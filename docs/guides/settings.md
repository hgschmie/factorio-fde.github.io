---
title: Factorio project settings
description: Choose the game and toolkit, set defaults for your mods, and configure publishing and debugger output.
---

Open **Tools → Factorio → Configure Factorio Project…**. You can also open IntelliJ **Settings** (⌘, on macOS) and search for **Factorio Development Environment**. The settings on this page apply to the current project. Two of them, **Dependencies** and **Package config**, can be overridden for an individual mod.

## Toolchain

| Setting | What to enter |
| --- | --- |
| **Node** | The Node.js executable that runs FMTK. On an Apple silicon Mac with Homebrew this is usually `/opt/homebrew/bin/node`. FDE 1.0.0 requires Node.js 22.7 or newer. |
| **Factorio** | The game executable. For the standard macOS installation, choose `/Applications/factorio.app/Contents/MacOS/factorio` inside the application bundle. |
| **API docs** | Leave blank to detect the documentation from the game executable. To select it yourself, choose the directory containing both `runtime-api.json` and `prototype-api.json` for that game version. FDE uses them to generate Lua definitions. |
| **Toolkit CLI** | Leave blank to use FDE’s bundled Factorio Modding Tool Kit (FMTK). To use a different build, select its `fmtk-cli.js`. It must support the [commands FDE uses](toolchain.html#fmtk), including `docs --target emmylua`. |
| **Command PATH** | Leave blank to use IntelliJ’s shell `PATH`. If a package hook cannot find a command such as `git` or `gpg`, enter the complete search path. On macOS, use colon-separated absolute directories such as `/opt/homebrew/bin:/usr/bin:/bin`. FDE replaces the inherited `PATH` with this value and uses the directories literally, so enter expanded paths. |

Choose **Apply**, then **Tools → Factorio → Check Factorio Toolchain** to see which executables FDE found. To rebuild the Lua definitions from the selected API docs, choose **Tools → Factorio → Regenerate Factorio API Definitions**.

{% include figure.html
   file="toolchain.webp" width="1600" height="671"
   alt="Factorio Development Environment settings showing the Node and Factorio executables, detected API docs, bundled toolkit and command search path"
   caption="In this macOS setup the two executables are set explicitly. The three other toolchain fields use their defaults." %}

## Project Defaults

- **Services** controls Factorio language services. **Automatic** (the default) enables them when FDE detects a mod. **Enabled** explicitly enables support in this project. Each mod still needs a module for its own analyzer. **Disabled** turns Factorio language services off for the project.
- **Dependencies** lists the mods whose sources every module should be able to resolve in the editor. Enter one mod directory or mod ZIP per line, or choose **Add…**. Select the individual mod’s folder containing `info.json`. For a library used by just one mod, set a [module override](#mod-modules). The game reads its own dependency list from the consuming mod’s `info.json`.
- **Package config** selects the FMTK configuration file to use for packaging and release commands across modules. Leave it blank to use the usual FMTK defaults and the selected mod’s package settings. For a mod with its own release configuration, set the file under **Mod Modules**.
- **Data library → Edit Exclusions…** controls which files the analyzer indexes from Factorio’s installed `data` directory. Enter one relative path or glob per line in the corresponding box. For example, the default globs include `*/scenarios/**`. Choose **Restore Defaults** to put both lists back to their shipped values, then **OK** and **Apply**.

## Publishing

**Author name** and **Author email** set the Git author for commits FMTK creates during **Publish Mod…**. Fill in both fields to override the author for this project, or leave both blank to use the package configuration or toolkit default. The mod’s author in `info.json` and the credentials used for the Mod Portal are separate. [Packaging and publishing guide](package.html#prepare-a-portal-release).

## Debugger

**Hide memory addresses in debugger values** is off by default. Turn it on to hide address suffixes such as `0x…` in variables, watches, hovers and Lua REPL previews. You’ll see the change the next time a value refreshes. Raw debug adapter logs retain the addresses. [Debugger guide](debug.html).

## Mod Modules

The table lists the **Module** name and **Mod folder** for each detected mod. To attach another mod, use **File → New → Module from Existing Sources…** and select its folder. To change an existing mod, select its row and choose **Edit Module Overrides…**, or double-click it.

| Override | Effect for the selected mod |
| --- | --- |
| **Override project dependencies** | Uses this module’s list in place of the project list. Enable it and leave the list empty for a mod that needs none of the project dependencies. |
| **Override project package config** | Uses the file selected here for this module’s FMTK commands. Enable it and leave the field blank to use the usual mod and toolkit defaults even when the project specifies a file. |

Clear either checkbox to inherit that project setting again. Choose **OK** in the override dialog, then **Apply** or **OK** in the parent settings window to save. The [two-mod workshop](workspace.html#connect-the-dependency) shows how to give just one mod access to a sibling library.
