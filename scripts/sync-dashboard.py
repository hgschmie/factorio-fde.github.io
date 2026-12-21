"""Publish a portable copy of the workspace dashboard and its active analyzer list."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

DOCS = Path(__file__).resolve().parents[1] / "docs"
DATA = re.compile(r'(<script id="dashboard-data" type="application/json">)(.*?)(</script>)', re.S)


def fields(record, names):
    return {key: record[key] for key in names.split() if key in record}


def public_urls(values):
    return [value for value in values if urlsplit(value).scheme == "https" and urlsplit(value).hostname == "github.com"]


def public_row(row):
    public = fields(row, "id repository title normalized_status status_label "
                         "proposal_at merged_at pr_closed_at retirement_date "
                         "local_retention_label "
                         "source_prerequisite_count pr_filter branch branch_url")
    # The build's free-text notes can refer to workspace-only receipts. The public view uses
    # the same lifecycle state, verified dates and source graph without those internal notes.
    status = row["normalized_status"]
    descriptions = {
        "local_unsubmitted": "Maintained in the fork. No open upstream proposal is recorded.",
        "open_pr": "Proposed upstream. See the pull request for its current discussion.",
        "merged": "Merged upstream.",
        "rejected": "Closed upstream without merging. The FMTK fork retains the change.",
        "superseded": "Superseded by a later change.",
        "absorbed": "The behavior is supplied by another change.",
        "internal": "Used by the development build.",
        "inactive_alternative": "Preserved as an inactive alternative.",
        "historical_backport": "Preserved as a historical backport.",
    }
    public["disposition_reason"] = public["status_description"] = descriptions[status]
    public["creation"] = fields(row["creation"], "value timezone precision")
    public["creation"]["source"] = "Original implementation date from the maintained inventory"
    public["retirement_date_source"] = "Verified upstream merge" if status == "merged" else "Maintained inventory"
    public["retirement_date_unknown_reason"] = "No retirement date recorded"
    # Some older titles retain a Markdown link to the same branch.
    public["title"] = re.sub(r"^\[(.+)\]\(https://[^)]+\)$", r"\1", row["title"])
    public["evidence_links"] = public_urls(row["evidence_links"])
    public["internal_reviews"] = [fields(review, "number url state draft readiness branch branch_url merged_at")
                                  for review in row.get("internal_reviews", [])]
    if row.get("local_retention"):
        public["local_retention"] = {"reason": "Retained indefinitely in the local FMTK fork."}
    if row.get("pr"):
        public["pr"] = fields(row["pr"], "number url state ready_at verified_at")
        public["pr"]["source"] = "GitHub"
    dep = public["dependency"] = fields(row["dependency"], "assessment reviewed_source_graph "
        "source_prerequisites all_source_prerequisites source_dependents all_source_dependents "
        "build_dependencies consumer_dependencies accidental_history cleanup_state label reviewed_head reviewed_base")
    dep["evidence_links"] = public_urls(row["dependency"].get("evidence_links", []))
    if row.get("maintenance"):
        public["maintenance"] = fields(row["maintenance"], "group_id kind constituent_ids maintained_branch "
            "maintained_head up_scoped_source_cut source_base own_constituent_commits original_branch original_head "
            "archive_ref external_group_source_prerequisites source_carrier_requirements validation_mode source_prefix_note")
        if "external_group_source_prerequisites" in row["maintenance"]:
            public["maintenance"]["external_group_source_prerequisites"] = [
                fields(item, "id base cut previous_cut")
                for item in row["maintenance"]["external_group_source_prerequisites"]
            ]
        public["maintenance"]["source_carrier_requirements"] = [
            fields(item, "prerequisite_id symbol cut required_source_scope semantic_boundary cut_interpretation")
            for item in row["maintenance"].get("source_carrier_requirements", [])
        ]
    return public


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dashboard", type=Path, help="Generated upstream/FIX_DASHBOARD.html")
    args = parser.parse_args()
    original = args.dashboard.read_text()
    match = DATA.search(original)
    if not match:
        parser.error("Missing build dashboard data")
    snapshot = json.loads(match[2])
    if snapshot["schema"] != 2:
        parser.error("Unsupported dashboard schema")
    snapshot["rows"] = [public_row(row) for row in snapshot["rows"]]
    active = sorted((row for row in snapshot["rows"] if row["repository"] == "Analyzer"
                     and row["normalized_status"] in ("local_unsubmitted", "open_pr")), key=lambda row: row["id"])
    counts = snapshot["maintenance_summary"]
    if not active or len(active) != counts["active_behavior_count"]:
        parser.error("Analyzer list and maintenance summary disagree")
    # The dashboard and the Markdown analyzer guide share this public snapshot.
    data = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    rendered = DATA.sub(lambda m: m[1] + "{{ site.data.patches | jsonify | replace: '<', '\\u003c' }}" + m[3],
                        original, count=1)
    # Fail on a changed template so a future refresh cannot publish an offline-only navigation target.
    def adapt_once(before, after):
        nonlocal rendered
        if rendered.count(before) != 1:
            parser.error(f"Dashboard renderer changed at {before!r}")
        rendered = rendered.replace(before, after, 1)

    adapt_once('<span class="mark" aria-hidden="true">↗</span>', '{% include logo.html %}')
    adapt_once('.mark{display:grid;place-items:center;width:29px;height:29px;background:var(--accent);color:white;border-radius:7px;font-size:18px}',
               '.brand img{flex:none}')
    adapt_once('<a href="FIX_INVENTORY.md">Canonical inventory ↗</a>', '<a href="./">FDE documentation</a>')
    adapt_once('<a href="fix-dashboard/README.md">About this view ↗</a>', '<a href="analysis.html">Lua analyzer changes</a>')
    adapt_once('<a href="FIX_INVENTORY.md">the canonical inventory</a>', '<a href="analysis.html#all-patches">the analyzer patch list</a>')
    adapt_once("['Canonical inventory','FIX_INVENTORY.md'],", "")
    adapt_once("function link(url,label){if(!url)return null;", "function link(url,label){if(!url || !url.startsWith('https://github.com/'))return null;")
    adapt_once('render();\n</script>', "render();\nconst requested = location.hash.slice(5);\nif (location.hash.startsWith('#fix-') && byId.has(requested)) focusFix(requested);\n</script>")
    adapt_once("<h1>Upstream fixes</h1>", "<h1>{{ page.title | escape }}</h1>")
    adapt_once('<footer class="foot">', '<div class="foot">')
    adapt_once('</span></footer>', '</span></div>')
    adapt_once('<p class="lede">Every fix, from first implementation to upstream resolution.<br>Explore current work and the history behind it.</p>',
               '<div class="lede">{{ content }}</div>')
    adapt_once("</head>", '{% include favicons.html %}\n<link rel="stylesheet" href="{{ \'/assets/footer.css\' | relative_url }}">\n</head>')
    adapt_once("</body>", "{% include footer.html %}\n</body>")
    if re.search(r'(?:/Users/|\.\./memory/|href="(?:FIX_INVENTORY|fix-dashboard/))', rendered + data):
        parser.error("A workspace-only path remains in the public dashboard")
    (DOCS / "_data" / "patches.json").write_text(data)
    (DOCS / "_layouts" / "dashboard.html").write_text(rendered)
    print(f'Published {len(snapshot["rows"])} dashboard records and {len(active)} active analyzer changes.')


if __name__ == "__main__":
    main()
