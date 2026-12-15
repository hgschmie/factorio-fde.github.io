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

[Why I built FDE](motivation.html) · [Feature overview and limitations](overview.html)

## Start building
{: #guides}

- [Install and configure](guides/install.html)
  Choose your IntelliJ version, install the necessary plugins, and connect the Factorio API.
- [Set up your workspace](guides/workspace.html)
  Give each mod its own module and follow a Lua import into a sibling mod.
- [Debug a running mod](guides/debug.html)
  Launch a test save, stop in a command handler, and inspect its live Lua values.
{: .start-guides}

### A two-mod workshop

One mod registers the in-game command `/fde-count`. The other supplies the counter it calls. Try module imports, completion, and breakpoints on a few lines of Lua. [Open the workshop](guides/workspace.html#example) or [download both mods](examples/workshop.zip).

## What FDE adds to IntelliJ IDEA
{: #features}

- **Mod projects and dependencies.** Create or import a mod as an IntelliJ module with its own Lua settings and dependencies. [Workspace guide](guides/workspace.html).
- **Game API in the editor.** Generate runtime and prototype definitions from the installed game. Complete names, read API documentation on hover and follow declarations across mods. [Lua analyzer improvements](guides/analysis.html).
- **Project diagnostics.** Filter Lua, locale and changelog problems by module or severity and jump to the source. [Check diagnostics](guides/workspace.html#diagnostics).
- **Live Lua debugging.** Launch a test save, step across mods and evaluate expressions in the selected Lua frame. [Debugger guide](guides/debug.html).
- **Lua profiling.** Capture an interval and inspect its flame graph, call tree and method list. [Profiler guide](guides/profile.html).
- **Packaging and release.** Build a ZIP, synchronize portal metadata and publish the selected mod. [Packaging guide](guides/package.html).
{: .home-features}

Read the [feature overview and limitations](overview.html) for the supported platform, Factorio version, and the changes in each component.

## Under the hood

FDE bundles parts of a forked and patched **Factorio Modding Tool Kit (FMTK)** to generate API definitions, provide locale and changelog language services, and package mods. EmmyLua2 supplies Lua editing and the companion analyzer. LSP4IJ connects these tools to IntelliJ. [Original FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) · [Bundled FMTK revision](https://github.com/hgschmie/vscode-factoriomod-debug/commit/73d44dcd4d0d128a51947393c71c55c632806722).

See [Using FDE’s patched tools](guides/toolchain.html) for configuration examples and CLI options. The [patch dashboard](patches.html) tracks individual changes and their upstream status.

[Report a plugin issue](https://github.com/hgschmie/intellij-factorio/issues).
