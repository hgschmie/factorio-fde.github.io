---
title: "Package a mod"
description: "Build a Factorio mod ZIP from the selected module and inspect it locally before sharing a release."
next_url: "/guides.html"
next_title: "Back to all guides"
next_label: "Documentation"
---

FDE runs the packaging commands from its bundled, patched [Factorio Modding Tool Kit (FMTK)](https://github.com/hgschmie/vscode-factoriomod-debug/commit/73d44dcd4d0d128a51947393c71c55c632806722).

For default IDE-file exclusions and an example of an explicit package extra, see [the FMTK usage guide](../toolchain.html#fmtk).

## Package one mod

For [FDE Hand Crank](first-mod.html), select its `info.json` and choose **Tools → Factorio → Build Mod ZIP**. The default output is `fde-hand-crank_0.1.0.zip` in the mod folder. Copy it into a separate test mod directory to try the packaged version on its own.

## Build the workshop ZIPs

1. In the Project view, select `workshop-lib/info.json`. Choose **Tools → Factorio → Build Mod ZIP**.
2. Open the **Factorio** tool window for the build output. With the example’s default package options, locate `workshop-lib_0.1.0.zip` in the mod folder.
3. Repeat for `signal-workshop`. Its ZIP includes the command handler and locale file. The library remains a separately installable dependency.
4. To test the packaged pair, place both ZIPs in a fresh test mod directory, select it in your Factorio run configuration, enable both mods and run `/fde-count` in a test map.

## Prepare a portal release

**Build Mod ZIP** is a local packaging action. FDE also offers **Increment Mod Version** and **Datestamp Changelog**. Select a file belonging to the intended mod before using these actions in a multi-module project.

For an existing portal mod, **Upload Mod ZIP…** uploads a chosen archive. **Synchronize Mod Portal Details…** updates the listing’s metadata and configured images. **Publish Mod…** runs the configured release workflow and can also create Git commits, tags, and pushes. Review the confirmation for the selected mod and operation.
