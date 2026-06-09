---
title: PresetStingExt4b
kind: module
group: modules
source: lib/modules/PresetStingExt4b.py
classes: [PresetStingExt]
status: stub
tags: []
---

# PresetStingExt4b

> [!summary]
> Extension classes enhance TouchDesigner components with python. An

```text
Extension classes enhance TouchDesigner components with python. An
extension is accessed via ext.ExtensionClassName from any operator
within the extended component. If the extension is promoted via its
Promote Extension parameter, all its attributes with capitalized names
can be accessed externally, e.g. op('yourComp').PromotedFunction().

Help: search "Extensions" in wiki
```

## Classes

### `PresetStingExt`

presetStingExt description

**Properties**

- `@PresetHeader` — _TODO_
- `@UpdateItems` — _TODO_
- `@PageBlackList` — ignore list for common pages that never get presets
- `@Name` — return the name of the ownerComp
- `@FxList` — _TODO_
- `@PresetList` — _TODO_
- `@PresetNames` — _TODO_
- `@Operators` — return the list of included operators
- `@selectedPreset` — _TODO_
- `@NumPresets` — _TODO_
- `@recentPreset` — _TODO_
- `@PageScope` — _TODO_
- `@ParBlackList` — _TODO_
- `@ParScope` — _TODO_
- `@MenuTable` — _TODO_

**Public methods**

- `selectedPreset(v)` — _TODO_
- `NumPresets(v)` — _TODO_
- `recentPreset(v)` — _TODO_
- `CreatePresetTable(name)` — _TODO_
- `CreateDefaultPreset()` — _TODO_
- `AddParameters(preset, pars)` — _TODO_
- `WritePreset(preset, default)` — Write a new preset tableDAT from supplied criterion.
- `Overwriteselectedpreset(preset)` — _TODO_
- `Updatemenu()` — _TODO_
- `Updateselectedpreset(preset)` — _TODO_
- `Removemissing(table)` — _TODO_
- `ParSet(pars, val, tween, type, time, curve, delay, mode, expr)` — _TODO_
- `Jump(preset, pageScope, parScope)` — Jump methods are mostly deprecated, but are a fallback for missing TWEENER
- `Tween(index, pageScope, parScope, time, type, curve, delay)` — TWEENER methods for interpolating to preset target values
- `SetPresetPars(preset, val, tween, type, time, curve, delay, mode, expr)` — _TODO_
- `Nextpreset()` — _TODO_
- `Prevpreset()` — _TODO_
- `UpdateNumPresets()` — _TODO_
- `Menureconcile()` — onDelete method to update menuTable, called to remove missing presets from menu
- `Addpreset(name)` — _TODO_
- `Createdefaultpreset()` — _TODO_
- `Editselectedpreset(preset)` — _TODO_
- `Duplicateselectedpreset(preset)` — _TODO_
- `Deleteselectedpreset(preset)` — _TODO_
- `Deleteallpresets()` — _TODO_
- `deletePresets(v)` — _TODO_
- `DeletePresets(v)` — _TODO_
- `deleteDialog(info)` — _TODO_
- `Renameselectedpreset()` — _TODO_
- `Exportpreset(preset)` — _TODO_
- `Exportallpresets(folder)` — _TODO_
- `Importpreset(fileName)` — _TODO_
- `Importpresetfolder(folder)` — _TODO_
- `ImportCallbacks(info)` — _TODO_
- `Importdialog(info)` — _TODO_
- `Appendparameter(par, preset)` — _TODO_
- `Appendpreset(preset)` — _TODO_
- `Test()` — _TODO_
- `onParValueChange(par, val, prev)` — panelexec_passThru value change callbacks to condense logic to ext
- `onParPulse(par, val)` — panelexec_passThru pulse callbacks to condense logic to ext

## Used by

- _TODO: which component(s) mount this as an extension._

## Dependencies

- _TODO: imports (TDFunctions, HIVEFunctions, etc.) and op references._

## Related

- [[HIVEindex]]

---
*Scaffolded 2026-06-09. API auto-extracted from source; prose is stub.*
