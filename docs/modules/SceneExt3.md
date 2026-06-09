---
title: SceneExt3
kind: module
group: modules
source: lib/modules/SceneExt3.py
classes: [SceneExt]
status: stub
tags: []
---

# SceneExt3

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

### `SceneExt`

SceneExt description

**Properties**

- `@Active` — _TODO_
- `@DataTable` — _TODO_

**Public methods**

- `Active(val)` — _TODO_
- `Init(info)` — _TODO_
- `Start(info)` — _TODO_
- `Exit(info)` — _TODO_
- `Done(info)` — _TODO_
- `Play()` — _TODO_
- `Editcallbacks()` — _TODO_
- `Initdatatable()` — _TODO_
- `File(par, val, prev)` — _TODO_
- `Collapsesting()` — sting target Op with a Header per customPage named expand for UberGUI
- `Fxsting()` — _TODO_
- `Presetsting()` — _TODO_
- `Iconsting()` — _TODO_
- `Moviesting()` — _TODO_
- `onParValueChange(par, val, prev)` — panelexec_passThru value change callbacks to condense logic to ext
- `onParPulse(par, val)` — panelexec_passThru pulse callbacks to condense logic to ext
- `Test(str)` — _TODO_

## Used by

- _TODO: which component(s) mount this as an extension._

## Dependencies

- _TODO: imports (TDFunctions, HIVEFunctions, etc.) and op references._

## Related

- [[HIVEindex]]

---
*Scaffolded 2026-06-09. API auto-extracted from source; prose is stub.*
