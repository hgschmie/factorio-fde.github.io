---
title: FDE overview
---

FDE is based on [IntelliJ-EmmyLua2](https://github.com/EmmyLua/Intellij-EmmyLua2) and the [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust). It uses [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) under the hood and integrates with IntelliJ using [lsp4ij](https://github.com/redhat-developer/lsp4ij).

There are a number of patches applied to all of those that will be slowly funneled back upstream, depending on their willingness and ability to absorb patches. There is a [patch dashboard](patches.html) which tracks the state of all patches.

| Dependency | Our revision | Upstream base | Base date | Closest upstream release | Our patches |
| --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [ee5fd7e](https://github.com/hgschmie/Intellij-EmmyLua2/commit/ee5fd7ec22368a39a5381eba176ccf360442bd5e) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 3 commits |
| EmmyLua analyzer | [4917ce6c7](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4917ce6c760a609241131de0a498289f7f75d7ba) | [2d2374fac](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/2d2374facd9a6cdad073a32e8b9beb376dac7f58) | Dec 3 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 101 fixes, 100 still active |
| FMTK | [73d44dc](https://github.com/hgschmie/vscode-factoriomod-debug/commit/73d44dcd4d0d128a51947393c71c55c632806722) | [44a5ab3](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/44a5ab3e6c8fbd6b284207743846a068db33fc02) (`next`) | Sep 1 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 fixes, including one test-only |
| LSP4IJ | [320410dd](https://github.com/redhat-developer/lsp4ij/commit/320410dd86330cc11646058d06d5c7e1f7fce037) | [320410dd](https://github.com/redhat-developer/lsp4ij/commit/320410dd86330cc11646058d06d5c7e1f7fce037) | Dec 7 | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | 0 |
{: #dependencies}

As of December 14, 2026. All dates are in 2026 (UTC). LSP4IJ 0.30.3 already includes all six of our contributions.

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
