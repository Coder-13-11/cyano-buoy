# Compact buoy prototype implementation plan

Goal: assemble and validate a compact tethered platform carrying an independently removable optical instrument.

Architecture: a closed-cell foam ring provides displacement. Split PETG deck panels, broad feet and a bolted splice support separate dry electronics and wet sampling modules. Optical validation remains useful before flotation or pumping is completed.

Tools: OpenSCAD source, Print Legion PETG printing, ordinary hand assembly, actual hardware drawings, scale, ruler, clean-water test containers and adult-supervised commissioning.

Spec: `docs/PROTOTYPE_V1_DESIGN.md`. This is an engineering assembly plan, not the student's initial fair research plan. The student must keep their actual work and AI contributions documented.

## Constraints

- Proposed outside diameter 360 mm, foam opening 180 mm, thickness 60 mm.
- Target total mass <=1.9 kg; proposed maximum 2.0 kg for this ring, subject to actual freeboard and stability tests.
- Two nominal 160 x 160 mm deck panels. Confirm printer build area including brim before release.
- No reliance on a spray coating for enclosure seams or on hollow printed shells for flotation.
- Actual enclosure, battery, optical head and fittings control final mounting CAD.

## Review focus

- Frame joint under real distributed equipment load: Task 3 proof test.
- External glands/straps/covers colliding despite body-envelope fit: Task 1 mockup.
- A completely sealed box becoming leaky after drilling: Task 4 indicators and gland tests.
- Cell draining or admitting air after pump stop: Task 5 retention check.
- Missing shipping or unsuitable material blocking the deadline: Task 2 printer confirmation before order.

## Task 1 — freeze actual component envelopes

Files: update `hardware/prototype_v1_bom.csv`, `hardware/prototype_v1_mass_budget.csv` and `docs/PROTOTYPE_V1_DESIGN.md`.

- [ ] Choose a compact purchased gasketed enclosure and protected 5 V USB power bank. Record exact models, all external dimensions, internal usable dimensions, ratings and measured mass.
- [ ] Select the detector, filter, cell and actual pump. Print paper outlines and stack-height spacers for the complete parts, not only their PCBs.
- [ ] On a 320 x 160 mm cardboard deck, fit the two modules, glands, connectors, tube bends, straps and lid access. Save top/side photos and ruler measurements.
- [ ] Resolve the sealed flow-cell solution before drawing pipe fittings. If not ready, keep manual cuvette loading as the bench mode.
- [ ] Replace mass allowances. If the total exceeds 2.0 kg, enlarge the ring or reduce mass; do not proceed by calling the old calculation a payload rating.

Deliverable: exact envelopes, mass list, accessible lids and no interference in the mockup.

## Task 2 — confirm printing and release a fit coupon

Files: `cad/prototype_v1_layout.scad`, later final hardware-specific models, and the student's build log.

- [ ] Arrange a Print Legion printer and confirm PETG availability, actual build volume, slicer settings, cost and expected dispatch. Public guidance specifies $50/kg plus shipping; funding coverage and arrival are not guaranteed.
- [ ] Ask for `part="coupon"` first if a local/quick test print is available. Check M3 and M4 bolts and the 10 mm strap slot. Record fit; compensate hole sizes from evidence.
- [ ] Reserve 4 or more perimeters around main parts and 6 top/bottom layers as a proposed starting slicer request; have the printer review orientation, local solid regions and bridging. Slicer settings are not proof of structural capacity.
- [ ] Finish the enclosure cradles, intake clamps and reinforced tether mounts using Task 1 dimensions. Preserve the deck splice's flat mating land. These mounts are not supplied by the simple box-envelope geometry.
- [ ] Export the final individual parts, slice all of them and record mass/support material/print time. Do not print the whole assembly or foam envelope.

Deliverable: printer-confirmed part package and a documented fit check. If print delivery misses the school schedule, keep the independently validated bench sensor as the fair deliverable; no rushed replacement float is required for the optical study.

## Task 3 — frame and float assembly

Files: record measurements/photos in the student's actual logbook; revise design if required.

- [ ] Source closed-cell buoyancy foam. Have a capable adult or fabrication provider cut the 360/180 mm annulus from 60 mm stock if a premade ring is unavailable. Capture actual geometry and mass.
- [ ] Bolt the deck splice and four support feet with washers/locknuts. Fit straps around the foam as the design drawing proposes, without crushing it.
- [ ] Place distributed dummy masses on the four-foot-supported deck on land. Increase to 2.5 kg total for 30 minutes. Require <3 mm loaded deflection, <1 mm residual set after unloading, and no cracking, loose fasteners or joint opening as preliminary screens.
- [ ] With no energized electronics, float the fully retained dummy load in a controlled tank. Test up to the intended total assembly mass, never assume it from individual component labels.
- [ ] After 60 minutes, require at least 30 mm measured foam freeboard at all four points, <=5 mm unevenness after balancing, no progressive list and no detached foam/parts. If actual behavior disagrees, reweigh and inspect geometry/compression.
- [ ] Test modest heel/recovery and the retrieval mounting as specified. Record conditions rather than claiming a general wave or towing rating.

Deliverable: mechanically retained platform with measured load/freeboard and recovery evidence.

## Task 4 — protected power and logger

- [ ] Assemble the battery, MCU, ADC/logging and protected LED/pump drivers on a removable internal plate. Keep motor and sensitive analog wiring apart.
- [ ] Fit glands to jacketed cables with the correct compression range. Keep all sample tubing outside the dry box; provide strain relief and drip loops.
- [ ] With electronics removed, close the box with absorbent indicators inside and test representative splashes. Inspect seams and cable entries. A spray coating cannot clear a failed leak test.
- [ ] Install electronics only after the case is dry and passes. Confirm driver supply voltage, startup peak and SD writes without resets.
- [ ] Run a two-hour duty-cycle test. Record energy use, faults and idle auto-shutoff behavior. Revise runtime estimate from measured usable energy and load.

Deliverable: dry, retrievable raw-data logging with demonstrated power margin.

## Task 5 — sampling module

- [ ] Secure the matched LED/filter/detector head and sealed cell in its optical enclosure. Manual cell loading on the bench precedes pumping.
- [ ] Route intake -> cell -> pump -> catch container, then compare clean-water flow with delivered pump data. Measure actual flow and wet volume.
- [ ] Cycle for 30 minutes and check tubing, seals, protected motor/amp and drainage. No liquid may reach unprotected circuitry.
- [ ] With intake/outlet at the planned heights, stop the pump and verify the optical volume stays flooded for at least 60 seconds over repeated cycles. Investigate siphoning, drain-down and bubbles before using stop-flow readings.
- [ ] Establish settling and flushing requirements from blank/carryover and signal tests. Preserve raw measurements and preparation/session IDs.
- [ ] Only after sensor validation and the required local approvals, attach the inlet depth clamp and separated return outlet for supervised field pilot testing. Never discharge pigment standards into the lake.

Deliverable: a measurement head whose geometry and filling are repeatable, with honest limits on the signals it can interpret.

## Task 6 — integration freeze

- [ ] Reweigh the complete wetted assembly, rebalance and repeat affected load/leak/power checks after the final hardware changes.
- [ ] Update the drawing, BOM, source CAD, photo log and AI disclosure to match the actual assembly. Archive raw data separately from cleaned results.
- [ ] Freeze new features before the school's presentation deadline. No propulsion is on the prototype's completion path.

No physical test above has been performed by Codex. The current source is a compiled layout study; it is not the final print package.
