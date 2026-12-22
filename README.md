# Cyno Buoy

I started out sketching a buoy that could take its own water samples. Somehow the first thing I need to figure out is whether I can put a tiny glass cuvette back in the same spot twice.

If I take the same sample out, put it back in and get a totally different number, how am I supposed to tell whether two spots on a lake are actually different?

So for now I'm building **Cyano V1**, a little USB reader that sits on my desk. I want to see how small a change in phycocyanin fluorescence I can pick up consistently. The float can wait.

![FreeCAD assembly with the hood hidden, showing the cuvette on the left and USB opening on the right](docs/screenshots/assembly-window.jpg)

[Full assembly STEP](cad/reader/Reader-with-electronics.step) · [FreeCAD source](cad/reader/CyanoV1.FCStd) · [Bill of materials](BOM.csv) · [Original A1 estimate](docs/A1-estimate.csv) · [Journal](JOURNAL.md) · [Drill file](hardware/cyano/gerbers/cyano.drl) · [Build notes](docs/build.md) · [Firmware](firmware/main.py)

I ordered the A1 board. The next big question is whether everything actually fits. The original case is 78 × 54 × 57.4 mm with the hood on. Those blocks in the CAD stand in for the electronics, so I'm checking the real USB plug, wires and cuvette cap before I stick anything down.

The parts list is a budget snapshot. I already have the XIAO and USB cable. The [build notes](docs/build.md) explain why the earlier estimate was different.

## Why the detector faces sideways

I put the BPW34 photodiode around the corner from the amber LED. The LED shines through one side of the cuvette and the detector looks in through the next side, 90° away. There's a 630 nm longpass filter in front of the detector to cut down the light coming straight from the LED.

I take a reading with the LED off, turn it on and subtract the first reading from the second. The annoying part is that scattered LED light also disappears when I switch the LED off. That means it can sneak into the difference right along with the fluorescence.

That's why [my first two checks](docs/build.md#first-readings) are a covered detector and a blank. For now all I get is a change in millivolts. I can't tell which species are in the water, whether there are toxins or whether it's safe.

## Inside the reader

| Part | Files | What to check |
| --- | --- | --- |
| Enclosure | [Fit gauge](cad/reader/Print/00_Fit_gauge.stl) · [Print plate](cad/reader/CyanoV1-Plate.3mf) · [Individual STLs](cad/reader/Print) | Check the glass, LED and detector in the gauge before printing the case. |
| Optical head | [STEP](cad/reader/02_Optical_head.step) · [Dimensions and print settings](cad/reader/START-HERE.txt) | Both light paths cross 15 mm above the cuvette floor. Check the cap with the hood closed. |
| Carrier A1 | [KiCad project](hardware/cyano/cyano.kicad_pro) · [Board](hardware/cyano/cyano.kicad_pcb) · [Gerbers and drills](hardware/cyano/gerbers.zip) | The 32 × 45 mm board uses a 3.3 V supply. Wire the modules by label. |
| USB logging | [MicroPython](firmware/main.py) · [Simulated tests](tests/test_reader.py) | Each run produces 12 pairs. Save the header and all 12 rows together. |

### A1 board

![KiCad PCB Editor showing the A1 carrier, copper tracks and module outlines](docs/screenshots/pcb-window.jpg)

The two rows of holes in the middle look just like spots for headers. **The pin order is different.** I'm mounting the XIAO RP2040 and ADS1115 on insulating pads and wiring each pin by name. Soldering the modules straight into those holes would put the wrong signals together.

### Signal path

![KiCad Schematic Editor showing the photodiode amplifier, module connections and LED switch](docs/screenshots/schematic-window.jpg)

I'm using both halves of the MCP6002. One holds the reference near 0.595 V and the other turns the photodiode current into a voltage. The ADS1115 compares that signal on A0 with the reference on A1.

[Schematic](hardware/cyano/cyano.kicad_sch) · [Pin connections](hardware/cyano/connections.csv) · [Board checks](hardware/cyano/README.md)

## How I plan to take the first reading

1. I'll go through the [assembly and power checks](docs/build.md#assemble-it) and keep the detector covered.
2. I'll put [main.py](firmware/main.py) on the XIAO RP2040 running MicroPython, open a USB serial console and reset the board.
3. As soon as the CSV header shows up, I'll type `covered_01` and hit Enter. There's no visible prompt, so it can look like the board froze.
4. I'll save the whole run, including the header. If I see `clip=1` or the run ends early, I'll set it aside. Otherwise I use the median of the 12 `delta_mV` values as one reading.

I keep the [software and board checks](hardware/cyano/README.md#checks-i-can-run-from-the-repo-root) with the wiring notes. I'll still need the real reader to check light leaks, noise and sensitivity.

[Build log](docs/BUILD_LOG.md) · [Enclosure source](cad/reader/build.py) · [Onshape](https://cad.onshape.com/documents/fa26c5fcbf3aa036ca43b9e7/w/6e625fb1fb1a4170f8710907/e/12e081facb7c92317ee7116d) · [Earlier float sketches](archive/float) · [Credits](CREDITS.md)
