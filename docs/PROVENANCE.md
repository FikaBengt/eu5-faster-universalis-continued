# Source and asset provenance — release review

Reviewed locally on 2026-11-28 against the supplied Faster Universalis 1.8.2, CMF 2.5.0, vanilla 1.4.9 reference and continuation 0.4.1 archives. The upstream Faster Universalis repository declares GPL-3.0: https://github.com/conner-olsen/eu5-faster-universalis. A complete GPL-3.0 license text is included; retain any original copyright notices and contributor attributions.

| Material | Origin / treatment |
| --- | --- |
| Performance define overrides | Values adapted from original mod and compared to installed EU5 1.4.9; dated change notice included. |
| World effects, triggers and pulses | Adapted from original Faster Universalis; dated notices included. |
| Settings GUI, scripted GUI and localization | Continuation implementation; references installed game's widgets and templates. |
| Alert wrapper | Continuation implementation, informed by CMF's approach. `in_game/gui/zz_fub14_alerts.gui` contains a small vanilla-derived `alerts_layout` block copied/adapted from `in_game/gui/alertmanager.gui`; Paradox retains rights to that material. |
| Thumbnail | Original mod's inherited PNG removed from release; new SVG/PNG generated for continuation. |
| Other media | No inherited DDS, game texture, audio, game reference ZIP, or full vanilla GUI file included. |

**Open release gate:** confirm the relevant Paradox mod distribution terms allow publishing the vanilla-derived alert block on Steam and GitHub, and check any CMF-derived material for applicable terms. GPL permission for upstream mod code does not automatically grant rights to third-party game content. See https://www.paradoxinteractive.com/legal-policies and the CMF repository. This review is not legal clearance. The prior public Git history may still contain the original thumbnail; replacing it does not erase it from prior commits. If it is not cleared for redistribution, address history separately before public distribution. Do not publish the beta until those rights are verified or the affected material is removed/reworked.

The local archive contains no standalone original copyright notice or license file; upstream history and license should remain linked, and any notices found in upstream should be retained. No claim is made that the supplied archive represents the entirety of upstream source history.
