---
title: "Advanced workshop · Connect two mods"
description: "Give each mod its own IntelliJ module, declare a dependency and follow a Lua call from one mod into the other."
next_url: "/guides/debug.html"
next_title: "Debug a running mod"
---

New to FDE? [Create your first module](first-mod.html) or [import a single mod](import.html) before trying this workshop.

## Try the workshop
{: #example}

Extract the example into a writable directory. It contains two source mods. `signal-workshop` registers a command and imports a helper from `workshop-lib`.

[Download the two-mod example](../examples/workshop.zip){: .button download="download"}

```text
workshop/
├── signal-workshop/
│   ├── info.json
│   ├── control.lua
│   └── locale/en/workshop.cfg
└── workshop-lib/
    ├── info.json
    └── lib/counter.lua
```

## Import one module per mod

1. Open the project you [configured for FDE](install.html#connect-factorio-and-node). The two workshop mods work independently of the starter mod. Their directories can live outside the project.
2. Choose **File → New → Module from Existing Sources…**. Select `workshop/signal-workshop` and choose the **Factorio Mod** import model. Complete the wizard.
3. Repeat for `workshop/workshop-lib`. Each module should have one content root with its own `info.json` directly inside.
4. Open **Tools → Factorio → Configure Factorio Project…**. Both names should appear under **Mod Modules**.

{% include figure.html
   file="mod-modules.webp" width="1510" height="500"
   alt="The Mod Modules table lists signal-workshop and workshop-lib with separate content roots"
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
3. Open `signal-workshop/control.lua` and use **Go to Declaration** on `counter.next`. It should open `workshop-lib/lib/counter.lua`. Hover over `next` to see its integer parameter and return type.

Use project-level dependencies only for libraries every module needs. A dependency entry points to a mod directory or a mod ZIP. Selecting the parent `workshop` folder would mix unrelated sources.

{% include figure.html
   file="workshop-editor.webp" width="1950" height="574"
   alt="The workshop project open in native IntelliJ with both mod folders, the cross-mod require and the command handler in control.lua"
   caption="The workshop’s command handler imports the counter from the sibling mod." %}

## Check diagnostics
{: #diagnostics}

Open **View → Tool Windows → Problems** and select **Factorio**. Expand a module and double-click a diagnostic to jump to its source. Put mod-specific analyzer settings in `.luarc.json` alongside that mod’s `info.json`.

## Run both mods

In a [Factorio run configuration](debug.html#create-the-launch-configuration), select `signal-workshop` as the **Mod module**. Set **Mod directory** to the parent `workshop` folder so the game finds both mods. Enable both in Factorio, start a new map and enter `/fde-count` twice in the console. The first call prints `Workshop count: 1` and the next prints `Workshop count: 2`.

To see which module does the work, change `return previous + 1` in `workshop-lib/lib/counter.lua` to `return previous + 2`. Restart the game with both mods and try the command on a fresh map. The first result should now be `2`. Restore the original line before the debugger walkthrough.
