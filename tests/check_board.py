"""Check the exported copper and drill files without a KiCad installation.

Handles this project's rectangular pads and circular trace apertures only.
Checks are independent of the renderer and do not replace a fab review.
"""
import csv
import math
import re
import zipfile
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'hardware' / 'cyano'
rows = list(csv.DictReader((ROOT / 'connections.csv').open()))
art = zipfile.ZipFile(ROOT / 'gerbers.zip')
assert art.testzip() is None


def read_plot(suffix):
    shapes = {}
    for line in art.read('cyano.' + suffix).decode().splitlines():
        if line.startswith('%ADD'):
            code, kind, data = re.fullmatch(r'%ADD(\d+)([CR]),([^*]+)\*%', line).groups()
            shapes[code] = kind, list(map(float, data.split('X')))
        elif line.startswith('D'):
            kind, sizes = shapes[line[1:-1]]
        elif line.startswith('X'):
            x, y, operation = re.fullmatch(r'X(\d+)Y(\d+)D0([123])\*', line).groups()
            pt = float(x) / 1e6, 45 - float(y) / 1e6
            if operation == '1':
                assert kind == 'C'
                yield last, pt, sizes[0] / 2, None
            if operation == '3':
                yield pt, pt, sizes[0] / 2 if kind == 'C' else 0, sizes if kind == 'R' else None
            last = pt


def cross(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])


def point_distance(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    if a == b:
        return math.dist(a, p)
    t = min(1, max(0, ((p[0]-a[0])*dx + (p[1]-a[1])*dy) / (dx*dx+dy*dy)))
    return math.dist(p, (a[0]+dx*t, a[1]+dy*t))


def gap(a, b, c, d):
    if cross(a, b, c)*cross(a, b, d) < 0 and cross(c, d, a)*cross(c, d, b) < 0:
        return 0
    return min(point_distance(p, u, v) for p, u, v in ((a,c,d),(b,c,d),(c,a,b),(d,a,b)))


def edges(shape):
    (x, y), b, r, size = shape
    if not size:
        return [((x,y), b)]
    w, h = size[0]/2, size[1]/2
    corners = [(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)]
    return list(zip(corners, corners[1:]+corners[:1]))


def distance(a, b):
    for p, q in ((a, b), (b, a)):
        if p[3] and any(all(abs(z-v) <= w/2 for z, v, w in zip(pt, p[0], p[3])) for pt in q[:2]):
            return 0
    return min(gap(u, v, x, y) for u, v in edges(a) for x, y in edges(b)) - a[2] - b[2]


def key(pt):
    return tuple(round(v, 5) for v in pt)


drills = set()
for line in art.read('cyano.drl').decode().splitlines():
    if line.startswith('X'):
        x, y = map(float, line[1:].split('Y'))
        drills.add(key((x, 45-y)))
assert len(drills) == 30
expected = {(float(r['X_mm']),float(r['Y_mm'])):r['Net'] for r in rows}
assert len(expected) == len(rows) == 47
layers = [list(read_plot(ext)) for ext in ('gtl','gbl')]
assert {key(s[0]) for s in layers[0] if s[3]} == set(expected)
assert {key(s[0]) for s in layers[1] if s[0] == s[1]} == drills
assert {key(s[0]) for s in layers[0] if s[0] == s[1]} >= drills
links = {}
pairs = []


def find(a):
    links.setdefault(a, a)
    while a != links[a]:
        links[a] = links[links[a]]
        a = links[a]
    return a


def join(a, b):
    links[find(a)] = find(b)


for z, layer in enumerate(layers):
    for i, shape in enumerate(layer):
        for p in shape[:2]:
            if key(p) in drills:
                join((z,i), ('barrel',key(p)))
        for j in range(i):
            d = distance(shape, layer[j])
            pairs.append(((z,i),(z,j),d))
            if d <= 1e-7:
                join((z,i),(z,j))
components = {}
for i, shape in enumerate(layers[0]):
    if shape[3]:
        name = expected[key(shape[0])]
        net = find((0,i))
        assert components.setdefault(net, name) == name, ('short', name, components[net])
assert Counter(components.values()) == Counter(set(expected.values())), 'Open net'
for z, layer in enumerate(layers):
    for i, shape in enumerate(layer):
        assert find((z,i)) in components, ('floating copper',z,i)
        for pt in shape[:2]:
            for axis, bound in enumerate((32,45)):
                radius = shape[3][axis]/2 if shape[3] else shape[2]
                assert min(pt[axis], bound-pt[axis])-radius >= .4-1e-6
clearance = min(d for a,b,d in pairs if find(a) != find(b))
assert clearance >= .2-1e-6, clearance
assert len(list(read_plot('gm1'))) == 4
assert len(list(read_plot('gtp'))) == 31
assert len(list(read_plot('gts'))) == 47
assert len(list(read_plot('gbs'))) == 16
print(f'{len(expected)} pads, {len(components)} nets, {len(drills)} plated holes')
print(f'Minimum measured gap between nets in exported copper: {clearance:.3f} mm')
print('All expected nets connected. No shorts or floating copper in the two plots.')
