---
title: HIVE Docs — How this works
kind: meta
status: draft
updated: 2026-06-09
---

# HIVE Documentation System

A self-documenting wiki for the HIVE project. Start at [[HIVEindex]].

This folder is the single source of documentation truth. It is designed to serve
four outputs from **one** set of Markdown files:

1. **Obsidian vault** — open `docs/` as a vault; `[[wiki-links]]` and callouts work natively.
2. **GitHub wiki** — the same `.md` files publish as wiki pages (flat namespace).
3. **Sphinx site** — extension/module pages map to Python autodoc targets.
4. **`par.help` tooltips** — the *Parameters* table on each component page is the
   staging ground for the help text pushed onto each parameter in TD.

> [!important] Nothing here modifies the `.toe`
> These are documentation files only. Pushing tooltips into live `par.help` is a
> separate, opt-in step (see [Parameter help pipeline](#parameter-help-pipeline)).

---

## Folder layout

The docs tree **mirrors the on-disk `lib/` structure** (the git-tracked source of
truth), so a doc page sits parallel to the file it documents.

```
docs/
├── HIVEindex.md            ← master index (start here)
├── README.md               ← this file
├── _tooling/
│   └── generate_stubs.py   ← (re)generates stubs from lib/
├── components/             ← mirrors lib/components/*.tox
├── fx/                     ← mirrors lib/fx/*.tox
├── scenes/                 ← mirrors lib/scenes/*.tox
├── modules/                ← mirrors lib/modules/*.py  (extensions + HIVEFunctions)
└── mappings/               ← mirrors lib/mappings/*     (TSV table DATs)
```

A **documentable entity** is anything reusable enough to stand on its own:
- a component `.tox` (every one gets a page);
- a folder/COMP with a **GLOBAL** OP shortcut (CAPS name per the style guide);
- a component with a **unique extension** (linked to its `*Ext` module page);
- an extension class / function library in `lib/modules`;
- a mapping table in `lib/mappings`.

---

## Cross-linking convention

Use `[[Basename]]` (no path, no `.md`). Basenames are unique across the tree, so
the link resolves identically in Obsidian and in a flat GitHub wiki:

- `[[PRESETSTINGER]]` → the component page
- `[[PresetStingerNewExt4b]]` → its extension page
- `[[HIVEindex#components]]` → a heading anchor

Prefer linking a component to its extension and vice-versa (`Used by` ↔
`Extension API`) so the graph stays navigable. A `🔗` in the index marks a link
that was inferred from naming and still needs to be verified against the live
network.

---

## Page anatomy

Every stub carries YAML frontmatter so the corpus is queryable (Obsidian
Dataview, or a simple script):

```yaml
title: PRESETSTINGER
kind: component        # component | fx | scene | module | mapping | table
group: components
source: lib/components/PRESETSTINGER.tox
extension: PresetStinger
extension_source: lib/modules/PresetStingerNewExt4b.py
global_shortcut:       # e.g. op.LOGGER, blank if none
parent_shortcut:
status: stub           # stub → draft → done
tags: []
```

Section contract:
- **Component pages:** Overview · Access · Extension API · Parameters · Use cases · Dependencies · Related
- **Module pages:** auto-extracted Classes (methods + `@properties`) · Module functions · Used by · Dependencies · Related

---

## Sphinx pipeline (extensions)

Module pages are written to be Sphinx-compatible:

- The **summary** comes from the module docstring; class/method docstrings are
  auto-extracted by the generator. Keep writing real docstrings in the `*Ext.py`
  files — they are the source of truth and flow both to Sphinx and to these pages.
- Follow the style guide: **PascalCase = promoted/public** methods (documented),
  `camelCase` / `_private` = hidden (excluded from the public API list).
- When wiring up Sphinx later, point `autodoc`/`automodule` at `lib/modules/` and
  these pages become the narrative layer around the autodoc reference.

To re-pull the API after editing extension code:

```bash
python docs/_tooling/generate_stubs.py --refresh-modules
```

This rewrites only the `modules/` + `mappings/` pages (component pages and your
hand-written prose elsewhere are untouched).

---

## Parameter help pipeline

The **Parameters** table on each component page is the authored source of truth
for parameter tooltips:

| Page | Parameter | Label | Help tip |
|------|-----------|-------|----------|

The `Help tip` column is what eventually lands in `par.help` for each custom
parameter. HIVE already ships the mechanism — `HIVEFunctions.DocstringsToHelp()`
(`mod.HF`) — so the intended flow is:

1. Author the tooltip text in the page's Parameters table.
2. Push it onto the live parameter's `.help` attribute (script step — not yet wired).
3. `DocstringsToHelp` / par metadata keeps method+par docs discoverable in-app.

This step is deliberately **not** automated yet — it writes to the live project,
which is out of scope for scaffolding. It is the natural next milestone.

---

## Regenerating / extending stubs

```bash
# add pages for any new .tox/.py, skip existing (safe default)
python docs/_tooling/generate_stubs.py

# re-pull only module/mapping API (preserves prose)
python docs/_tooling/generate_stubs.py --refresh-modules

# nuke & repave everything (loses hand edits — use deliberately)
python docs/_tooling/generate_stubs.py --force
```

The generator reads `lib/` directly, so adding a component to the project and
re-running picks it up automatically. Verify-and-fill the `🔗` links and the
`_TODO_` slots as you document each entity; flip `status:` from `stub` → `draft`
→ `done` to track coverage.
