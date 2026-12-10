# Factorio Development Environment documentation

This repository contains the public installation guide, multi-module workshop, debugger and profiler walkthroughs, and packaging guide for FDE.

## Preview and publish

Run `python3 -m http.server 8000 --directory docs` from this checkout and open <http://localhost:8000/>. The pages are static HTML and CSS. GitHub Pages publishes `/docs` on `main` at [factorio-fde.software-forge.com](https://factorio-fde.software-forge.com/). Keep the custom domain in `docs/CNAME`. All local links resolve relative to the publishing root so the same files work at an account or project Pages address.

## Update the guides

The guides live in `docs/guides/`. Keep installation requirements, archive availability, and tested versions in `install.html` together. When the first release is published, replace its preview notice with the actual release and companion download links and verified platform coverage. This repository distributes the example source, not the plugins.

The example mod folders live under `docs/examples/workshop/`. After editing the example, run `python3 scripts/package-example.py` to refresh its download. The archive expands to a single `workshop/` folder containing both mods.

The debugger and REPL images are crops of an FDE debug session. The toolchain, module, launch, wizard, and profiler figures show the plugin’s real IntelliJ components. The module and launch forms use portable example paths. The installation menu screenshot is linked from JetBrains’ IntelliJ IDEA documentation and credited on the installation page. Barlow Condensed is distributed under the SIL Open Font License in `docs/assets/fonts/OFL.txt`.
