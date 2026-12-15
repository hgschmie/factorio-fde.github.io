---
title: "Debug a running mod"
description: "Use a Factorio run configuration to launch the game and inspect the Lua state at a breakpoint. This walkthrough uses the workshop counter."
next_url: "/guides/profile.html"
next_title: "Profile Lua execution"
---

## Prepare a test game

Use a spare save or start a new map. For the [workshop example](two-mods.html#example), pass the extracted `two-mods` directory as the game’s mod directory. It contains both mod folders. Enable **Signal Workshop** and **Workshop Library** in Factorio’s Mods screen, apply, and load the test map.

## Create the launch configuration

1. Choose **Run → Edit Configurations… → Add New Configuration (+) → Factorio**. Name it **two-mods**.
2. Choose **signal-workshop** as the **Mod module** and select your Factorio executable. Set **Mod directory** to the parent `two-mods` folder. This field is passed to the game as `--mod-directory`.
3. Choose a **Save ZIP** to load at launch, or leave it empty and load a map in-game. If you maintain a separate Factorio test profile, point **Config file** at its `config.ini`. A separate `write-data` directory keeps test saves and settings together.
4. Apply, then start **Debug ‘two-mods’**. FDE launches Factorio’s native debug adapter. The **Console** tab shows game output.

{% include figure.html
   file="launch-fields.webp" width="1300" height="660"
   alt="IntelliJ’s two-mods launch configuration with signal-workshop selected and the two-mods folder set as the mod directory"
   caption="Point Mod directory at the two-mods folder so Factorio finds both mods. Keep the test save outside that folder." %}

## Inspect the module as it loads

To pause without typing a command in-game, put a breakpoint on the line beginning `commands.add_command` before starting the debugger. When Factorio loads the save, the `require` on the preceding line has already returned. Expand `counter` under **Threads & Variables → Locals** to see the imported function.

{% include figure.html
   file="breakpoint.webp" width="2080" height="1376"
   alt="IntelliJ paused at commands.add_command in control.lua with the current stack frame and counter local visible"
   caption="Factorio 2.1.27 paused on line 3 of `signal-workshop/control.lua`. The debugger shows the active mod and the locals in its Lua frame." %}

## Pause in the counter

1. Open `signal-workshop/control.lua`. Click the gutter beside `local total = counter.next(previous)` to set a line breakpoint.
2. Resume from the startup breakpoint if needed. In the running game, open the console and enter `/fde-count`. IntelliJ pauses before the call. In **Threads & Variables**, `previous` is `0` on a fresh save.
3. Choose **Step Into** to follow the call into the library. **Step Out** returns to the command handler. **Resume Program** lets Factorio print `Workshop count: 1`. Call the command again to see the stored count advance.

## Evaluate Lua in the paused frame

In the Debug window, select the command handler frame and open **Lua REPL**, marked with the FDE Terminal Gear. Enter `previous + 1` and press Enter. At the first breakpoint the result is `1`. Expand table results to inspect their fields. Resuming or stepping clears the old results because their runtime references belong to the paused frame.

{% include figure.html
   file="lua-repl.webp" width="2000" height="619"
   alt="The Lua REPL in the two-mods debug session shows counter.next(41) returning 42"
   caption="At the registration breakpoint, `counter.next(41)` returns `42` from the library. At the handler breakpoint you can also inspect `previous`." %}

<details markdown="1">
<summary>My breakpoint stays inactive</summary>

Check that you launched with **Debug**, both mods are enabled, and the selected mod directory contains the sources open in IntelliJ. A second installed or packaged copy can cause the game to execute different files. For this example the command runs only when a player enters `/fde-count`.

</details>
