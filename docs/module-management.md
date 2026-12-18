---
title: Factorio mod management
description: Organize one or more mods in the IDE and on the filesystem.
---

FDE supports multiple project structures and modes for developing Factorio mods:

## Setup IntelliJ projects

### A factorio mod as a single IntelliJ project

This is the simplest way to setup a project. Here, an IntelliJ project represents a Factorio mod. Use this mode if you work on a single mod. The [first module tutorial](guides/first-mod.html) shows how to set this up and use it to develop a mod.

{% include figure.html
   file="hand-crank-project.webp" width="1760" height="656"
   alt="IntelliJ IDEA showing the fde-hand-crank project with info.json open and the Lua files directly under the project root"
   caption="IntelliJ Project used as a Factorio mod" %}

### One or more mods as IntelliJ modules in a project

If you work on multiple mods at the same time or want to build a more complex mod that may depend on another mod (such as a library), use IntelliJ Modules within a single Project. The [Dependent mods tutorial](guides/two-mods.html) shows how to add multiple mods as IntelliJ modules and setup dependencies between them for development.

{% include figure.html
   file="workshop-editor.webp" width="2160" height="555"
   alt="IntelliJ IDEA showing signal-workshop and workshop-lib as separate modules in the two-mods project, each with its own info.json"
   caption="IntelliJ project holding two modules, each used as a Factorio mod." %}

## Organize mod code on disk

### Develop directly in the mod folder

This is the only way developing mods on Windows. A folder on disk is the home folder for the Factorio game (this does not have to be the home folder that your regular game uses when playing). This folder contains a `mods` folder which in turn contains all the source code. IntelliJ adds the folders as projects or modules and makes changes directly in those folders. The folders must be named according to [Factorio mod name conventions](https://lua-api.factorio.com/latest/auxiliary/mod-structure.html#mod-folder-and-file-structure).

### Use symlinks for development on Linux and macOS

The most flexible way to organize mod development is to use symlinks. This allows mod source code to be anywhere on the filesystem and the source code folder names don't have to follow the name conventions. Right-click the mod or its root folder in the **Project** window. **Link mod** and **Unlink mod** stay together in their own menu section. FDE enables **Link mod** for an unlinked source and **Unlink mod** for a linked one. Both are disabled when the source is already in the mods folder or the badge shows a location error.

## IDE mod status

An IntelliJ project or module representing a Factorio mod must be accessible from the game to allow debugging and testing. The IDE will show the status of a mod in the Project view:

| Status | What it means |
| --- | --- |
| <img src="assets/mod-in-folder.png" width="32" height="32" alt="Gear with a solid green circle"> In mods folder | The source folder sits directly under `mods` and matches the `name` in `info.json`. |
| <img src="assets/mod-linked.png" width="32" height="32" alt="Gear with a chain in a green circle"> Linked | A symlink in `mods` points to your source folder. **Unlink mod** removes the symlink again. |
| <img src="assets/mod-not-linked.png" width="32" height="32" alt="Gear with an empty circle"> Not linked | The source is outside `mods`. On macOS and Linux, right-click the module and choose **Link mod**. The symlink uses the mod name without a version suffix. |
| <img src="assets/mod-location-error.png" width="32" height="32" alt="Gear with a red exclamation mark"> Location error | Hover over the module for the reason and expected path. Check for a folder name mismatch, an occupied path or an invalid **Factorio home**. On Windows, **Outside the mods folder** means the source must go directly under `mods`. |

The badge follows the module’s selected Factorio installation. A green badge means the source is available in that installation’s mods folder. A [run configuration](guides/debug.html#choose-the-mods-folder) can use a different folder. You still need to enable the mod in the game.
