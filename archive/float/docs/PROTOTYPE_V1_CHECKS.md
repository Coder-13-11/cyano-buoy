# Did the bigger ring fit?

On November 29, 2026 the assembly and five part selections compiled to STL with OpenSCAD WebAssembly 2025.03.25. I was mainly checking whether the two deck halves would fit on a printer and how much plastic they might take.

| Selection | Triangles | Bounding size (mm) | Solid volume (cm^3) |
|---|---:|---|---:|
| assembly | 5348 | 360.0 x 360.0 x 188.0 | 7937.65 |
| left_panel | 1852 | 160.0 x 160.0 x 10.0 | 126.07 |
| right_panel | 1852 | 160.0 x 160.0 x 10.0 | 126.07 |
| splice | 1052 | 40.0 x 140.0 x 6.0 | 33.22 |
| foot | 296 | 55.0 x 40.0 x 8.0 | 17.30 |
| coupon | 800 | 60.0 x 35.0 x 6.0 | 12.25 |

Every mesh had positive signed volume and two triangles sharing each edge. Each deck half fits in 160 × 160 × 10 mm before I leave room for the brim and printer tolerances.

The assembly volume looks huge because it counts the foam and both boxes as solid. For the print estimate I only counted the two panels, one splice and four feet. At 1.27 g/cm³ for PETG that's about 450 g solid. I penciled in 550 g to leave room for mounts. I still need the slicer's number.

My [mass budget](../hardware/prototype_v1_mass_budget.csv) adds up to 1,854 g. The ideal ring displaces 4.580 L fully submerged. At 2 kg total, about 33.8 mm of foam should sit above still water. I haven't measured the actual foam, compression, balance or stability.

The old preview was a Python/Pillow projection of the assembly STL. Those big boxes just mark reserved space. I still need the real parts to finish the cradles, protect the wet bay, reinforce the tether points and seal the flow cell. Strength, sealing, print quality and optical performance all need physical checks.
