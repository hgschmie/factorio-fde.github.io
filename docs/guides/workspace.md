---
title: "Set up a multi-mod project"
description: "Keep one IntelliJ project for your workspace and one module for each mod. Each module gets its own Lua analysis scope and can declare the other mods it uses."
next_url: "/guides/debug.html"
next_title: "Debug a running mod"
---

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

1. Create an **Empty Project** in IntelliJ. The mod directories can live beside it or elsewhere on disk.
2. Choose **File → New → Module from Existing Sources…**. Select `workshop/signal-workshop` and choose the **Factorio Mod** import model. Complete the wizard.
3. Repeat for `workshop/workshop-lib`. Each module should have one content root with its own `info.json` directly inside.
4. Open **Tools → Factorio → Configure Factorio Project…**. Both names should appear under **Mod Modules**.

{% include figure.html
   file="mod-modules.webp" width="1510" height="500"
   alt="The Mod Modules table lists signal-workshop and workshop-lib with separate content roots"
   caption="Both source mods appear under **Mod Modules**. Select the consuming mod to edit its dependency overrides." %}

## Connect the dependency

The game reads `signal-workshop/info.json` to decide which mods to load. Its `dependencies` list includes `workshop-lib >= 0.1.0`. The IDE also needs the location of that library’s files.

1. Under **Mod Modules**, select **signal-workshop** and choose **Edit Module Overrides…**.
2. Enable the dependency override, choose **Add…**, and select the individual `workshop-lib` folder. A single mod ZIP works too. Confirm the override and apply the parent settings.
3. Open `signal-workshop/control.lua` and use **Go to Declaration** on `counter.next`. It should open `workshop-lib/lib/counter.lua`. Hover over `next` to see its integer parameter and return type.

```lua
local counter = require("__workshop-lib__.lib.counter")
```

Use project-level dependencies only for libraries every module needs. A dependency entry points to a mod directory or a mod ZIP. Selecting the parent `workshop` folder would mix unrelated sources.

{% include figure.html
   file="workshop-editor.webp" width="1950" height="574"
   alt="The workshop project open in native IntelliJ with both mod folders, the cross-mod require and the command handler in control.lua"
   caption="The workshop’s command handler imports the counter from the sibling mod." %}

## Check diagnostics
{: #diagnostics}

Open **View → Tool Windows → Problems** and select **Factorio**. Expand a module and double-click a diagnostic to jump to its source. Mod-specific analyzer settings, such as `.emmyrc.json`, belong alongside that mod’s `info.json`.

<details markdown="1">
<summary>Start a new mod instead</summary>

Choose **Factorio Mod** in New Project or New Module. Enter its internal name, title, author, and target Factorio version. The wizard creates `info.json`, the Lua entry points, a changelog, and directories for scripts, prototypes, and graphics.

{% include figure.html
   file="new-mod.webp" width="1400" height="1166"
   alt="IntelliJ New Project window with Factorio Mod selected and fields for mod name, title, author and Factorio version"
   caption="The Factorio Mod generator creates one mod per module." %}

</details>
