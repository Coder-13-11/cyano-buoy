# Cyano Buoy — working prototype

A portable instrument for evaluating pigment fluorescence measurements under controlled conditions. A tethered floating platform and up to four lake sites are conditional extensions after the bench instrument passes validation and field approvals are complete. The project does not forecast blooms or identify toxins. The optical detector remains a design choice until bench measurements establish usable signal and noise.

The core architecture has close published precedents. See `docs/PRIOR_ART_REVIEW.md`. Original work must come from the student's measured design decisions, testing, analysis and iteration. A different hull or a local lake alone does not establish novelty.

## Current design

- `cad/optical_cassette.scad`: parametric cuvette cradle, dark sleeve, and interchangeable detector plates.
- `cad/buoy_deck.scad`: parametric twin-float deck, float straps, and tether point.
- `cad/circular_platform.scad`: circular-float layout based on the student's sketch; preferred deployment concept pending hardware dimensions. See `docs/CIRCULAR_PLATFORM.md`.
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
