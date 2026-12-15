---
title: "Downloads"
description: "Get LSP4IJ from JetBrains Marketplace and the matching FDE and EmmyLua2 plugins from the FDE release."
next_url: "/install.html"
next_title: "Install the plugins and connect Factorio"
next_label: "Installation guide"
---

**Tested platform** FDE has been tested only on macOS with Apple silicon. The companion analyzer runs natively on arm64. See the [supported platform and limitations](overview.html#limitations).
{: .note}

## Install the IntelliJ plugins

### 1. LSP4IJ

Open **Settings → Plugins → Marketplace**, search for LSP4IJ by Red Hat and click **Install**. The tested version is 0.30.3.

[LSP4IJ on JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij)

### 2. EmmyLua2 with the FDE analyzer
{: #emmylua}

This companion ZIP supplies the Lua editor integration and the matching language server for macOS arm64. Keep the archive intact for installation from disk.

[Download IntelliJ-EmmyLua2-0.30.0-223.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/IntelliJ-EmmyLua2-0.30.0-223.zip)

### 3. Factorio Development Environment
{: #fde}

The FDE ZIP adds mod projects, the Factorio toolchain, debugging, profiling and packaging to IntelliJ IDEA.

[Download intellij-factorio-1.0.0.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/intellij-factorio-1.0.0.zip)

[1.0.0 release notes](https://github.com/hgschmie/intellij-factorio/releases/tag/v1.0.0) · [SHA-256 checksums](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/SHA256SUMS) · [EmmyLua license notices](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/EmmyLua-NOTICES.txt) · [All releases](https://github.com/hgschmie/intellij-factorio/releases).

## Standalone Lua analyzer

For a different language-server client, choose the macOS arm64 `emmylua_ls` archive. IntelliJ users get this same server inside the EmmyLua2 companion.

[Download emmylua_ls-macos-arm64.tar.gz](https://github.com/hgschmie/intellij-factorio/releases/download/v1.0.0/emmylua_ls-macos-arm64.tar.gz)

## Example mods

- [FDE Hand Crank 0.1.0](examples/fde-hand-crank_0.1.0.zip) is a playable Factorio 2.1 mod. [Extract it for editing](guides/import.html#zip) or [build it from scratch](guides/first-mod.html).
- [Two-mod workshop](examples/two-mods.zip) contains two source folders. [Extract and connect both modules](guides/two-mods.html#example) to follow a Lua call across mods.

FDE is distributed under the [MIT License]({{ site.license_url }}). The companion release includes separate license notices for its bundled components.
