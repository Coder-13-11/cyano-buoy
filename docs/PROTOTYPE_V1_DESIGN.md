# Compact buoy prototype v1 — proposed engineering design

Date: November 29, 2026. Status: reviewable design proposal, not permission to print or a verified floating instrument. Supersedes the previous 300 mm circular layout for prototype sizing. The student's initial research plan remains the student's own writing; this document records AI-assisted mechanical and electrical design proposals.

## 1. What the prototype does

A compact, tethered circular platform carries a removable optical instrument. The instrument operates on the bench first. Once its readings are usable, the same unit mounts to the float. There are no motors for navigation. A pump moves water through a fixed optical chamber when the sealed sampling assembly is ready. Manual cuvette loading remains the bench commissioning mode.

The design goal is calm freshwater, short supervised deployment from an accessible bank, easy retrieval, and local raw-data storage. It is not designed for offshore use, storms, unattended deployment or permanent immersion. Ring shape comes from the student's sketch. Proposed material, sizes and packaging below are engineering choices to review, not components the student already owns.

## 2. Approaches and recommendation

| Approach | Benefit | Cost / unresolved issue |
|---|---|---|
| Closed-cell foam ring plus small printed frame parts | Flotation remains independent of print porosity; small parts can be shipped; frame can be revised | Needs a purchased or locally cut foam ring and straps |
| Fully printed hollow floating shell | Integrated appearance and custom shape | Large print volume, seals between segments, trapped leaks, printing/shipping time |
| Twin floats | Simple alternate platform if ring stock is unavailable | Different footprint from the student's selected circular layout |

Recommended proposal: foam ring, split printed deck, purchased gasketed dry box, separate drained wet bay. The foam floats; printed parts hold the hardware. Waterproof spray is optional surface treatment, not a substitute for gaskets, cable glands or leak tests. Do not spray optical windows, lenses, detector surfaces, sample-contact surfaces or gasket lands.

## 3. Dimensions and mass limit

| Item | Proposed envelope / dimension |
|---|---|
| Foam ring | 360 mm outside diameter, 180 mm opening, 60 mm thick |
| Material | Closed-cell PE / XLPE buoyancy foam; verify density and actual shape |
| Deck | 320 x 160 mm assembled, 4 mm skin with 6 mm underside ribs and 8 mm support feet |
| Print segmentation | Two nominal 160 x 160 mm panels; joints and fastening bosses must stay inside the confirmed printer envelope |
| Electronics box reserved envelope | 180 x 125 x 80 mm, centered approximately x = -65 mm, y = 0 |
| Wet bay reserved envelope | 110 x 100 x 110 mm, centered approximately x = +100 mm, y = 0 |
| Empty gap between nominal boxes | 20 mm; reserve it for detachable cable routing, not a new PCB |
| Deck support locations | Four broad pads centered near x = +/-130 mm, y = +/-55 mm |
| Hardware target mass | 1.9 kg total or less; 2.0 kg maximum for this proposed ring |
| Nominal intake depth | Adjustable 50–150 mm below the measured waterline; begin at 100 mm if water depth permits |

The two box footprints fit the deck on paper. Glands, flanges, tube bend radii, lids, straps and cables are not included in body-only dimensions. Match these reserved envelopes to manufacturer drawings and a paper/cardboard mockup before final CAD. Enclosure selection may change the split point or deck footprint. Taller wet-bay space is deliberately reserved for pump and optics; it is not a claim they fit until modeled individually.

At 360/180/60 mm, ideal external foam volume is 4.580 L. With freshwater density approximated as 1,000 kg/m^3:

| Total mass including foam, water and every component | Predicted draft | Foam freeboard |
|---|---|---|
| 1.5 kg | 19.6 mm | 40.4 mm |
| 1.8 kg | 23.6 mm | 36.4 mm |
| 2.0 kg | 26.2 mm | 33.8 mm |

These values assume a level, rectangular-section annulus with no cutouts, compression or absorption. They are not wave clearance or capsize predictions. Do not interpret 4.580 L as allowable payload. If the actual assembly exceeds 2 kg or the real float shape gives less displacement, resize before field use. At an illustrative foam density of 35 kg/m^3, the ring itself weighs about 160 g. Weigh the actual material.

## 4. Structure and retention

Use four printed load-spreading feet, approximately 55 x 40 mm, between the deck and foam. Use four local 10 mm webbing straps to retain the foam against the deck; do not rely on glue bonding PE foam to PETG. Deck slots are reserved at x = +/-45 mm, y = +/-70 mm, just inside the foam opening. Each strap passes through its slot, across the outer deck strip and around the foam section/outer edge. Keep buckles clear of case lids and gasket seams. Verify routing in the mockup; straps must restrain the float without visibly crushing it. Avoid exposed loose foam fragments.

Two panels meet at x = 0. Use a separate under-deck splice plate and through-bolts with washers and locknuts. A first layout reserves a 40 x 140 x 6 mm splice and four M4 fasteners at x = +/-12 mm, y = +/-55 mm. The splice carries the central joint. Its placement must avoid support feet and underside ribs. Recessed channels or rib relief must give the splice a flat mating surface. The panels, joint and ribs require structural testing before this connection is accepted.

Use straps or manufacturer mounting feet for the electronics case. Do not drill through its floor just to mount it. Use a separate removable carrier for the wet bay. Through-bolted attachment is preferred to snap fits for the main load path. Reserve M3 for small sensor brackets and M4 for the deck joint, feet and equipment restraint. Exact bolt lengths depend on measured stack thickness; require at least two full threads past the locknut without sharp protrusions near tubing.

Route the retrieval tether into a two-point bridle attached to reinforced frame points, not the lid or thin printed sensor bracket. Put those points at the front support areas and keep the bridle low. It is a retrieval/station-keeping line, not a towing system. Printed tether brackets need proof testing and must be backed by the frame.

Keep battery mass low. Adjust box positions to keep the loaded platform level; no ballast is assumed. The tall wet bay is a packaging reserve, so minimize final height once actual parts fit. No stability claim is made from the drawing alone.

## 5. Dry electronics box

Use a purchased gasketed enclosure suitable for outdoor splash exposure and preferably a documented IP67-or-better product. An original box rating does not certify the modified assembly. Verify the exact part's rating, dimensions, gasket and cable entry method. For example, the Polycase WP-27F body is approximately 171 x 121 x 80 mm but its product page specifies IP65 and a mass of 0.90 lb; it is a size reference, not the selected IP67 enclosure.

Inside: a protected commercial 5 V USB power bank, microcontroller, ADC if required, SD logger, LED driver and pump driver. Strap the battery down. Put the low-level detector amplifier beside the detector rather than sending an unamplified photodiode signal along a long cable. Keep motor wiring away from detector wiring. Use removable internal mounting plates and labeled connectors.

Route electrical cables through correctly sized glands with external drip loops. Start with one detachable sensor/power harness if possible. Keep tubing entirely outside the dry electronics box. Desiccant and a humidity indicator are useful checks, but do not repair a leaking seal.

## 6. Wet bay and optical head

This bay contains the sample cell and its tubing. A printed splash cover can drain downward, while the optical cell has its own opaque light enclosure. A vented/drained wet bay is not a waterproof enclosure for bare electronics: protect the motor and detector electronics in separate sealed sub-enclosures or verify the complete protective arrangement. Do not place an exposed amplifier or pump motor beside an expected drip path.

Keep the same opaque optical head on the bench and buoy. Put the LED and filtered detector approximately at right angles to the fixed sample volume. Camera and photodiode remain alternatives until sensitivity, focus, saturation and noise are measured. Candidate long-pass filtering can pass non-target fluorescence; a positive reading alone does not establish cyanobacterial abundance.

The old open cuvette cradle is not a sealed flow cell. The pump stage needs a purchased flow-through cell or a separately designed and pressure/leak-tested cell cap. Its fittings, seals, optical windows and dead volume must be specified before tubing CAD is finalized. If this cannot be completed in time, retain manually loaded cuvettes for bench validation rather than improvising a leaking lake instrument.

Proposed sampling route: coarse intake guard -> flow cell -> peristaltic pump -> outlet. The pump is downstream to keep it out of the optical head's upstream flow. Suction-side leaks can introduce air and must be checked. Use a coarse debris guard rather than a filter that removes the organisms being measured. Keep the return outlet on the opposite side of the float from the intake, not beside it. Bench commissioning uses clean, adult-approved test liquid collected in a container; do not release calibration standards into a lake.

Flush with fresh sample, stop the pump, allow bubbles and electrical transients to settle, record LED-off and LED-on readings, and save the raw values and settings. Determine the actual flush volume, carryover, settle time and measurement repeatability experimentally. Do not use pump headline flow rate as measured delivered flow. Check whether results change after passage through the tubing and pump.

Adafruit 3910 is a candidate 5–6 V pump. Its published values are 500 mA, up to 100 mL/min, 104 g, 66.8 mm overall length, 3.7 mm mounting holes at 50 mm spacing, and 5 mm OD / 3.5 mm ID tubing. Confirm full head geometry and delivered pump before designing its bracket. Do not substitute Adafruit 1150 blindly; it is a different voltage product.

## 7. Power and logging

Start with a commercial protected 5 V USB power bank capable of at least 2 A continuous output; verify the real load and startup surge. Avoid a custom lithium charging circuit for this first prototype. A nominal 5,000 mAh power bank is usually specified at the internal cell voltage, not at 5 V output. Use labeled watt-hours and measured usable output to estimate runtime.

Proposed design budget: 0.75 W continuous electronics and 2.5 W pump at 25% duty gives about 1.38 W average before extra losses. With an illustrative 10 Wh usable output this is about 7.3 hours. These are assumptions, not achieved runtime. Initial acceptance is two continuous hours of logging with repeatable pump operation and no resets. Test power-bank automatic shutoff at idle and SD write/pump startup together. Select fuse and wire size from measured maximum load and the supply's protection; do not select a fuse from the 2 A label alone.

The controller drives the pump through a suitable transistor/driver with flyback protection, not directly from a GPIO. Keep all voltages within the microcontroller/ADC pin limits. Save timestamp, site/sample ID, raw detector readings, LED state, exposure/gain or ADC configuration, water temperature, pump/settle state and fault flags. Keep raw data even if a later correction is rejected. SD logging is primary; wireless transmission is optional.

## 8. Print request and fabrication constraints

Request PETG for the frame and black opaque material for the optical cover. Ask the printer about the actual material, build volume, orientation and settings before finalizing holes and joints. If the program only offers PLA, treat those parts as short bench/fit-test parts until their use conditions are reviewed. Leave the buoy out of hot cars and direct prolonged sun during prototype work.

Proposed parts: two deck panels, one splice, four broad feet, two equipment cradles, two tether brackets, one intake/outlet clamp set, one optical-head mount, and one dry-box internal mounting plate. The wet-bay cover and flow-cell details follow actual hardware. Do not print a 360 mm hollow ring merely because printing is free.

Start with one small fit coupon containing M3/M4 holes and the strap slot. Nominal initial clearances: M3 hole 3.4 mm, M4 hole 4.5 mm, 10 mm webbing slot 12 x 3 mm. These are design allowances, not calibrated printer tolerances. Ask for enough walls and local solid material around fasteners; do not assign a load rating from infill percentage. Avoid printed threads and thin upright snap tabs in the main structure.

The student confirmed Print Legion. Its current printer guide allows PLA and PETG, with other materials requiring program review. It specifies $50/kg of slicer-reported print mass plus shipping, charged against the recipient's grant. A 400 g package therefore implies $20 printing before shipping. Confirm your grant eligibility, actual slicer mass, printer build volume, and turnaround with the matched printer. No delivery date is promised by the public guide. Do not count AI-generated CAD as student design hours. Keep the prompt log and record actual student CAD work according to the applicable funding program rules.

## 9. Acceptance tests before lake use

These are proposed engineering checks for the prototype, not claims of passed tests or a formal biological research protocol. Obtain the relevant adult review before experimental data collection.

1. Fit check: close both covers, remove the battery, access SD, and disconnect the head without disturbing optical alignment. Glands and tubes must not collide with latches or straps.
2. Weigh the fully assembled, wetted unit with all retained sample water and tether attachments. Require <=2.0 kg for this ring. Measure freeboard at four compass points; minimum target 30 mm in still water and maximum difference 5 mm after load adjustment.
3. With dummy masses and no energized electronics, float for 60 minutes in a controlled tank. No sinking foam, loosening straps or progressive list. Record actual immersion and compare with the sizing calculation.
4. Splash test the empty closed dry case with absorbent indicators inside. Inspect all seams and glands before installing electronics. Follow the selected enclosure's limits; no unsupported immersion claim.
5. Test the tubing/cell with clean water for at least 30 minutes at normal pumping cycles, and check for leaks and bubbles. A leak must drain away from any unprotected electrical part and be detected on inspection. Do not intentionally dead-head an unrated cell.
6. In a safe shallow tank, test recovery from modest displacement/heel with dummy masses and gentle disturbances. No tip-over, submerged lid seam or loose module. Set the usable conditions from actual behavior; ring displacement alone does not prove stability.
7. On land, load the retrieval attachment with a measured 10 N pull for 10 seconds in its intended direction. No cracking, joint movement or strap slip >5 mm. This is an initial screen, not a rated towing strength.
8. Run the logger/pump for two hours. No resets, missing files, unintended idle shutdown, overheating or wet electronics. Save the power measurements.
9. Confirm LED-off/on stability, bubble/carryover checks and independent sensor validation before interpreting field readings as pigment differences.

Additional checks from the independent builder review:

10. Deck proof test on its four feet: load distributed dummy equipment to 2.5 kg total for 30 minutes on land, without electronics. Use a straightedge to measure deflection before/under/after loading. Initial targets: <3 mm loaded deflection, <1 mm permanent set after unloading, no cracks, joint opening, loose nuts or strap-slot damage. Adjust these proposed screens with the advisor if the print/material differs. Passing this screen is not a fatigue or transport rating.
11. Pump-off retention: mount intake, outlet, tubing and cell at their intended heights. With clean water, verify the optical measurement volume stays completely flooded for at least 60 seconds after pump stop. Check for siphoning, draining, bubbles and air entry over repeated cycles. If it fails, change routing or select an appropriate cell/valve arrangement and retest before using a timed measurement sequence.

## 10. Remaining decisions before print release

Confirm printing program/material/lead time; choose and measure the actual dry case and battery; fit the pump and complete optical head in the wet-bay reserve; choose the flow-cell solution; source the closed-cell ring; prove a small print fit; revise the mass budget. The frame layout can be modeled now, but final mounting holes, enclosure seals and fluid fittings must follow real parts.

`cad/prototype_v1_layout.scad` now supplies the proposed split-panel geometry, splice, feet, fit coupon and simple box keep-out volumes. Enclosure cradles, tether brackets, internal plate, plumbing and sensor mount are still design tasks; the two simple box volumes are not those products. Do not request the entire assembly as a solid print.

## Sources inspected

- Trelleborg, surface buoyancy materials and typical PE foam properties: https://www.trelleborg.com/marine-and-infrastructure/-/media/marine-systems/resources/brochures/downloads/surfacebuoyancy.pdf
- Polycase, WP-27F dimensions, mass and IP65 specification (size comparator): https://www.polycase.com/wp-27f
- Hammond, 1554 enclosure series (candidate family; exact SKU to choose): https://www.hammfg.com/electronics/small-case/plastic/1554
- Adafruit, pump 3910 technical details: https://www.adafruit.com/product/3910
- Print Legion printer guide: coordinate filament, slicer settings and shipping with the printer; no turnaround assumed: https://printlegion.hackclub.com/docs/printers
- USGS, algal fluorescence instrument selection and interference guidance: https://pubs.usgs.gov/publication/tm1D10/full
