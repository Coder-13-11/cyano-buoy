# Optical carrier A1

This is a 32 × 45 mm, two-layer board for hand soldering. The two modules sit on insulating pads and use short point-to-point wires. The long rows are wire pads. Don't solder the modules onto them as headers.

Open [cyano.kicad_pro](cyano.kicad_pro) in KiCad 10 with the local libraries beside it. Use the [schematic](cyano.kicad_sch), [Schematic Editor screenshot](../../docs/screenshots/schematic-window.jpg), and [pin list](connections.csv). Board coordinates start at the upper left, with Y increasing toward the USB end. On the silkscreen, V means 3.3 V, G means ground, AD means ADDR, DA means SDA and CL means SCL.

## What to check before ordering

- The A1 board uses the **SOIC-8** MCP6002-I/SN and **SOT-23** MMBT3904LT1G. Through-hole parts from earlier breadboard sketches won't fit.
- The small components use 0805 pads except C4, which uses 1206. Check U1 pin 1 against the dot, then check the diode leads with the manufacturer drawings. Solder the wires before sticking down the modules.
- The [Gerber archive](gerbers.zip) contains two copper layers, two mask layers, front silk and paste, an outline and plated drills. The design uses routed returns and has no copper pour. The back is blank except for copper and mask.
- KiCad 10.0.8 reported zero ERC and DRC violations, zero unconnected items, and zero schematic parity issues for A1. Re-run the checks after edits and verify the fabrication preview before ordering. Physical prototype testing is still pending.

From the repo root, run the following checks.

```sh
python3 tests/check_sources.py
python3 tests/check_board.py
python3 tests/test_reader.py
kicad-cli sch erc --exit-code-violations -o /tmp/cyano-erc.txt hardware/cyano/cyano.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o /tmp/cyano-drc.txt hardware/cyano/cyano.kicad_pcb
```

The first script compares named schematic pins, board pads and the CSV. The second reads the copper plots and drills to check continuity and spacing. The third simulates the ADC and LED. None can measure noise, stray light or sensitivity.

If you change the source, regenerate the manufacturing files and the connection table before using them. The board image shows both copper layers as viewed from the front.
