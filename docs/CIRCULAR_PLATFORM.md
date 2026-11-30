# Circular platform concept

The student's November 29 sketch proposes a circular floating structure with four supports and a central camera/sensor. The proposed interpretation keeps that arrangement but makes the entire sensor a removable, independently testable unit. These notes and the companion CAD are AI-assisted engineering discussion material, not the student's official research plan.

## Proposed arrangement

- Purchased closed-cell foam annulus supports a ring carrier and four spokes.
- A gasketed electronics case mounts centrally above the float. Keep the battery low within the case and avoid a tall mast.
- A fixed-path dark cuvette/chamber sits within the dry unit. The excitation LED and filtered detector view the same sample at approximately 90 degrees, following a conventional fluorometer geometry. The chosen detector can be a camera or photodiode; bench performance decides.
- Start by manually loading the chamber on the bench. Pumped intake and return tubing are a later option. A sealed flow cell is a separate required design; the existing cuvette cradle is not one.
- The float does not need exposed underwater LEDs. Keep the optical head unchanged between bench and field operation.

## Preliminary dimensions, not hardware commitments

Outside diameter 300 mm, opening 180 mm, foam thickness 40 mm, carrier thickness 5 mm, central tray 130 x 100 mm. Purchased case envelope is temporarily 120 x 90 x 60 mm. Actual hardware dimensions and loaded mass must replace these assumptions before manufacture.

For an ideal rectangular-section annular float, its external geometric volume is pi/4 x (0.300^2 - 0.180^2) x 0.040 = 0.00181 m^3, or about 1.81 L. At half immersion in freshwater, that corresponds to about 0.90 kg of supported TOTAL mass, including foam, frame, battery and electronics. This is a preliminary displacement estimate, not a payload rating or stability proof. Real shape, foam mass, cutouts and required freeboard reduce useful payload. If total measured mass is too large, enlarge/thicken the float or reduce mass before field use.

## What remains to design

Measure the chosen case, battery, optics and tubing; calculate mass and center of gravity; decide ring material; add structural joints if printing segments; design reliable straps, tether attachment and strain relief; check camera focus if selected; define sample flushing and bubble management; test loaded float stability and enclosure seals under adult supervision. The 300 mm carrier exceeds many printer beds. Its quadrant preview has no joints and is not ready to manufacture.

The CAD has not been compiled or rendered in OpenSCAD in this environment. The PNG is an explanatory schematic, not a CAD render.
