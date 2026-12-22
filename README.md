# Cyno Buoy

**Cyano V1** is the USB-powered bench reader for Cyno Buoy. The first thing I want to find out is how much the reading changes when I take out a cuvette and put it back. If moving the same sample changes the reading as much as changing the sample, there's no point putting the sensor on a buoy yet.

![FreeCAD assembly with the hood hidden, showing the cuvette on the left and USB opening on the right](docs/screenshots/assembly-window.jpg)

[Full assembly STEP](cad/reader/Reader-with-electronics.step) · [FreeCAD source](cad/reader/CyanoV1.FCStd) · [Bill of materials](BOM.csv) · [Original A1 estimate](docs/A1-estimate.csv) · [Journal](JOURNAL.md) · [Drill file](hardware/cyano/gerbers/cyano.drl) · [Build notes](docs/build.md) · [Firmware](firmware/main.py)

The case measures 78 × 54 × 57.4 mm with the hood on. The CAD uses simplified shapes for the electronics. I still need to print the parts, solder the board and measure the response to a known phycocyanin reference.

## Why the detector faces sideways

A yellow LED shines into a square glass cuvette. The BPW34 photodiode looks through the adjacent window, at 90° to the beam. That keeps it out of the direct beam. A 630 nm longpass filter sits between the glass and the detector to reduce the amount of yellow light that gets through.

The reader takes one measurement with the LED off and another with it on. Subtracting the two helps with background light, but scattered LED light can still show up in the difference. That's why the [first checks](docs/build.md#first-readings) start with the detector covered and then a blank. The result is a voltage change in millivolts. It can't establish toxin levels or water safety.

## Inside the reader

| Part | Files | What to check |
| --- | --- | --- |
| Enclosure | [Fit gauge](cad/reader/Print/00_Fit_gauge.stl) · [Print plate](cad/reader/CyanoV1-Plate.3mf) · [Individual STLs](cad/reader/Print) | Check the glass, LED and detector in the gauge before printing the case. |
| Optical head | [STEP](cad/reader/02_Optical_head.step) · [Dimensions and print settings](cad/reader/START-HERE.txt) | Both light paths cross 15 mm above the cuvette floor. Check the cap with the hood closed. |
| Carrier A1 | [KiCad project](hardware/cyano/cyano.kicad_pro) · [Board](hardware/cyano/cyano.kicad_pcb) · [Gerbers and drills](hardware/cyano/gerbers.zip) | The 32 × 45 mm board uses a 3.3 V supply. Wire the modules by label. |
| USB logging | [MicroPython](firmware/main.py) · [Simulated tests](tests/test_reader.py) | Each run produces 12 pairs. Save the header and all 12 rows together. |

### A1 board

![KiCad PCB Editor showing the A1 carrier, copper tracks and module outlines](docs/screenshots/pcb-window.jpg)

The XIAO RP2040 and ADS1115 sit on insulating pads. The two rows of holes in the middle are for short wires. Their order differs from the module headers, so soldering the modules straight into those rows would connect the wrong pins.

### Signal path

![KiCad Schematic Editor showing the photodiode amplifier, module connections and LED switch](docs/screenshots/schematic-window.jpg)

One half of the MCP6002 buffers a reference near 0.595 V. The other half converts photodiode current into a voltage. The ADS1115 measures the difference between that output on A0 and the reference on A1.

[Schematic](hardware/cyano/cyano.kicad_sch) · [Pin connections](hardware/cyano/connections.csv) · [Board checks](hardware/cyano/README.md)

## First run

1. Follow the [assembly and power checks](docs/build.md#assemble-it). Keep the detector covered for the first run.
2. Copy [main.py](firmware/main.py) onto a XIAO RP2040 running MicroPython. Connect over USB, open a serial console and reset the board.
3. When the CSV header appears, type `covered_01` and press Enter. The program waits for a run ID without printing a prompt.
4. Save the output. If any row has `clip=1` or the run stops early, set the whole run aside. For a complete run, use the median of the 12 `delta_mV` values.

## Checks without hardware

Run these from the repository root with Python 3.10 or newer.

```sh
python3 tests/check_sources.py
python3 tests/check_board.py
python3 tests/test_reader.py
```

These compare the schematic with the pad list, check the exported copper and drills, and simulate the ADC. They can't measure light leaks or sensitivity.

[Build log](docs/BUILD_LOG.md) · [Enclosure source](cad/reader/build.py) · [Onshape](https://cad.onshape.com/documents/fa26c5fcbf3aa036ca43b9e7/w/6e625fb1fb1a4170f8710907/e/12e081facb7c92317ee7116d) · [Earlier float sketches](archive/float)
