---
title: FDE overview
---

FDE is based on [IntelliJ-EmmyLua2](https://github.com/EmmyLua/Intellij-EmmyLua2) and the [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust). It uses [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) under the hood and integrates with IntelliJ using [lsp4ij](https://github.com/redhat-developer/lsp4ij).

There are a number of patches applied to the dependencies. All of those will be slowly funneled back upstream, depending on their willingness and ability to absorb patches. There is a [patch dashboard](patches.html) which tracks the current patch state.

See [the change log](changelog.html) for dependency versions and patch status for every release.

## Limitations

- **I develop and test FDE on macOS 27 on Apple silicon (arm64)**. There is some limited testing on Windows and the development tests use Linux in docker containers. Test coverage implies that most of the basic functionality works and is reasonable stable. But there are probably sharp corners and platform-specific bugs. If you test it and find problems, please report them; I'm happy to look at reports and fix bugs to support those platforms.
- **Factorio 2.1** is the only supported game version. I don't plan to support earlier versions. Upgrading Factorio is free. If you want to develop for Factorio 2.0 or earlier, [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) is an option.
- **FDE 1.1.2 requires LSP4IJ 0.31.0 or later.** The [installation guide](install.html#get-the-plugins) explains how to upgrade.
- **FDE requires the patched EmmyLua2 IntelliJ plugin.** I don't plan to add support for LuaLS.

Everything is available from the [downloads page](downloads.html).

## Features

### Core FDE

- Uses IntelliJ's native Project, Problems, Run, Debug and Profiler windows.
- [Create a mod as its own IntelliJ project](guides/first-mod.html) with the Factorio Mod wizard or [clone and import an existing mod](guides/import.html).
- Support development within the mod folder (all platforms) or using symlinks (macOS and Linux only).
- Manage several Factorio mods as modules in one project, each with its own dependencies and analyzer configuration. [Set up a multi-mod project](guides/two-mods.html).
- Run and debugging using the IntelliJ configurations through the Debug Adapter Protocol (DAP). Capture profiling information and navigate from a slow call to its source. [Debugging](guides/debug.html) · [Profiling](guides/profile.html).
- Build a mod ZIP, prepare a release and publish it to the Factorio Mod Portal using the bundled FMTK CLI. [Package a mod](guides/package.html).

### FDE-specific changes in IntelliJ-EmmyLua2

- In FDE 1.2.0, hide the standalone Lua debugger choice when placing breakpoints in Factorio mods.
- Route each mod's Lua files to the language server responsible for its IntelliJ module.
- Apply runtime changes to the appropriate server. A Factorio module keeps its game-specific Lua runtime when the default for other Lua projects changes.

### FDE-specific changes in the EmmyLua analyzer

- Dictionary lookups and nil guards with `strict.tableIndex`
- An optional [warning for unknown local types](toolchain.html#unknown-variable-type) in the upcoming EmmyLua2 companion build 240
- Separate read and write types for API properties
- More accurate function returns and nested calls
- Better checking of table-shaped API calls
- Stronger typing for collections, iterators and callbacks
- Metatable-aware navigation, hover and completion
- Diagnostics that keep up with edits
- Protection against cyclic generic inheritance

The analyzer has accumulated more than a hundred patches during the development of this project. I keep rebasing onto the project main branch as the upstream stabilizes.

### FDE-specific changes in FMTK

- In FDE 1.2.0, keep named coordinates when reading a game-provided bounding box.
- Generate separate read and write types for Factorio API properties.
- Link a prototype or type field directly to its documentation section in FDE 1.2.0.
- Preserve the return values of typed `remote.call` interfaces, including multiple return values.
- Make numeric enums usable as integers.
- Describe Factorio-specific types such as `LocalisedString` and the coordinate forms the game accepts.
- Support locale and changelog file changes outside the editor.

See [the FMTK usage notes](toolchain.html#fmtk) for the definition generator and mod packaging defaults.
