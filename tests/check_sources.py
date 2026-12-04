"""Compare board pads, schematic wires and named nets with connections.csv."""
import csv
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'hardware' / 'cyano'


def parse(file):
    tokens = re.findall(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()"]+', file.read_text())
    stack = [[]]
    for tok in tokens:
        if tok == '(':
            stack.append([])
        elif tok == ')':
            expr = stack.pop()
            stack[-1].append(expr)
        else:
            stack[-1].append(tok.strip('"'))
    assert len(stack) == 1 and len(stack[0]) == 1, file
    return stack[0][0]


def many(tree, field):
    return [x for x in tree if isinstance(x, list) and x[0] == field]


def one(tree, field):
    found = many(tree, field)
    assert len(found) == 1, (field, len(found))
    return found[0]


def point(node):
    return tuple(round(float(v), 4) for v in node[1:3])


def reference(node):
    return next(p[2] for p in many(node, 'property') if p[1] == 'Reference')


sch = parse(BASE / 'cyano.kicad_sch')
pcb = parse(BASE / 'cyano.kicad_pcb')
for name in ['Cyano.kicad_sym', 'sym-lib-table', 'fp-lib-table']:
    parse(BASE / name)
for file in (BASE / 'Cyano.pretty').glob('*.kicad_mod'):
    parse(file)
for ext in ['pro', 'prl']:
    json.loads((BASE / ('cyano.kicad_' + ext)).read_text())
rows = list(csv.DictReader((BASE / 'connections.csv').open()))
expected = {(r['Reference'], r['Pad']): r['Net'] for r in rows}
positions = {(r['Reference'], r['Pad']): (float(r['X_mm']), float(r['Y_mm'])) for r in rows}
actual = {}
for footprint in many(pcb, 'footprint'):
    ref = reference(footprint)
    x, y = point(one(footprint, 'at'))
    for pad in many(footprint, 'pad'):
        dx, dy = point(one(pad, 'at'))
        key = ref, pad[1]
        assert abs(x+dx-100-positions[key][0]) < .001 and abs(y+dy-70-positions[key][1]) < .001
        actual[key] = one(pad, 'net')[2].lstrip('/')
assert actual == expected
symbols = {s[1]: s for s in many(one(sch, 'lib_symbols'), 'symbol')}
labels = {point(one(t,'at')):t[1] for t in many(sch, 'label')}
wires = {}
for wire in many(sch, 'wire'):
    a,b = map(point, many(one(wire, 'pts'), 'xy'))
    assert a not in wires and b not in wires
    wires[a], wires[b] = b,a
connected = {}
for sym in many(sch, 'symbol'):
    x,y = point(one(sym, 'at'))
    lib = symbols[one(sym, 'lib_id')[1]]
    for group in many(lib, 'symbol'):
        for pin in many(group, 'pin'):
            u,v = point(one(pin, 'at'))
            pt = round(x+u,4), round(y-v,4)
            connected[reference(sym),one(pin,'number')[1]] = labels[wires[pt]]
assert connected == expected
print(f'{len(connected)} schematic pins agree with the carrier pads and connection list.')
