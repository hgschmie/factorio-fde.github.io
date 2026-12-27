---
title: "Install and configure"
description: "Install the plugins in IntelliJ IDEA and check the Factorio toolchain in your project."
next_url: "/guides/first-mod.html"
next_title: "Create your first Factorio mod"
---

## What you need

- **IntelliJ IDEA 2026.2 or 2026.3** [Download the unified IntelliJ IDEA installer](https://www.jetbrains.com/idea/download/). The free tier is sufficient for FDE.
- **A local Factorio 2.1 installation.** FDE only supports Factorio 2.1. [Download it from the homepage](https://www.factorio.com/download) or use the Steam installation.
- **Node.js 22.7 or newer.** FDE runs the bundled Factorio Modding Tool Kit (FMTK) with your Node executable. On macOS, [install with Homebrew](https://brew.sh/).

## Get the plugins

**Upgrading from 1.1.2 or earlier?** Install both the EmmyLua2 0.30.0-240 and FDE 1.2.0 ZIPs, then restart IntelliJ. The companion includes the new analyzer and breakpoint filter. Keep LSP4IJ 0.31.0 or later.
{: .note}

| Plugin | Where to get it |
| --- | --- |
| LSP4IJ | Install the official Red Hat plugin from [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij). FDE requires 0.31.0 or later. We tested 0.31.0. |
| EmmyLua2 | [IntelliJ-EmmyLua2-0.30.0-240.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/IntelliJ-EmmyLua2-0.30.0-240.zip) |
| Factorio Development Environment | [intellij-factorio-1.2.0.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/intellij-factorio-1.2.0.zip) |

[SHA-256 checksums](https://github.com/hgschmie/intellij-factorio/releases/download/v1.2.0/SHA256SUMS) · [Release notes](changelog.html#version-120---december-26th-2026)

## Install from disk

1. Keep the plugin ZIPs intact. Open **Settings → Plugins** in IntelliJ.
2. Open the settings menu on the Plugins page and choose **Install Plugin from Disk…**. Select the EmmyLua2 ZIP, then repeat for FDE.
3. Apply the changes and restart the IDE when prompted. Under **Settings → Plugins → Installed**, check that all plugins are enabled and that the versions match.

{% include figure.html
   file="install-menu.webp" width="1780" height="467"
   alt="IntelliJ Plugins settings showing FDE 1.1.1 enabled and Install Plugin from Disk in the gear menu"
   caption="This example shows FDE 1.1.1 before the upgrade. Choose **Install Plugin from Disk…** for each ZIP, even if IntelliJ shows **Cannot update plugin**." %}

## Connect Factorio and Node

Starting from the welcome screen? [Create your first Factorio project](guides/first-mod.html#create) with **New Project → Factorio Mod**. FDE looks for installed copies of Factorio and Node.js automatically. You can check the detected paths once the project opens.

1. In your project, choose **Tools → Factorio → Configure Factorio Project…**.
2. Under **IDE Toolchain Defaults**, check the detected **Node** path. Leave **FMTK CLI** empty to use the bundled FMTK.
3. Choose a Steam or standalone **Installation**. If yours is missing, click **Detect installations** or use **Add…** to name it and select the game executable. Under **Project Defaults**, leave **Installation** on **Use IDE default**.
4. Keep **Services** on **Automatic**, apply, then run **Tools → Factorio → Check Factorio Toolchain**. The Factorio tool window shows the results. If necessary, correct the settings, then choose **Regenerate Factorio API Definitions**. This is also necessary after a game update.

The toolchain report shows a green check mark or red cross for each check, alongside the detected and expected values. Check the [toolchain details](settings.html#toolchain) if a required tool fails. Git, GPG and the Lua breakpoint filter are optional. Leave **FMTK CLI** blank for the pinned 2.2.0-18 build. A custom CLI must report 2.2.0-16 or later. The version check ignores build metadata such as `+local`.

{% include figure.html
   file="toolchain.webp" width="1600" height="609"
   alt="IntelliJ settings with Factorio selected under IDE Toolchain Defaults and Use IDE default selected under Project Defaults"
   caption="Choose the game once for the IDE. A project can follow that choice or select a different installation." %}

The [Factorio project settings reference](settings.html) covers every field, including the command search path, per-mod overrides, publishing author and debugger display.

<details markdown="1">
<summary>The toolchain check reports an incompatible plugin</summary>

Check **Settings → Plugins → Installed**. Update LSP4IJ if it is older than 0.31.0. If FDE reports missing mod routing support, install the [EmmyLua2 companion](downloads.html#emmylua) from the FDE release, even if another build has a newer version number. Restart IntelliJ and run **Check Factorio Toolchain** again.

Until the check passes, ordinary EmmyLua2 handles Lua files. You can still debug with a compatible LSP4IJ if only EmmyLua2 needs updating.

</details>

<details markdown="1">
<summary>FDE is missing after restarting</summary>

Check your IDEA build under **Help → About** and the plugin dependencies under **Settings → Plugins → Installed**. An incompatible build or a disabled dependency prevents FDE from loading.

</details>

## Choose a guide

[Build FDE Hand Crank](guides/first-mod.html) as a standalone project. The [second tutorial](guides/two-mods.html) connects two mods in one project. If you already have source files, [import a mod from GitHub or a ZIP](guides/import.html).
