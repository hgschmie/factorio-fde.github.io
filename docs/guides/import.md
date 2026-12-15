---
title: "Import an existing mod"
description: "Attach a GitHub checkout or an extracted mod to an IntelliJ project. FDE reads the existing info.json and leaves the mod’s source files in place."
next_url: "/guides/two-mods.html"
next_title: "Advanced workshop · Connect two mods"
---

Open the IntelliJ project you [configured for FDE](../install.html#connect-factorio-and-node). An **Empty Project** works well. Choose one source below, then [add its folder as a module](#module). For a blank mod, use the [new module wizard](first-mod.html#create).

## Clone a mod from GitHub
{: #github}

[Extended Underground Pipes](https://github.com/hgschmie/factorio-ai-extended-underground-pipes) is a small Factorio 2.1 mod. Its entire change fits in `data.lua`. It increases the underground reach of a pipe by one tile.

Open **View → Tool Windows → Terminal** in IntelliJ. In a directory where you keep projects, run the following commands with Git installed.

```sh
mkdir -p pipe-test/mods
cd pipe-test/mods
git clone https://github.com/hgschmie/factorio-ai-extended-underground-pipes.git extended-underground-pipes
```

The last argument gives the checkout the name Factorio expects. Open `extended-underground-pipes/info.json` and compare its `name` with the folder name. For a repository containing several mods, locate the individual folder with the `info.json` you want.

## Or extract the starter ZIP
{: #zip}

[Download FDE Hand Crank](../examples/fde-hand-crank_0.1.0.zip) and extract it into an empty `test-mods` directory. Move the ZIP outside that directory. You should have `test-mods/fde-hand-crank_0.1.0/info.json`. The version suffix is valid for an extracted mod.

## Add the folder as a module
{: #module}

1. Choose **File → New → Module from Existing Sources…**.
2. Select the folder that directly contains `info.json`, or select `info.json` itself. For the Git example, choose `extended-underground-pipes`. For the ZIP, choose `fde-hand-crank_0.1.0`.
3. Select the **Factorio Mod** import model and finish. IntelliJ adds a module to your project. FDE reads the mod name and version from the existing file.
4. Open **Tools → Factorio → Configure Factorio Project…**. Check the folder under **Mod Modules**. Open a Lua file in the Project window and check **View → Tool Windows → Problems → Factorio**.

Imported **FDE Hand Crank**? Continue with [Run the mod](first-mod.html#run). Use the extracted folder’s parent, `test-mods`, as the game’s mod directory.

## Check the GitHub example

In `data.lua`, find `connection.max_underground_distance`. Use **Go to Declaration** on the field to inspect its Factorio API definition. This mod changes a prototype as Factorio starts, so it needs no `control.lua`.

Create a [Factorio run configuration](first-mod.html#run). Select `extended-underground-pipes` as the module and `pipe-test/mods` as the **Mod directory**. Enable **Extended Underground Pipes** in the game and apply. On Factorio 2.1.27 with only the base game, the log contains the following line.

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
