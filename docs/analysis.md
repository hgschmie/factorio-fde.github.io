---
title: "Lua analyzer improvements"
description: "How FDE’s companion analyzer handles guards, API properties and Lua return values, with a complete list of the maintained patches."
---

The changes below apply to the analyzer packaged for macOS, Linux and Windows on x86_64 and arm64. Its [source revision](https://github.com/hgschmie/emmylua-analyzer-rust/commit/4eed71eb16c88244358dbf2ba83cf70c81bb6821) includes the maintained patches on [upstream main](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/a8bea03d94cc6c0f8cad9105f92aa68e229e6c76).

For settings, annotation syntax and examples, see [Using FDE’s patched tools](toolchain.html#analyzer).

## Coming in FDE 1.2.0

EmmyLua2 0.30.0-240 packages [analyzer 662c4ddb7](https://github.com/hgschmie/emmylua-analyzer-rust/commit/662c4ddb76d5efa52ee08fad019b58bbf81dc1e5) on [upstream main `c6a64b6da`](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/commit/c6a64b6da8463cae44065fcdd8b74c37c9feb20e).

### Finding unknown types in local variables
{: #unknown-variables}

The optional [unknown-variable-type](toolchain.html#unknown-variable-type) warning helps find missing type information that can hide a bad argument. Consider a function that takes a list of names.

```lua
---@param name string
local function show_name(name)
    print(name)
end

local function show_children(children)
    for _, child in ipairs(children) do
        show_name(child)
    end
end
```

Without a type for `children`, the analyzer can accept `child` as a string because its type is `unknown`. With the warning enabled, it flags `child` at the call. If the list contains records, describe the array and pass the string field.

```lua
---@param children { name: string }[]
local function show_children(children)
    for _, child in ipairs(children) do
        show_name(child.name)
    end
end
```

The annotation alone makes `show_name(child)` report a parameter mismatch. Passing `child.name` fixes that mismatch. [UP-166](patches.html#fix-UP-166).

### Loop counters and tagged tables
{: #counters-and-tags}

Integer counters updated in a loop keep their type when a callback returns them in an array. When a tag selects a specific table shape, the analyzer highlights the incompatible field. For example, if a checkbox expects a string for its font, `{ type = "checkbox", font = false }` highlights `false`. [UP-061](patches.html#fix-UP-061), [UP-165](patches.html#fix-UP-165).

### Values in loops and copied methods

A loop over `pairs(constants.distances)` can infer numeric distances even when another file defines the table. A guarded iterator, a copied method or a Boolean expression can also retain its result type. Better inference can expose a real argument or return type error that `unknown` used to hide. An unused `_` can discard a result. Loop-local names go out of scope when the loop ends.

With strict indexing, a write to a separate, freshly constructed output table does not invalidate a bounded input read.

```lua
---@type { by_id: table<integer, boolean> }
local output = { by_id = {} }
for i = 1, #items do
    output.by_id[items[i].unit_number] = true
end
```

If `output.by_id` aliases the input, removing an entry can change a later read. The analyzer also checks whether a cleanup write occurs before or after the guarded read. Numeric accumulators keep their type through loop updates and calls such as `math.max`, including when building localized strings.

### API values that can change

```lua
local before = entity.bounding_box
entity.direction = direction
local after = entity.bounding_box
local shift = after.left_top.x - before.left_top.x
```

Changing direction can change the box. The analyzer no longer suggests reusing `before` for the second read. FMTK describes a game-returned box as `BoundingBox.struct` with named coordinates. A named input table can use `BoundingBox.input`, while `BoundingBox` also accepts a pair of corners. See [input and output types](toolchain.html#game-geometry).

An explicit cast that makes a field optional now survives a later field access. This matters in migrations where an older save can lack a field required by the current storage type.

### Numeric keys, enums and partial updates

- A class with `---@field [integer] Item` supplies the item type for `items[i]`. Resetting an annotated dictionary with `items = {}` keeps the declared key and value types.
- A computed integer passed to a numeric enum parameter can still give the call a known return type. An optional field such as `direction? defines.direction` keeps its enum constraint. Invalid literals still produce a diagnostic.
- When a nested prototype update uses `meld`, the analyzer checks supplied values and lets the original table supply omitted fields. An intersection type can also use the operators declared by its components.

## What changes while editing a mod?

### Dictionary lookups and guards

With `strict.tableIndex` enabled, a dictionary read can return nil. Inside `if items[name] then`, the analyzer remembers that the entry exists across a read or a write to an unrelated field. A conflicting write can invalidate the guard. [UP-016](patches.html#fix-UP-016), [UP-033](patches.html#fix-UP-033), [UP-078](patches.html#fix-UP-078).

### Factorio properties with different read and write types

A generated API definition can describe both the value the game returns and the forms it accepts on assignment. Reading `LuaBurner.currently_burning` uses the getter type, while assigning it checks the setter type. [UP-015](patches.html#fix-UP-015).

### Multiple return values

In `string.sub(text, string.find(text, pattern))`, the last expression can supply more than one argument. The analyzer checks the start and end positions in their own slots. A genuinely missing match can still produce a warning about the start position. [UP-160](patches.html#fix-UP-160).

### Metatables and navigation

When a mod exposes methods through `__index`, Go to Declaration can follow the lookup to the backing definition. Hover can show the method’s documentation. [UP-010](patches.html#fix-UP-010)–[UP-013](patches.html#fix-UP-013).

### Tagged tables and callbacks

For overloaded calls that accept records, the analyzer tries signatures matching a tag field first. It also infers callback parameters from annotated tables and arrays. [UP-151](patches.html#fix-UP-151), [UP-153](patches.html#fix-UP-153), [UP-088](patches.html#fix-UP-088).

### Hover, completion and diagnostics

Hover can use a receiver’s type after a guard. Completion continues past an unrelated member candidate, and a file edit can interrupt an outdated diagnostics pass. [UP-080](patches.html#fix-UP-080), [UP-099](patches.html#fix-UP-099), [UP-116](patches.html#fix-UP-116).

## All active analyzer changes
{: #all-patches}

These are the changes the build tooling still tracks as local or proposed upstream. The [patch dashboard](patches.html) also records contributions already merged, absorbed or retired, plus changes to EmmyLua2, LSP4IJ and FMTK.

{% include analyzer-list.html %}
