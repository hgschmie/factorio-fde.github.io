---
title: "Downloads"
description: "Get LSP4IJ from JetBrains Marketplace and the matching FDE and EmmyLua2 plugins from the FDE release."
next_url: "/install.html"
next_title: "Install the plugins and connect Factorio"
next_label: "Installation guide"
---

**Platform coverage** FDE 1.1.1 passed IntelliJ integration tests on macOS with Apple silicon. Windows checks covered Steam launch and mod badges. The companion analyzer includes arm64 and x86_64 binaries for macOS, Windows and Linux. See the [release test results](changelog.html#version-111---december-16th-2026).
{: .note}

## Install the IntelliJ plugins

### 1. LSP4IJ

Open **Settings → Plugins → Marketplace**, search for LSP4IJ by Red Hat and click **Install**. The tested version is 0.30.3.

[LSP4IJ on JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij)

### 2. EmmyLua2 with the FDE analyzer
{: #emmylua}

This companion ZIP supplies the Lua editor integration and a language server selected for your platform. The customized analyzer ships with binaries for ARM64 and x86_64 on macOS, Windows and Linux.

[IntelliJ-EmmyLua2-0.30.0-228.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/IntelliJ-EmmyLua2-0.30.0-228.zip)

### 3. Factorio Development Environment
{: #fde}

The FDE ZIP adds mod projects, the Factorio toolchain, debugging, profiling and packaging to IntelliJ IDEA.

[intellij-factorio-1.1.1.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/intellij-factorio-1.1.1.zip)

[SHA-256 checksums](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.1/SHA256SUMS) · [Release notes](changelog.html)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.1.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.1.tar.gz)

[All releases](https://github.com/hgschmie/intellij-factorio/releases)

## Example mods

- [FDE Hand Crank 0.1.0](examples/fde-hand-crank_0.1.0.zip) is a playable Factorio 2.1 mod. [Extract it for editing](guides/import.html#zip) or [build it from scratch](guides/first-mod.html).
- [Two-mod workshop](examples/two-mods.zip) contains two source folders. [Extract and connect both modules](guides/two-mods.html#example) to follow a Lua call across mods.

FDE is distributed under the [MIT License]({{ site.license_url }}).
