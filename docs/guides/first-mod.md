---
title: "Your first Factorio mod"
description: "Create a Factorio project in IntelliJ IDEA, add a keyboard shortcut and charge an accumulator by hand in Factorio 2.1."
next_url: "/guides/two-mods.html"
next_title: "Use dependent mods"
---

Start with [the three plugins installed](../install.html#install-from-disk). You’ll use the **Factorio Mod** wizard to create FDE Hand Crank as its own IntelliJ project. The project folder is the mod folder, so Factorio can run the files you edit.

FDE Hand Crank is based on [Eradicator’s Hand Crank Generator](https://github.com/lossycrypt/eradicators-hand-crank-generator), which was released into the public domain under the Unlicense. In this version, each key press charges a standard Factorio accumulator.

[Download FDE Hand Crank 0.1.0](../examples/fde-hand-crank_0.1.0.zip){: .button download="download"}

The ZIP contains the finished example. If you’re following along, keep it outside Factorio’s `mods` folder so the game sees only your project.

## Create the project
{: #create}

On IntelliJ’s welcome screen, click **New Project**. If you already have a project open, choose **File → New → Project…**. Under **Generators**, select **Factorio Mod** and fill in the mod details.

| Wizard field | Enter |
| --- | --- |
| Mod name | `fde-hand-crank` |
| Title | FDE Hand Crank |
| Author | Your name |
| Description | Charge an accumulator by hand. |
| Factorio version | `2.1` |

{% include figure.html
   file="new-mod.webp" width="1400" height="1166"
   alt="IntelliJ New Project wizard with the Factorio Mod generator selected and the Hand Crank fields filled in"
   caption="Factorio uses `fde-hand-crank` to identify the mod. Players see the title **FDE Hand Crank**." %}

Click **Next**. Set **Project name** to `fde-hand-crank`. For **Project location**, choose a new or empty folder named `fde-hand-crank` inside your game’s `mods` directory.

| System | Typical project location |
| --- | --- |
| macOS | `~/Library/Application Support/factorio/mods/fde-hand-crank` |
| Windows | `C:\Users\YourName\AppData\Roaming\Factorio\mods\fde-hand-crank` |
| Linux | `~/.factorio/mods/fde-hand-crank` |

If you set a custom [Factorio home](../settings.html#edit-an-installation), use its `mods` folder.

{% include figure.html
   file="hand-crank-location.webp" width="1600" height="228"
   alt="Project name fde-hand-crank and its project location inside the Factorio mods folder on macOS"
   caption="The location ends in `mods/fde-hand-crank`. IntelliJ creates the project files and the mod files together in that folder." %}

Leave **More Settings** at its defaults. Click **Create** and confirm creation of the directory if IntelliJ asks.

## Check the generated files

In the **Project** window, open `info.json` directly under `fde-hand-crank`. The wizard sets the mod version to `0.1.0` in both `info.json` and `changelog.txt`. The **Factorio version** field selects the game release, `2.1`.

{% include figure.html
   file="hand-crank-project.webp" width="1760" height="656"
   alt="The fde-hand-crank project with info.json open alongside changelog.txt, control.lua, data.lua and the other generated files"
   caption="The green dot on the project folder means FDE found the mod in the selected game’s `mods` folder." %}

Choose **Tools → Factorio → Check Factorio Toolchain**. If the game or Node.js is missing, [check the installation and Node settings](../install.html#connect-factorio-and-node). Then open `data.lua` and `control.lua`. Each starts with a comment explaining when Factorio runs it.

## Add a shortcut and a recipe

In `data.lua`, replace the starter comment with the following code. The first prototype registers a key binding. The second makes a standard accumulator craftable from one wood so you can try it on a new map. Use a test game because this recipe changes the cost of an accumulator.

{% raw %}
```lua
data:extend({
  {
    type = "custom-input",
    name = "fde-crank",
    key_sequence = "CONTROL + SHIFT + H"
  },
  {
    type = "recipe",
    name = "fde-test-accumulator",
    localised_name = {"recipe-name.fde-test-accumulator"},
    enabled = true,
    ingredients = {{type = "item", name = "wood", amount = 1}},
    results = {{type = "item", name = "accumulator", amount = 1}}
  }
})
```
{% endraw %}

## Handle the key press

Replace the comments in `control.lua` with this handler. The name `fde-crank` connects the key binding to the handler. Each press adds 100,000 joules, up to the accumulator’s capacity. The `---@param` annotation tells EmmyLua that a custom input supplies `event.player_index`.

```lua
-- Based on Eradicator’s public-domain Hand Crank Generator.
-- https://github.com/lossycrypt/eradicators-hand-crank-generator

---@param event EventData.CustomInputEvent
local function turn_crank(event)
  local player = game.get_player(event.player_index)
  if not player then return end

  local target = player.selected
  if not target or target.type ~= "accumulator"
      or target.force ~= player.force or not player.can_reach_entity(target) then
    player.print({"fde-hand-crank.hint"})
    return
  end

  local capacity = target.electric_buffer_size
  if not capacity then return end

  target.energy = math.min(target.energy + 100000, capacity)
  player.print({"fde-hand-crank.charge", math.floor(target.energy / 1000)})
end

script.on_event("fde-crank", turn_crank)
```

Try **Go to Declaration** on `get_player` to open the generated Factorio API definition. If it is missing, check the [project toolchain](../install.html#connect-factorio-and-node) and run **Tools → Factorio → Regenerate Factorio API Definitions**. If setup fails, use **Open latest log** to identify the missing docs or dependency and [retry setup](../settings.html#recover-setup).

## Give the controls and messages names

Under the mod folder, create `locale/en/hand-crank.cfg`. The game substitutes the number passed to `player.print` for `__1__`.

```ini
[controls]
fde-crank=Turn the hand crank

[recipe-name]
fde-test-accumulator=Test accumulator

[fde-hand-crank]
hint=Point at one of your accumulators within reach.
charge=Stored energy: __1__ kJ
```

Open `changelog.txt` and replace the words `Initial release.` with a short description of the new feature. Keep the indentation. The other generated Lua files can stay as they are.

FDE highlights `changelog.txt` at the mod root and `locale/<language>/*.cfg` anywhere in the mod, including scenarios, campaigns and tutorials. The same rules apply to configured dependency mods. Files outside those locations keep their usual IntelliJ file types.

You can also read highlighted locale files in the loaded game data. FMTK looks up translation keys in the mod and its configured dependencies. Opening a game file for reference does not add its keys to that index.

## Run the mod
{: #run}

1. Open **Run → Edit Configurations…**, click **+** and choose **Factorio**. Name the configuration **Hand Crank**. FDE selects `fde-hand-crank` automatically because it’s the only mod in the project.
2. Keep the default **Factorio installation**. Leave **Mod directory**, **Config file** and **Save ZIP** empty. Click **OK**, then run **Hand Crank**.
3. In Factorio, enable **FDE Hand Crank** under **Mods** and apply the change. Start a new freeplay map. Collect one wood from a tree, craft a **Test accumulator** and place it away from power poles.
4. Stand beside the accumulator, point at it and press **Control + Shift + H**. Look for `Stored energy: 100 kJ`. Press again to see `200 kJ`. You can rebind **Turn the hand crank** in the game’s control settings.

**Try a breakpoint.** Quit the game, click the gutter beside `target.energy = math.min(...)` and launch **Debug ‘Hand Crank’**. Press the shortcut over an accumulator. Inspect `target.energy`, step over the line and compare the new value. [More about debugging](debug.html).
{: .note}

## Build your own ZIP

Select `info.json` in the Project window and choose **Tools → Factorio → Build Mod ZIP**. The **Factorio** tool window shows the result. With the defaults, `fde-hand-crank_0.1.0.zip` appears in the mod folder. To test the ZIP, copy it to a separate, empty mod directory and point the run configuration there.

The Factorio wiki [walks through the original generator’s code](https://wiki.factorio.com/Tutorial:Inspecting_a_live_mod). For a longer introduction to the game’s loading stages, see [Gangsir’s modding tutorial](https://wiki.factorio.com/Tutorial:Modding_tutorial/Gangsir).
