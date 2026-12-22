# My first round buoy

On November 29 I sketched a ring with four spokes and a sensor right in the middle. I wanted to be able to lift that sensor out and run the same test on my desk.

## Where everything would go

- I'd use a closed-cell foam ring under the carrier and put a gasketed case in the center. I'd keep the battery low and skip the tall mast.
- I'd put the sample in a dark chamber inside the dry unit. The LED and the filtered detector would look through adjacent sides at about 90°. I was still deciding between a camera and a photodiode.
- I'd load the cuvette by hand first. A pump would need a separate sealed flow cell. The cradle in this sketch is open.
- That way I can use the same head on the desk and on the float without putting LEDs underwater.

## How much could it actually hold?

My starting dimensions were 300 mm across, a 180 mm opening, 40 mm of foam and a 5 mm carrier. I left a 130 × 100 mm tray for a case I estimated at 120 × 90 × 60 mm.

For a ring with a rectangular cross section, I get `π/4 × (0.300² − 0.180²) × 0.040 ≈ 0.00181 m³`. That's about 1.81 L. Halfway underwater in fresh water, that gives me roughly **0.90 kg for everything**, including the foam. The frame, battery and electronics all come out of that allowance.

Cutouts, the actual foam shape and the amount I want above water all matter. I still need to weigh everything, check balance and go bigger or lighter if needed. That's why I tried a [larger ring](PROTOTYPE_V1_DESIGN.md).

## What I hadn't figured out yet

The 300 mm carrier is too big for a lot of printers. I split the preview into quarters but hadn't drawn joints. I still needed to pick the material, measure the case, battery, optics and tubing, find the center of gravity and figure out the straps, tether and strain relief.

I'd also need to check camera focus if I used one, work out flushing and bubbles, and test stability under load and the case seals with adult supervision. My original picture was a sketch. I hadn't compiled this particular model in OpenSCAD yet.
