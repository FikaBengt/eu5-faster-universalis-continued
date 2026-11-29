# Changelog

## 0.6.0 — 2026-11-29 (development beta)
- Added selectable 1, 2, 4 and 8-year culling intervals (default 4); uses existing native country pulses.
- Added optional player-country and ruling-dynasty protection; both off by default to preserve prior behavior.
- Added persistent total targets and latest processing-year target counts; no historical counts before 0.6.0.
- Avoid duplicate processing of a country within the same calendar year. Only living adults are counted and selected.
- Expanded settings window; retained existing alert and close controls, Europe-centric mode and all 11 Balanced defines.
- Existing save settings are retained; runtime validation of the new controls and culling logic is pending.

## 0.5.0 — 2026-11-28 (beta candidate)
- Added README, credits, GPL-3.0 license text, provenance notes, contribution and test guides.
- Replaced inherited thumbnail with an original typographic design and editable SVG source.
- Added GitHub issue templates, static validation workflow, and local ZIP packaging/deployment tool.
- Added prominent dated notices to derived performance/world scripts (comments only).
- Preserved all 11 Balanced settings, the world/culling logic and the working 0.4.1 GUI.

## 0.4.1 — 2026-11-28
- Moved FU settings to a blue alert-bar banner, replacing floating launcher.
- Fixed window close controls and banner toggle. Maintainer reported banner and close button working.

## 0.4.0 — 2026-11-28
- Removed CMF and Glorp UI dependency; added standalone settings window.
- Added player-owned-land guard and confirmation for world removal.

## 0.3.0 — 2026-11-28
- Integrated Europe-centric mode and periodic character culling into Balanced, initially via CMF.

## Earlier 1.4 port — 2026-11-28
- Replaced the 1.3 custom tick approach with 1.4-compatible define-only performance tuning.
- Removed tick compensation and outdated UI overrides. Adapted optional world and character features from Faster Universalis 1.8.2.
