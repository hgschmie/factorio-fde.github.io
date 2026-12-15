---
layout: home
title: Factorio mod development in IntelliJ IDEA
headline: Develop Factorio mods in *IntelliJ IDEA.*
description: Edit Lua against the game’s API, work on several mods in one project, and pause Factorio at a breakpoint in your editor.
release: 1.0.0
platform: Tested only on macOS with Apple silicon.
screenshot: /assets/workshop-debugger.webp
screenshot_alt: IntelliJ IDEA on macOS paused at the workshop command registration with the Lua stack frame and locals visible
caption: The workshop running in Factorio’s native debugger on macOS. Open the full-size screenshot.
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

### First example · Hand Crank

Point at an accumulator and press a key to charge it. [Build Hand Crank from scratch](guides/first-mod.html#create) or [download the working mod](examples/fde-hand-crank_0.1.0.zip) and [import its source](guides/import.html#zip).

### Advanced workshop · Connect two mods

One mod registers the in-game command `/fde-count`. The other supplies the counter it calls. Try module imports, completion, and breakpoints on a few lines of Lua. [Open the workshop](guides/workspace.html#example) or [download both mods](examples/workshop.zip).

## What FDE adds to IntelliJ IDEA
{: #features}

- **Mod projects and dependencies.** Give each mod its own IntelliJ module, Lua settings and dependencies. [Start with one mod](guides/first-mod.html) or [connect several mods](guides/workspace.html).
- **Game API in the editor.** Generate runtime and prototype definitions from the installed game. Complete names, read API documentation on hover and follow declarations across mods. [Lua analyzer improvements](guides/analysis.html).
- **Project diagnostics.** Filter Lua, locale and changelog problems by module or severity and jump to the source. [Check diagnostics](guides/workspace.html#diagnostics).
- **Live Lua debugging.** Launch a test save, step across mods and evaluate expressions in the selected Lua frame. [Debugger guide](guides/debug.html).
- **Lua profiling.** Capture an interval and inspect its flame graph, call tree and method list. [Profiler guide](guides/profile.html).
- **Packaging and release.** Build a ZIP, synchronize portal metadata and publish the selected mod. [Packaging guide](guides/package.html).
{: .home-features}

Read the [feature overview and limitations](overview.html) for the supported platform, Factorio version, and the changes in each component.

## Under the hood

FDE bundles the FMTK CLI to generate API definitions, provide locale and changelog language services, package and publish mods. EmmyLua2 supplies Lua language services. LSP4IJ connects these tools to IntelliJ. [Original FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) · [Bundled FMTK revision](https://github.com/hgschmie/vscode-factoriomod-debug/commit/73d44dcd4d0d128a51947393c71c55c632806722).

See [Using FDE’s patched tools](guides/toolchain.html) for configuration examples and CLI options. The [patch dashboard](patches.html) tracks individual changes and their upstream status.

[Report a plugin issue](https://github.com/hgschmie/intellij-factorio/issues).
