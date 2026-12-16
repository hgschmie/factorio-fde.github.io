---
title: "Your first Factorio mod"
description: "Create one IntelliJ module, add a keyboard shortcut and charge an accumulator by hand in Factorio 2.1."
next_url: "/guides/import.html"
next_title: "Import a mod from GitHub"
---

Start with [FDE installed and configured](../install.html). An IntelliJ **project** holds your IDE settings. A **module** points to one mod folder. That folder contains the mod’s `info.json` and Lua files.

FDE Hand Crank is based on [Eradicator’s Hand Crank Generator](https://github.com/lossycrypt/eradicators-hand-crank-generator), which was released into the public domain under the Unlicense. In this version, each key press charges a standard Factorio accumulator.

[Download FDE Hand Crank 0.1.0](../examples/fde-hand-crank_0.1.0.zip){: .button download="download"}

To skip the coding steps, [import the extracted mod](import.html#zip) and jump to [Run the mod](#run). To build it yourself, start below. Use just one copy of the mod.

## Create a Factorio Mod module
{: #create}

1. Open the project you configured during installation. If you need a project, choose **File → New → Project… → Empty Project** and name it `Mod Lab`.
2. Choose **File → New → Module…**. Select **Factorio Mod** under **Generators**.
3. Fill in the fields below. Choose **Next** and set the module name to `fde-hand-crank`. Create it in a new or empty folder at `<Factorio home>/mods/fde-hand-crank`. On macOS or Linux you can also develop elsewhere and [link the module](import.html#mod-location) after creation.
4. Finish the wizard. Under **Tools → Factorio → Configure Factorio Project… → Mod Modules**, check that the mod folder ends in `fde-hand-crank`. Leave its dependencies at the defaults.

| Wizard field | Enter |
| --- | --- |
| Mod name | `fde-hand-crank` |
| Title | FDE Hand Crank |
| Author | Your name |
| Description | Charge an accumulator by hand. |
| Factorio version | `2.1` |

{% include figure.html
   file="new-mod.webp" width="1400" height="1166"
   alt="New Module wizard with Factorio Mod selected and the fields filled in for FDE Hand Crank on Factorio 2.1"
   caption="Use `fde-hand-crank` for the folder and mod name. The title **FDE Hand Crank** is what players see in the game." %}

The wizard starts the **mod version** at `0.1.0` in both `info.json` and `changelog.txt`. The **Factorio version** selects the game release. Open the module in the Project window to see the five Lua files, each with a comment about its purpose.

```text
<Factorio home>/mods/
└── fde-hand-crank/
    ├── info.json
    ├── changelog.txt
    ├── settings.lua
    ├── data.lua
    ├── data-updates.lua
    ├── data-final-fixes.lua
    ├── control.lua
    ├── prototypes/
    ├── scripts/
    └── graphics/
```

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

Try **Go to Declaration** on `get_player` to open the generated Factorio API definition. If it is missing, check the [project toolchain](../install.html#connect-factorio-and-node) and run **Tools → Factorio → Regenerate Factorio API Definitions**.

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

## Run the mod
{: #run}

1. Check for a [green badge](import.html#mod-location) on the module in the Project window. Open **Run → Edit Configurations…**, click **+** and choose **Factorio**. Name the configuration **Hand Crank** and select `fde-hand-crank` under **Mod module**.
2. Keep **Use module or project installation** selected. Leave **Mod directory** and **Save ZIP** empty, apply the configuration and click **Run**.
3. In Factorio, enable **FDE Hand Crank** under **Mods** and apply the change. Start a new freeplay map. Collect one wood from a tree, craft a **Test accumulator** and place it away from power poles.
4. Stand beside the accumulator, point at it and press **Control + Shift + H**. Look for `Stored energy: 100 kJ`. Press again to see `200 kJ`. You can rebind **Turn the hand crank** in the game’s control settings.

**Try a breakpoint.** Quit the game, click the gutter beside `target.energy = math.min(...)` and launch **Debug ‘Hand Crank’**. Press the shortcut over an accumulator. Inspect `target.energy`, step over the line and compare the new value. [More about debugging](debug.html).
{: .note}

## Build your own ZIP

Select this module’s `info.json` and choose **Tools → Factorio → Build Mod ZIP**. The **Factorio** tool window shows the result. With the defaults, `fde-hand-crank_0.1.0.zip` appears in the mod folder. To test the ZIP, copy it to a separate, empty mod directory and point the run configuration there.

The Factorio wiki [walks through the original generator’s code](https://wiki.factorio.com/Tutorial:Inspecting_a_live_mod). For a longer introduction to the game’s loading stages, see [Gangsir’s modding tutorial](https://wiki.factorio.com/Tutorial:Modding_tutorial/Gangsir).
