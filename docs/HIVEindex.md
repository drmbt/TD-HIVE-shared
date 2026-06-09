---
title: HIVE Index
kind: index
status: scaffold
updated: 2026-06-09
---

# 🐝 HIVE — Master Documentation Index

> [!abstract] What this is
> The self-documenting wiki for **HIVE** — a family of global components, UI
> elements and plugins that form a reusable operating system for TouchDesigner.
> Every documentable entity (a component with a unique extension, a folder with a
> GLOBAL extension, an effect, a scene, a function library) has its own page,
> cross-linked with `[[wiki-style]]` links that resolve in both Obsidian and a
> flat GitHub wiki.
>
> See [[README]] for conventions, the build pipeline, and how to (re)generate stubs.

**Legend:** ⚙️ has a unique extension · 🌐 GLOBAL OP shortcut · 📄 stub (needs prose) · 🔗 to-verify link

---

## 🗺️ Live architecture map

The project root in TD is `/project1/Hive`. Its global components (verified live,
2026-06-09):

| COMP | Type | Role | Docs |
|------|------|------|------|
| `SETTINGS` / `SETTINGS_NEW` | baseCOMP | Global settings hub (`ctrl .`) — collects most-used pars | _TODO_ |
| `LIB` | baseCOMP | Core component library (`ASSETS`, `components`) | _TODO_ |
| `GUI` | containerCOMP | Dashboard / dock / panels / browsers | _TODO_ |
| `SceneChanger` | containerCOMP | Scene gating + transitions (replicated `sceneGate*`) | [[SceneExt3]] |
| `sceneLib` | containerCOMP | Instantiated scenes | see [Scenes](#-scenes) |
| `POSTFX` | containerCOMP | Post-processing FX chain (`FxSting`, `PresetSting`) | see [FX](#-fx) |
| `OUTPUT` | containerCOMP | Output routing (NDI, Syphon/Spout, window, mapping) | [[OUTPUT]] |
| `code` | baseCOMP | Launcher + utilities (`TDLauncherPlusUtility`) | _TODO_ |

> [!note] Mirror, not duplicate
> The docs tree mirrors the **on-disk** `lib/` folder structure (the git-tracked
> source of truth). This live map is the bridge: it shows where each on-disk
> component is mounted in the running network. As components get documented,
> backfill the **Docs** column above.

---

## 📦 Components — `lib/components/`

Reusable global components and UI building blocks. ⚙️ marks ones with a unique
externalized extension; 🌐 marks ones expected to carry a GLOBAL OP shortcut.

### Sources & inputs
- [[AUDIO]] 🌐 · [[AUDIOSOURCE]] ⚙️🔗 ([[AudioSourceExt]]) · [[VIDEOSOURCE]] ⚙️🔗 ([[VideoSourceExt]]) · [[DATASOURCE]] ⚙️🔗 ([[MenuSourceExt]]) · [[DATAPALETTE]] · [[RANDOM]] · [[SUPERBEAT]]

### Input / control & mapping
- [[KEYS]] · [[MIDI]] · [[OSC]] · [[VSCRIPT]] ([[FuzzyEvalExt]] 🔗) · [[backgroundKeyState_simple]] · [[backgroundMouseState]] · [[pj_controller_rs232]] · [[TDABLETON]]

### Stingers / presets / tweening
- [[PRESETSTINGER]] ⚙️🔗 ([[PresetStingerNewExt4b]] / [[PresetStingExt4b]]) · [[FXSTINGER]] · [[ICONSTINGER]] · [[MOVIESTINGER]] ⚙️🔗 ([[MovieStingExt]], [[HandlerMovieStingExt]]) · [[PARSTINGER]] · [[TWEENER]]

### UI / editor tools
- [[TOOLBAR]] · [[FNS_Toolbar_volume]] · [[INSPECTORGADGET]] · [[ListerUI]] · [[ParametersUI]] · [[COLORPICKER]] · [[CONSOLE]] · [[TD_SearchPalette]] · [[VRAM_DETECTIVE]] · [[cook_bar_Plus_cooksPerFrame]]

### Output / capture / time
- [[OUTPUT]] 🌐 · [[OUTPUTsimplified]] · [[RECORD]] 🌐 · [[TIME]] 🌐 · [[timeline_execute]] · [[timer_exec]]

### Folders / system / logging
- [[FOLDERS]] · [[LOGGER]] ⚙️🌐🔗 ([[logLocalScript]]) · [[localModulesSting]] · [[MapBeacons]] · [[MapperBeacon]]

---

## ✨ FX — `lib/fx/`

Standalone, input-agnostic post-process effects (TOP filters). Each is a reusable
`.tox` following the filter convention (select-or-wire input, `null_bg` out).

- [[ASCII]] · [[Colorize]] · [[Complex]] · [[FeedbackSimple]] · [[LensDistort]] · [[LookupPalette]] · [[QuickGlow]] · [[QuickGrain]] · [[Sharpen]] · [[TEST_PATTERN]] · [[TubeWarp]] · [[Vignette]] · [[VoronoiStippling]]
- [[alpha_fixer]] · [[drop_shadow]] · [[edge]] · [[edge_cache_feedback]] · [[hueRotate]] · [[marbling]] · [[mirror]] · [[monochrome]] · [[rgbaDelay]] · [[transform]] · [[watercolor]]

---

## 🎬 Scenes — `lib/scenes/`

Generative / content scenes instantiated under `sceneLib`. Most mount a `SceneExt`
([[SceneExt3]] / [[SceneExt2]]) and a [[callbacksSceneTemplate]] callback set.

- [[COLORS]] · [[Caustics]] · [[ConstantRampNoise]] · [[Flame_Vortex_edit]] · [[POLYGON]] · [[RIBBONS]] · [[RYOJI_PK12]] · [[SUNBURST]] · [[TEXT_distort]] · [[VideoFolder]] · [[VideoPlayer]] · [[noiseTest]] · [[point_field]] · [[pointcloud]] · [[waveTOP]]

---

## 🧩 Extensions & modules — `lib/modules/`

Externalized Python (PascalCase + `Ext` suffix per the style guide). These are the
**sphinx-able core** — public methods and `@properties` are auto-extracted into each
page; fill in the prose and the "Used by" backlinks.

| Module | Class(es) | Mounts on | 
|--------|-----------|-----------|
| [[AudioSourceExt]] | `AudioSourceExt` | [[AUDIOSOURCE]] 🔗 |
| [[VideoSourceExt]] / [[extVideoSource]] | `VideoSourceExt` | [[VIDEOSOURCE]] 🔗 |
| [[MovieStingExt]] / [[HandlerMovieStingExt]] | `MovieStingExt`, `ExtHandlerExt` | [[MOVIESTINGER]] 🔗 |
| [[PresetStingerNewExt4b]] / [[PresetStingExt4b]] | `PresetStinger`, `PresetStingExt` | [[PRESETSTINGER]] 🔗 |
| [[MenuSourceExt]] | `MenuSourceExt` | [[DATASOURCE]] 🔗 |
| [[FuzzyEvalExt]] | `FuzzyEvalExt` | `GUI/FuzzyEval`, [[VSCRIPT]] 🔗 |
| [[SceneExt3]] / [[SceneExt2]] | `SceneExt` | `sceneLib/*`, [[SceneChanger]] 🔗 |
| [[callbacksSceneTemplate]] | _(callbacks)_ | scene templates 🔗 |
| [[ExtHandlerExt]] | `ExtHandlerExt` | extension handler utility 🔗 |
| [[logLocalScript]] | _(script)_ | [[LOGGER]] 🔗 |
| [[HIVEFunctions]] | _(function library)_ | global `mod.HF` / `op.MOD.mod.HF` |

> [!tip] HIVEFunctions
> [[HIVEFunctions]] is a TDFunctions-style global module (`mod.HF`). Note
> `HF.DocstringsToHelp(targetOp)` — the existing mechanism that pushes extension
> docstrings into `par.help`. The **Parameters** table on each component page is
> the staging ground that feeds this. See [[README#parameter-help-pipeline]].

---

## 🔑 Mappings — `lib/mappings/`

TSV table DATs (not code) driving the shortcut systems.

- [[UserShortcutsTable]] — user keyboard shortcuts (208 rows)
- [[TDdefault_shortcuts]] — TD default shortcut reference

---

## ✅ Documentation progress

All 98 entities are scaffolded as stubs. Suggested fill order (highest leverage
first — the components with unique extensions and global reach):

1. [[PRESETSTINGER]] · [[MOVIESTINGER]] · [[AUDIOSOURCE]] · [[VIDEOSOURCE]] · [[DATASOURCE]]
2. [[LOGGER]] · [[OUTPUT]] · [[RECORD]] · [[TIME]] · [[SceneChanger]]
3. [[HIVEFunctions]] (global API) + the [[SceneExt3]] scene contract
4. FX + scenes (mostly parameter docs + use cases)

Track status via each page's `status:` frontmatter (`stub` → `draft` → `done`).
