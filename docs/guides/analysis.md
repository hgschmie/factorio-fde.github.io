---
title: "Lua analyzer improvements"
description: "How FDE’s companion analyzer handles guards, API properties and Lua return values, with a complete list of the maintained patches."
---

The EmmyLua2 companion includes FDE’s build of the EmmyLua analyzer. It carries changes for Lua patterns found in real mods. FDE 1.0.0 ships companion build **0.30.0-223**. This release was checked against [upstream main on December 9, 2026](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76). [Packaged analyzer source](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4917ce6c760a609241131de0a498289f7f75d7ba) · [Upstream analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust).

For settings, annotation syntax and examples, see [Using FDE’s patched tools](toolchain.html#analyzer).

## What changes while editing a mod?

### Dictionary lookups and guards

With `strict.tableIndex` enabled, a dictionary read can return nil. Inside `if items[name] then`, the analyzer remembers that the entry exists across a read or a write to an unrelated field. A conflicting write can invalidate the guard. [UP-016](../patches.html#fix-UP-016), [UP-033](../patches.html#fix-UP-033), [UP-078](../patches.html#fix-UP-078).

### Factorio properties with different read and write types

A generated API definition can describe both the value the game returns and the forms it accepts on assignment. Reading `LuaBurner.currently_burning` uses the getter type, while assigning it checks the setter type. [UP-015](../patches.html#fix-UP-015).

### Multiple return values

In `string.sub(text, string.find(text, pattern))`, the last expression can supply more than one argument. The analyzer checks the start and end positions in their own slots. A genuinely missing match can still produce a warning about the start position. [UP-160](../patches.html#fix-UP-160).

### Metatables and navigation

When a mod exposes methods through `__index`, Go to Declaration can follow the lookup to the backing definition. Hover can show the method’s documentation. [UP-010](../patches.html#fix-UP-010)–[UP-013](../patches.html#fix-UP-013).

### Tagged tables and callbacks

For overloaded calls that accept records, the analyzer tries signatures matching a tag field first. It also infers callback parameters from annotated tables and arrays. [UP-151](../patches.html#fix-UP-151), [UP-153](../patches.html#fix-UP-153), [UP-088](../patches.html#fix-UP-088).

### Hover, completion and diagnostics

Hover can use a receiver’s type after a guard. Completion continues past an unrelated member candidate, and a file edit can interrupt an outdated diagnostics pass. [UP-080](../patches.html#fix-UP-080), [UP-099](../patches.html#fix-UP-099), [UP-116](../patches.html#fix-UP-116).

## All active analyzer changes
{: #all-patches}

These are the changes the build tooling still tracks as local or proposed upstream. The [patch dashboard](../patches.html) also records contributions already merged, absorbed or retired, plus changes to EmmyLua2, LSP4IJ and FMTK.

{% include analyzer-list.html %}
