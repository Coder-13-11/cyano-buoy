# Cyano Buoy — working prototype

A portable instrument for evaluating pigment fluorescence measurements under controlled conditions. A tethered floating platform and up to four lake sites are conditional extensions after the bench instrument passes validation and field approvals are complete. The project does not forecast blooms or identify toxins. The optical detector remains a design choice until bench measurements establish usable signal and noise.

The core architecture has close published precedents. See `docs/PRIOR_ART_REVIEW.md`. Original work must come from the student's measured design decisions, testing, analysis and iteration. A different hull or a local lake alone does not establish novelty.

## Current design

- `docs/PROTOTYPE_V1_DESIGN.md`: current compact prototype proposal, packaging, water path, power and acceptance checks.
- `docs/PROTOTYPE_V1_BUILD_PLAN.md`: staged fabrication and commissioning sequence.
- `cad/prototype_v1_layout.scad`: compiled 360 mm ring layout with two deck panels, splice, feet and fit coupon. Case volumes are keep-out envelopes; hardware-specific mounts and seals remain unfinished.
- `hardware/prototype_v1_bom.csv` and `hardware/prototype_v1_mass_budget.csv`: current platform components and mass allowances.
- `cad/optical_cassette.scad`: parametric cuvette cradle, dark sleeve, and interchangeable detector plates.
- `cad/buoy_deck.scad` and `cad/circular_platform.scad`: historical twin-float and 300 mm ring concepts, retained for the design record.
- `hardware/bom.csv`: original provisional sensor/system list; use the v1 files for the current platform.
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
