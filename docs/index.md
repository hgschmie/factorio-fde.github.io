---
layout: home
title: Factorio mod development in IntelliJ IDEA
headline: Develop Factorio mods in *IntelliJ IDEA.*
description: Edit Lua against the game’s API, work on several mods in one project, and pause Factorio at a breakpoint in your editor.
release: 1.0.0
screenshot: /assets/workshop-debugger.webp
screenshot_alt: IntelliJ IDEA on macOS paused at command registration in the two-mods project with the Lua stack frame and locals visible
caption: The two-mods project in Factorio’s native debugger on macOS. Open the full-size screenshot.
---

## Start building
{: #guides}

- [Install and configure](guides/install.html)
  Choose your IntelliJ version, install the necessary plugins, and connect the Factorio API.
- [Create your first mod](guides/first-mod.html)
  Add a Factorio Mod module, write a key handler and try it in a new game.
- [Import a mod from GitHub](guides/import.html)
  Clone an existing mod, attach its folder and check the change in Factorio.
{: .start-guides}

## IntelliJ IDEA Integration
{: #features}

- **Mod projects and dependencies.** Give each mod its own IntelliJ module, Lua settings and dependencies. [Start with one mod](guides/first-mod.html) or [connect several mods](guides/two-mods.html).
- **Game API in the editor.** Generate runtime and prototype definitions from the installed game. Complete names, read API documentation on hover and follow declarations across mods. [Lua analyzer improvements](guides/analysis.html).
- **Project diagnostics.** Filter Lua, locale and changelog problems by module or severity and jump to the source. [Check diagnostics](guides/two-mods.html#diagnostics).
- **Live Lua debugging.** Launch a test save, step across mods and evaluate expressions in the selected Lua frame. [Debugger guide](guides/debug.html).
- **Lua profiling.** Capture an interval and inspect its flame graph, call tree and method list. [Profiler guide](guides/profile.html).
- **Packaging and release.** Build a ZIP, synchronize portal metadata and publish the selected mod. [Packaging guide](guides/package.html).
{: .home-features}

See [feature overview and limitations](overview.html) for the supported platform, Factorio version, and the changes in each component.

[Report a plugin issue](https://github.com/hgschmie/intellij-factorio/issues).
