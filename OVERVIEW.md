# FDE Overview

## Limitations

* FDE currently runs on exactly one architecture (macOS  27, arm 64). I am pretty sure that porting to Linux is trivial and Windows does not need much work but the point is that I don't need it. If you need it, put in the effort to port it (or spend some tokens to get an AI to do it). I will look at patches and may incorporate them back
* FDE currently only supports Factorio 2.1. I will not support any older factorio versions (there is no point as upgrading is free. If you insist on still developing for Factorio 2.0 or earlier, FMTK is a fine option)
* FDE needs a patched version of the Intellij-EmmyLua2 plugin and only supports the EmmyLuaLS analyzer. No support for LuaLS will be added.

## Features

*Core FDE*

- Use native IntelliJ as much as possible
- Manage factorio mods as modules within a single, large project.
- Run and Debug using the DAP interface. Support profiling.
- Support the mod lifecycle similar to FMTK

*FDE specific IntelliJ-EmmyLua2 changes*

- manage lua mods as IntelliJ modules (merged upstream but as of 0.25.1 not yet published)
- runtime changes are applied to the right LSP server (merged upstream but as of 0.25.1 not yet published)

*FDE specfic Luals-analyzer changes*

- Dictionary lookups and nil guards with `strict.tableIndex`
- Separate read and write types for API properties
- More accurate function returns and nested calls
- Better checking of table-shaped API calls
- Stronger typing for collections, iterators and callbacks
- Metatable-aware navigation, hover and completion
- Diagnostics that keep up with edits
- Protection against cyclic generic inheritance

The analyzer has more than a hundred patches. I am planning to slowly feed them back upstream but work there is intermittent and it is not clear when they are ready to take bug fixes/improvements. Right now, they are still stabilizing.

There is a dashboard linked from the site that shows the state of the various patches and their upstream acceptance. I hope to reduce this to "no open patches" one day.

*FDE specific FMTK changes*

- allow read/write type separation for API functions
- preserve remote call return types
- handle numeric enums correctly
- fix some of the Factorio specific type quirks (e.g. for LocalisedString)
- improve handling of external edits for locale and changelog files
