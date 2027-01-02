---
title: Changelog
---

## Version 1.2.1 - Unreleased

### Bug fixes

- When IntelliJ restores **Problems → Factorio** after a restart, **Automatic** mode now starts diagnostics for all configured mods, even with no files open. You no longer need to click **Start services**.

## Version 1.2.0 - December 26th, 2026

**Upgrading from 1.1.2?** Install FDE 1.2.0 and EmmyLua2 0.30.0-240 from disk and restart IntelliJ. The companion ZIP contains the new analyzer and breakpoint filter. Keep LSP4IJ 0.31.0 or later.

### Changes

- **Check Factorio Toolchain** shows a pass or fail mark and the detected and expected values for each check. A custom FMTK CLI can report version 2.2.0-16 or later, including builds with local metadata.
- **Regenerate Factorio API Definitions** lists each Factorio API version and documentation folder, including cached definitions.
- When you set a breakpoint in a Factorio mod, IntelliJ hides the standalone EmmyLua choice. Existing breakpoints and other debug adapters remain available.
- To find missing type information, enable `unknown-variable-type` in your mod’s `.luarc.json`. The analyzer warns once per local or loop variable at its first unsuppressed read with an unknown type. The check is off by default.

### Bug fixes

- **View Documentation** opens the correct section for prototype and type fields. Regenerate definitions to replace old links.
- Reading a game-provided bounding box now gives you named corners with numeric `x` and `y` coordinates. The API still accepts tuple inputs.
- The analyzer keeps more type information across method calls, copied methods, loops and guarded table reads. It handles numeric enum indices, optional fields, dictionary resets and writes to a separate output table more accurately. Better inference can reveal real argument or return type errors.
- Partial updates to nested prototypes inherit unchanged fields. Operator checks handle intersection types, and localized strings can use scalar values accumulated in loops.
- Reading `entity.bounding_box` again after changing `entity.direction` no longer prompts you to reuse the old box. Unused `_` placeholders in loop assignments no longer trigger a warning.

### Components

| Dependency | FDE revision | Upstream revision | Base date | Version |
| --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [77e6b80](https://github.com/hgschmie/Intellij-EmmyLua2/commit/77e6b8081ef1b4d640bace4cd857080a6d65ee77) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | 0.30.0-240 |
| EmmyLua analyzer | [662c4ddb7](https://github.com/hgschmie/emmylua-analyzer-rust/commit/662c4ddb76d5efa52ee08fad019b58bbf81dc1e5) | [c6a64b6da](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/c6a64b6da8463cae44065fcdd8b74c37c9feb20e) | Dec 18 | 0.30.0-240 |
| FMTK | [1d2a083](https://github.com/hgschmie/vscode-factoriomod-debug/commit/1d2a0834ea326ea92f6259eeaff07ecc67a09a78) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | 2.2.0-18 |
| LSP4IJ | Official release | [0.31.0](https://github.com/redhat-developer/lsp4ij/releases/tag/0.31.0) | Dec 17 | 0.31.0 |

### Installation and platform coverage

For a new installation, install [LSP4IJ from JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij), then install both ZIPs from disk and restart IntelliJ. See [installation and configuration](https://github.com/hgschmie/intellij-factorio/blob/v1.2.0/README.md#install-and-configure).

We tested the plugins with LSP4IJ 0.31.0 on IntelliJ IDEA 2026.2 and 2026.3 on Apple silicon. The six analyzer builds passed smoke tests on macOS, Linux and Windows targets for x86_64 and arm64. We used Rosetta for Intel macOS, Docker for Linux and Wine in Docker for Windows. The Linux analyzer requires glibc 2.34 or newer. We also tested debugger shutdown at a breakpoint with headless Factorio 2.1.28 on Linux ARM64.

[IntelliJ-EmmyLua2-0.30.0-240.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/IntelliJ-EmmyLua2-0.30.0-240.zip) · [intellij-factorio-1.2.0.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/intellij-factorio-1.2.0.zip) · [SHA256SUMS](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/SHA256SUMS)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.2.0.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.2.0.tar.gz)

## Version 1.1.2 - December 17th, 2026

**Update LSP4IJ to 0.31.0 or later before installing FDE 1.1.2.** If you use FDE 1.1.1 or 1.0.2, keep your EmmyLua2 0.30.0-228 companion, install the new FDE ZIP and restart IntelliJ.

### Changes

- On macOS and Linux, **Link mod** and **Unlink mod** stay together in the Project view context menu. Actions that do not apply to the selected mod are disabled.
- Replace a saved Mod Portal key in the confirmation dialog or remove it with **Tools → Factorio → Forget Mod Portal API Key…**. FDE saves a new key only after the command succeeds.
- **Check Factorio Toolchain** now identifies outdated companion plugins and missing EmmyLua2 mod routing support. If only EmmyLua2 needs updating, debugging still works.
- You can cancel module setup. Each FMTK API generation has a two-minute timeout, and separate projects can generate definitions concurrently.

### Bug fixes

- When you select a custom `config.ini` in a run configuration, Factorio now uses that profile’s mods folder unless you explicitly set **Mod directory**. This also works with `--config` and `-c`.
- Editing a run configuration preserves custom debugger options and trims surrounding spaces from paths you enter. FDE now reports invalid launch JSON before saving and handles empty LSP4IJ configurations without crashing.
- With LSP4IJ 0.31.0, an empty launch configuration uses FDE’s Factorio settings. Stopping a session avoids a second disconnect request. Closing the debug tab cancels a pending restart.
- A missing API file or broken dependency no longer disables Lua support for unrelated mods. FDE groups repeated setup errors and offers **Open latest log**. Regenerating definitions repairs interrupted cache updates.
- FDE limits Factorio highlighting to mod changelogs and locale files, including nested scenarios, campaigns and tutorials. Open tabs update after a move, a rename or dependency discovery. Refreshing an unchanged file preserves its entries in **Problems**.
- **Publish Mod…** checks for uncommitted changes, existing tags and Git errors before starting. Failed commands show a short notification with a link to the log.

### Components

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [99df87a](https://github.com/hgschmie/Intellij-EmmyLua2/commit/99df87a5e1eda82ca93c3859c51bc4fa22b4180f) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 2 | 0.30.0-228 |
| EmmyLua analyzer | [4eed71eb1](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) | [a8bea03d9](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76) | Dec 8 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-228 |
| FMTK | [74b007d](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.2.0-15 |
| LSP4IJ | - | - | - | [0.31.0](https://github.com/redhat-developer/lsp4ij/releases/tag/0.31.0) · Dec 17 | 0 | 0.31.0 |

### Installation and platform coverage

For a new installation, install [LSP4IJ from JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij), then install both ZIPs from disk and restart IntelliJ. See [installation and configuration](https://github.com/hgschmie/intellij-factorio/blob/v1.1.2/README.md#install-and-configure).

We tested FDE with LSP4IJ 0.31.0 on IntelliJ IDEA 2026.2 and 2026.3.1 on macOS with Apple silicon. We also tested debugger shutdown at a breakpoint with headless Factorio 2.1.28 on Linux ARM64. The Linux analyzer requires glibc 2.34 or newer.

[IntelliJ-EmmyLua2-0.30.0-228.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/IntelliJ-EmmyLua2-0.30.0-228.zip) · [intellij-factorio-1.1.2.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/intellij-factorio-1.1.2.zip) · [SHA256SUMS](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/SHA256SUMS)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.2.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.2.tar.gz)

## Version 1.1.1 - December 16th, 2026

### Changes

- Switch between named Factorio installations. FDE can detect Steam and standalone installations. Each installation has its own executable, API docs, game data folder and Factorio home.
- Projects inherit the IDE’s default installation. Newly imported mod modules inherit the project’s selection. You can choose a different installation for a project or module. Node, FMTK CLI and Command PATH are shared across the IDE.
- The Project view shows whether Factorio can find a mod in its `mods` folder and flags folder names that differ from `info.json`. On macOS and Linux, right-click a module and choose **Link mod** or **Unlink mod** to develop outside that folder. Links use the mod name without a version suffix.
- On Windows and Linux, FDE finds the API definitions in the installation’s `doc-html` folder when the executable is under `bin/x64`.
- When you debug the Steam edition, FDE supplies Factorio’s Steam app ID so the IDE stays connected to the game.
- **Stop** briefly resumes a paused debugger to work around a [Factorio shutdown hang](https://forums.factorio.com/viewtopic.php?t=137219) seen since 2.1.22.

### Components

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [99df87a](https://github.com/hgschmie/Intellij-EmmyLua2/commit/99df87a5e1eda82ca93c3859c51bc4fa22b4180f) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 2 | 0.30.0-228 |
| EmmyLua analyzer | [4eed71eb1](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) | [a8bea03d9](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76) | Dec 8 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-228 |
| FMTK | [74b007d](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.2.0-15 |
| LSP4IJ | - | - | - | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | 0 | 0.30.3 |

### Installation and platform coverage

**Upgrading from 1.0.2?** Update only FDE and restart IntelliJ. The EmmyLua2 ZIP is unchanged.

For a new installation, install official LSP4IJ 0.30.3, then install both plugin ZIPs from disk and restart IntelliJ. See [installation and configuration](https://github.com/hgschmie/intellij-factorio/blob/v1.1.1/README.md#install-and-configure) for the installation selector and mod folder setup. When you stop at a breakpoint, some Lua code may run before Factorio exits.

FDE passed integration tests on IntelliJ IDEA 2026.2 and 2026.3.1 on Apple silicon. Windows checks covered Steam launch and Project view badges. Debugger shutdown was tested on macOS and in a Linux ARM64 container. The Linux analyzer requires glibc 2.34 or newer.

[IntelliJ-EmmyLua2-0.30.0-228.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/IntelliJ-EmmyLua2-0.30.0-228.zip) · [intellij-factorio-1.1.1.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/intellij-factorio-1.1.1.zip) · [SHA256SUMS](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/SHA256SUMS)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.1.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.1.tar.gz)

## Version 1.0.2 - December 15th, 2026

### Changes

- Factorio mod projects using EmmyLua2 0.30.0-228 now use FDE’s patched Lua analyzer on Intel macOS and on Windows x64 and ARM64. All six macOS, Linux and Windows targets now use the same analyzer revision.
- The companion also packages the refreshed Windows x64 and ARM64 debugger DLLs. Factorio mod debugging continues to use the game’s built-in DAP server.

### Components

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [99df87a](https://github.com/hgschmie/Intellij-EmmyLua2/commit/99df87a5e1eda82ca93c3859c51bc4fa22b4180f) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 2 | 0.30.0-228 |
| EmmyLua analyzer | [4eed71eb1](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) | [a8bea03d9](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76) | Dec 8 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-228 |
| FMTK | [74b007d](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.2.0-15 |
| LSP4IJ | - | - | - | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | 0 | 0.30.3 |

### Installation and platform coverage

Install official LSP4IJ 0.30.3, then install the EmmyLua2 and FDE ZIPs from disk and restart IntelliJ. FDE was tested on macOS with Apple silicon using IntelliJ IDEA 2026.2 and 2026.3.1. The six analyzer binaries passed protocol tests on Apple silicon, under Rosetta for Intel macOS, in Linux containers and under Wine 11 for Windows. Linux requires glibc 2.34 or newer. Desktop IDE and game testing is limited to Apple silicon. [Installation guide](https://factorio-fde.software-forge.com/install.html)

[IntelliJ-EmmyLua2-0.30.0-228.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.2/IntelliJ-EmmyLua2-0.30.0-228.zip) · [intellij-factorio-1.0.2.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.2/intellij-factorio-1.0.2.zip) · [SHA256SUMS](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.2/SHA256SUMS)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.0.2.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.0.2.tar.gz)

## Version 1.0.1 - December 14th, 2026

### Changes

- FDE’s Terminal Gear now marks the plugin, **Tools → Factorio**, the Factorio Problems tab, the Lua REPL and the Factorio output tool window. Mods, game file types and Factorio run configurations keep the Factorio gearwheel.
- EmmyLua2 0.30.0-226 brings the customized Lua analyzer to Linux x86_64 and arm64 alongside Apple silicon. Windows x86_64, Windows arm64 and Intel macOS use the upstream 0.25.1 analyzer. Each bundled server includes its source revision.
- FDE bundles FMTK 2.2.0-15. The CLI reports its build with `--version`, and IntelliJ settings now use the name FMTK consistently.

### Components

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [f6daddd](https://github.com/hgschmie/Intellij-EmmyLua2/commit/f6daddd18ccfe4f44097f6ae7a518500d4a1c510) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 2 | 0.30.0-226 |
| EmmyLua analyzer | [4eed71eb1](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) | [a8bea03d9](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76) | Dec 8 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-226 |
| FMTK | [74b007d](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7) | [e564244](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/e564244414f8df02e212b4cc8e18ad77e709dc89) (`next`) | Oct 27 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.2.0-15 |
| LSP4IJ | - | - | - | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | 0 | 0.30.3 |

### Installation and platform coverage

Install official LSP4IJ 0.30.3, then install the EmmyLua2 and FDE ZIPs from disk and restart IntelliJ. FDE was tested on macOS with Apple silicon using IntelliJ IDEA 2026.2 and 2026.3.1. Both Linux analyzers passed container smoke tests and require glibc 2.34 or newer. Windows and Intel macOS have no desktop validation for this release. [Installation guide](https://factorio-fde.software-forge.com/install.html)

[IntelliJ-EmmyLua2-0.30.0-226.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.1/IntelliJ-EmmyLua2-0.30.0-226.zip) · [intellij-factorio-1.0.1.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.1/intellij-factorio-1.0.1.zip) · [SHA256SUMS](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.1/SHA256SUMS)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.0.1.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.0.1.tar.gz)

## Version 1.0.0 - December 9th, 2026

### Components

| Dependency | FDE Revision | Upstream revision | Base date | Closest upstream release | Additional Patches | Internal Version |
| --- | --- | --- | --- | --- | --- | --- |
| IntelliJ EmmyLua2 | [0a9fcce](https://github.com/hgschmie/Intellij-EmmyLua2/commit/0a9fcce9867a2c2d1c91baed1b54d701314f7fc1) | [6d766fc](https://github.com/EmmyLua/Intellij-EmmyLua2/commit/6d766fc62c2b7bcb24dc8d162c25007746977816) | Nov 20 | [0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) · Nov 20 | 1 | 0.30.0-223 |
| EmmyLua analyzer | [4917ce6c7](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4917ce6c760a609241131de0a498289f7f75d7ba) | [2d2374fac](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/2d2374facd9a6cdad073a32e8b9beb376dac7f58) | Dec 3 | [0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1) · Aug 14 | 100 | 0.30.0-223 |
| FMTK | [73d44dc](https://github.com/hgschmie/vscode-factoriomod-debug/commit/73d44dcd4d0d128a51947393c71c55c632806722) | [44a5ab3](https://github.com/justarandomgeek/vscode-factoriomod-debug/commit/44a5ab3e6c8fbd6b284207743846a068db33fc02) (`next`) | Sep 1 | [2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9) · Aug 13 | 13 | 2.1.10 |
| LSP4IJ | - | - | - | [0.30.3](https://github.com/redhat-developer/lsp4ij/releases/tag/0.30.3) · Dec 7 | 0 | 0.30.3 |
{: #dependencies}

### Changelog

- First public release
