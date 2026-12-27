---
title: "Package a mod"
description: "Build a Factorio mod ZIP from the selected module and inspect it locally before sharing a release."
next_url: "/guides.html"
next_title: "Back to all guides"
next_label: "Documentation"
---

FDE runs the packaging commands from its bundled, patched [Factorio Modding Tool Kit (FMTK)](https://github.com/hgschmie/vscode-factoriomod-debug/commit/74b007d5cf5c67409de741474cb95354309447a7).

FDE 1.2.0 will bundle [FMTK 2.2.0-18](https://github.com/hgschmie/vscode-factoriomod-debug/commit/1d2a0834ea326ea92f6259eeaff07ecc67a09a78).

For default IDE-file exclusions and an example of an explicit package extra, see [the FMTK usage guide](../toolchain.html#fmtk).

## Package one mod

For [FDE Hand Crank](first-mod.html), select its `info.json` and choose **Tools → Factorio → Build Mod ZIP**. The default output is `fde-hand-crank_0.1.0.zip` in the mod folder. Copy it into a separate test mod directory to try the packaged version on its own.

## Build the workshop ZIPs

1. In the Project view, select `workshop-lib/info.json`. Choose **Tools → Factorio → Build Mod ZIP**.
2. Open the **Factorio** tool window for the build output. With the example’s default package options, locate `workshop-lib_0.1.0.zip` in the mod folder.
3. Repeat for `signal-workshop`. Its ZIP includes the command handler and locale file. The library remains a separately installable dependency.
4. To test the packaged pair, place both ZIPs in a fresh test mod directory, select it in your Factorio run configuration, enable both mods and run `/fde-count` in a test map.

## Prepare a portal release

**Build Mod ZIP** is a local packaging action. FDE also offers **Increment Mod Version** and **Datestamp Changelog**. Select a file belonging to the intended mod before using these actions in a multi-module project. If the selection and active editor leave the target unclear, the **Factorio Mod** dialog lists each mod with its module and folder. Choose the intended source or cancel the action.

For an existing portal mod, **Upload Mod ZIP…** uploads a chosen archive. **Synchronize Mod Portal Details…** updates the listing’s metadata and configured images. **Publish Mod…** runs the configured release workflow and can also create Git commits, tags, and pushes. Review the confirmation for the selected mod and operation.

### Check the Git destination

**Publish Mod…** stops before the release starts if Git reports uncommitted changes, the release tag already exists or the Git checks fail. Check the branch and push destination in the confirmation. FDE accepts named remotes, URLs and paths to Git repositories. A relative path such as `repos/mod.git` starts at the working tree root even when your mod is in a subfolder. FDE masks credentials in URLs. Outside a Git repository, the confirmation explains which Git steps FMTK skips.

### Use or replace a Mod Portal key
{: #portal-key}

The first portal operation asks for an API key. To replace it, choose the **with New Key…** option in the confirmation. FDE saves the key in IntelliJ Password Safe only after the command succeeds. **Tools → Factorio → Forget Mod Portal API Key…** removes the saved key for all projects.

If your package sets `no_portal_upload`, **Publish** skips the key prompt and leaves Password Safe alone. If a custom script needs the key, choose **Publish with Portal Key…**. Only use this with scripts you trust. Every hook FMTK runs receives the key in `FACTORIO_UPLOAD_API_KEY`.

### Recover from a failed command

Choose **Open log** in the notification for the full error. Before retrying **Publish Mod…**, inspect the local commits and tags and check the Mod Portal. FMTK can commit and tag a release before an upload fails. Cancelling or retrying does not undo completed steps.
