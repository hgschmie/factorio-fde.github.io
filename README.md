# Factorio Development Environment documentation

The public FDE site includes plugin downloads, an installation guide, a two-mod workshop, debugger and profiler walkthroughs, packaging, and the upstream patch dashboard.

## Preview and publish

Run `python3 -m http.server 8000 --directory docs` from this checkout and open <http://localhost:8000/>. GitHub Pages publishes `/docs` on `main` at [factorio-fde.software-forge.com](https://factorio-fde.software-forge.com/). The custom domain belongs in `docs/CNAME`.

## Update for a release

- Keep the tested IntelliJ, Factorio, Node and platform information in `docs/guides/install.html` and `docs/guides/downloads.html` current. LSP4IJ comes from JetBrains Marketplace. FDE, the companion EmmyLua2 ZIP and the standalone analyzer are separate assets in the FDE GitHub release. After publishing a new version, verify the asset names against GitHub Releases and update the direct download links and version labels.
- After the workspace build tooling regenerates its canonical patch dashboard, run `python3 scripts/sync-dashboard.py ../upstream/FIX_DASHBOARD.html` from this checkout. Commit the generated `docs/patches.html` and the refreshed list in `docs/guides/analysis.html` together. Update the guide’s packaged analyzer revision when the companion changes. The exporter keeps the original renderer and verified lifecycle data and only includes publicly usable source and review links.
- The maintainer’s forthcoming motivation text belongs at the marked insertion point between the hero and the guides in `docs/index.html`.
- The example sources live in `docs/examples/workshop/`. After editing, run `python3 scripts/package-example.py`. Its ZIP expands to a single directory containing both mods.

## Screenshots

The screenshots come from a native macOS session in IntelliJ IDEA 2026.3.1 with the free feature set, FDE 0.9.11-dev, EmmyLua2 0.30.0-223 and LSP4IJ 0.30.3. The debugger images show the two-mod workshop running in Factorio 2.1.27, including a real REPL evaluation. The profiler shows a saved native Factorio recording. Capture the actual IDE window or menu on macOS when refreshing these images.

Barlow Condensed is distributed under the SIL Open Font License in `docs/assets/fonts/OFL.txt`.
