---
title: Factorio Development Tips
description: Give IntelliJ type information for calls between mods and for the data your mod keeps in a save.
---

[Typing remote APIs](#remote-apis) · [Typing storage](#storage)

Create `types.lua` next to your mod’s `info.json` and put `---@meta` on the first line. If you use both examples, you only need that line once. FDE indexes the file along with the rest of your mod. **Never `require` this file.** The annotation tells the editor what the file is for, but it won’t stop Factorio from executing the Lua inside it.

## Typing remote APIs
{: #remote-apis}

What does `remote.call("PickerDollies", "dolly_moved_entity_id")` return? Factorio knows which function to call at runtime. To give IntelliJ the same information, add the interface name and its function signatures to `LuaRemote.InterfaceMap` in the **calling mod**.

### Match the name the provider registers

Look at the provider’s [`remote.add_interface` call](https://github.com/hgschmie/factorio-even-pickier-dollies/blob/09fc4b0656551417bbfea17b1528168b9bde4ea7/control.lua#L396). Even Pickier Dollies passes [`"PickerDollies"`](https://github.com/hgschmie/factorio-even-pickier-dollies/blob/09fc4b0656551417bbfea17b1528168b9bde4ea7/scripts/constants.lua#L20) as the first argument. Use that exact spelling, even though the mod is called `even-pickier-dollies`. You only need to describe the functions you call.

Here is a shortened version of [Miniloader Redux’s declarations](https://github.com/hgschmie/factorio-miniloader-redux/blob/07e85717e6326423784a92457202f6beabd8af50/types.lua#L104-L113), with a second interface from the [Logistic Train Network (LTN) demo](https://github.com/hgschmie/factorio-LogisticTrainNetwork/blob/b68d00649c5ea029a3da19db051549a8e0a993a1/Interface_Demo/control.lua#L36-L41).

```lua
---@meta

---@class (partial) LuaRemote.InterfaceMap
---@field PickerDollies epd.RemoteInterface
---@field logistic-train-network ltn.RemoteInterface

---@class epd.RemoteInterface
---@field dolly_moved_entity_id fun(): defines.events
---@field get_oblong_names fun(): table<string, number>
---@field add_oblong_name fun(name: string, distance: number?): boolean

---@class ltn.RemoteInterface
---@field on_stops_updated fun(): defines.events
```

`(partial)` extends the map in FDE’s generated Factorio definitions. Each field on the map names an interface. Each field on an interface describes one function, with just the arguments **after** the two names in `remote.call`. For example, [`add_oblong_name`](https://github.com/hgschmie/factorio-even-pickier-dollies/blob/09fc4b0656551417bbfea17b1528168b9bde4ea7/scripts/remote-interface.lua#L21-L31) takes an entity name and an optional distance and returns a boolean.

### Call an optional mod

The player might have disabled the other mod or installed a version without the function. [Miniloader checks for both the interface and the function](https://github.com/hgschmie/factorio-miniloader-redux/blob/07e85717e6326423784a92457202f6beabd8af50/lib/other-mods/picker-dollies.lua#L22-L31) before subscribing. Here is the same pattern in a standalone `control.lua`.

```lua
local function subscribe()
    local api = remote.interfaces["PickerDollies"]
    if not (api and api.dolly_moved_entity_id) then return end

    local moved = remote.call("PickerDollies", "dolly_moved_entity_id")
    script.on_event(moved, function(event)
        log("Entity moved at tick " .. event.tick)
    end)
end

script.on_init(subscribe)
script.on_load(subscribe)
```

Hover over `moved`. IntelliJ should show `defines.events`, the ID used to subscribe. The event payload arrives separately in the handler. [`remote.interfaces`](https://lua-api.factorio.com/latest/classes/LuaRemote.html#interfaces) lists available functions as `true` values, so use `remote.call` to invoke them.

Use literal names when you can. With the declarations above, `remote.call("logistic-train-network", "on_stops_updated")` also returns `defines.events`, while `remote.call("PickerDollies", "get_oblong_names")` returns `table<string, number>`. If either name is only known as `string`, the analyzer can lose the specific return type.

## Typing storage
{: #storage}

Factorio saves a separate [`storage` table](https://lua-api.factorio.com/latest/auxiliary/storage.html) for each mod. You can describe the whole table once or let each module describe the part it owns.

### Describe the whole table

[LTN](https://github.com/hgschmie/factorio-LogisticTrainNetwork/blob/b68d00649c5ea029a3da19db051549a8e0a993a1/types.lua#L7-L24) defines a class and assigns its type to the global `storage`. Here is a small example using the entity offsets from [Even Pickier Dollies](https://github.com/hgschmie/factorio-even-pickier-dollies/blob/09fc4b0656551417bbfea17b1528168b9bde4ea7/types.lua#L38-L42) and an optional timestamp.

```lua
---@meta

---@class demo.Storage
---@field oblong_names table<string, number>
---@field last_move_tick uint64?

---@type demo.Storage
storage = {}
```

**Keep `storage = {}` in `types.lua` only.** It gives the editor a declaration for the global. In `control.lua`, initialize fields on the table Factorio provides. If you already have an `on_init` handler, add the initialization to that handler.

```lua
script.on_init(function()
    storage.oblong_names = { pump = 0.5 }
end)
```

Inside an event handler, `storage.last_move_tick` can be `nil` until the first move. The table `storage.oblong_names` always exists after initialization, but an individual name can be absent. With [`strict.tableIndex` enabled](toolchain.html#stricttableindex---treat-a-missing-dictionary-key-as-nil), IntelliJ shows `storage.oblong_names[name]` as `number?`. Use a default such as `storage.oblong_names[name] or 0` when a missing entry means no offset.

### Describe one part of storage

[Miniloader’s controller](https://github.com/hgschmie/factorio-miniloader-redux/blob/07e85717e6326423784a92457202f6beabd8af50/scripts/controller.lua#L74-L84) owns `storage.ml_data`. It [defines a class](https://github.com/hgschmie/factorio-miniloader-redux/blob/07e85717e6326423784a92457202f6beabd8af50/types.lua#L59-L62) for that field and puts `---@type` directly above the assignment. This works well when a framework or another module manages other fields.

```lua
-- types.lua, below the existing @meta line
---@class miniloader.Storage
---@field count integer
---@field by_main table<integer, miniloader.Data>
---@field open_guis table<integer, miniloader.Data>

---@class miniloader.Data
---@field main LuaEntity
---@field loader LuaEntity
```

```lua
-- Inside the controller's initialization function
---@type miniloader.Storage
storage.ml_data = storage.ml_data or {
    count = 0,
    by_main = {},
    open_guis = {},
}
```

The `or` keeps existing records when initialization runs again. It won’t add a new field to an existing record.

### Account for older saves

Adding a field to `types.lua` doesn’t update a save. Use a migration or `on_configuration_changed` to fill in missing data. When a field is required in the current version but might be absent in an old save, [Even Pickier Dollies makes it optional just in the migration](https://github.com/hgschmie/factorio-even-pickier-dollies/blob/09fc4b0656551417bbfea17b1528168b9bde4ea7/migrations/3.1.1_biter_blacklist.lua#L5-L8). Apply the same pattern to the offsets table.

```lua
---@cast storage.oblong_names +?
storage.oblong_names = storage.oblong_names or { pump = 0.5 }
```

The cast lets the analyzer consider `nil` here. The assignment supplies the missing table.

Factorio restores saved data after running the top level of `control.lua`. Read it inside a handler. You can rebuild local references in [`on_load`](https://lua-api.factorio.com/latest/classes/LuaBootstrap.html#on_load), but you can’t write to `storage` there.
