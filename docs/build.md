# How I plan to put the reader together

My [December 4 estimate](A1-estimate.csv) came to $109.91 for the A1 parts and fit gauge, plus $63.09 for shipping. That's $173 before tax. I guessed at shipping because the parts were coming from several places. The [saved BOM](../BOM.csv) is a later snapshot at $184.91. I already have the controller and USB cable, so I won't buy those twice.

Why are there five tiny PLA prices? I counted just the plastic in each part, using the solid STL volume, 1.24 g/cm³ and $7.99/kg, rounded to cents. A whole spool brought that first budget to $180. The actual print depends on walls, infill, brim and supports. The PCB quote covers the minimum five bare boards. I used the [Gerbers](../hardware/cyano/gerbers.zip) for the [board quote](https://cart.jlcpcb.com/).

I still need to check whether the cuvette comes with a cap that fits. I didn't price a separate one. I'm also assuming I can use a printer, calipers, a soldering station, fine tweezers, solder, flux, wire strippers and a multimeter.

## Lab access for validation

I'll check what the lab can provide before buying anything here. I need a documented nonliving pigment reference and matching blank, a reference fluorometer, a thermometer, a volumetric pipette with a filler, clean containers, gloves, labels and eye protection. I kept these estimates separate from the build because I don't know yet what I'll have access to.

| Item | Listed purchase or access cost in USD |
| --- | ---: |
| [Cayman #45958 nonliving C-phycocyanin, 1 mg](https://www.caymanchem.com/product/45958) | $32.00 plus [published U.S. standard overnight shipping](https://www.caymanchem.com/faq/how-much-will-shipping-cost) of $46.00. Confirm the lot documentation and matching blank with the lab. |
| [UF fluorescence spectrophotometer](https://geology.ufl.edu/research-and-facilities/facilities/hydrogeochemistry-laboratory/hydrogeochemistry-laboratory-analysis-prices/) | $35/hour external academic or $50/hour external market. Access and applicable rate are unconfirmed. |
| [Digital lab thermometer](https://www.carolina.com/lab-thermometers/digital-pocket-thermometer/745360.pr) | $25.95 |
| [1 mL Class A pipette](https://www.thelabstockroom.com/products/class-a-graduated-borosilicate-glass-volumetric-pipette) and [12 glass vials](https://www.carolina.com/lab-supplies-and-equipment/lab-glass-plasticware/lab-dishes/10261.ct?viewIndex=24&viewSize=12) | $16.89 + $26.30 = $43.19 |
| [Nitrile gloves](https://www.homedepot.com/p/330438900), [dry labeling tape](https://www.target.com/p/-/A-13356386), and [splash goggles](https://www.carolina.com/lab-eye-protection/goggles-economy-chemical-splash/646706B.pr) | $2.98 + $2.99 + $5.35 = $11.32 |

## Fit check

I'd rather find out the glass doesn't fit after printing a tiny gauge than after printing the whole box. I'll use the same opaque black filament, settings and orientation for both. My starting point is a 0.4 mm nozzle, 0.2 mm layers, four walls, five solid layers at the top and bottom and 20–25% infill. I'll check the side openings for sag and stop if I have to push on the glass.

| Item | Expected size in mm | Opening in mm |
| --- | --- | --- |
| Cuvette | 12.5 square, 45 tall | 13.1 square |
| Capped cell | Up to 16 square and 49.5 total height | 16.4 square and 50 above seat |
| Filter | 12.5 diameter, 3 thick | 13.4 wide, 3.8 thick |
| LED | 5 diameter | 5.6 square |
| BPW34 | 5.4 wide, 4.3 tall | 6.4 wide, 5.1 tall |

I'll put the hood upside down with its roof on the bed and check the 19 mm USB opening in the slicer. Once any support is out of the way, I'll shine a light through each port. The two paths should cross 15 mm above the bottom of the cell.

## Assemble it

1. I'll mark the leads while I can still see them. The LED goes in from the front and the photodiode from the right, with its sensitive side facing the glass. I'll tape the backs and leave both light paths clear.
2. The glass filter slides into the narrow slot. I'll put the keeper on top and tape it down, leaving room for the cuvette.
3. The head sits between the rails. The controller goes at the front right with USB facing out and the ADC goes at the back. I'm trying the actual cable before I stick either board down. The hood needs to clear all the wires.
4. I'll wire by pin name using the table below, keep the detector wires short and check both diodes against their drawings. Before USB power I'll check for shorts between power and ground.
5. I'll cover the little LEDs on the boards and leave the USB port clear. If the hood presses on the cap, I'll stop and check the fit.

| Connection | Destination |
| --- | --- |
| XIAO 3V3, GND | ADC VIN and GND, amplifier supply and common return |
| XIAO D2, GPIO28 | LED switch through 4.7 kΩ |
| XIAO D4, GPIO6 | SDA |
| XIAO D5, GPIO7 | SCL |
| ADS1115 ADDR | GND for 0x48 |
| ADS1115 A0, A1 | U1 pin 7 and buffered reference on pin 1 |
| Photodiode anode, cathode | U1 pin 1 and pin 6 respectively |

With 3.3 V in, I'm looking for about 0.595 V at pin 3 from the 10 kΩ and 2.2 kΩ divider. Pins 1, 2 and 5 should be close to that too. The 330 kΩ resistor and 22 pF capacitor sit in parallel between pins 6 and 7. I'll cover the detector and check that pin 7 isn't stuck near a supply rail. The LED has a switched series resistor, so its current depends on the actual LED and supply.

## First readings

I'm keeping the bench dry. I'll fill and cap the cuvette away from the electronics, wipe the outside and mark one side so I always put it back the same way. Clean water is enough for a fit check. For measurements I'll stick with a documented nonliving reference and matching blank approved by my school.

I'll save the USB serial output on my computer. Each run has 12 pairs. For each half of a pair the reader waits 20 ms and averages four conversions at 0.0625 mV per count. I'll reject clipped or incomplete runs and keep the sign on the rest. A negative number is worth investigating. The median of the 12 on-minus-off differences gives me **one reading** in mV.

Here's the order I'm trying so I can tell what went wrong.

1. **Cover the photodiode.** If the LED still changes the reading, I'll check for electrical pickup or a gap in the cover.
2. **Leave a blank in place.** I'll change the room lighting. A jump here would make me check the seams.
3. **Take the same cell out and put it back three times.** If the spread is about as big as the difference between my blank and reference, I'll work on the fit and stray light before spending money on a different ADC.

I'll save the run ID, date, time, temperature, cell ID, orientation, fill height and anything I changed. I'll use fresh preparations for validation and report bias and absolute error separately. Until I have a known standard, I'll stick to relative readings. Other red light gets through the filter too, so I can't use this to identify a species, measure toxins or say the water is safe.

[Seeed pin map](https://wiki.seeedstudio.com/XIAO-RP2040/) · [ADC breakout](https://learn.adafruit.com/adafruit-4-channel-adc-breakouts/pinouts) · [ADS1115 datasheet](https://www.ti.com/lit/ds/symlink/ads1115.pdf) · [USGS interference guidance](https://pubs.usgs.gov/publication/tm1D10/full)
