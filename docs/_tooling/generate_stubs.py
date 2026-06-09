"""
generate_stubs.py — scaffold/refresh the HIVE docs wiki.

Walks the on-disk project (lib/components, lib/fx, lib/scenes, lib/modules,
lib/mappings) and emits one Markdown stub per documentable entity into the
docs/ tree, mirroring the project's folder structure.

Design goals (see docs/README.md):
  - Stubs are sphinx-friendly: module/extension stubs are auto-populated from
    the real Python via `ast` (docstrings, classes, public methods, @properties).
  - Wiki/Obsidian friendly: cross-links use [[Note]] by basename, which resolves
    in both Obsidian and a flat GitHub wiki (note basenames are unique).
  - A "Parameters" table per component is the staging ground for tooltips that
    eventually get pushed to each par.help (see HIVEFunctions.DocstringsToHelp).

IDEMPOTENT: existing stubs are NOT overwritten (your hand edits are safe).
Pass --force to regenerate everything, or --refresh-modules to re-pull only the
auto-extracted API for module stubs while preserving the hand-written sections.

Usage:
    python docs/_tooling/generate_stubs.py [--force] [--refresh-modules]
"""

import ast
import argparse
import datetime
from pathlib import Path

# repo root = two levels up from this file (docs/_tooling/generate_stubs.py)
ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "lib"
DOCS = ROOT / "docs"
TODAY = datetime.date.today().isoformat()

# Component groups that map 1:1 from a lib/ subfolder of .tox files to a docs/
# subfolder of .md stubs.
COMPONENT_GROUPS = {
    "components": LIB / "components",
    "fx": LIB / "fx",
    "scenes": LIB / "scenes",
}

# Python source groups (extensions, function libs, mapping tables).
MODULE_GROUPS = {
    "modules": LIB / "modules",
    "mappings": LIB / "mappings",
}

# Best-guess association of a component (.tox basename) to its externalized
# extension module (lib/modules/<stem>.py). These are HINTS to verify against
# the live network — left blank where unknown. Fill in as you document.
EXT_BY_COMPONENT = {
    "AUDIOSOURCE": "AudioSourceExt",
    "VIDEOSOURCE": "VideoSourceExt",
    "MOVIESTINGER": "MovieStingExt",
    "PRESETSTINGER": "PresetStingerNewExt4b",
    "DATASOURCE": "MenuSourceExt",
    "LOGGER": "logLocalScript",
}

# Best-guess global OP shortcut (CAPS components per the style guide). Verify live.
GLOBAL_SHORTCUT_HINT = {
    "AUDIO", "MIDI", "OSC", "KEYS", "LOGGER", "OUTPUT", "TIME", "TWEENER",
    "RECORD", "CONSOLE", "TOOLBAR", "RANDOM", "SUPERBEAT", "TDABLETON",
}


def fm(d: dict) -> str:
    """Render a YAML frontmatter block from a flat dict (lists/strings only)."""
    lines = ["---"]
    for k, v in d.items():
        if isinstance(v, list):
            inner = ", ".join(str(x) for x in v)
            lines.append(f"{k}: [{inner}]")
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines)


def first_line(doc) -> str:
    if not doc:
        return "_TODO_"
    for ln in doc.strip().splitlines():
        ln = ln.strip()
        if ln:
            return ln
    return "_TODO_"


def parse_py(path: Path):
    """Return (module_doc, [class_info], [module_func_info]) via ast.

    class_info = {name, doc, methods:[(sig, doc)], properties:[(name, doc)]}
    module_func_info = (sig, doc)
    """
    src = path.read_text(encoding="utf-8", errors="replace").lstrip("﻿")
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return (None, [], [])
    mod_doc = ast.get_docstring(tree)

    def sig(fn: ast.FunctionDef) -> str:
        args = [a.arg for a in fn.args.args]
        if fn.args.vararg:
            args.append("*" + fn.args.vararg.arg)
        if fn.args.kwarg:
            args.append("**" + fn.args.kwarg.arg)
        args = [a for a in args if a != "self"]
        return f"{fn.name}({', '.join(args)})"

    def is_property(fn: ast.FunctionDef) -> bool:
        for dec in fn.decorator_list:
            if isinstance(dec, ast.Name) and dec.id == "property":
                return True
        return False

    classes = []
    mod_funcs = []
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            methods, props = [], []
            seen_props = set()
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if is_property(item):
                        if item.name not in seen_props:
                            props.append((item.name, first_line(ast.get_docstring(item))))
                            seen_props.add(item.name)
                    elif not item.name.startswith("_"):
                        methods.append((sig(item), first_line(ast.get_docstring(item))))
            classes.append({
                "name": node.name,
                "doc": first_line(ast.get_docstring(node)),
                "methods": methods,
                "properties": props,
            })
        elif isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            mod_funcs.append((sig(node), first_line(ast.get_docstring(node))))
    return (mod_doc, classes, mod_funcs)


def component_stub(name: str, group: str, source_rel: str) -> str:
    ext = EXT_BY_COMPONENT.get(name, "")
    gshort = name if name in GLOBAL_SHORTCUT_HINT else ""
    front = fm({
        "title": name,
        "kind": "component",
        "group": group,
        "source": source_rel,
        "extension": ext,
        "extension_source": f"lib/modules/{ext}.py" if ext else "",
        "global_shortcut": gshort,
        "parent_shortcut": "",
        "status": "stub",
        "tags": [],
    })
    ext_section = (
        f"> Class `{ext}` — see [[{ext}]]\n\n"
        "<!-- sphinx: this component's behaviour is documented on its extension page -->"
        if ext else
        "_No extension associated yet (static COMP, or TODO: link the extension module)._"
    )
    access = [f"- On disk: `{source_rel}`"]
    access.append(f"- Global shortcut: `op.{gshort}`" if gshort else "- Global shortcut: _TODO / none_")
    access.append("- Parent shortcut: _TODO_")
    return f"""{front}

# {name}

> [!summary]
> _TODO: one-line description of what {name} does._

## Overview

_TODO: what it is, why it exists, where it sits in the HIVE architecture._

## Access

{chr(10).join(access)}

## Extension API

{ext_section}

## Parameters

<!-- Staging table for help tips. The "Help tip" column is the source of truth
     that gets pushed to each par.help (e.g. via HIVEFunctions.DocstringsToHelp
     or a direct par.help assignment). Keep labels clean english per the style guide. -->

| Page | Parameter | Label | Help tip |
|------|-----------|-------|----------|
|      |           |       | _TODO_   |

## Typical use cases

- _TODO_

## Dependencies

- **Local (HIVE):** _TODO — op shortcuts / sibling components this relies on_
- **External:** _TODO — pip packages, files, hardware_

## Related

- [[HIVEindex]]
{f"- [[{ext}]] (extension)" if ext else ""}

---
*Scaffolded {TODAY}. Status: stub — fill in from the live component.*
"""


def module_stub(stem: str, group: str, source_rel: str) -> str:
    mod_doc, classes, mod_funcs = parse_py(LIB / group.replace("modules", "modules").replace("mappings", "mappings") / f"{stem}.py")
    class_names = [c["name"] for c in classes]
    front = fm({
        "title": stem,
        "kind": "module" if group == "modules" else "mapping",
        "group": group,
        "source": source_rel,
        "classes": class_names if class_names else [],
        "status": "stub",
        "tags": [],
    })

    body = [front, "", f"# {stem}", ""]
    body.append("> [!summary]")
    body.append(f"> {first_line(mod_doc)}")
    body.append("")
    if mod_doc:
        body.append("```text")
        body.append(mod_doc.strip())
        body.append("```")
        body.append("")

    if classes:
        body.append("## Classes")
        body.append("")
        for c in classes:
            body.append(f"### `{c['name']}`")
            body.append("")
            body.append(c["doc"])
            body.append("")
            if c["properties"]:
                body.append("**Properties**")
                body.append("")
                for pname, pdoc in c["properties"]:
                    body.append(f"- `@{pname}` — {pdoc}")
                body.append("")
            if c["methods"]:
                body.append("**Public methods**")
                body.append("")
                for msig, mdoc in c["methods"]:
                    body.append(f"- `{msig}` — {mdoc}")
                body.append("")

    if mod_funcs:
        body.append("## Module functions")
        body.append("")
        for fsig, fdoc in mod_funcs:
            body.append(f"- `{fsig}` — {fdoc}")
        body.append("")

    body.append("## Used by")
    body.append("")
    body.append("- _TODO: which component(s) mount this as an extension._")
    body.append("")
    body.append("## Dependencies")
    body.append("")
    body.append("- _TODO: imports (TDFunctions, HIVEFunctions, etc.) and op references._")
    body.append("")
    body.append("## Related")
    body.append("")
    body.append("- [[HIVEindex]]")
    body.append("")
    body.append("---")
    body.append(f"*Scaffolded {TODAY}. API auto-extracted from source; prose is stub.*")
    body.append("")
    return "\n".join(body)


def table_stub(stem: str, group: str, source_rel: str) -> str:
    """For mappings/* that are TSV table DATs exported as .py rather than code."""
    raw = (LIB / group / f"{stem}.py").read_text(encoding="utf-8", errors="replace")
    lines = [ln for ln in raw.splitlines() if ln.strip()]
    header = lines[0].split("\t") if lines else []
    nrows = max(len(lines) - 1, 0)
    front = fm({
        "title": stem,
        "kind": "table",
        "group": group,
        "source": source_rel,
        "columns": header if header else [],
        "rows": nrows,
        "status": "stub",
        "tags": [],
    })
    cols = "\n".join(f"- `{c.strip()}`" for c in header) if header else "- _TODO_"
    return f"""{front}

# {stem}

> [!summary]
> _TODO: what this mapping table drives (shortcuts / routing / etc.)._

This is a **table DAT** (TSV) synced to disk, not a Python module.

## Columns

{cols}

Rows: **{nrows}**

## Used by

- _TODO: which component reads this table._

## Related

- [[HIVEindex]]

---
*Scaffolded {TODAY}. Status: stub.*
"""


def write_stub(target: Path, content: str, force: bool, refresh_modules: bool, is_module: bool):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and not force and not (refresh_modules and is_module):
        return "skip"
    target.write_text(content, encoding="utf-8")
    return "write"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="overwrite all existing stubs")
    ap.add_argument("--refresh-modules", action="store_true",
                    help="regenerate module/mapping stubs only (re-pull API)")
    args = ap.parse_args()

    counts = {"write": 0, "skip": 0}

    for group, folder in COMPONENT_GROUPS.items():
        if not folder.exists():
            continue
        for tox in sorted(folder.glob("*.tox")):
            name = tox.stem
            source_rel = str(tox.relative_to(ROOT))
            target = DOCS / group / f"{name}.md"
            r = write_stub(target, component_stub(name, group, source_rel),
                           args.force, args.refresh_modules, is_module=False)
            counts[r] += 1

    for group, folder in MODULE_GROUPS.items():
        if not folder.exists():
            continue
        for py in sorted(folder.glob("*.py")):
            stem = py.stem
            source_rel = str(py.relative_to(ROOT))
            target = DOCS / group / f"{stem}.md"
            # mappings/* are TSV table DATs, not code → use the table stub.
            _, classes, funcs = parse_py(py)
            if group == "mappings" and not classes and not funcs:
                content = table_stub(stem, group, source_rel)
            else:
                content = module_stub(stem, group, source_rel)
            r = write_stub(target, content, args.force, args.refresh_modules, is_module=True)
            counts[r] += 1

    print(f"Stubs written: {counts['write']}, skipped (existing): {counts['skip']}")
    print(f"Docs root: {DOCS}")


if __name__ == "__main__":
    main()
