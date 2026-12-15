---
title: "Install and configure"
description: "Set up IntelliJ IDEA, the Lua language service, and the Factorio toolchain before opening your first mod."
next_url: "/guides/first-mod.html"
next_title: "Create your first Factorio mod"
---

## What you need

- **IntelliJ IDEA 2026.2 or 2026.3** [Download the unified IntelliJ IDEA installer](https://www.jetbrains.com/idea/download/). The free tier is sufficient for FDE.
- **A local Factorio 2.1 installation.** FDE only supports Factorio 2.1. [Download it from the homepage](https://www.factorio.com/download) or use the Steam installation.
- **Node.js 22.7 or newer.** FDE runs the bundled Factorio Modding Tool Kit (FMTK) with your Node executable. On macOS, [install with Homebrew](https://brew.sh/).

## Get the plugins

{: .note}

| Plugin | Where to get it |
| --- | --- |
| LSP4IJ | Install the official Red Hat plugin from [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij). FDE was tested with 0.30.3. |
| EmmyLua2 | [IntelliJ-EmmyLua2-0.30.0-226.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.1/IntelliJ-EmmyLua2-0.30.0-226.zip) |
| Factorio Development Environment | [intellij-factorio-1.0.1.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.1/intellij-factorio-1.0.1.zip) |

## Install from disk

1. Keep the plugin ZIPs intact. Open **Settings → Plugins** in IntelliJ.
2. Open the settings menu on the Plugins page and choose **Install Plugin from Disk…**. Select the EmmyLua2 ZIP, then repeat for FDE.
3. Apply the changes and restart the IDE when prompted. Under **Settings → Plugins → Installed**, check that all plugins are enabled and that the versions match.

{% include figure.html
   file="install-menu.webp" width="1780" height="467"
   alt="Plugins settings in IntelliJ on macOS with the gear menu open and Install Plugin from Disk visible"
   caption="The gear next to the Plugins search field opens **Install Plugin from Disk…**. Use it for each downloaded ZIP." %}

## Connect Factorio and Node

1. Open an IntelliJ project. For the first tutorial, choose **New Project → Empty Project** and name it `Mod Lab`. In the project, choose **Tools → Factorio → Configure Factorio Project…**.
2. Set **Node** to your Node executable and **Factorio** to the game executable.
3. Leave the CLI path empty to use the bundled toolkit. FDE detects the **API docs** folder from the game installation. If detection fails, select the directory containing both `runtime-api.json` and `prototype-api.json`.
4. Keep **Services** on **Automatic**, apply, then run **Tools → Factorio → Check Factorio Toolchain**. The Factorio tool window shows the results. If necessary, correct the settings, then choose **Regenerate Factorio API Definitions**. This is also necessary after a game update.

{% include figure.html
   file="toolchain.webp" width="1600" height="649"
   alt="Factorio settings in IntelliJ with the Node and Factorio executables and automatically detected API docs"
   caption="Configure these paths once for the project. All its Factorio modules share the toolchain." %}

The [Factorio project settings reference](settings.html) covers every field, including the command search path, per-mod overrides, publishing author and debugger display.

<details markdown="1">
<summary>FDE is missing after restarting</summary>

Check your IDEA build under **Help → About** and the plugin dependencies under **Settings → Plugins → Installed**. An incompatible build or a disabled dependency prevents FDE from loading.

</details>

## Add your first module

[Create a mod from scratch](guides/first-mod.html) or [import an existing mod from GitHub or a ZIP](guides/import.html). Both start with one mod in one IntelliJ module. Once that works, the [advanced workshop](guides/two-mods.html) connects two mods.
