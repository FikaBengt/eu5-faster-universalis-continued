# Testing and benchmark checklist

Use a new campaign or a disposable copy of a save, and only this mod in the playset initially. Record game version and checksum, mod version, OS, CPU and RAM. Keep camera, graphics and speed 5 fixed.

- [ ] Mod loads; error.log has no new mod-related errors versus vanilla.
- [ ] FU alert opens, closes via X, Close and banner; vanilla alerts and urban rights still work.
- [ ] Both optional settings are off initially; limit defaults to 200 and clamps at 10/300.
- [ ] Save, exit, reload; verify limit, culling state and world-removal guard persist.
- [ ] Culling on: run past a four-year country pulse; confirm counts decrease in an eligible country and important characters survive. Culling off: verify no further mod-triggered removal.
- [ ] Europe mode: confirm target land is stripped, excluded regions stay intact and pops remain; check player-owned-land block and repeat-application guard. Use separate disposable saves.
- [ ] Test Meritocracy compensation after 1390; review game logs.
- [ ] Test upgrading from 0.4.1 and enabling/disabling in an existing save. Removed characters/ownership cannot be restored by uninstalling.
- [ ] Run extended campaign (50–100 years) and observe AI expansion, economy and stability.

## Benchmarks

Compare vanilla, Balanced defaults, Balanced + culling, Balanced + Europe mode and both options. Use identical save snapshots (e.g. 1337, 1500, 1700), measure real seconds per simulated year, run each scenario three times, report median and range. Optional pruning creates a different world; report it as such. Avoid publishing percentages without measurements.

| Year | Config | Run 1 s | Run 2 s | Run 3 s | Median s | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1337 | Vanilla | | | | | |
| 1337 | Balanced | | | | | |

Keep raw logs local; redact personal paths and identifiers before sharing excerpts.
