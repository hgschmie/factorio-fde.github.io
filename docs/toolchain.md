---
title: Using FDE’s patched tools
description: Settings, annotations and commands that matter when using FDE’s patched tools in place of their standard distributions.
---

[Analyzer settings and annotations](#analyzer) · [EmmyLua2 in IntelliJ](#emmylua2) · [FMTK commands and packaging](#fmtk)

## EmmyLua analyzer
{: #analyzer}

### Warn about unknown local variable types
{: #unknown-variable-type}

**Unreleased · EmmyLua2 0.30.0-240.** The `unknown-variable-type` warning is off by default. To turn it on for one mod, add the following setting to `.luarc.json` or `.emmyrc.json` next to `info.json`. If you already have a `diagnostics.enables` list, append the name and keep the other entries.

```json
{
  "diagnostics": {
    "enables": ["unknown-variable-type"]
  }
}
```

To try the warning in a single file, put this directive at the top.

```lua
---@diagnostic enable: unknown-variable-type
```

The analyzer checks local and loop variables in source order. Each variable gets at most one warning, at the first unsuppressed read where its type is exactly `unknown`. A read with a known type on one branch can still be followed by a warning on another branch. An assignment or a cast can establish a type before the first read.

The check skips function parameters, globals, names starting with `_`, write-only assignments, `any` and unions containing `unknown`. To skip one read, put `---@diagnostic disable-next-line: unknown-variable-type` above it. A later read can still trigger the warning. See [how an untyped loop variable can hide a bad argument](analysis.html#unknown-variables).

### `strict.tableIndex` - Treat a missing dictionary key as nil

By default, `strict.tableIndex` is **off**. To enable it, set `tableIndex` to `true` in the `strict` section of your mod’s `.luarc.json`, next to `info.json`.

```json
{
  "strict": {
    "tableIndex": true
  }
}
```

In Factorio’s data stage, e.g. `mods["nullius"]` contains a version string if the "Nullius" mod is enabled. With `strict.tableIndex` enabled, the lookup has type `string?`. Inside the guard, `version` narrows to `string`. With the setting disabled, the analyzer infers `string` at the lookup and flags the guard as unnecessary.

```lua
local version = mods["nullius"]
if version then
    log("Nullius version " .. version)
end
```

This setting applies to `table<K, V>` and anonymous index signatures such as `{[string]: string}`. A declared, required named field keeps its declared type. Iterating using `pairs` yields values from entries that exist. Assigning `nil` removes an entry. Arrays have a separate setting, `strict.arrayIndex`. [Configuration at the packaged revision](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4eed71eb16c88244358dbf2ba83cf70c81bb6821/docs/config/emmyrc_json_EN.md#strict).

### `diagnostics.disable.unused-self` - Suppress unused implicit self

A colon method such as `function Counter:reset()` has an implicit `self`. To keep unused-argument and unused-local diagnostics while allowing methods that never read their receiver, add the following to your mod configuration.

```json
{
  "diagnostics": {
    "disable": ["unused-self"]
  }
}
```

For one method, put `---@diagnostic disable-next-line: unused-self` immediately above its declaration. An explicit parameter named `self` in `function Counter.reset(self)` still uses the ordinary `unused` diagnostic. Disabling the parent `unused` suppresses both. [Diagnostic reference at the packaged revision](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4eed71eb16c88244358dbf2ba83cf70c81bb6821/docs/emmylua_doc/annotations_EN/diagnostic.md#unused-variables-and-implicit-self).

### Define properties whose getter and setter accept different types

When writing a library definition, declare a pair of fields with the same name. Here a setter accepts a name or an object. Reading the property returns the resolved object.

```lua
---@class ItemHandle
---@field name string

---@class Slot
---@field (read) item? ItemHandle
---@field (write) item? string|ItemHandle
```

Code using a `Slot` can assign `slot.item = "coal"`. A later read has type `ItemHandle?`.  [EmmyLua2 field syntax and examples](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4eed71eb16c88244358dbf2ba83cf70c81bb6821/docs/emmylua_doc/annotations_EN/field.md#different-read-and-write-types).

## EmmyLua2 in IntelliJ IDEA
{: #emmylua2}

We tested FDE 1.1.2 with LSP4IJ 0.31.0 and EmmyLua2 0.30.0-228. These are the minimum versions. FDE also checks that EmmyLua2 can route Lua files to the correct mod. If **Tools → Factorio → Check Factorio Toolchain** reports missing routing support, install the [matching companion ZIP](downloads.html#emmylua) and restart IntelliJ.

For FDE 1.2.0 we tested LSP4IJ 0.31.0 with EmmyLua2 0.30.0-240. The optional breakpoint filter requires build 234 or later. The [new analyzer](analysis.html#unknown-variables) is packaged with the companion. Updating FDE alone leaves the installed analyzer unchanged.

**Configure one mod at a time.** Import each mod as a Factorio module. The companion routes the file you open to that mod’s analyzer. Its working directory is the folder containing `info.json`. Saving a mod’s `.luarc.json` restarts that mod’s analyzer, so you can try `strict.tableIndex` in one mod while its siblings keep their own settings.

**Leave game-specific settings with FDE.** FDE supplies Lua 5.2, the game API definitions, module roots and `__mod-name__` imports. To add another mod as a dependency, use **Tools → Factorio → Configure Factorio Project… → Mod Modules → Edit Module Overrides…**. Put diagnostics, completion and hint preferences in the mod’s analyzer configuration.

For standalone Lua debugging on Linux, the companion includes EmmyLuaDebugger 1.9.2 for x86_64 and arm64. On arm64, stopping the listener before its first client connects can hang. FDE’s Factorio run configuration uses the game’s native debug adapter.

## Factorio Modding Tool Kit (FMTK)
{: #fmtk}

Run `node "$FDE_PLUGIN/fmtk/fmtk-cli.js" --version` from an extracted FDE installation to print `2.2.0-15` with FDE 1.1.2. The `version` subcommand increments a mod’s version.

FDE 1.2.0 bundles [FMTK 2.2.0-18](https://github.com/hgschmie/vscode-factoriomod-debug/commit/1d2a0834ea326ea92f6259eeaff07ecc67a09a78). The version check accepts 2.2.0-16 and later, including builds such as `2.2.0-18+local`. Use the bundled CLI for the nested geometry definitions.

### Game output and accepted input in 1.2.0
{: #game-geometry}

Use `BoundingBox.struct` for a box read from the game. Each corner is a `MapPosition.struct`, so `box.left_top.x` and `box.right_bottom.y` are numbers. `BoundingBox.read` is an alias. Use `BoundingBox.input` for a named table you construct with corners such as `{0, 0}`. Use `BoundingBox` when accepting either a named table or a pair of corners. Assigning a tuple to a local Lua variable does not convert it into a struct. After writing a tuple to a property, read the property again to get the normalized value. The analyzer can miss an invalid field access immediately after a write.

### Generate definitions for the patched analyzer

In IntelliJ, choose **Tools → Factorio → Regenerate Factorio API Definitions**. FDE invokes its bundled FMTK with `docs --target emmylua`. For a manual run, use the same CLI that ships in the FDE ZIP. In this shell example, set `FDE_PLUGIN` to the extracted `intellij-factorio` directory and `API_DOCS` to the directory containing the two JSON files from your Factorio installation.

```sh
node "$FDE_PLUGIN/fmtk/fmtk-cli.js" docs ./factorio-definitions \
  --target emmylua \
  --docs "$API_DOCS/runtime-api.json" \
  --protos "$API_DOCS/prototype-api.json"
```

`--target emmylua` emits the annotations for separate read and write types. For compatibility the CLI defaults to `--target luals` when the option is omitted. That choice controls the generated files. The standard FMTK CLI has no `--target` switch. FDE itself only supports the EmmyLua analyzer. When using local JSON, supply both `--docs` and `--protos` from the same game version.

### Control which IDE files go into your mod ZIP

**Build Mod ZIP** skips `**/*.iml`, `**/.idea/**` and `**/.emmyrc.json` in its default file scan. You can keep project metadata beside a mod without shipping it to players. If you intentionally distribute an editor configuration, add an explicit extra to the mod’s `info.json`. For example, this fragment includes the root `.emmyrc.json`.

```json
{
  "package": {
    "extra": [
      { "root": ".", "glob": ".emmyrc.json" }
    ]
  }
}
```

Merge the fragment with the mod’s existing metadata, then inspect the archive after building. Changes to locale and changelog files made outside the IDE are picked up by the bundled language service. [Packaging guide](guides/package.html).
