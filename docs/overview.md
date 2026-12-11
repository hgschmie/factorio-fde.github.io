---
title: FDE overview
---

## Limitations

- **macOS 27 on Apple silicon (arm64)** is the only platform I run and test. I expect a Linux or Windows port to be feasible, but I don’t use either platform for FDE. If you need a port, I’m happy to look at patches.
- **Factorio 2.1** is the supported game version. I don’t plan to support earlier versions. Upgrading Factorio is free. If you want to keep developing for Factorio 2.0 or earlier, [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) is an option.
- **FDE requires the patched EmmyLua2 IntelliJ plugin and the EmmyLua language server.** I don’t plan to add support for LuaLS. The [downloads page](guides/downloads.html) has the matching companion plugin.

## Features

### Core FDE

- Work in IntelliJ’s native Project, Problems, Run, Debug and Profiler windows.
- Manage several Factorio mods as modules in one project, each with its own dependencies and analyzer configuration. [Set up a multi-mod project](guides/workspace.html).
- Run the game and debug mods through the Debug Adapter Protocol (DAP). Capture a Lua profile and navigate from a slow call to its source. [Debugging](guides/debug.html) · [Profiling](guides/profile.html).
- Build a mod ZIP, prepare a release and publish it to the Factorio Mod Portal using the bundled FMTK. [Package a mod](guides/package.html).

### FDE-specific changes in IntelliJ-EmmyLua2

- Route each mod’s Lua files to the language server responsible for its IntelliJ module.
- Apply runtime changes to the appropriate server. A Factorio module keeps its game-specific Lua runtime when the default for other Lua projects changes.

The Marketplace build 0.25.1.124-IDEA262 already includes per-file routing and default-server restarts. FDE 1.0.0 ships its own companion for the patched analyzer and handling of nested mod roots. [File routing](https://github.com/EmmyLua/Intellij-EmmyLua2/pull/60) · [Details in the usage guide](guides/toolchain.html#emmylua2).

### FDE-specific changes in the EmmyLua analyzer

- Dictionary lookups and nil guards with `strict.tableIndex`
- Separate read and write types for API properties
- More accurate function returns and nested calls
- Better checking of table-shaped API calls
- Stronger typing for collections, iterators and callbacks
- Metatable-aware navigation, hover and completion
- Diagnostics that keep up with edits
- Protection against cyclic generic inheritance

The analyzer has accumulated more than a hundred patches over the life of the project. I plan to offer them upstream gradually, as maintainers have time to review them. My hope is that one day the dashboard will show no open patches. [Configuration and annotation examples](guides/toolchain.html#analyzer) · [Active analyzer changes](guides/analysis.html#all-patches) · [Patch dashboard](patches.html).

### FDE-specific changes in FMTK

- Generate separate read and write types for Factorio API properties.
- Preserve the return values of typed `remote.call` interfaces, including multiple return values.
- Keep Factorio’s numeric enums usable as integers.
- Describe Factorio-specific types such as `LocalisedString` and the coordinate forms the game accepts.
- Refresh locale and changelog diagnostics when files change outside the editor.

See [the FMTK usage notes](guides/toolchain.html#fmtk) for the definition generator and mod packaging defaults.
