---
title: "Use dependent mods"
description: "Give each mod its own IntelliJ module, declare a dependency and follow a Lua call from one mod into the other."
next_url: "/guides/import.html"
next_title: "Import an existing mod"
---

In [Your first Factorio mod](first-mod.html), the project folder was the mod itself. Here you’ll work on two mods together. An IntelliJ **module** tells the IDE which folder belongs to each mod. Each module has its own `info.json`, Lua files and dependencies.

## Get the example
{: #example}

Extract the ZIP outside the Hand Crank project. It contains two source mods. `signal-workshop` registers a command and imports a helper from `workshop-lib`.

[Download the two-mod example](../examples/two-mods.zip){: .button download="download"}

```text
two-mods/
├── signal-workshop/
│   ├── info.json
│   ├── control.lua
│   └── locale/en/workshop.cfg
└── workshop-lib/
    ├── info.json
    └── lib/counter.lua
```

## Import one module per mod

1. Choose **File → New → Project… → Empty Project**. Name the project `two-mods` and use the extracted `two-mods` directory as its location. The project groups the mods together. Each mod keeps its own folder.
2. On macOS and Linux, leave the two mod folders in place and use `Link Mod* from the context menu to use a symlink. On Windows, move `signal-workshop` and `workshop-lib` directly into `<Factorio home>/mods` before importing them. A module can point to a folder outside the project.
3. Choose **File → New → Module from Existing Sources…**. Select the `signal-workshop` folder under `two-mods` or `mods` and choose the **Factorio Mod** import model. Complete the wizard.
4. Repeat for the sibling `workshop-lib` folder. Each module should have one content root with its own `info.json` directly inside.
5. Open **Tools → Factorio → Configure Factorio Project…**. Both names should appear under **Mod Modules**.

{% include figure.html
   file="mod-modules.webp" width="1510" height="500"
   alt="The Mod Modules table lists signal-workshop and workshop-lib in separate folders under two-mods"
   caption="Both source mods appear under **Mod Modules**. Select the consuming mod to edit its dependency overrides." %}

## Connect the dependency

Factorio reads `signal-workshop/info.json` to decide which mods to load. The dependency names the other mod and the minimum version it accepts.

```json
{
  "dependencies": ["base >= 2.1.0", "workshop-lib >= 0.1.0"]
}
```

In `signal-workshop/control.lua`, the name between the two pairs of underscores matches the library’s `name` in its own `info.json`. The remaining path points to `lib/counter.lua` inside that mod.

```lua
local counter = require("__workshop-lib__.lib.counter")
```

Tell the IDE where to find that file for completion, navigation and type checking.

1. Under **Mod Modules**, select **signal-workshop** and choose **Edit Module Overrides…**.
2. Enable **Override project dependencies**, choose **Add…**, and select the individual `workshop-lib` folder. A single mod ZIP works too. Confirm the override and apply the parent settings.

{% include figure.html
   file="module-overrides.webp" width="1260" height="588"
   alt="Module Overrides for signal-workshop with Use project installation selected and workshop-lib added under Override project dependencies"
   caption="`signal-workshop` inherits the game installation and adds `workshop-lib` to its own editor dependencies." %}

Use project-level dependencies only for libraries every module needs. A dependency entry points to a mod directory or a mod ZIP. Selecting the parent `two-mods` folder would mix unrelated sources.

Close Settings and check the [mod location badges](import.html#mod-location) in the Project window. If you kept the folders under `two-mods`, right-click each module and choose **Link mod**. Factorio should now find both mods in the same installation.

Open `signal-workshop/control.lua` and use **Go to Declaration** on `counter.next`. It should open `workshop-lib/lib/counter.lua`. Hover over `next` to see its integer parameter and return type.

{% include figure.html
   file="workshop-editor.webp" width="2160" height="555"
   alt="Green link badges on both modules in IntelliJ, with control.lua importing the counter from workshop-lib"
   caption="The green chains show that both mods are linked. The `require` call loads the counter from `workshop-lib`." %}

## Check diagnostics
{: #diagnostics}

Open **View → Tool Windows → Problems** and select **Factorio**. Expand a module and double-click a diagnostic to jump to its source. Put mod-specific analyzer settings in `.luarc.json` alongside that mod’s `info.json`.

If the path to `workshop-lib` is wrong in **signal-workshop**’s dependency settings, only the consuming module needs repair. You can still inspect the library’s own diagnostics. Choose **Open latest log** in the setup notification, correct the [module override](../settings.html#mod-modules) and apply. If you fixed the folder outside IntelliJ, [regenerate the definitions](../settings.html#recover-setup) to retry.

## Run both mods

In a [Factorio run configuration](debug.html#create-the-launch-configuration), select `signal-workshop` as the **Mod module**. Leave **Mod directory** and **Config file** blank so the game uses the installation’s `mods` folder. Enable both mods in Factorio, start a new map and enter `/fde-count` twice in the console. The first call prints `Workshop count: 1` and the next prints `Workshop count: 2`.

To see which module does the work, change `return previous + 1` in `workshop-lib/lib/counter.lua` to `return previous + 2`. Restart the game with both mods and try the command on a fresh map. The first result should now be `2`. Restore the original line before the debugger walkthrough.
