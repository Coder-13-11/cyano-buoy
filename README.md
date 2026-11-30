# Cyano Buoy — working prototype

A portable instrument to compare an optical signal associated with cyanobacteria at four lake sites. The buoy is carried between sites; it does not forecast blooms or identify toxins. The optical detector remains a design choice until a bench test compares a camera with a photodiode using the same light source, filter, and water samples.

## Current design

- `cad/optical_cassette.scad`: parametric cuvette cradle, dark sleeve, and interchangeable detector plates.
- `cad/buoy_deck.scad`: parametric twin-float deck, float straps, and tether point.
- `hardware/bom.csv`: provisional hardware and measurements needed before ordering.
- `docs/FORM_CHECKLIST.md`: 2027 official forms and approval decision.
- `docs/BUILD_LOG.md`: dated work and decisions. Keep your own research notebook separately.
- `docs/AI_DISCLOSURE.md`: AI contribution record for ISEF and Hack Club.

Open the `.scad` files in OpenSCAD and set `part` at the top to preview/export each piece. Dimensions are in millimeters. **These are first-pass mechanical models, not fabrication-ready drawings.** Measure the actual cuvette, lens/photodiode board, enclosure, and float stock, then update the parameters and test-fit before printing.

## Immediate next step

Bench-test dark-cuvette optical measurements, get school/adult-sponsor review of the research plan and Form 3, and confirm the 2026–27 Hillsborough school-fair and SRC deadlines. Do not collect project data before the required signatures and any local approval.

## Scope and safety

Use normal, non-bloom water only; do not culture organisms. Do not sample a known active harmful algal bloom. Field sampling needs adult supervision, a site-access check, and a risk assessment. Keep the low-voltage electronics sealed and away from water.

## License

No license selected yet; the student should choose one before publishing. Do not upload signed forms, personal information, or private site permissions to a public repository.
