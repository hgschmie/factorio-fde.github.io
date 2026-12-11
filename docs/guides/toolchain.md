---
title: Using FDE’s patched tools
description: Settings, annotations and commands that matter when using FDE’s patched tools in place of their standard distributions.
---

These examples apply to **FDE 1.0.0** and **EmmyLua2 0.30.0-223**. Install the [matching release downloads](downloads.html). The comparison uses the [upstream analyzer 0.25.1](https://github.com/EmmyLuaLs/emmylua-analyzer-rust/releases/tag/0.25.1), [Marketplace EmmyLua2 0.25.1.124-IDEA262](https://plugins.jetbrains.com/plugin/25076-emmylua2/versions/stable/1224852) and [npm FMTK 2.1.9](https://github.com/justarandomgeek/vscode-factoriomod-debug/releases/tag/2.1.9). The [patch dashboard](../patches.html) tracks later upstream changes.

[Analyzer settings and annotations](#analyzer) · [EmmyLua2 in IntelliJ](#emmylua2) · [FMTK commands and packaging](#fmtk)

## EmmyLua analyzer
{: #analyzer}

### Treat a missing dictionary key as nil

In the FDE analyzer, `strict.tableIndex` is **off by default**. Enable it when a dictionary can be missing keys. Save this as `.emmyrc.json` next to the mod’s `info.json`. If the mod already has a `.luarc.json`, add the same setting there.

```json
{
  "strict": {
    "tableIndex": true
  }
}
```

For example, in the data stage Factorio’s `mods` table maps enabled mod names to version strings. With the setting enabled, the lookup below has type `string | nil`. Inside the guard, `version` has type `string`. With the setting disabled the analyzer infers `string` at the lookup and can flag that guard as unnecessary.

```lua
local version = mods["nullius"]
if version then
    log("Nullius version " .. version)
end
```

In the Marketplace comparison build the lookup stays `string` even with this setting enabled. FDE companion build 223 accepts `tableIndex`, although its bundled JSON schema omits the key. You can type it directly.

This setting applies to `table<K, V>` and anonymous index signatures such as `{[string]: string}`. A declared, required named field keeps its declared type. Iterating using `pairs` yields values from entries that exist. Assigning `nil` removes an entry. Arrays have a separate setting, `strict.arrayIndex`. [Configuration at the packaged revision](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4917ce6c760a609241131de0a498289f7f75d7ba/docs/config/emmyrc_json_EN.md#strict).

### Suppress unused implicit self

A colon method such as `function Counter:reset()` has an implicit `self`. To keep unused-argument and unused-local diagnostics while allowing methods that never read their receiver, add the following to your mod configuration.

```json
{
  "diagnostics": {
    "disable": ["unused-self"]
  }
}
```

For one method, put `---@diagnostic disable-next-line: unused-self` immediately above its declaration. An explicit parameter named `self` in `function Counter.reset(self)` still uses the ordinary `unused` diagnostic. Disabling the parent `unused` suppresses both. [Diagnostic reference at the packaged revision](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4917ce6c760a609241131de0a498289f7f75d7ba/docs/emmylua_doc/annotations_EN/diagnostic.md#unused-variables-and-implicit-self).

### Describe a property whose getter and setter accept different types

When writing a library definition, declare a pair of fields with the same name. Here a setter accepts a name or an object. Reading the property returns the resolved object.

```lua
---@class ItemHandle
---@field name string

---@class Slot
---@field (read) item? ItemHandle
---@field (write) item? string|ItemHandle
```

Code using a `Slot` can assign `slot.item = "coal"`. A later read has type `ItemHandle | nil`. The FMTK generator supplies these annotations for applicable game API properties. [Field syntax and examples](https://github.com/hgschmie/emmylua-analyzer-rust/blob/4917ce6c760a609241131de0a498289f7f75d7ba/docs/emmylua_doc/annotations_EN/field.md#different-read-and-write-types).

## EmmyLua2 in IntelliJ IDEA
{: #emmylua2}

**Configure one mod at a time.** Import each mod as a Factorio module. The companion routes the file you open to that mod’s analyzer. Its working directory is the folder containing `info.json`. A `.emmyrc.json` in one mod affects that mod. Sibling mods have their own settings. Saving the file restarts the affected analyzer, so you can try the dictionary option above in one mod first.

**Leave game-specific settings with FDE.** FDE supplies Lua 5.2, the game API definitions, module roots and `__mod-name__` imports. To add another mod as a dependency, use **Tools → Factorio → Configure Factorio Project… → Mod Modules → Edit Module Overrides…**. Put diagnostics, completion and hint preferences in the mod’s analyzer configuration. [Two-mod workshop](workspace.html#example) · [Per-mod configuration in FDE 1.0.0](https://github.com/hgschmie/intellij-factorio/blob/v1.0.0/docs/PER_MOD_SERVERS.md).

**For ordinary Lua projects**, search IntelliJ Settings for **EmmyLua Settings → Default Lua version**. This sets the fallback for files outside an integration-managed runtime. Attached Factorio mods keep Lua 5.2. The Marketplace comparison build already includes per-file routing and the default runtime control. The release companion also handles nested Factorio roots that could otherwise be scanned by the parent server. [Companion settings at the packaged revision](https://github.com/hgschmie/Intellij-EmmyLua2/blob/0a9fcce9867a2c2d1c91baed1b54d701314f7fc1/src/main/java/com/cppcxy/ide/setting/EmmyLuaSettingsPanel.java) · [Upstream status of nested-root handling](https://github.com/EmmyLua/Intellij-EmmyLua2/pull/67).

**Lua indentation** is available under **Settings → Editor → Code Style → Lua → Tabs and Indents**. This companion includes the code-style provider contributed upstream. [Lua code-style settings in the packaged source](https://github.com/hgschmie/Intellij-EmmyLua2/blob/0a9fcce9867a2c2d1c91baed1b54d701314f7fc1/src/main/java/com/tang/intellij/lua/codeStyle/LuaCodeStyleSettingsProvider.java).

## Factorio Modding Tool Kit (FMTK)
{: #fmtk}

### Generate definitions for the patched analyzer

In IntelliJ, choose **Tools → Factorio → Regenerate Factorio API Definitions**. FDE invokes its bundled FMTK with `docs --target emmylua`. For a manual run, use the same CLI that ships in the FDE ZIP. In this shell example, set `FDE_PLUGIN` to the extracted `intellij-factorio` directory and `API_DOCS` to the directory containing the two JSON files from your Factorio installation.

```sh
node "$FDE_PLUGIN/fmtk/fmtk-cli.js" docs ./factorio-definitions \
  --target emmylua \
  --docs "$API_DOCS/runtime-api.json" \
  --protos "$API_DOCS/prototype-api.json"
```

`--target emmylua` emits the annotations for separate read and write types. For compatibility the CLI defaults to `--target luals` when the option is omitted. That choice controls the generated files. The standard FMTK 2.1.9 CLI has no `--target` switch. FDE itself uses the EmmyLua analyzer. When using local JSON, supply both `--docs` and `--protos` from the same game version. [Bundled CLI options](https://github.com/hgschmie/vscode-factoriomod-debug/blob/73d44dcd4d0d128a51947393c71c55c632806722/src/cli/docs.ts).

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

Merge the fragment with the mod’s existing metadata, then inspect the archive after building. Changes to locale and changelog files made outside the IDE are picked up by the bundled language service. [Packaging guide](package.html) · [Archive rules in the bundled FMTK](https://github.com/hgschmie/vscode-factoriomod-debug/blob/73d44dcd4d0d128a51947393c71c55c632806722/src/cli/tasks.ts).
