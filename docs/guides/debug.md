---
title: "Debug a running mod"
description: "Use a Factorio run configuration to launch the game and inspect the Lua state at a breakpoint. This walkthrough uses the workshop counter."
next_url: "/guides/profile.html"
next_title: "Profile Lua execution"
---

## Prepare a test game

FDE 1.1.2 requires LSP4IJ 0.31.0 or later for debugging. If **Check Factorio Toolchain** reports that only EmmyLua2 needs an update, you can still run the debugger while Factorio language services are unavailable.

Use a spare save or start a new map. For the [two-mod example](two-mods.html#run-both-mods), check that both mods have green badges in the Project view and use the same Factorio installation. Enable **Signal Workshop** and **Workshop Library** in Factorio’s Mods screen and apply.

## Create the launch configuration

1. Choose **Run → Edit Configurations… → Add New Configuration (+) → Factorio**. Name it **two-mods**.
2. Choose **signal-workshop** as the **Mod module**. Leave **Factorio installation** on **Use module or project installation**. Leave **Mod directory** and **Config file** blank. FDE uses the `mods` folder in that installation’s Factorio home.
3. Choose a **Save ZIP** to load at launch, or leave it empty and load a map in-game.
4. Apply the configuration. Set the breakpoint described below, then start **Debug ‘two-mods’**. FDE launches Factorio’s native debug adapter. For Steam installations, FDE supplies the Steam app ID automatically. The **Console** tab shows game output.

{% include figure.html
   file="launch-fields.webp" width="1300" height="590"
   alt="The two-mods configuration inherits the installation from signal-workshop and leaves Mod directory blank, with a test save and config.ini selected"
   caption="Here a test config.ini is selected and **Mod directory** is blank, so Factorio finds mods in the test profile. For the workshop, clear **Config file** or explicitly select the folder containing your linked mods." %}

### Choose the mods folder

| Run configuration | Where Factorio looks |
| --- | --- |
| **Mod directory** is set | The folder you selected, even with a custom config file. |
| Only **Config file** is set | The `mods` folder under the profile’s `write-data`. This also applies to `--config` or `-c` in **Additional arguments**. |
| Both fields are blank and there are no command-line overrides | The `mods` folder under the selected installation’s **Factorio home**. |

To keep test saves separate while using your development mods, set **Config file** to the test profile’s `config.ini` and **Mod directory** to your development `mods` folder. Project badges always describe the module’s installation, even when a run uses a different folder.

## Inspect the module as it loads

**Coming in 1.2.0.** The companion hides the standalone EmmyLua breakpoint choice in Factorio mod sources. Existing breakpoints still work. Other debug adapters can still offer their own choices. If both Lua choices appear, check the optional **Lua breakpoint filter** row in **Check Factorio Toolchain**.

To pause without typing a command in-game, put a breakpoint on the line beginning `commands.add_command` before starting the debugger. When Factorio loads the save, the `require` on the preceding line has already returned. Expand `counter` under **Threads & Variables → Locals** to see the imported function.

{% include figure.html
   file="breakpoint.webp" width="2160" height="1350"
   alt="IntelliJ paused at commands.add_command in control.lua with the current stack frame and counter local visible"
   caption="Factorio 2.1.28 paused on line 3 of `signal-workshop/control.lua`. The local `counter` table contains the `next` function from the linked library." %}

## Pause in the counter

1. Open `signal-workshop/control.lua`. Click the gutter beside `local total = counter.next(previous)` to set a line breakpoint.
2. Resume from the startup breakpoint if needed. In the running game, open the console and enter `/fde-count`. IntelliJ pauses before the call. In **Threads & Variables**, `previous` is `0` on a fresh save.
3. Choose **Step Into** to follow the call into the library. **Step Out** returns to the command handler. **Resume Program** lets Factorio print `Workshop count: 1`. Call the command again to see the stored count advance.

## Evaluate Lua in the paused frame

In the Debug window, open **Lua REPL**, marked with the FDE Terminal Gear. At the registration breakpoint on line 3, enter `counter.next(41)` and press Enter. At the breakpoint inside the command handler, try `previous + 1`. On the first call in a fresh save the result is `1`. Expand table results to inspect their fields. Resuming or stepping clears the old results because their runtime references belong to the paused frame.

{% include figure.html
   file="lua-repl.webp" width="2000" height="619"
   alt="The Lua REPL in the two-mods debug session shows counter.next(41) returning 42"
   caption="At the registration breakpoint, `counter.next(41)` returns `42` from the library. At the handler breakpoint you can also inspect `previous`." %}

If you click **Stop** while paused, FDE briefly resumes execution before Factorio exits. Some Lua code can run during that interval. This avoids a [shutdown hang in Factorio](https://forums.factorio.com/viewtopic.php?t=137219).
{: .note}

<details markdown="1">
<summary>My breakpoint stays inactive</summary>

Check that you launched with **Debug**, both mods are enabled, and the selected mod directory contains the sources open in IntelliJ. A second installed or packaged copy can cause the game to execute different files. For this example the command runs only when a player enters `/fde-count`.

</details>
