from pathlib import Path
from itertools import product,combinations
from collections import defaultdict,Counter
import struct,zipfile,math
out=Path(__file__).resolve().parent
(out/'Print').mkdir(exist_ok=True)
def box(*bounds): return (1,bounds)
def cut(*bounds): return (0,bounds)
# bounds: x min,max; y min,max; z min,max. Units millimetres.
case=[box(0,78,0,54,0,39),cut(2.4,75.6,2.4,51.6,2.6,40),cut(75,79,5,24,4.5,19)]
# low locator rails, open in front for LED wiring
case += [box(3.8,5.65,10,39,2.6,6.6),box(39.35,41,10,39,2.6,6.6),box(7,37,40.35,42.25,2.6,6.6)]
for x in (7,29): case.append(box(x,x+8,6.8,8.65,2.6,6.6))
for y in (5,45): case.append(box(42,73.5,y,y+4,2.6,5.6))
head=[box(6,39,9,40,2.6,37),cut(13.45,26.55,20.45,33.55,5,38),
cut(17.2,22.8,8,18.2,17.2,22.8),cut(18,22,18,21,18,22),
cut(26,34.6,25.2,28.8,18.2,21.8),cut(34.4,40,23.8,30.2,17.45,22.55),
cut(28.4,32.2,20.3,33.7,13.6,38)]
plug=[box(28.7,31.9,20.6,33.4,26.7,36.8)]
lid=[box(0,78,0,54,39,57.4),cut(2.4,75.6,2.4,51.6,38,55),
box(2.75,75.25,2.75,51.25,33.5,40.6),cut(4.6,73.4,4.6,49.4,32,41),
box(9.8,30.2,16.8,37.2,37.4,55.5),cut(11.8,28.2,18.8,35.2,37,54.99)]
# underside skirt joins shell through separate wide shoulder
lid[0:2]=[box(0,78,0,54,39,57.4),cut(4.6,73.4,4.6,49.4,38,55)]
lid[2]=box(2.75,75.25,2.75,51.25,33.5,40.6)
lid[-1]=cut(11.8,28.2,18.8,35.2,37,55)
# hollow underside of hood, face-down printing
gauge=[box(0,52,0,18,0,5),cut(2,15.1,2.45,15.55,-1,6),cut(17.5,21.3,2.3,15.7,-1,6),
cut(24,29.6,6.2,11.8,-1,6),cut(32,38.4,6.45,11.55,-1,6),cut(41,49,4,14,-1,6)]
# extended body of side-entry gauge reproduces horizontal opening bridging
gauge=gauge[:3]+[box(22,45,0,18,5,10),cut(25,30.6,-1,19,2.2,7.8),cut(34,40.4,-1,19,2.45,7.55),cut(45,53,-1,19,-1,11)]
parts={'01_Base':case,'02_Optical_head':head,'03_Filter_keeper':plug,'04_Hood':lid,'00_Fit_gauge':gauge}
def split(spec):
    grid=[sorted(set(v for _,b in spec for v in b[2*i:2*i+2])) for i in range(3)]
    filled=set()
    for add,b in spec:
        cells=product(*(range(g.index(b[2*i]),g.index(b[2*i+1])) for i,g in enumerate(grid)))
        (filled.update if add else filled.difference_update)(cells)
    faces=[]; boxes=[];vol=0
    for cell in sorted(filled):
        a=[g[k] for g,k in zip(grid,cell)];b=[g[k+1] for g,k in zip(grid,cell)]
        boxes.append((a,b));vol+=math.prod(y-x for x,y in zip(a,b))
        for i,s in product(range(3),(-1,1)):
            n=list(cell);n[i]+=s
            if tuple(n) in filled:continue
            j,k=(i+1)%3,(i+2)%3
            v=a.copy();v[i]=(b if s>0 else a)[i];ring=[]
            for u,w in [(0,0),(1,0),(1,1),(0,1)]:
                v[j]=(a,b)[u][j];v[k]=(a,b)[w][k];ring.append(tuple(v))
            faces.append((i,s,ring[::s]))
    return faces,boxes,vol
def edges(loop):return zip(loop,loop[1:]+loop[:1])
def norm(i,s):return tuple(s if j==i else 0 for j in range(3))
def rings(faces):
    planes=defaultdict(list)
    for i,s,r in faces:planes[i,s,r[0][i]].append(r)
    for (i,s,_),rs in planes.items():
        seg={};neighbours=defaultdict(set)
        for idx,r in enumerate(rs):
            for a,b in edges(r):
                if (b,a) in seg:
                    other=seg.pop((b,a));neighbours[other].add(idx);neighbours[idx].add(other)
                else:seg[a,b]=idx
        todo=set(range(len(rs)))
        while todo:
            queue=[todo.pop()];group=set(queue)
            while queue:
                for m in neighbours[queue.pop()] & todo:todo.remove(m);group.add(m);queue.append(m)
            e={a:b for (a,b),m in seg.items() if m in group}
            loops=[]
            while e:
                start=next(iter(e));r=[start];n=e.pop(start)
                while n!=start:r.append(n);n=e.pop(n)
                r=[p for h,p in enumerate(r) if sum(x!=y for x,y in zip(r[h-1],r[(h+1)%len(r)]))>1]
                loops.append(r)
            j,k=(i+1)%3,(i+2)%3
            area=lambda r:s*sum(a[j]*b[k]-a[k]*b[j] for a,b in edges(r))
            loops.sort(key=area,reverse=True)
            assert area(loops[0])>0 and all(area(r)<0 for r in loops[1:])
            yield i,s,loops
def check(ts):
    ec=Counter(e for t in ts for e in edges(t))
    assert all(c==1 and ec[b,a]==1 for (a,b),c in ec.items())
    links=defaultdict(set)
    for a,b in ec: links[a].add(b)
    todo=[next(iter(links))];seen=set(todo)
    while todo:
        for v in links[todo.pop()]-seen:seen.add(v);todo.append(v)
    assert len(seen)==len(links)
    return sum(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]) for a,b,c in ts)/6
solids={};plates={};printlist=[]
for name,spec in parts.items():
    fs,bs,vol=split(spec);loops=list(rings(fs));solids[name]=bs,loops
    es=Counter(e for i,s,ll in loops for r in ll for e in edges(r))
    assert all(es[b,a]==1 and count==1 for (a,b),count in es.items()),name
    lo=[min(a[i] for a,b in bs) for i in range(3)];hi=[max(b[i] for a,b in bs) for i in range(3)]
    def pose(v):
        x,y,z=v
        if name=='04_Hood':return x,54-y,57.4-z
        if name=='03_Filter_keeper':return y-lo[1],z-lo[2],x-lo[0]
        return tuple(x-y for x,y in zip(v,lo))
    ts=[[pose(r[p]) for p in idx] for i,s,r in fs for idx in ((0,1,2),(0,2,3))]
    assert abs(check(ts)-vol)<.001
    with (out/'Print'/(name+'.stl')).open('wb') as f:
        f.write(struct.pack('<80sI',name.encode(),len(ts)))
        for a,b,c in ts:
            u=[q-p for p,q in zip(a,b)];v=[q-p for p,q in zip(a,c)]
            n=[u[j-2]*v[j-1]-u[j-1]*v[j-2] for j in range(3)]
            f.write(struct.pack('<12fH',*(x/math.hypot(*n) for x in n),*a,*b,*c,0))
    print(name,len(loops),round(vol/1000,2),'cc',len(ts),'triangles')
    plates[name]=ts
def overlap(a,b):
    return all(min(q,t)-max(p,r)>1e-6 for p,q,r,t in zip(*a,*b))
actual=list(parts)[:4]
for n,m in combinations(actual,2):
    assert not any(overlap(a,b) for a in solids[n][0] for b in solids[m][0]),(n,m)
def clear(name,limits):
    env=(limits[::2],limits[1::2])
    for n in actual:assert not any(overlap(env,b) for b in solids[n][0]),(name,n)
clear('glass',[13.75,26.25,20.75,33.25,5,50])
clear('cap',[12,28,19,35,50,54.5])
clear('filter',[28.8,31.8,20.75,33.25,13.6,26.1])
clear('LED',[17.5,22.5,9,17.6,17.5,22.5])
clear('flange',[17,23,7.9,9,17,23])
clear('BPW34',[34.4,37.6,24.3,29.7,17.85,22.15])
clear('PCB',[42,74,4.5,49.5,5.6,8.5])
clear('USB plug',[74,88,7,22,5.5,17])
clear('controller',[53,74,5.6,23.4,8.5,15])
clear('ADC',[47,72.4,30,47.8,8.5,17])
clear('amplifier',[42,52,12,26,8.5,17])
clear('excitation beam',[19,21,17.6,27,19,21])
clear('detector beam',[20,34.4,26,28,19,21])
print('All clearances checked')
def step():
    lines=[]
    def emit(data):
        ref='#'+str(len(lines)+1);lines.append(ref+'='+data+';');return ref
    def seq(v):return '('+','.join(v)+')'
    def xyz(p):return seq(str(float(v)) for v in p)
    app=emit("APPLICATION_CONTEXT('automotive design')")
    emit("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,"+app+")")
    pc=emit("PRODUCT_CONTEXT('',"+app+",'mechanical')")
    pr=emit("PRODUCT('CyanoV1','Cyano V1 compact reader','',("+pc+"))")
    form=emit("PRODUCT_DEFINITION_FORMATION('1','',"+pr+")")
    ctx=emit("PRODUCT_DEFINITION_CONTEXT('part definition',"+app+",'design')")
    pd=emit("PRODUCT_DEFINITION('design','',"+form+","+ctx+")")
    shape=emit("PRODUCT_DEFINITION_SHAPE('','',"+pd+")")
    unit=emit("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
    angle=emit("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
    solid=emit("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
    prec=emit("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),"+unit+",'distance_accuracy_value','')")
    context=emit("(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(("+prec+")) GLOBAL_UNIT_ASSIGNED_CONTEXT(("+unit+","+angle+","+solid+")) REPRESENTATION_CONTEXT('','3D'))")
    from functools import lru_cache
    @lru_cache(None)
    def pt(p):return emit("CARTESIAN_POINT('',"+xyz(p)+")")
    @lru_cache(None)
    def direction(d):return emit("DIRECTION('',"+xyz(d)+")")
    def axis(a,i,s):return emit("AXIS2_PLACEMENT_3D('',"+pt(a)+","+direction(norm(i,s))+","+direction(norm((i+1)%3,1))+")")
    bodies=[axis((0,0,0),2,1)]
    for name in actual:
        vs={};ee={};ff=[]
        for i,s,loops in solids[name][1]:
            bounds=[]
            for idx,r in enumerate(loops):
                oe=[]
                for a,b in edges(r):
                    for p in (a,b):
                        if p not in vs:vs[p]=emit("VERTEX_POINT('',"+pt(p)+")")
                    u,v=sorted((a,b))
                    if (u,v) not in ee:
                        vec=tuple(int(q>p) for p,q in zip(u,v))
                        vector=emit("VECTOR('',"+direction(vec)+",1.)")
                        line=emit("LINE('',"+pt(u)+","+vector+")")
                        ee[u,v]=emit("EDGE_CURVE('',"+vs[u]+","+vs[v]+","+line+",.T.)")
                    oe.append(emit("ORIENTED_EDGE('',*,*,"+ee[u,v]+(","+".T." if a==u else ",.F.")+")"))
                loop=emit("EDGE_LOOP('',"+seq(oe)+")")
                bounds.append(emit(("FACE_OUTER_BOUND" if idx==0 else "FACE_BOUND")+"('',"+loop+",.T.)"))
            pl=emit("PLANE('',"+axis(loops[0][0],i,s)+")")
            ff.append(emit("ADVANCED_FACE('',"+seq(bounds)+","+pl+",.T.)"))
        shell=emit("CLOSED_SHELL('',"+seq(ff)+")")
        bodies.append(emit("MANIFOLD_SOLID_BREP('"+name+"',"+shell+")"))
    rep=emit("ADVANCED_BREP_SHAPE_REPRESENTATION('Cyano V1',"+seq(bodies)+","+context+")")
    emit("SHAPE_DEFINITION_REPRESENTATION("+shape+","+rep+")")
    header="""ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('Cyano reader V1'),'2;1');
FILE_NAME('CyanoV1.step','2026-12-04T00:00:00',('Designer'),(''),'CAD','CAD','');
FILE_SCHEMA(('AUTOMOTIVE_DESIGN'));
ENDSEC;
DATA;
"""
    (out/'CyanoV1.step').write_text(header+'\n'.join(lines)+'\nENDSEC;\nEND-ISO-10303-21;\n')
step()
def three():
    objects=[];items=[]
    for idx,(name,(dx,dy)) in enumerate(zip(actual,[(5,5),(5,65),(48,65),(90,5)]),1):
        ts=plates[name];points=dict.fromkeys(p for t in ts for p in t)
        vertices=[];tris=[]
        for num,(x,y,z) in enumerate(points):
            points[x,y,z]=num
            vertices.append(f'<vertex x="{x:.3f}" y="{y:.3f}" z="{z:.3f}"/>')
        for a,b,c in ts:tris.append(f'<triangle v1="{points[a]}" v2="{points[b]}" v3="{points[c]}"/>')
        objects.append(f'<object id="{idx}" type="model" name="{name}"><mesh><vertices>'+''.join(vertices)+'</vertices><triangles>'+''.join(tris)+'</triangles></mesh></object>')
        items.append(f'<item objectid="{idx}" transform="1 0 0 0 1 0 0 0 1 {dx} {dy} 0"/>')
    with zipfile.ZipFile(out/'CyanoV1-Plate.3mf','w',8) as z:
        def save(name, content):
            info = zipfile.ZipInfo(name, date_time=(2026,12,4,0,0,0))
            z.writestr(info, content, compress_type=zipfile.ZIP_DEFLATED)
        save('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        save('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        save('3D/3dmodel.model','<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+''.join(objects)+'</resources><build>'+''.join(items)+'</build></model>')
three()

# Export individual parts and a separate assembly with component envelopes.
for n in parts:
    actual=[n]
    step()
    (out/"CyanoV1.step").replace(out/(n+".step"))
hardware={
'Carrier':[box(42,74,4.5,49.5,6.2,7.8)],
'XIAO_RP2040':[box(53,74,5.6,23.4,9.8,11.4),box(68,74.7,9.8,19.2,11.4,14.9),box(57,63,11.5,17.5,11.4,12.7)],
'ADS1115':[box(45.7,71.1,31,48.8,9.8,11.4),box(55,61,37,42,11.4,13),box(45.7,49.7,36,43,11.4,14.4),box(67.1,71.1,36,43,11.4,14.4)],
'XIAO_mount':[box(55,71,7.6,21,7.8,9.8)],
'ADC_mount':[box(48,69,33,47,7.8,9.8)],
'U1':[box(45.25,49.15,23.75,28.65,7.8,9.55)],
'R1':[box(43.3,45.3,21.275,22.525,7.8,8.4)],
'R2':[box(43.3,45.3,19.075,20.325,7.8,8.4)],
'C1':[box(43.3,45.3,16.875,18.125,7.8,9.05)],
'R3':[box(51.475,52.725,25.2,27.2,7.8,8.4)],
'C2':[box(53.525,54.775,25.2,27.2,7.8,9.05)],
'C3':[box(49.0,51.0,29.075,30.325,7.8,9.05)],
'C4':[box(47.9,51.1,20.3,21.9,7.8,9.5)],
'Q1':[box(48.525,49.875,12.025,14.975,7.8,8.95)],
'R4':[box(48.375,49.625,16.95,18.95,7.8,8.4)],
'R5':[box(43.5,45.5,14.575,15.825,7.8,8.4)],
'R6':[box(48.5,50.5,9.375,10.625,7.8,8.4)],
'LED_590nm':[box(17.5,22.5,9,17.6,17.5,22.5),box(17,23,8,9,17,23)],
'BPW34':[box(34.4,37.6,24.3,29.7,17.85,22.15)],
'RG630':[box(28.8,31.8,20.75,33.25,13.6,26.1)],
'Cuvette':[box(13.75,26.25,20.75,33.25,5,50),cut(15,25,22,32,6.5,51)],
'Cap':[box(12,28,19,35,50,54.5)]}
for n,b in hardware.items():
    fs,bs,vol=split(b);solids[n]=bs,list(rings(fs))
actual=list(parts)[:4]+list(hardware)
for n,m in combinations(actual,2):
    assert not any(overlap(a,b) for a in solids[n][0] for b in solids[m][0]),(n,m)
step()
(out/'CyanoV1.step').replace(out/'Reader-with-electronics.step')
actual=list(parts)[:4]
step()

from xml.etree import ElementTree as ET
for p in (out/'Print').glob('*.stl'):
    data=p.read_bytes()
    count=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+count*50
    ts=[[tuple(f[i:i+3]) for i in (3,6,9)] for f in struct.iter_unpack('<12fH',data[84:])]
    assert check(ts)>0
    assert min(p[2] for t in ts for p in t)==0
with zipfile.ZipFile(out/'CyanoV1-Plate.3mf') as z:
    assert z.testzip() is None
    root=ET.fromstring(z.read('3D/3dmodel.model'))
    assert len(root.findall('.//{*}item'))==4
    bb=[]
    for obj,item in zip(root.findall('.//{*}object'),root.findall('.//{*}item')):
        pts=[tuple(float(v.get(x)) for x in 'xyz') for v in obj.findall('.//{*}vertex')]
        ts=[[pts[int(t.get(k))] for k in ('v1','v2','v3')] for t in obj.findall('.//{*}triangle')]
        assert check(ts)>0
        d=list(map(float,item.get('transform').split()[-3:]))
        bb.append(tuple([fn(q)+a for q,a in zip(zip(*pts),d)] for fn in (min,max)))
    assert not any(overlap(a,b) for a,b in combinations(bb,2))
    print('3MF bounds',bb)
