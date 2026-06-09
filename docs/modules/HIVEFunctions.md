---
title: HIVEFunctions
kind: module
group: modules
source: lib/modules/HIVEFunctions.py
classes: []
status: stub
tags: []
---

# HIVEFunctions

> [!summary]
> This is my attempt at a TDFunctions style global module. It can be called

```text
This is my attempt at a TDFunctions style global module. It can be called
via op.MOD.mod.HF, or if it lives in local/modules, simply mod.HF 
and is meant to house generic functions I find myself coming back to again and again
```

## Module functions

- `NumberTypes()` — _TODO_
- `ParSet(Op, Print, Debug, **kwargs)` — Generic kwargs setter for an arbitrary number of parameters.
- `ParGet(Op, *args)` — ParGet uses kwargs as a generic par getter returning a list of ordered dict items.
- `Open(Op, Print, Debug, **kwargs)` — Opens the target Op's viewer, calling ParSet to arbitrarily set target Op's parameters
- `OpenParameters(Op)` — use PARPOPUP component to open a floating viewer if you've got it
- `DestroyPages(comp, pages)` — Destroy customPar pages based on stringName. if no list of pages is specified, all customPages will be destroyed
- `SetParMode(targetOp, pageScope, parScope, mode)` — Change the par mode for a list of pages and or parameters
- `CopyPars(fromOp, toOp, pageScope, parScope, builtin, default, expression, reference, bind, dataRef, bindRef, dataBind, bindParent, expr2const, readOnly)` — Copy customPars from one COMP to another, or a list of other ops. a list of pages and or parameters
- `COMPSting(fromOp, toOp, pageScope, parScope, bind, dataRef)` — _TODO_
- `AppendExtensions(fromOp, toOp)` — Method for copying the extension references from one COMP to another. kind of hacky, I had some edge cases that wanted this
- `Customize(comp)` — open CustomPar dialog editor for argued operator. if the OP is not a COMP, it will instead customize the parent
- `SetDefaultFromValue(comp, pageScope, parScope)` — set the specified operator's parameters' or pages of parameters' defaults
- `OpenNetwork(comp, showParameters, inside, floating)` — helper method to open a floating or inherited network at the supplied comp position
- `Explorer(path)` — _TODO_
- `DocstringsToHelp(targetOp)` — hacky method for writing extension docstrings to customPar alt.rollover help attribute for par passthrough customPars
- `CollapseSting(targetComp)` — sting target Op with a Header per customPage named expand for UberGUI
- `Test(string)` — _TODO_
- `Timestamp(format)` — _TODO_
- `AddAboutPage(COMP, drmbt)` — _TODO_
- `AboutSting(path)` — _TODO_
- `ReadmeSting(COMPpath)` — _TODO_
- `LogdebugSting(COMPpath)` — add Logdebug parameter to debug page of supplied path
- `Vscript(string, fromOP)` — _TODO_
- `Lag(caller_id, input_value, lag_up, lag_down)` — _TODO_
- `Filter(caller_id, input_value, time)` — oneline expression that replicates functionality of Filter chop

## Used by

- _TODO: which component(s) mount this as an extension._

## Dependencies

- _TODO: imports (TDFunctions, HIVEFunctions, etc.) and op references._

## Related

- [[HIVEindex]]

---
*Scaffolded 2026-06-09. API auto-extracted from source; prose is stub.*
