# My 360 mm buoy idea

November 29, 2026. My [first ring](CIRCULAR_PLATFORM.md) was 300 mm across. Once I counted the battery and both boxes I wanted more room. This is the larger version I sketched out. I haven't floated it yet.

## 1. What I wanted to try

I'd start on the bench with a cuvette I fill by hand. Once I trust the readings, I'd move the same head onto the float. A pump could pull water through a sealed cell later. I'd use a tether to get it back and save the raw readings locally. No steering motors.

I had a short supervised test in calm fresh water near an accessible bank in mind. I'd keep it out of storms and offshore water, bring it in after each test and never leave it out unattended. The sizes below are space I set aside in CAD. I still have to check them against the parts.

## 2. Why I went with a ring

| Approach | Benefit | Cost / unresolved issue |
|---|---|---|
| Closed-cell foam ring plus small printed frame parts | Flotation remains independent of print porosity. I can ship small parts and change the frame | Needs a purchased or locally cut foam ring and straps |
| Fully printed hollow floating shell | Integrated appearance and custom shape | Large print volume, seals between segments, trapped leaks, printing/shipping time |
| Twin floats | Simple alternate platform if ring stock is unavailable | Different footprint from my round sketch |

I'd let a closed-cell foam ring do the floating. That way a tiny gap in a print can't sink a hollow hull. I'd use a split deck, a gasketed dry box and a separate wet bay that drains. Spray can only treat a surface. I still need gaskets, glands and leak checks, and I'd keep spray off the optics, sample path and gasket surfaces.

## 3. Dimensions and mass limit

| Item | Proposed envelope / dimension |
|---|---|
| Foam ring | 360 mm outside diameter, 180 mm opening, 60 mm thick |
| Material | Closed-cell PE / XLPE buoyancy foam. Verify density and actual shape |
| Deck | 320 x 160 mm assembled, 4 mm skin with 6 mm underside ribs and 8 mm support feet |
| Print segmentation | Two nominal 160 x 160 mm panels. Joints and fastening bosses must stay inside the confirmed printer envelope |
| Electronics box reserved envelope | 180 x 125 x 80 mm, centered approximately x = -65 mm, y = 0 |
| Wet bay reserved envelope | 110 x 100 x 110 mm, centered approximately x = +100 mm, y = 0 |
| Empty gap between nominal boxes | 20 mm. Reserve it for detachable cable routing, not a new PCB |
| Deck support locations | Four broad pads centered near x = +/-130 mm, y = +/-55 mm |
| Hardware target mass | 1.9 kg total or less. 2.0 kg maximum for this proposed ring |
| Nominal intake depth | Adjustable 50–150 mm below the measured waterline. Begin at 100 mm if water depth permits |

Both boxes fit on paper. Then there's the stuff that sticks out, like the glands, tube bends, flanges, latches, straps and cables. I'd make a cardboard mockup against the part drawings before deciding where to split the deck. I left extra height above the pump and optics until I can try them together.

For the 360/180/60 mm ring I get 4.580 L of foam volume. Using 1,000 kg/m³ for fresh water, here's how deep I'd expect it to sit.

| Total mass including foam, water and every component | Predicted draft | Foam freeboard |
|---|---|---|
| 1.5 kg | 19.6 mm | 40.4 mm |
| 1.8 kg | 23.6 mm | 36.4 mm |
| 2.0 kg | 26.2 mm | 33.8 mm |

I'm assuming a level ring with a rectangular cross section, no cutouts, no compression and no absorbed water. At 35 kg/m³ the foam alone would weigh about 160 g. I'll weigh the real ring. If it displaces less water or the whole setup goes over 2 kg, I'll resize it. This math can't tell me how it'll handle waves or tipping.

## 4. How I'd hold it together

- **Feet and straps.** I'd spread the load over four 55 × 40 mm feet. Four 10 mm straps go through slots at x = ±45 mm and y = ±70 mm, over the outer deck strip and around the foam. I don't want to rely on glue between PE and PETG. I'll check that the buckles clear the lids and seals and that the straps don't crush the foam or let pieces break off.
- **Middle joint.** The panels meet at x = 0. Underneath I'd use a 40 × 140 × 6 mm splice and four M4 bolts at x = ±12 mm and y = ±55 mm with washers and locknuts. The splice needs a flat seat clear of the ribs and feet. I'll load-test that joint first.
- **Boxes.** I'd use the dry box's own feet or straps so I don't drill through the floor. The wet bay gets its own removable carrier. I'd use through-bolts for the main load, M3 for small brackets and M4 for the joint, feet and equipment. I'll measure each stack so at least two full threads clear the locknut without leaving sharp ends near tubing.
- **Retrieval.** I'd attach a low two-point bridle to reinforced, frame-backed points near the front supports. I'd keep the load off the lid and sensor bracket and test the attachment on land. It's only for holding position and retrieval. I wouldn't tow with it.
- **Balance.** I'll keep the battery low, shorten the wet bay where I can and move the boxes to level the deck. I haven't budgeted for ballast.

## 5. What stays dry

I'd like a gasketed outdoor case with a documented IP67 rating or better. The Polycase WP-27F is about 171 × 121 × 80 mm and 0.90 lb, but it's IP65. I used it to picture the size. Once I add cable entries I'll have to test the modified case myself.

I'd strap down a protected 5 V USB power bank and use removable plates for the controller, ADC if needed, SD logger and LED and pump drivers. I'd put the amplifier right by the detector so the tiny signal doesn't have to travel down a long wire alongside a motor cable.

I'd label the connectors and try one detachable power and sensor harness with properly sized glands and drip loops. All tubing stays outside. A humidity indicator and desiccant can help me spot trouble, but I'll still need to fix any leak.

## 6. What gets wet

The cell and tubing go under a splash cover that drains downward. The optical head needs its own dark box. I'll seal the detector electronics and motor separately or test an equivalent protective setup. I won't put a bare amplifier or motor under a drip path.

In this sketch I was still choosing between a camera and a photodiode. I'd compare focus, sensitivity, noise and saturation with the LED and filtered detector around 90° apart. Other red light can pass the filter, so one positive reading won't tell me how many cyanobacteria are present.

My open cuvette holder would leak if I tried pumping through it. I'd need a flow-through cell or a pressure-tested, leak-tested cap. I need to know the fittings, seals, window positions and dead volume before I draw the plumbing. Until then I'll fill the cuvette by hand.

I'd run water through a coarse debris guard, the cell, then a peristaltic pump, then out the far side of the ring. I want to keep debris out without filtering away what I'm measuring. I'll check the suction side for air leaks. My first supervised bench checks would use clean water and a catch container. Standards never go into the lake.

I'd measure the actual flow, flush the cell, stop the pump, wait for bubbles and electrical noise to settle and save both LED readings and settings. I'll check carryover, flush volume, settling time and repeatability, including whether the tubing or pump changes the signal.

I was looking at the Adafruit 3910. Its listed specs are 5–6 V, 500 mA, up to 100 mL/min, 104 g, 66.8 mm overall, 3.7 mm holes spaced 50 mm apart and 5 mm OD / 3.5 mm ID tubing. I'll check the actual head before drawing its bracket. The 1150 runs at a different voltage.

## 7. How long could it run?

I'd start with a protected commercial 5 V USB pack rated for at least 2 A continuously. I'll check startup current and usable watt-hours. The 5,000 mAh on a pack usually refers to its internal cell voltage. I won't build my own lithium charger for this.

My rough math was 0.75 W for the electronics plus 2.5 W for a pump running a quarter of the time. That's about 1.38 W before other losses. With 10 Wh usable I'd get about 7.3 hours on paper. My first goal is two hours without a reset. I'll try an SD write at pump startup and see if the pack shuts off while idle. Wire and fuse choices depend on the actual peak load and supply protection.

I'll use a driver with flyback protection for the pump and keep the motor off the GPIO pins. I'll check the controller and ADC voltage limits. For each SD record I want the time, site or sample ID, raw reading, LED state, exposure and gain or ADC settings, water temperature, pump and settling state and any fault flags. I'll keep the raw data even if I drop a correction. Wireless can wait.

## 8. What I'd send to the printer

I'd ask for PETG for the frame and opaque black material around the optics. I'll check bed size, orientation and settings first. If I can only get PLA I'll use it for bench fit checks until the printer and I review the conditions. I'll keep the prototype out of hot cars and prolonged direct sun.

My list is two deck panels, one splice, four feet, two cradles, two tether brackets, intake and outlet clamps, an optical mount and a plate inside the dry box. I'll wait on the wet cover and cell until I have the parts. The foam ring stays off the printer.

I'd try a small coupon with a 3.4 mm hole for M3, 4.5 mm for M4 and a 12 × 3 mm slot for 10 mm webbing. I'll check the fit and ask for extra walls and solid material around bolts. I can't get a load rating from the infill percentage. I'll skip printed threads and thin upright snap tabs in the main structure.

My Print Legion notes listed PLA and PETG, with other materials needing review. At $50/kg of sliced mass, 400 g would cost $20 plus shipping against the grant. I'll check eligibility, weight, turnaround and bed size with the printer and keep records of my own design time.

## 9. My checks before any lake test

These are targets I want to discuss with my advisor before collecting data. None of these physical tests have passed yet.

1. Fit check: close both covers, remove the battery, access SD, and disconnect the head without disturbing optical alignment. Glands and tubes must not collide with latches or straps.
2. Weigh the fully assembled, wetted unit with all retained sample water and tether attachments. Require <=2.0 kg for this ring. Measure freeboard at four compass points. Minimum target 30 mm in still water and maximum difference 5 mm after load adjustment.
3. With dummy masses and no energized electronics, float for 60 minutes in a controlled tank. No sinking foam, loosening straps or progressive list. Record actual immersion and compare with the sizing calculation.
4. Splash test the empty closed dry case with absorbent indicators inside. Inspect all seams and glands before installing electronics. Follow the selected enclosure's limits. I won't assume it can be submerged.
5. Test the tubing/cell with clean water for at least 30 minutes at normal pumping cycles, and check for leaks and bubbles. A leak must drain away from any unprotected electrical part and be detected on inspection. Do not intentionally dead-head an unrated cell.
6. In a safe shallow tank, test recovery from modest displacement/heel with dummy masses and gentle disturbances. No tip-over, submerged lid seam or loose module. Set the usable conditions from actual behavior. Ring displacement alone does not prove stability.
7. On land, load the retrieval attachment with a measured 10 N pull for 10 seconds in its intended direction. No cracking, joint movement or strap slip >5 mm. This is an initial screen, not a rated towing strength.
8. Run the logger/pump for two hours. No resets, missing files, unintended idle shutdown, overheating or wet electronics. Save the power measurements.
9. Confirm LED-off/on stability, bubble/carryover checks and independent sensor validation before interpreting field readings as pigment differences.

**Two more checks from the builder review**

10. Deck proof test on its four feet: load distributed dummy equipment to 2.5 kg total for 30 minutes on land, without electronics. Use a straightedge to measure deflection before/under/after loading. Initial targets: <3 mm loaded deflection, <1 mm permanent set after unloading, no cracks, joint opening, loose nuts or strap-slot damage. Adjust these proposed screens with the advisor if the print/material differs. Passing this screen is not a fatigue or transport rating.
11. Pump-off retention: mount intake, outlet, tubing and cell at their intended heights. With clean water, verify the optical measurement volume stays completely flooded for at least 60 seconds after pump stop. Check for siphoning, draining, bubbles and air entry over repeated cycles. If it fails, change routing or select an appropriate cell/valve arrangement and retest before using a timed measurement sequence.

## 10. What's missing from the layout

The [OpenSCAD model](../cad/prototype_v1_layout.scad) has the two panels, splice, feet, coupon and blocks for the boxes. I still need to source the ring, weigh the hardware, choose a flow cell and work out the cradles, brackets, wiring plate, plumbing and sensor mount. I'll try the coupon before committing to any final holes or seals.

## Where I got the numbers

- Trelleborg, surface buoyancy materials and typical PE foam properties: https://www.trelleborg.com/marine-and-infrastructure/-/media/marine-systems/resources/brochures/downloads/surfacebuoyancy.pdf
- Polycase, WP-27F dimensions, mass and IP65 specification (size comparator): https://www.polycase.com/wp-27f
- Hammond, 1554 enclosure series (I still need to choose a model): https://www.hammfg.com/electronics/small-case/plastic/1554
- Adafruit, pump 3910 technical details: https://www.adafruit.com/product/3910
- Print Legion printer guide: coordinate filament, slicer settings and shipping with the printer. No turnaround assumed: https://printlegion.hackclub.com/docs/printers
- USGS, algal fluorescence instrument selection and interference guidance: https://pubs.usgs.gov/publication/tm1D10/full
