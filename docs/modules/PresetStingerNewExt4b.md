---
title: PresetStingerNewExt4b
kind: module
group: modules
source: lib/modules/PresetStingerNewExt4b.py
classes: [PresetStinger]
status: stub
tags: []
---

# PresetStingerNewExt4b

> [!summary]
> PresetStinger is a component that allows you to create and manage presets for your TouchDesigner projects.

```text
PresetStinger is a component that allows you to create and manage presets for your TouchDesigner projects.
It injects a PresetSting into the target operator and manages the presets for all operators in the project that have a PresetSting extension.
```

## Classes

### `PresetStinger`

PresetStingExt description

**Properties**

- `@PresetSting` — _TODO_
- `@PresetsTable` — _TODO_
- `@PresetsTemp` — _TODO_

**Public methods**

- `Openpreseteditor(owner, preset)` — _TODO_
- `Refreshpresetstable()` — _TODO_
- `Sting(path)` — _TODO_
- `Exportresolumefx(fromOp)` — _TODO_
- `Stingffgl(target, exportFolder, normParDict)` — _TODO_
- `NormalizePresets(fromOp, newOp, normParDict, exportFolder)` — Update each preset DAT in newOp.PresetList to match the new normalized parameter ranges.
- `Unsting(target)` — _TODO_
- `UpdatePresetSting(targetOp)` — _TODO_
- `ReplacePresets(targetOp)` — _TODO_
- `removeDependencies(target)` — _TODO_
- `removePresetsPage(target)` — _TODO_
- `removeExtensions(target)` — _TODO_
- `removeTags(target)` — _TODO_
- `removePresetSting(target)` — _TODO_
- `Addpreset()` — Main way to add a new preset to a component through the UI
- `Jump()` — _TODO_
- `Tween()` — _TODO_
- `Exportallpresetops(folder)` — _TODO_
- `Exportselectedpresetops(folder)` — _TODO_
- `onParValueChange(par, prev)` — panelexec_passThru value change callbacks to condense logic to ext
- `onParPulse(par)` — panelexec_passThru pulse callbacks to condense logic to ext

## Used by

- _TODO: which component(s) mount this as an extension._

## Dependencies

- _TODO: imports (TDFunctions, HIVEFunctions, etc.) and op references._

## Related

- [[HIVEindex]]

---
*Scaffolded 2026-06-09. API auto-extracted from source; prose is stub.*
