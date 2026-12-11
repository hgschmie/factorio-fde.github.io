---
title: "Install and configure"
description: "Set up IntelliJ IDEA, the Lua language service, and the Factorio toolchain before opening your first mod."
next_url: "/guides/workspace.html"
next_title: "Set up a multi-mod project"
---

## What you need

- **IntelliJ IDEA 2026.2 or 2026.3.** Download the unified IntelliJ IDEA installer. The free tier supports the FDE workflow. The older standalone Community Edition falls outside this plugin’s supported build range. [Download IntelliJ IDEA](https://www.jetbrains.com/idea/download/).
- **A local Factorio 2.1 installation.** FDE targets this game version and uses its native Lua debugger. Keep the game executable and the API documentation from the same installation.
- **Node.js 22.7 or newer.** FDE runs the bundled Factorio Modding Tool Kit (FMTK) with your Node executable. [Get Node.js](https://nodejs.org/en/download).

## Get the three plugins

**Tested only on macOS with Apple silicon.** The customized analyzer is built for arm64. The FDE plugin set has been exercised on IntelliJ IDEA 2026.2 and 2026.3.1. The supported environment is macOS 27 on arm64. See the [platform and toolchain limitations](../overview.html#limitations).
{: .note}

| Plugin | Where to get it |
| --- | --- |
| LSP4IJ | Install the official Red Hat plugin from [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij). FDE was tested with 0.30.3. |
| EmmyLua2 | Get the [EmmyLua2 0.30.0-223 companion ZIP](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/IntelliJ-EmmyLua2-0.30.0-223.zip) for FDE. It includes the customized Lua analyzer. |
| Factorio Development Environment | Get the [FDE 1.0.0 plugin ZIP](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/intellij-factorio-1.0.0.zip) from the same release as the companion. |

For the standalone language server, release notes or file checksums, see [all downloads](downloads.html).

## Install from disk

1. Keep the plugin ZIPs intact. Open **Settings → Plugins** in IntelliJ.
2. Open the settings menu on the Plugins page and choose **Install Plugin from Disk…**. Select the EmmyLua2 ZIP, then repeat for FDE.
3. Apply the changes and restart the IDE when prompted. Under **Settings → Plugins → Installed**, check that all three plugins are enabled and that the versions match.

{% include figure.html
   file="install-menu.webp" width="1560" height="471"
   alt="Plugins settings in IntelliJ on macOS with the gear menu open and Install Plugin from Disk visible"
   caption="The gear next to the Plugins search field opens **Install Plugin from Disk…**. Use it for each downloaded ZIP." %}

## Connect Factorio and Node

1. Open or create an IntelliJ project. Choose **Tools → Factorio → Configure Factorio Project…**.
2. Set **Node** to your Node executable and **Factorio** to the game executable. On macOS the latter is usually `/Applications/factorio.app/Contents/MacOS/factorio`.
3. Leave the CLI path empty to use the bundled FMTK. FDE detects the **API docs** folder from the game installation. If detection fails, select the directory containing both `runtime-api.json` and `prototype-api.json`.
4. Keep **Services** on **Automatic**, apply, then run **Tools → Factorio → Check Factorio Toolchain**. The Factorio tool window shows the results. After correcting the API paths, choose **Regenerate Factorio API Definitions**.

{% include figure.html
   file="toolchain.webp" width="1600" height="671"
   alt="Factorio settings in IntelliJ with the Node and Factorio executables and automatically detected API docs"
   caption="Configure these paths once for the project. All its Factorio modules share the toolchain." %}

The [Factorio project settings reference](settings.html) covers every field, including the command search path, per-mod overrides, publishing author and debugger display.

<details markdown="1">
<summary>FDE is missing after restarting</summary>

Check your IDEA build under **Help → About** and the two dependencies under **Settings → Plugins → Installed**. An incompatible build or a disabled dependency prevents FDE from loading.

</details>
