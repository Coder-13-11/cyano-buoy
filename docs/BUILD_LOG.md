# How I got from a buoy to a box on my desk

## November 29, 2026 · First sketches

I started with a removable optical cassette and a deck with two floats. I wanted to compare a camera and a photodiode without having to rebuild the whole thing, so the first CAD has a separate plate for each one.

The plan was to compare four spots on a lake. At this point I had a local Git repo and a bunch of ideas about what to measure. I hadn't taken any readings.

### What if the float was round?

My next sketch had four supports and a camera or sensor in the middle. I wanted to be able to lift the whole sensor out to test it on a desk. I also liked the idea of putting the sample in a dark chamber so I could control the distance the light traveled.

The [300 mm ring](../archive/float/docs/CIRCULAR_PLATFORM.md) looked fine until I added up what had to sit on it. Halfway underwater, it could support about 900 g total, including the ring itself. That was a rough calculation. I hadn't compiled this version in OpenSCAD or tested it in water.

### Making room for everything

The [next layout](../archive/float/docs/PROTOTYPE_V1_DESIGN.md) had a 360 mm ring, a 180 mm opening and 60 mm of foam. I split the deck into two 160 × 160 × 10 mm panels and kept the tubing separate from the dry electronics. I was aiming to keep the whole thing under 2 kg.

I was looking at Print Legion for the smaller parts. The rate in my notes was $50/kg plus shipping for PLA or PETG. I still needed an actual printer, slicer estimate and delivery date.

The assembly and five individual selections compiled in OpenSCAD WebAssembly 2025.03.25. The [mesh checks](../archive/float/docs/PROTOTYPE_V1_CHECKS.md) came back clean. The boxes in the Python/Pillow preview just showed how much space I needed to leave for the hardware.

A builder review gave me two more things to check. How much would the middle of the deck sag? And would the cell stay full once the pump stopped? Both were still on paper. I hadn't built the float, checked for leaks or tested a sensor.

## December 4, 2026 · Starting smaller

I can test the optics without the pump, battery or foam ring. That's how I ended up with the [bench reader](../README.md), a little fit gauge, rough models of the electronics and a first pass at USB logging. I still need to check the printed fit, noise, light leaks and sensitivity.

## What I'll keep with each test

I want to be able to come back a week later and figure out exactly what changed. I'll keep the date, setup, photos, raw filename, help I got and anything that went wrong, even for runs I end up leaving out of the results.
