# Factorio Development Environment documentation

This repository publishes the [FDE documentation](https://factorio-fde.software-forge.com/). In the FDE workspace its checkout is `~/ai/fde/site`. The plugin source and release assets live in [hgschmie/intellij-factorio](https://github.com/hgschmie/intellij-factorio). A push to a plugin or an upstream fork does not update these pages.

## Where a code change belongs

| When this changes | Update these files in `docs/` |
| --- | --- |
| FDE features, menu names, module setup or dependency routing | `index.html` feature list and the affected instructions in `guides/install.html` or `guides/workspace.html`. |
| Game launch, native debugger, Lua REPL, profiler, packaging or portal actions | The walkthrough in `guides/debug.html`, `guides/profile.html` or `guides/package.html`, plus screenshots or workshop steps that show the changed behavior. |
| FDE or EmmyLua2 downloads, official LSP4IJ version, prerequisites or tested platforms | `guides/downloads.html`, `guides/install.html` and the version or platform text on `index.html`. |
| Analyzer behavior or the analyzer included in EmmyLua2 | The release comparison, upstream reference, packaged source link and affected examples in `guides/analysis.html`. The patch list on that page comes from the dashboard export. |
| Bundled FMTK revision or a change in the services FMTK provides | The FMTK credit, pinned source links and feature descriptions on `index.html` and `guides/package.html`, plus the guide for the affected service. |
| An upstream patch is added, merged, absorbed or retired, or its branch or review status changes | At the next major refresh, export `patches.html` and the active list in `guides/analysis.html` together. |

For a change still in development, put the affected page names and the behavior to document in the build or release handoff. The installation guide describes what a reader can download today. The dated patch dashboard can reflect newer development work.

## Release and dependency updates

1. Use the FDE **release tag** to read `build.gradle.kts`, `emmy-analyzer.lock`, `lsp4ij.lock`, `toolkit.lock`, and the tagged release notes and acceptance results under `docs/`. These identify the versions, source revisions and tested IDEs. Extend the current macOS Apple silicon coverage statement only when a validation result covers another platform.
2. Inspect the published release with `gh api repos/hgschmie/intellij-factorio/releases/latest --jq '{tag_name, html_url, assets: [.assets[].browser_download_url]}'`. For a specific tag use `releases/tags/<tag>` instead of `releases/latest`. Use the returned asset URLs on the download and install pages. The FDE plugin ZIP and the EmmyLua2 companion ZIP are separate IntelliJ installs. The companion contains the analyzer. The standalone analyzer archive is for other language-server clients. Link the release notes, checksums and license notices, and keep LSP4IJ linked to [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij).
3. Check the page map above for changes to features, screenshots and examples. In the analyzer guide, identify both the packaged commit and the stock upstream commit used for the comparison. Keep the upstream FMTK credit and the link to the bundled fork revision current when its pin moves.

## Upstream patch milestones

The canonical inventory is `upstream/FIX_INVENTORY.md` in the FDE workspace. Follow `upstream/fix-dashboard/README.md` there to refresh the reviewed evidence, generate `upstream/FIX_DASHBOARD.html` and run its coverage checks. Once the major operation is complete, run the export from the **site checkout**.

```sh
python3 scripts/sync-dashboard.py ../upstream/FIX_DASHBOARD.html
git diff --stat -- docs/patches.html docs/guides/analysis.html
```

The exporter retains the dashboard renderer, selects public fields and links, and replaces the table between the `analyzer-list` markers. Edit the explanatory text outside those markers. Check the reported total and active-analyzer counts against the workspace dashboard, then open a changed `UP-###` link from the list and check its status, source and review. If the exporter reports a changed renderer or a workspace-only path, reconcile the exporter with the reviewed source before publishing. Commit both generated outputs together.

## Screenshots and workshop

Capture the real IntelliJ IDEA window on macOS in an isolated profile with the relevant plugins and the two-mod workshop. Capture a paused game and an evaluated expression for the debugger, and open a real recording for the profiler. Store the resulting WebP under `docs/assets/`, update the image dimensions, alt text and caption on the page, and check legibility on a narrow screen.

The 1.0.0 screenshots used IDEA 2026.3.1 with the free feature set, FDE 0.9.11-dev, EmmyLua2 0.30.0-223 and LSP4IJ 0.30.3. The workshop debugger ran Factorio 2.1.27. Update this record with the next capture.

Edit the example mods under `docs/examples/workshop/`, then run `python3 scripts/package-example.py` and `python3 -m zipfile -t docs/examples/workshop.zip` from this checkout. Check that the ZIP opens with the two documented mod folders under `workshop/`. Keep the source, ZIP and walkthrough together in the change.

The maintainer’s motivation document belongs at the marked place between the hero and the guides in `docs/index.html`.

## Preview and publish

1. From the site checkout run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` and open <http://127.0.0.1:8000/>. Check the affected navigation, links, images and downloads. For layout changes, check a desktop and a phone-sized viewport. For a dashboard export, also exercise the repository/status filters and a patch deep link.
2. Review the diff and run `git diff --cached --check` after staging the intended files. Commit and push the reviewed site change to `origin/main` in [hgschmie/factorio-fde.github.io](https://github.com/hgschmie/factorio-fde.github.io). GitHub Pages serves the static files in `main:/docs`. Keep `docs/.nojekyll` and the custom hostname in `docs/CNAME`.
3. Find the Pages run for the pushed commit and watch it finish. Then open the changed page on the custom domain. For example, after a dashboard refresh, run the following from the checkout holding the published revision. The final command compares the deployed HTML with the local file.

```sh
site_commit=$(git rev-parse HEAD)
gh run list --repo hgschmie/factorio-fde.github.io --commit "$site_commit" --json databaseId,workflowName,status,conclusion
# Substitute the databaseId of the pages-build-deployment run.
gh run watch RUN_ID --repo hgschmie/factorio-fde.github.io --exit-status
curl -fsSL "https://factorio-fde.software-forge.com/patches.html?rev=$site_commit" | cmp - docs/patches.html
```

Record the site commit and verified public page in the release or dashboard handoff. To inspect the publishing configuration, use `gh api repos/hgschmie/factorio-fde.github.io/pages --jq '{source,cname,https_enforced}'`. For a domain problem, `dig +short CNAME factorio-fde.software-forge.com` should return the Pages owner host, `hgschmie.github.io.`.

Barlow Condensed is distributed under the SIL Open Font License in `docs/assets/fonts/OFL.txt`.
