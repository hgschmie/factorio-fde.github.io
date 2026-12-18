---
title: "Downloads"
description: "Get LSP4IJ from JetBrains Marketplace and the matching FDE and EmmyLua2 plugins from the FDE release."
next_url: "/install.html"
next_title: "Install the plugins and connect Factorio"
next_label: "Installation guide"
---

**Upgrading from 1.1.1 or 1.0.2?** Update LSP4IJ to 0.31.0 or later, keep EmmyLua2 0.30.0-228 and install the [FDE 1.1.2 ZIP](#fde). Restart IntelliJ.
{: .note}

We tested FDE 1.1.2 with IntelliJ IDEA 2026.2 and 2026.3.1 on macOS with Apple silicon. We also tested stopping the debugger at a breakpoint with headless Factorio on Linux ARM64. See the [release test results](changelog.html#version-112---december-17th-2026).

## Install the IntelliJ plugins

### 1. LSP4IJ

Open **Settings → Plugins → Marketplace**, search for LSP4IJ by Red Hat and click **Install**. FDE requires 0.31.0 or later. We tested 0.31.0.

[LSP4IJ on JetBrains Marketplace](https://plugins.jetbrains.com/plugin/23257-lsp4ij)

### 2. EmmyLua2 with the FDE analyzer
{: #emmylua}

This companion ZIP supplies the Lua editor integration and a language server selected for your platform. The customized analyzer ships with binaries for ARM64 and x86_64 on macOS, Windows and Linux.

[IntelliJ-EmmyLua2-0.30.0-228.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/IntelliJ-EmmyLua2-0.30.0-228.zip)

### 3. Factorio Development Environment
{: #fde}

The FDE ZIP adds mod projects, the Factorio toolchain, debugging, profiling and packaging to IntelliJ IDEA.

[intellij-factorio-1.1.2.zip](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/intellij-factorio-1.1.2.zip)

[SHA-256 checksums](https://github.com/hgschmie/intellij-factorio/releases/download/v1.1.2/SHA256SUMS) · [Release notes](changelog.html#version-112---december-17th-2026)

[Source code (ZIP)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.2.zip) · [Source code (tar.gz)](https://github.com/hgschmie/intellij-factorio/archive/refs/tags/v1.1.2.tar.gz)

[All releases](https://github.com/hgschmie/intellij-factorio/releases)

## Example mods

- [FDE Hand Crank 0.1.0](examples/fde-hand-crank_0.1.0.zip) is a playable Factorio 2.1 mod. [Extract it for editing](guides/import.html#zip) or [build it from scratch](guides/first-mod.html).
- [Two-mod workshop](examples/two-mods.zip) contains two source folders. [Extract and connect both modules](guides/two-mods.html#example) to follow a Lua call across mods.

FDE is distributed under the [MIT License]({{ site.license_url }}).
