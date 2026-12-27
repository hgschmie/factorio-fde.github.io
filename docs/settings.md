---
title: Factorio project settings
description: Choose the game and FMTK, set defaults for your mods, and configure publishing and debugger output.
---

Open **Tools → Factorio → Configure Factorio Project…**. You can also open IntelliJ **Settings** (⌘, on macOS) and search for **Factorio Development Environment**. Choose a default game installation for the IDE, then decide which projects and mods should use a different one.

## IDE Toolchain Defaults
{: #toolchain}

These settings apply across projects. FDE looks for Steam and standalone copies of Factorio on first use. Click **Detect installations** to scan again, **Add…** to name a new installation or **Edit…** to change the selected one.

| Setting | What to enter |
| --- | --- |
| **Node** | The Node.js executable that runs FMTK. FDE requires Node.js 22.7 or newer. |
| **FMTK CLI** | Leave blank to use FDE’s bundled FMTK CLI (`fmtk-cli.js`). A replacement must support the [commands FDE uses](toolchain.html#fmtk), including `docs --target emmylua`. |
| **Command PATH** | Leave blank to use IntelliJ’s shell `PATH`. If a package hook cannot find a command such as `git` or `gpg`, enter the complete search path. |
| **Installation** | Select the game that projects inherit by default. |

{% include figure.html
   file="toolchain.webp" width="1600" height="609"
   alt="Factorio selected as the IDE installation, with the project inheriting that choice and Services set to Automatic"
   caption="Changing the IDE default also switches every project and module that inherits it." %}

### Edit an installation

{% include figure.html
   file="installation.webp" width="1178" height="526"
   alt="Edit Factorio Installation dialog showing the executable inside the macOS app, detected API docs and game data, and the default Factorio home"
   caption="Two named installations can use the same executable with separate Factorio homes, for example for playing and development." %}

| Setting | What to enter |
| --- | --- |
| **Name** | A name you’ll recognize in the project, module and run configuration menus. |
| **Factorio executable** | The game binary for this installation. |
| **API docs** | Defaults to the installation’s `doc-html` folder. If you choose a different directory, it must contain both `runtime-api.json` and `prototype-api.json` for this game version. |
| **Game data** | Defaults to the game’s `data` folder. FDE looks here for Lua sources even if you moved the API docs. |
| **Factorio home** | The user data folder containing `mods`, `saves` and `script-output`. Leave it blank for the installation’s default. If you use a custom configuration, enter its user data directory. |

On Windows, try `C:\FactorioDev` as **Factorio home** and keep each mod in its own folder under `C:\FactorioDev\mods`. Leave **Mod directory** and **Config file** blank to use that folder. A [custom run profile](guides/debug.html#choose-the-mods-folder) can select another one. On macOS and Linux, you can also [link a checkout](guides/import.html#mod-location) from elsewhere.

Choose **Apply**, then **Tools → Factorio → Check Factorio Toolchain** to see which executables FDE found. To rebuild the Lua definitions from the selected API docs, choose **Tools → Factorio → Regenerate Factorio API Definitions**.

**In FDE 1.2.0**, the toolchain report shows the detected and expected values side by side. It checks the LSP4IJ and EmmyLua2 versions, EmmyLua2 mod routing, Node.js 22.7 or newer, FMTK CLI 2.2.0-16 or newer, Factorio 2.1.x and native `--dap` support. Git, GPG and the Lua breakpoint filter are optional. The log includes the executable paths and full command output.

The 1.2.0 build pins FMTK 2.2.0-18. If you select a custom CLI, FDE checks its minimum version. Build metadata such as `+local` does not affect that comparison. A passing version check cannot guarantee that a custom build includes every FDE patch.

When you regenerate definitions, check the reported game version and documentation folder for each set of API files. Cached definitions also appear in this list. If **View Documentation** opens a broken field link, regenerate the definitions after updating FDE.

### Recover from a setup error
{: #recover-setup}

1. Choose **Open latest log** in the notification. FDE groups mods with the same error. A missing API file or dependency affects only the modules that use it.
2. Check the installation’s **API docs** folder and the affected module’s **Dependencies**. Restore the missing files or correct the paths and apply.
3. If you repaired files outside IntelliJ and the error remains, choose **Tools → Factorio → Regenerate Factorio API Definitions**. This also repairs interrupted API generation and incomplete dependency ZIP extractions.

When the mod and its settings are unchanged, FDE can keep using its last working definitions. Otherwise a parent mod or a mod that depends on it may still handle the files. Ordinary EmmyLua2 handles Lua files left without a Factorio server.

You can cancel **Configure Factorio modules**. Each FMTK generation has a two-minute timeout, and another project can generate its definitions independently. FDE can remove generated libraries and extracted dependencies after 30 days of disuse if no open project is using them. Older cache folders without usage tracking are left alone.

## Project Defaults

- **Installation** follows the IDE selection until you select a named installation for this project. Choose **Use IDE default** to resume following the IDE.
- **Services** controls Factorio language services. **Automatic** (the default) enables them when FDE detects a mod. **Enabled** explicitly enables support in this project. Each mod still needs a module for its own analyzer. **Disabled** turns Factorio language services off for the project.
- **Dependencies** lists the mods whose sources every module should be able to resolve in the editor. Enter one mod directory or mod ZIP per line, or choose **Add…**. Select the individual mod’s folder containing `info.json`. For a library used by just one mod, set a [module override](#mod-modules). The game reads its own dependency list from the consuming mod’s `info.json`.
- **Package config** selects the FMTK configuration file to use for packaging and release commands across modules. Leave it blank to use the FMTK defaults and the selected mod’s package settings. For a mod with its own release configuration, set the file under **Mod Modules**.
- **Data library → Edit Exclusions…** controls which files the analyzer indexes from Factorio’s installed `data` directory. Enter one relative path or glob per line in the corresponding box. For example, the default globs include `*/scenarios/**`. Choose **Restore Defaults** to put both lists back to their shipped values, then **OK** and **Apply**.

## Publishing

**Author name** and **Author email** set the Git author for commits FMTK creates during **Publish Mod…**. Fill in both fields to override the author for this project, or leave both blank to use the package configuration or toolkit default. The author in `info.json` and the Mod Portal credentials are separate.

The Mod Portal API key in IntelliJ Password Safe is shared by all projects. Choose the **with New Key…** option when confirming an upload, details update or publish. FDE saves the replacement after the command succeeds. **Tools → Factorio → Forget Mod Portal API Key…** removes it for all projects. See [publishing with custom hooks](guides/package.html#portal-key).

## Debugger

**Hide memory addresses in debugger values** is off by default. Turn it on to hide address suffixes such as `0x…` in variables, watches, hovers and Lua REPL previews. You’ll see the change the next time a value refreshes. Raw debug adapter logs retain the addresses. [Debugger guide](guides/debug.html).

## Mod Modules

The table lists the **Module** name and **Mod folder** for each detected mod. To attach another mod, use **File → New → Module from Existing Sources…** and select its folder. To change an existing mod, select its row and choose **Edit Module Overrides…**, or double-click it.

| Override | Effect for the selected mod |
| --- | --- |
| **Factorio installation** | **Use project installation** follows the project. Selecting a named installation changes the game, API definitions and mod location for this module. |
| **Override project dependencies** | Uses this module’s list in place of the project list. Enable it and leave the list empty for a mod that needs none of the project dependencies. |
| **Override project package config** | Uses the file selected here for this module’s FMTK commands. Enable it and leave the field blank to use the usual mod and toolkit defaults even when the project specifies a file. |

Clear either checkbox to inherit that project setting again. Choose **OK** in the override dialog, then **Apply** or **OK** in the parent settings window to save. The [two-mod workshop](guides/two-mods.html#connect-the-dependency) shows how to give just one mod access to a sibling library.
