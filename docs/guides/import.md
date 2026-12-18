---
title: "Import an existing mod"
description: "Attach a GitHub checkout or an extracted mod to an IntelliJ project. FDE reads the existing info.json and leaves the mod’s source files in place."
next_url: "/guides/debug.html"
next_title: "Debug a running mod"
---

Open the IntelliJ project where you want to work on the mod, or choose **New Project → Empty Project** to start a separate workspace. Choose one source below, then [add its folder as a module](#module). To write a new mod from scratch, use the [Factorio Mod project wizard](first-mod.html#create).

## Clone a mod from GitHub
{: #github}

[Extended Underground Pipes](https://github.com/hgschmie/factorio-ai-extended-underground-pipes) is a small Factorio 2.1 mod. Its entire change fits in `data.lua`. It increases the underground reach of a pipe by one tile.

Open **View → Tool Windows → Terminal** in IntelliJ. Run this command in the `mods` folder of your [Factorio home](../settings.html#edit-an-installation). On macOS and Linux, you can also clone into your usual projects directory and use "Link Mod" from the context menu after importing it.

```sh
git clone https://github.com/hgschmie/factorio-ai-extended-underground-pipes.git extended-underground-pipes
```

The last argument gives the checkout the name Factorio expects. Open `extended-underground-pipes/info.json` and compare its `name` with the folder name. For a repository containing several mods, locate the individual folder with the `info.json` you want.

## Or extract the starter ZIP
{: #zip}

[Download FDE Hand Crank](../examples/fde-hand-crank_0.1.0.zip) and extract it. For development, rename the extracted folder from `fde-hand-crank_0.1.0` to `fde-hand-crank` and place it in your installation’s `mods` folder. Keep the ZIP elsewhere so Factorio sees only one copy.

## Add the folder as a module
{: #module}

1. Choose **File → New → Module from Existing Sources…**.
2. Select the folder that directly contains `info.json`, or select `info.json` itself. For the Git example, choose `extended-underground-pipes`. For the ZIP, choose `fde-hand-crank`.
3. Select the **Factorio Mod** import model and finish. IntelliJ adds a module to your project. FDE reads the mod name and version from the existing file.
4. Open **Tools → Factorio → Configure Factorio Project…**. Check the folder under **Mod Modules**. Open a Lua file in the Project window and check **View → Tool Windows → Problems → Factorio**.

## Check the mod location
{: #mod-location}

In the **Project** window, hover over the mod’s gear icon to see its status and the path Factorio expects. An imported module inherits the [project installation](../settings.html#project-defaults) unless you choose another one under **Edit Module Overrides…**.

{% include figure.html
   file="mod-links.webp" width="566" height="558"
   alt="Project view showing an empty circle on signal-workshop and a green chain on workshop-lib"
   caption="In the [two-mod example](two-mods.html), `workshop-lib` is linked. Right-click `signal-workshop` and choose **Link mod** to connect the other mod." %}

| Badge | What it means |
| --- | --- |
| Solid green circle | **In mods folder**. The source is already in the expected location. |
| Green chain | **Linked**. The game can reach the source through a symlink. |
| Empty circle | **Not linked**. On macOS or Linux, right-click the module and choose **Link mod**. |
| Red exclamation mark | Hover to check for a folder name mismatch, an occupied path or an invalid Factorio home. On Windows, **Outside the mods folder** also appears in red. |

**Link mod** creates a symlink using the `name` in `info.json`, without a version suffix (matching the [Factorio mod folder naming convention](https://lua-api.factorio.com/latest/auxiliary/mod-structure.html#mod-folder-and-file-structure)). For example, the Git checkout appears at `<Factorio home>/mods/extended-underground-pipes`. 

**Unlink mod** removes the symlink and leaves your source files in place. On macOS and Linux both commands stay visible together. If both are disabled, check the badge for a location error or a source already in the mods folder. Check the badge again if you switch installations.

On Windows, set **Factorio home** to a shared development folder such as `C:\FactorioDev`. Import each checkout from `C:\FactorioDev\mods`, for example `C:\FactorioDev\mods\extended-underground-pipes`. Leave **Mod directory** and **Config file** blank in the run configuration.

A green badge describes the source location. You still need to enable the mod in Factorio. If you imported **FDE Hand Crank**, continue with [Run the mod](first-mod.html#run).

## Check the GitHub example

In `data.lua`, find `connection.max_underground_distance`. Use **Go to Declaration** on the field to inspect its Factorio API definition. This mod changes a prototype as Factorio starts, so it needs no `control.lua`.

Create a [Factorio run configuration](first-mod.html#run). Select `extended-underground-pipes` as the module and leave **Mod directory** and **Config file** blank. Enable **Extended Underground Pipes** in the game and apply. On Factorio 2.1.27 with only the base game, the log contains the following line.

```text
Extended underground pipe reach from 10 to 11
```

<details markdown="1">
<summary>Factorio Mod is missing from the import wizard</summary>

Check that FDE and IntelliJ’s bundled **Java** plugin are enabled. The Java plugin supplies the existing-sources importer. Select the mod folder itself and check that `info.json` has a `name`, a three-part `version` and a two-part `factorio_version`.

</details>

<details markdown="1">
<summary>I get a duplicate mod warning</summary>

Check **Mod Modules** for two roots with the same `name` in `info.json`. Keep one copy attached to the project. For the game, keep only one copy in the selected mod directory. You can keep the downloaded ZIP elsewhere.

</details>
