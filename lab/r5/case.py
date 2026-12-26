"""R5 fit prototype. Millimetres, origin at centre of underside."""
from pathlib import Path
from itertools import combinations
import cadquery as cq
out=Path(__file__).parent
def slab(w,h,z,t,r,x=0,y=0):
    return cq.Workplane().box(w,h,t,centered=(True,True,False)).edges('|Z').fillet(r).translate((x,y,z))
def hole(x,y,z,r,h):
    return cq.Workplane().center(x,y).circle(r).extrude(h).translate((0,0,z))
def ring(w,z,t):
    return slab(54+w,98+w,z,t,9+w/2).cut(slab(54-w,98-w,z-.1,t+.2,9-w/2))
base=slab(64,108,0,18,13).edges('<Z').fillet(4)
base=base.cut(slab(50,94,2,17,7)).cut(ring(2.2,16.8,1.3))
top=slab(64,108,18,5,13).edges('>Z').fillet(1)
top=top.cut(slab(50,94,17,4,7)).cut(slab(36,60,20,4,1,y=-6))
parts={}
for x,y in [(x,y) for x in (-29.6,29.6) for y in (-36,0,36)]+[(0,-51.6),(0,51.6)]:
    base=base.cut(hole(x,y,11,.8,8))
    top=top.cut(hole(x,y,17,1.1,7))
# Contact pads represent silicone diaphragms. No moving actuator yet.
for sign in (-1,1):
    for y in (-14,10):
        key=f'{sign}_{y}'
        cut=slab(10,12,8,6,1,x=sign*29,y=y)
        base=base.cut(cut)
        parts['boot'+key]=slab(10,12,8,6,1,x=sign*28,y=y).intersect(cut).cut(slab(50,94,2,17,7))
        parts['key'+key]=slab(2,5,9,4,.3,x=sign*23.7,y=y)
parts.update(tray=base,cover=top,
    seal=ring(1.47,16.8,1.2),
    adhesive=slab(42,66,23,.2,3,y=-6).cut(slab(36,60,22,2,1,y=-6)),
    glass=slab(42,66,23.2,1,3,y=-6),
    battery=slab(37,61,3,7.5,2,y=-5),
    board=slab(44,90,11,1,5),
    GNSS=slab(16,16,12,7,1,y=36),
    S3=slab(16,21,12,2.6,.5,y=-33),
    display=slab(44,65,18.8,2,2,y=-6))
assembly=cq.Assembly()
for name,p in parts.items():
    assert p.val().isValid() and len(p.solids().vals())==1,name
    assembly.add(p,name=name)
for i,j in combinations(parts,2):
    assert parts[i].intersect(parts[j]).val().Volume()<1e-5,(i,j)
for name in ['tray','cover','board']:
    cq.exporters.export(parts[name],str(out/(name+'.stl')),tolerance=.04)
assembly.save(str(out/'R5.step'))
assert len(cq.importers.importStep(str(out/'R5.step')).solids().vals())==len(parts)
print(len(parts),'solids, no volumetric overlap. Tray + cover cm3:',(base.val().Volume()+top.val().Volume())/1000)
