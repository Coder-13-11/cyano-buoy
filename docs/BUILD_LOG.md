# Build log

## 2026-11-29

- Created local Git repository and first-pass parametric CAD for optical cassette and twin-float deck.
- Kept camera and photodiode mounting plates interchangeable pending an apples-to-apples bench test.
- Chose a four-site portable sampling concept, with claims limited to measured optical differences.
- Measurements and component choices remain open. No project data have been collected for this design.

## Student entries

Record each build session, measurement, failed test, design change, mentor help, and raw data file here. Preserve original dated records.

## 2026-11-29 — sketch interpretation

- Student supplied a circular float sketch with four supports and central camera/sensor.
- The first circular layout kept the sensor removable. Proposed keeping the measurement in a fixed dark chamber instead of illuminating open lake water.
- Added preliminary geometric displacement calculation. No fabrication, loaded flotation test, or sensor test was performed. OpenSCAD compilation remains outstanding.

## 2026-11-29 — compact prototype design

- Student confirmed Print Legion fabrication and compact packaging; no suitable existing hardware is owned.
- Proposed a 360/180/60 mm foam ring, split printed deck, separate dry/wet modules and 2 kg gross design limit. Created engineering design, build sequence, BOM and mass allowances.
- Compiled the new assembly and five part selections with official OpenSCAD WebAssembly 2025.03.25. Exported closed STL meshes for checks, not fabrication release. Each deck panel is 160 x 160 x 10 mm.
- Generated the v1 illustration from the compiled assembly mesh with a Python/Pillow projection. Simple box solids are component keep-out volumes, not finished enclosures.
- Independent builder check added deck proof loading and pump-off water-retention checks to the proposed commissioning plan.
- Reviewed Print Legion's current PETG/PLA and $50/kg plus shipping guidance. Delivery, matched printer and actual slicer mass remain unconfirmed.
- No physical build, flotation, waterproofing or sensor validation has occurred in this session.

## 2026-12-04 — bench reader

Added the compact enclosure, a fit gauge, electronic clearance models and a first pass at USB logging. Printed fit, noise, light leaks and sensitivity are still open.
