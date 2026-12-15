---
title: FDE overview
---

FDE is based on [IntelliJ-EmmyLua2](https://github.com/EmmyLua/Intellij-EmmyLua2) and the [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust). It uses [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) under the hood and integrates with IntelliJ using [lsp4ij](https://github.com/redhat-developer/lsp4ij).

There are a number of patches applied to all of those that will be slowly funneled back upstream, depending on their willingness and ability to absorb patches. There is a [patch dashboard](patches.html) which tracks the state of all patches.

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [cc8ac39](https://github.com/hgschmie/Intellij-EmmyLua2/commit/cc8ac39e6a12f6c374dcfa45167210aa1ff213c3) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 1 | 0.30.0-224 |
| EmmyLua analyzer | [4eed71eb1](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) | [a8bea03d9](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76) | Dec 8 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-224 |
| FMTK | [74b007d](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.2.0-15 |
| LSP4IJ | - | - | - | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | - |
{: #dependencies}

(December 14, 2026)


## Limitations

- This has only been tested on **macOS 27 on Apple silicon (arm64)**. It is the only platform I use and test on. I expect a Linux or Windows port to be feasible, but I don't use either platform for FDE. If you need a port, I'm happy to look at patches. The analyzer is the only binary piece and the plugin contains ARM64 and x86_64 binaries for macOS, Windows and Linux.
- **Factorio 2.1** is the supported game version. I don't plan to support earlier versions. Upgrading Factorio is free. If you want to keep developing for Factorio 2.0 or earlier, [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) is an option.
- **FDE requires the patched EmmyLua2 IntelliJ plugin.** I don't plan to add support for LuaLS. Everything is available from the [downloads page](guides/downloads.html).

## Features

### Core FDE

- Uses IntelliJ's native Project, Problems, Run, Debug and Profiler windows.
- Add a single mod as an IntelliJ module. [Create a mod from scratch](guides/first-mod.html) or [clone and import an existing mod](guides/import.html).
- Manage several Factorio mods as modules in one project, each with its own dependencies and analyzer configuration. [Set up a multi-mod project](guides/workspace.html).
- Run and debugging using the IntelliJ configurations through the Debug Adapter Protocol (DAP). Capture profiling information and navigate from a slow call to its source. [Debugging](guides/debug.html) · [Profiling](guides/profile.html).
- Build a mod ZIP, prepare a release and publish it to the Factorio Mod Portal using the bundled FMTK CLI. [Package a mod](guides/package.html).

### FDE-specific changes in IntelliJ-EmmyLua2

- Route each mod's Lua files to the language server responsible for its IntelliJ module.
- Apply runtime changes to the appropriate server. A Factorio module keeps its game-specific Lua runtime when the default for other Lua projects changes.

### FDE-specific changes in the EmmyLua analyzer

- Dictionary lookups and nil guards with `strict.tableIndex`
- Separate read and write types for API properties
- More accurate function returns and nested calls
- Better checking of table-shaped API calls
- Stronger typing for collections, iterators and callbacks
- Metatable-aware navigation, hover and completion
- Diagnostics that keep up with edits
- Protection against cyclic generic inheritance

The analyzer has accumulated more than a hundred patches during the development of this project. I keep rebasing onto the project main branch as the upstream stabilizes.

### FDE-specific changes in the FMTK

- Generate separate read and write types for Factorio API properties.
- Preserve the return values of typed `remote.call` interfaces, including multiple return values.
- Make numeric enums usable as integers.
- Describe Factorio-specific types such as `LocalisedString` and the coordinate forms the game accepts.
- Support locale and changelog file changes outside the editor.

See [the FMTK usage notes](guides/toolchain.html#fmtk) for the definition generator and mod packaging defaults.
