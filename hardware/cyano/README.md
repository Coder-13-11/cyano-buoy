# My A1 board

The part I'd double-check before soldering is the two long rows of holes. They look like module headers, but their order is different. I'm putting the XIAO and ADS1115 on insulating pads and running short wires by pin name. The carrier is a 32 × 45 mm two-layer board.

I open [cyano.kicad_pro](cyano.kicad_pro) in KiCad 10 with the local libraries beside it. I keep the [schematic](cyano.kicad_sch), [screenshot](../../docs/screenshots/schematic-window.jpg) and [pin list](connections.csv) open together. The origin is at the top left and Y increases toward the USB end.

My shorthand on the board is **V** for 3.3 V, **G** for ground, **AD** for ADDR, **DA** for SDA and **CL** for SCL.

## What I'm checking

- I need the **SOIC-8** MCP6002-I/SN and **SOT-23** MMBT3904LT1G. The through-hole versions from the breadboard sketches won't fit.
- C4 is the odd one out. It's 1206 and the other small passives are 0805. I'll line up pin 1 of U1 with the dot, check the diode leads against the drawings and solder the wires before sticking down the modules.
- The [Gerber ZIP](gerbers.zip) has two copper layers, two masks, front silk and paste, the outline and [plated drills](gerbers/cyano.drl). The return paths are traces. There's no copper pour and the back only has copper and mask.
- The saved KiCad 10.0.8 checks show zero ERC or DRC violations, unconnected items or schematic mismatches. I'll rerun them if I change the board and check the fab preview before another order.

## Checks I can run from the repo root

```sh
python3 tests/check_sources.py
python3 tests/check_board.py
python3 tests/test_reader.py
kicad-cli sch erc --exit-code-violations -o /tmp/cyano-erc.txt hardware/cyano/cyano.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o /tmp/cyano-drc.txt hardware/cyano/cyano.kicad_pcb
```

The first script compares the pin names with the pads and CSV. The second checks the exported copper and holes for continuity and spacing. The third simulates the ADC and LED. I still need real hardware to measure noise, light leaks and sensitivity.

If I change the board, I'll regenerate the manufacturing files and pin table together. The screenshot shows both copper layers from the front.
