# Cyano V1

I want to see how much a small reader can pick up from phycocyanin, a pigment found in cyanobacteria. My first question is pretty simple. If I take the same cuvette out and put it back, how much does the reading change?

This is a **bench prototype**. The case is 78 × 54 × 57.4 mm. The first version runs off USB and logs readings to a laptop. I still need to print it, check the wiring and take real measurements.

![Full CAD assembly with the hood on and off](docs/assembly.png)

A yellow LED shines through one side of a square cuvette. A photodiode looks in from the side at 90° through a red longpass filter. The reader measures the difference between the LED being off and on. Stray light can also change that number. It can't tell you whether water is safe or how much toxin is present.

## How to try it

1. Print the [fit gauge](cad/reader/Print/00_Fit_gauge.stl). Check the cuvette, filter, LED and photodiode before printing the [full plate](cad/reader/CyanoV1-Plate.3mf).
2. Check the [parts list](BOM.csv) and [assembly notes](docs/build.md). Print all four parts in opaque black. Keep the electronics dry.
3. Copy [main.py](firmware/main.py) to a XIAO RP2040 running MicroPython. Open the USB serial console and reset the board.
4. Put in a capped water blank, close the hood, type `blank_01` and press Enter. Save the header and 12 rows on the laptop. Use a fresh ID each time. See [first readings](docs/build.md#first-readings) for the checks.

## Board and wiring

The 32 × 45 mm carrier holds the amplifier and LED switch. The XIAO and ADS1115 sit on insulating pads and connect with short wires. Match the printed labels. The rows of holes have a different order from the pins on the modules.

[KiCad project](hardware/cyano/cyano.kicad_pro) · [Schematic](hardware/cyano/cyano.kicad_sch) · [Gerbers and drill file](hardware/cyano/gerbers.zip) · [Checks before ordering](hardware/cyano/README.md)

![Actual front and back copper with pad locations](docs/pcb.png)

![Wire map for the controller, ADC, LED and photodiode](docs/wiring.png)

## Design files

- [Full assembly including electronics](cad/reader/Reader-with-electronics.step) · [Onshape enclosure](https://cad.onshape.com/documents/fa26c5fcbf3aa036ca43b9e7/w/6e625fb1fb1a4170f8710907/e/12e081facb7c92317ee7116d)
- [Individual STEP files and source](cad/reader) · [Print files](cad/reader/Print) · [Print settings](cad/reader/START-HERE.txt)
- [Build log](docs/BUILD_LOG.md) · [Earlier platform ideas](docs/PROTOTYPE_V1_DESIGN.md)

The assembly uses simplified shapes for the electronics. The wires, solder joints and exact shape of the USB plug still need a physical fit check. The earlier platform files are here for reference.

Run `python3 tests/test_reader.py` to check the reading and error handling with a simulated ADC. Run `python3 cad/reader/build.py` to regenerate the CAD and check the meshes and clearances. Both scripts use the Python standard library.
