---
layout: home
title: Factorio mod development in IntelliJ IDEA
headline: Develop Factorio mods in *IntelliJ IDEA.*
description: Edit Lua against the game’s API, work on several mods in one project, and pause Factorio at a breakpoint in your editor.
release: 1.1.1
screenshot: /assets/workshop-debugger.webp
screenshot_alt: IntelliJ IDEA on macOS paused at command registration in the two-mods project with the Lua stack frame and locals visible
caption: The two-mods project in Factorio’s native debugger on macOS. Open the full-size screenshot.
---

## Start building
{: #guides}

- [Install and configure](install.html)
  Choose your IntelliJ version, install the necessary plugins, and connect the Factorio API.
- [Create your first mod](guides/first-mod.html)
  Create a project with the Factorio Mod wizard, write a key handler and try it in a new game.
- [Use dependent mods](guides/two-mods.html)
  Connect two mods in one project and follow a call from one mod into the other.
{: .start-guides}

## IntelliJ IDEA Integration
{: #features}

- **Mod projects and dependencies.** [Create a project](guides/first-mod.html), [import a mod from GitHub](guides/import.html) or [connect several mods](guides/two-mods.html) with separate Lua settings and dependencies.
- **Game API in the editor.** Generate runtime and prototype definitions from the installed game. Complete names, read API documentation on hover and follow declarations across mods. [Lua analyzer improvements](analysis.html).
- **Project diagnostics.** Filter Lua, locale and changelog problems by module or severity and jump to the source. [Check diagnostics](guides/two-mods.html#diagnostics).
- **Live Lua debugging.** Launch a test save, step across mods and evaluate expressions in the selected Lua frame. [Debugger guide](guides/debug.html).
- **Lua profiling.** Capture an interval and inspect its flame graph, call tree and method list. [Profiler guide](guides/profile.html).
- **Packaging and release.** Build a ZIP, synchronize portal metadata and publish the selected mod. [Packaging guide](guides/package.html).
{: .home-features}

See [feature overview and limitations](overview.html) for the supported platform, Factorio version, and the changes in each component.

[Report a plugin issue](https://github.com/hgschmie/intellij-factorio/issues).
