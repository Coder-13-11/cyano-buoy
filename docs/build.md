# Building the bench reader

First, compare the parts on hand with the [BOM](../BOM.csv). Ownership is unconfirmed. Some links point to a supplier search, so match the value and package before ordering. Borrow a cell first if possible.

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
