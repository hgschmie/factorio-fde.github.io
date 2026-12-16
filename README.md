# Factorio Development Environment documentation

This repository publishes the [FDE documentation](https://factorio-fde.software-forge.com/). In the FDE workspace its checkout is `~/ai/fde/site`. The plugin source and release assets live in [hgschmie/intellij-factorio](https://github.com/hgschmie/intellij-factorio). A push to a plugin or an upstream fork does not update these pages.

## Editing the documentation

GitHub Pages builds the Markdown under `docs/` with Jekyll. Each page has a small YAML header for its title, optional introduction and layout. The shared header, navigation, screenshots and license footer live in `docs/_layouts/`, `docs/_includes/` and `docs/_data/navigation.yml`. Link to a page’s rendered `.html` URL. The home page links to the maintainer’s [Motivation](docs/motivation.md) and [Overview](docs/overview.md). Preserve the Overview’s Limitations section and feature groups when updating it.

The sidebar submenu and [Guides page](docs/guides.md) share the `children` list under `Guides` in `docs/_data/navigation.yml`. Keep those pages in `docs/guides/` and all other documentation pages directly in `docs/`. The Guides page takes each summary from the linked page’s `description`.

Use fenced Markdown blocks with a language such as `lua`, `json`, `sh`, `ini` or `text` for examples. Jekyll generates the syntax highlighting styled in `docs/assets/site.css`. The shared layout loads `docs/assets/code.js` on pages with code blocks to add Copy buttons.

The shared header and patch dashboard use Terminal Gear from `docs/assets/terminal-gear.svg` through `_includes/logo.html` and `_includes/favicons.html`. If the artwork changes, rebuild the PNG fallback with `rsvg-convert -w 64 -h 64 docs/assets/terminal-gear.svg -o docs/assets/favicon.png`. Keep the dashboard exporter’s references to both includes when updating its layout.

## Where a code change belongs

| When this changes | Update these source files in `docs/` |
| --- | --- |
| FDE features or limitations | `overview.md`, the summary in `index.md` and the affected walkthrough under `guides/`. |
| Mod creation, import or module setup | Check `guides/first-mod.md` against the released `FactorioWizard` and `ModSkeleton`, `guides/import.md` against `FactorioImport` and `ModDiscovery`, and `guides/two-mods.md` for cross-mod dependencies. Keep the standalone project first and introduce modules in the two-mod tutorial. Check this sequence in `install.md`, `index.md`, `overview.md` and `_data/navigation.yml`. |
| A control or default in IntelliJ’s Factorio Development Environment settings | `settings.md`. Check labels, defaults and module inheritance against the released plugin. |
| Game launch, native debugger, profiler, packaging or portal actions | `guides/debug.md`, `guides/profile.md` or `guides/package.md`, including screenshots and workshop steps. |
| FDE or EmmyLua2 downloads, official LSP4IJ version, prerequisites or validated platforms | `downloads.md`, `install.md`, `overview.md` and the version in `index.md`. Add each release to `changelog.md` using its published artifacts and pinned revisions. |
| A user-facing analyzer setting, annotation, EmmyLua2 setting, FMTK CLI option or packaging default | `toolchain.md`. Verify names, defaults and examples against the shipped revisions. |
| Analyzer behavior or a different packaged analyzer | The release comparison, source links and examples in `analysis.md` and `toolchain.md`. |
| Bundled FMTK revision or responsibilities | The FMTK credit and pinned source links in `index.md`, `guides/package.md` and `toolchain.md`. |
| Upstream patch status, source or reviews | Export the dashboard at a major milestone. Its public snapshot also supplies the table in `analysis.md`. |

For a change still in development, put the affected page names and the behavior to document in the build or release handoff. The installation guide describes what a reader can download today. The dated patch dashboard can reflect newer development work.

## Release and dependency updates

1. Use the FDE **release tag** to read `build.gradle.kts`, `emmy-analyzer.lock`, `lsp4ij.lock`, `toolkit.lock`, and the tagged release notes and acceptance results under `docs/`. These identify the versions, source revisions and tested IDEs. Extend the current macOS Apple silicon coverage statement only when a validation result covers another platform.
2. Inspect the published release with `gh api repos/hgschmie/intellij-factorio/releases/latest --jq '{tag_name, html_url, assets: [.assets[].browser_download_url]}'`. For a specific tag use `releases/tags/<tag>` instead of `releases/latest`. Use the returned asset URLs on the download and install pages. The FDE plugin ZIP and the EmmyLua2 companion ZIP are separate IntelliJ installs. The companion contains the analyzer. FDE 1.0.1 publishes the two plugin ZIPs and their checksums. Keep the GitHub source archive links and link the release notes and checksums, and keep LSP4IJ linked to [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij).
3. Check the page map above for changes to features, screenshots and examples. In the analyzer guide, identify both the packaged commit and the stock upstream commit used for the comparison. Keep the upstream FMTK credit and the link to the bundled fork revision current when its pin moves.

## Upstream patch milestones

The canonical inventory is `upstream/FIX_INVENTORY.md` in the FDE workspace. Follow `upstream/fix-dashboard/README.md` there to refresh the reviewed evidence, generate `upstream/FIX_DASHBOARD.html` and run its coverage checks. Once the major operation is complete, run the export from the **site checkout**.

```sh
python3 scripts/sync-dashboard.py ../upstream/FIX_DASHBOARD.html
git diff --stat -- docs/_data/patches.json docs/_layouts/dashboard.html
```

The exporter writes the public records to `docs/_data/patches.json` and the interactive renderer to `docs/_layouts/dashboard.html`. Jekyll uses the same records for `patches.md` and the active list included by `analysis.md`. Edit prose in those Markdown files. Reconcile any renderer changes in the exporter, then verify the reported counts, filters and a changed `UP-###` deep link. Commit any changed generated files together.

## Screenshots and workshop

Capture the real IntelliJ IDEA window on macOS in an isolated profile with the relevant plugins and the two-mod workshop. Capture a paused game and an evaluated expression for the debugger, and open a real recording for the profiler. Inspect the full-size image for personal path prefixes, including paths in the project tree and dialog fields. Blur those prefixes in the image itself before committing it. Keep the project names and useful path suffixes legible. Store the resulting WebP under `docs/assets/`, update the image dimensions, alt text and caption on the page, and check legibility on a narrow screen.

The 2026-12-16 screenshots used IntelliJ IDEA 2026.3.1 with the free feature set on macOS, FDE 1.1.1, EmmyLua2 0.30.0-228 and LSP4IJ 0.30.3. Use `two-mods` for both the project folder and the run configuration. Capture the Project view with just `workshop-lib` linked, then link `signal-workshop` too. Leave the installation inherited and **Mod directory** empty. The debugger ran Factorio 2.1.28 with the example mods, paused on line 3 of `signal-workshop/control.lua` and evaluated `counter.next(41)` to `42`. The profiler displayed an existing recording of `fmtk-probe`. Update this record with the next capture.

For the first tutorial, capture **New Project → Factorio Mod** with the Hand Crank fields filled in, the project location under the isolated Factorio home’s `mods` folder, and the generated project with `info.json` open. Verify that a new Factorio run configuration selects the only mod automatically.

The single-mod tutorial uses original Lua in `docs/examples/starter/fde-hand-crank/`. Keep the Lua and locale listings in `guides/first-mod.md` identical to those files. Wrap Lua containing double braces in Liquid raw tags. Check the [GitHub import example](https://github.com/hgschmie/factorio-ai-extended-underground-pipes) for changes to its internal name, game version or startup log. The advanced example lives under `docs/examples/two-mods/`.

Rebuild both archives with `python3 scripts/package-example.py`. Run `python3 -m zipfile -t` on each ZIP and keep the sources, ZIPs and walkthroughs together. Hand Crank has one versioned mod folder and can run directly from its ZIP. A version bump requires updating the download links. Extract `two-mods.zip` before testing its two mod folders. Use a separate test mod directory for each example. Check Hand Crank for 100 and 200 kJ after two presses and the workshop for counts 1 and 2.

## Preview and publish

From the site checkout, build with the GitHub Pages Jekyll image and serve the generated files locally. These commands use the image from the Pages build action, including its Jekyll and kramdown versions. Rerun the build after editing a page.

```sh
mkdir -p _site
docker run --rm --platform linux/amd64 --network none \
  -e PAGES_REPO_NWO=hgschmie/factorio-fde.github.io \
  -v "$PWD/docs:/source:ro" -v "$PWD/_site:/preview" \
  --entrypoint github-pages ghcr.io/actions/jekyll-build-pages:v1.0.13 \
  build --source /source --destination /preview
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open <http://127.0.0.1:8000/>. Check the affected navigation, images and downloads. For layout changes, check a desktop and a phone-sized viewport, including the shared footer on the dashboard. After a dashboard export, also check the repository/status filters, active analyzer count and a patch deep link.

GitHub Pages serves the `main` branch from `/docs`. The custom hostname lives in `docs/CNAME`. Stage the intended sources, run `git diff --cached --check`, then commit and push to `origin/main`. Find the Pages run for the exact commit and verify the public result.

```sh
site_commit=$(git rev-parse HEAD)
gh run list --repo hgschmie/factorio-fde.github.io --commit "$site_commit" --json databaseId,workflowName,status,conclusion
# Substitute the databaseId of the pages-build-deployment run.
gh run watch RUN_ID --repo hgschmie/factorio-fde.github.io --exit-status
curl -fsSL "https://factorio-fde.software-forge.com/patches.html?rev=$site_commit"
```

Record the site commit and verified public page in the release or dashboard handoff. To inspect the publishing configuration, use `gh api repos/hgschmie/factorio-fde.github.io/pages --jq '{source,cname,https_enforced}'`. For a domain problem, `dig +short CNAME factorio-fde.software-forge.com` should return the Pages owner host, `hgschmie.github.io.`.

Barlow Condensed is distributed under the SIL Open Font License in `docs/assets/fonts/OFL.txt`.
