# How I'd build the float

I'm keeping this plan around for after the bench tests. I want a tethered float that I can pull back in and a sensor I can take off without rewiring everything. The foam holds it up. The PETG panels, feet and bolted splice hold the two boxes in place.

My [drawing and numbers](PROTOTYPE_V1_DESIGN.md) assume a 360 mm ring with a 180 mm hole and 60 mm of foam. I'm aiming for 1.9 kg or less, with 2 kg as my proposed limit. I'll need real measurements, hand tools, a scale, a ruler and a supervised clean-water setup. I'll keep my fair plan and records of outside help separately.

## 1. Try cardboard before plastic

- [ ] Pick a gasketed case and protected 5 V USB power bank. Record model numbers, usable inside space, outside dimensions, ratings and actual weight in my [parts list](../hardware/prototype_v1_bom.csv) and [mass budget](../hardware/prototype_v1_mass_budget.csv).
- [ ] Cut paper outlines for the detector, filter, cell and pump. Add spacers for height. The boards alone won't tell me if the lid shuts.
- [ ] Try both boxes, fittings, glands, tube bends, straps and cables on 320 × 160 mm of cardboard. Take top and side photos with a ruler and try opening both lids.
- [ ] Decide how to seal the flow cell before drawing fittings. Until then I'll load cuvettes by hand.
- [ ] Add up the wet weight. Over 2 kg means I need a bigger ring or lighter parts.

## 2. Try one small print

- [ ] Ask the Print Legion printer about PETG, bed size, dispatch and cost. My old estimate used $50/kg plus shipping. I need space for the brim around both 160 × 160 mm panels.
- [ ] Try `part="coupon"` in [OpenSCAD](../cad/prototype_v1_layout.scad) first. Measure how M3 and M4 bolts and the 10 mm strap fit before changing the holes.
- [ ] Start the slicer discussion with at least four walls and six top and bottom layers. Check orientation, bridges and solid areas around bolts with the printer.
- [ ] Finish the cradles, intake clamps and reinforced tether mounts from the mockup. Leave a flat spot for the splice.
- [ ] Export each part separately. Save the plastic weight, support material and time. The full assembly includes foam and empty space drawn as solid blocks, so printing it would be a pretty expensive mistake.

If the prints arrive late I'll keep working on the bench tests.

## 3. Find out how much the deck bends

- [ ] Weigh and measure the closed-cell ring. If I can't buy it precut, I'll have an experienced adult or shop cut the 360/180 mm ring from 60 mm stock.
- [ ] Bolt the splice and four feet down with washers and locknuts. Strap the foam in without crushing it.
- [ ] On land, support the deck on its four feet. Gradually bring the distributed dummy load to 2.5 kg for 30 minutes. My first targets are under 3 mm of sag, under 1 mm remaining after unloading and no cracks, loose fasteners or gaps in the joint.
- [ ] With the power off and dummy loads secured, test the intended total mass in a controlled tank for 60 minutes. Measure the exposed foam at four points. I'm looking for at least 30 mm at each point and no more than 5 mm difference after balancing.
- [ ] Stop if it keeps leaning or something comes loose. Recheck weight, shape and compression. Record how it recovers from a small tilt and how the retrieval attachment handles the pull test in the design notes.

## 4. Keep the electronics dry

- [ ] Put the battery, controller, ADC, logger and protected drivers on a removable plate. Separate motor wiring from the detector leads.
- [ ] Match the glands to the cable jackets, add strain relief and drip loops and keep tubing outside the dry case.
- [ ] Splash-test the closed case with absorbent indicators inside and all electronics removed. Check every seam and gland. If water gets through I'll fix the seal and repeat the test.
- [ ] Once it's dry and passes, check supply voltage, peak startup current and SD writes together.
- [ ] Log power, faults and idle shutoff during a two-hour run. Use measured usable energy and load to update the runtime estimate.

## 5. Check what happens when the pump stops

- [ ] Try the matched LED, filter and detector with manual loading before mounting a sealed cell.
- [ ] Run clean water from the intake through the cell and pump into a catch container. Measure the volume in the tubing and cell and compare the actual flow with the pump specs.
- [ ] Cycle for 30 minutes. Inspect seals, tubing, motor and amplifier protection and drainage. Keep liquid away from exposed circuitry.
- [ ] Set the real inlet and outlet heights. After each stop the optical window should stay completely flooded for at least 60 seconds. Look for bubbles, siphoning and drain-down.
- [ ] Use blank and carryover checks to set flushing and settling times. Keep the raw files, preparation IDs and session IDs.
- [ ] Wait for sensor validation, local approvals and supervision before fitting the depth clamp and separated return for a field pilot. Never discharge pigment standards into a lake.

## 6. Put it back together and check again

- [ ] Weigh and balance the complete wet setup. Repeat any load, leak and power checks affected by changes.
- [ ] Update my drawings, CAD, BOM, photos and records of help. Keep the original data separate from cleaned copies.
- [ ] Leave time before the fair to explain what worked and what didn't. I'm leaving propulsion out of this version.

These boxes are still open. So far I have a compiled layout and a plan for testing it.
