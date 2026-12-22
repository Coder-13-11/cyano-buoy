# Building the bench reader

The [original A1 estimate](A1-estimate.csv) covers one bench reader and a fit gauge. The estimate is $109.91 for parts plus $63.09 for shipping, or $173.00 before tax. Prices are from December 4, 2026. Shipping is an allowance across suppliers. Replace it with actual quotes and mark parts already on hand before ordering.

The five print rows use each STL's solid volume, an assumed PLA density of 1.24 g/cm³ and $7.99 per kg. Each row rounds to cents. A slicer will give a better estimate with the intended infill, supports and brim. Buying a whole spool instead brings the original cash budget to $180.00. The PCB price covers the minimum lot of five bare boards. Upload the [Gerbers](../hardware/cyano/gerbers.zip) to the [quote page](https://cart.jlcpcb.com/) to price this design.

Check whether the cuvette includes a suitable cap. A separate cap is outside this estimate. The build assumes access to a printer, calipers, a soldering station, fine tweezers, solder, flux, wire strippers and a multimeter.

## Lab access for validation

Confirm access to a documented nonliving pigment reference, a suitable reference fluorometer, thermometer, volumetric pipette and filler, clean sample containers, gloves, labels, and eye protection with the lab. These items are outside the parts purchase for the first build.

| Item | Listed purchase or access cost in USD |
| --- | ---: |
| [Cayman #45958 nonliving C-phycocyanin, 1 mg](https://www.caymanchem.com/product/45958) | $32.00 plus [published U.S. standard overnight shipping](https://www.caymanchem.com/faq/how-much-will-shipping-cost) of $46.00. Confirm the lot documentation and matching blank with the lab. |
| [UF fluorescence spectrophotometer](https://geology.ufl.edu/research-and-facilities/facilities/hydrogeochemistry-laboratory/hydrogeochemistry-laboratory-analysis-prices/) | $35/hour external academic or $50/hour external market. Access and applicable rate are unconfirmed. |
| [Digital lab thermometer](https://www.carolina.com/lab-thermometers/digital-pocket-thermometer/745360.pr) | $25.95 |
| [1 mL Class A pipette](https://www.thelabstockroom.com/products/class-a-graduated-borosilicate-glass-volumetric-pipette) and [12 glass vials](https://www.carolina.com/lab-supplies-and-equipment/lab-glass-plasticware/lab-dishes/10261.ct?viewIndex=24&viewSize=12) | $16.89 + $26.30 = $43.19 |
| [Nitrile gloves](https://www.homedepot.com/p/330438900), [dry labeling tape](https://www.target.com/p/-/A-13356386), and [splash goggles](https://www.carolina.com/lab-eye-protection/goggles-economy-chemical-splash/646706B.pr) | $2.98 + $2.99 + $5.35 = $11.32 |

## Fit check

Start with the gauge. Use the same opaque black filament, extrusion settings and orientation as the main print. Try a 0.4 mm nozzle, 0.2 mm layers, four walls, five solid layers on top and bottom and 20–25% infill. Check for sag in the side openings. Don't force the glass.

| Item | Expected size in mm | Opening in mm |
| --- | --- | --- |
| Cuvette | 12.5 square, 45 tall | 13.1 square |
| Capped cell | Up to 16 square and 49.5 total height | 16.4 square and 50 above seat |
| Filter | 12.5 diameter, 3 thick | 13.4 wide, 3.8 thick |
| LED | 5 diameter | 5.6 square |
| BPW34 | 5.4 wide, 4.3 tall | 6.4 wide, 5.1 tall |

Print the hood with its outside top on the bed. Check the 19 mm USB opening in the slicer. Remove any support that would block an optical port. Shine a light through each opening to check the path. Both should line up 15 mm above the cell floor.

## Assemble it

1. Fit the LED from the front and the photodiode from the right. The sensitive face points toward the cuvette. Mark the leads before covering them. Hold them with opaque tape outside the light paths.
2. Lower the glass filter into the narrow slot. Place the keeper over it and tape the top. Keep the cuvette well clear.
3. Place the head between the base rails. Install the controller at the front right, USB toward the side wall. Put the ADC toward the back. Check the actual plug with the board loose before attaching the insulating tape. Keep wires away from the hood skirt.
4. Use the pin names in the table. Keep detector leads short. Check diode polarity from the component drawings and check for a short between power and ground before connecting USB.
5. Cover onboard LEDs with opaque tape and leave the USB connector accessible. Make sure the cap clears the hood without pressing on the glass.

| Connection | Destination |
| --- | --- |
| XIAO 3V3, GND | ADC VIN and GND, amplifier supply and common return |
| XIAO D2, GPIO28 | LED switch through 4.7 kΩ |
| XIAO D4, GPIO6 | SDA |
| XIAO D5, GPIO7 | SCL |
| ADS1115 ADDR | GND for 0x48 |
| ADS1115 A0, A1 | U1 pin 7 and buffered reference on pin 1 |
| Photodiode anode, cathode | U1 pin 1 and pin 6 respectively |

The 10 kΩ and 2.2 kΩ divider should give about 0.595 V at pin 3 on a 3.3 V supply. Check the same voltage on pins 1, 2 and 5. A 330 kΩ resistor and 22 pF capacitor in parallel connect pins 6 and 7. With the detector covered, check pin 7 for saturation before interpreting any readings. The LED uses a switched resistor. Its actual current depends on the LED and supply.

## First readings

Use a dry bench. Fill and cap the cell away from the electronics and wipe its outside. Use only a documented, nonliving reference and its matching blank, with the school's approval. Use clean water for a first mechanical check. Mark one side so the cell always goes back the same way.

Save the USB serial output on the computer. Each run has 12 pairs. Each half is the mean of four conversions after a 20 ms settling delay. Reject clipped or incomplete runs. Report the median on-minus-off value in mV. The firmware uses 0.0625 mV per count. A negative value can be a useful clue, so keep it.

First cover the photodiode. Any persistent LED-dependent signal now points to electrical coupling or incomplete covering. Next compare a blank in dim and bright room light. Then remove and reinsert the same cell three times. Compare that spread with the change between blank and reference. If they're close, fix the source of variation before buying a more expensive ADC.

Save run ID, date, time, temperature, cell ID, orientation, fill height and any changes. Treat the 12 pairs as one reading. Use fresh preparations for validation and report bias and absolute error separately. Without a known standard, report relative response only. A longpass filter admits other red light too. The sensor can't establish species, toxin level or water safety.

[Seeed pin map](https://wiki.seeedstudio.com/XIAO-RP2040/) · [ADC breakout](https://learn.adafruit.com/adafruit-4-channel-adc-breakouts/pinouts) · [ADS1115 datasheet](https://www.ti.com/lit/ds/symlink/ads1115.pdf) · [USGS interference guidance](https://pubs.usgs.gov/publication/tm1D10/full)
