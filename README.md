# Faster Universalis – Community Continuation [1.4]

**v0.6.0 development beta · EU5 1.4.9 baseline · Standalone · Single-player settings**

An unofficial continuation of [Faster Universalis](https://steamcommunity.com/sharedfiles/filedetails/?id=3662193478), adapted to the native daily tick system introduced in Europa Universalis V 1.4. The goal is to reduce simulation overhead while preserving vanilla gameplay wherever practical.

## Features

- 11 balanced adjustments to AI evaluation, construction queue limits, sampling and portrait generation.
- Optional Europe-centric mode and periodic character culling; both disabled by default.
- Standalone settings through the blue **FU** banner in the alert bar. Click again or use Close / X to close it.
- No Community Mod Framework or Glorp UI dependency.
- No custom tick, combat, movement or construction-time multipliers.

AI evaluation changes can affect AI decisions; no measured speedup is claimed. The performance settings are always active when the mod is enabled.

### Optional settings

**Europe-centric mode:** permanently strips territorial ownership, buildings and units from East Asia, South Asia, Southeast Asia, Australasia, Pacific Islands and South America, with Caucasus, Steppes and Egypt region exclusions. Populations remain and recolonization is possible. Applying the mode is blocked if a player owns target land. This check does not protect player units in target land. The operation has an explicit confirmation and a one-time guard. Back up your save first. Meritocracy spread compensation from 1390 is retained.

**Character culling:** defaults to the native four-year country pulse; select 1, 2, 4 or 8 years by clicking the interval button. The eight-year option uses the four-year pulse with an eight-year per-country cooldown. A country cannot be processed twice in the same calendar year; interval changes take effect on future eligible pulses, not immediately. The adult-character limit defaults to 200 and can be set from 10 to 300 in steps of 10. Culling targets low-total-ability adults first, excluding children, rulers, heirs, regents, crown-estate characters, cabinet members, generals, admirals and architectural visionaries. Optional player-country protection skips human-controlled countries; optional dynasty protection excludes members of the current ruler’s dynasty in that country. Both are off by default to preserve earlier behavior. Protected characters can exceed the limit. Turning the feature off prevents future culling but does not restore removed characters. Statistics count targets selected for the kill effect (not confirmed deaths), globally across processed countries, since 0.6.0. The latest-year count resets on the first pass of a later calendar year; it is not a synchronized world cycle. Existing settings are preserved and new settings initialized only when missing.

## Screenshots

### Alert bar integration
![Faster Universalis alert banner](docs/screenshots/overview.png)

### Settings menu (v0.5.0)
![Faster Universalis settings](docs/screenshots/settings.png)

The settings screenshot shows the previous release; 0.6.0 adds interval, protection and statistics controls.

## Installation

Use the existing Workshop listing when it is public, or download the versioned ZIP from [Releases](https://github.com/FikaBengt/eu5-faster-universalis-continued/releases) and extract the `FU_1_4_Balanced` folder into your EU5 user-data `mod` directory. Do not install the GitHub development files into the game directory.

Windows (typical): `Documents/Paradox Interactive/Europa Universalis V/mod`.

Linux / Steam Proton (typical): `~/.local/share/Steam/steamapps/compatdata/3450310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Europa Universalis V/mod`.

Enable the mod in the EU5 mod manager. Disable the original Faster Universalis and earlier continuation versions. Launch a single-player game and use the FU banner to configure optional settings. Restart the game after changing the installed mod version.

## Compatibility and status

- Targeted at EU5 1.4.x, with static comparison against 1.4.9. Other patches are not independently validated.
- The 0.4.1 alert and close controls were reported working in-game by the maintainer. 0.5.0 changes packaging, documentation and artwork; game logic is unchanged.
- The maintainer reports a 60-year 0.5.0 campaign with save/reload and no observed issues. The new 0.6.0 logic still requires in-engine testing; comprehensive save compatibility and measured speedups remain unverified. Back up saves before adding, removing or updating the mod.
- May conflict with mods overriding `alert_manager` or the same defines. No complete vanilla GUI file is bundled.
- English localization; settings UI restricted to single-player.

## Contributing / support

Use [Issues](https://github.com/FikaBengt/eu5-faster-universalis-continued/issues) for bug reports, benchmarks and feature requests. Include game/mod version, OS, CPU, playset, campaign year and reproduction steps. Share only relevant, redacted log excerpts, not full game files or private data. See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/TESTING.md](docs/TESTING.md).

## Credits and license

Based on Faster Universalis 1.8.2 by Conner Olsen and contributors. See [CREDITS.md](CREDITS.md), [CHANGELOG.md](CHANGELOG.md), [LICENSE](LICENSE) and [docs/PROVENANCE.md](docs/PROVENANCE.md). Original project code is GPL-3.0; this continuation's original and adapted mod code is distributed under GPL-3.0. Third-party game material remains subject to its own rights and terms. Not affiliated with the original developers or Paradox Interactive.
