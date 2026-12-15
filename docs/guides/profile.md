---
title: "Profile Lua execution"
description: "Record a repeatable piece of gameplay, then use the flame graph and call tree to find where your mod spent its time."
next_url: "/guides/package.html"
next_title: "Package a mod"
---

## Capture an interval

1. Start the [Factorio run configuration](debug.html) and load a save. Pick an activity you can repeat, such as several trains arriving at a station.
2. Choose **Tools → Factorio → Start Lua Profiling**. Perform the activity, then choose **Stop Lua Profiling** while the game is still running.
3. Wait for the saved snapshot path in the console. You can record another interval immediately or stop the game once the snapshot has been saved.

To capture startup too, choose **Profile with Factorio Lua** from the Profile menu. Recording starts at launch. Use **Stop Lua Profiling** before quitting Factorio or stopping the IDE session so the game can finish writing the snapshot.
{: .note}

## Read the recording

**Flame Graph** shows which call paths consumed the most recorded time. Select a wide frame, then switch to **Call Tree** for its callers and callees or **Method List** to compare functions. Use **Modules: All** to focus the views on one mod. Choose a Lua source location to navigate back to the code.

{% include figure.html
   file="flame-graph.webp" width="2020" height="588"
   alt="IntelliJ Profiler displaying a native Factorio Lua recording in Flame Graph, alongside the Call Tree and Method List tabs"
   caption="This saved Lua recording shows the `fmtk-probe` mod. Select a frame to inspect a call, or use **Modules** to narrow the view." %}

Choose **Tools → Factorio → Open Factorio Profile…** to revisit a saved `.cpuprofile`. The unified free IDE exposes the common Profiler UI used by FDE. On an IDE distribution without that component, FDE can still save and reveal the snapshot file.
