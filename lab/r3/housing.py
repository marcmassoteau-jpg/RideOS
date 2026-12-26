"""R3 concept, millimetres. Ring shown as an area-preserving ellipse."""
import math
from pathlib import Path
import cadquery as cq
out=Path(__file__).parent

def plate(w,h,r,z,t):
    return cq.Workplane('XY').box(w,h,t,centered=(True,True,False)).edges('|Z').fillet(r).translate((0,0,z))

def ring(width,z,t):
    return plate(52+width,88+width,7+width/2,z,t).cut(plate(52-width,88-width,7-width/2,z-.1,t+.2))

base=plate(64,100,12,0,17).cut(plate(48,84,5,2,16)).cut(ring(2.2,15.8,1.3))
lid=plate(64,100,12,17,3).cut(plate(42,62,2,16,5).translate((0,6,0)))
# Continuous adhesive land under glass, no cutout through the keypad area.
glass=plate(46,66,4,20.2,1).translate((0,6,0))
bond=plate(46,66,4,20,.2).cut(plate(42,62,2,19,2)).translate((0,6,0))
for x,y in [(x,y) for x in (-29.5,29.5) for y in (-35,0,35)]+[(0,-47.5),(0,47.5)]:
    def bore(r,z,h):
        return cq.Workplane('XY').center(x,y).circle(r).extrude(h).translate((0,0,z))
    base=base.cut(bore(.8,10,8))
    lid=lid.cut(bore(1.15,16,5))
# Elliptical cross section with 1.5 mm original cord diameter.
path=plate(52,88,7,0,1).faces('>Z').wires().val().translate((0,0,15.4))
# Start on a straight section and use the tangent as profile normal.
origin=path.positionAt(0)
plane=cq.Plane(origin,xDir=(0,0,1),normal=path.tangentAt(0))
seal=cq.Workplane(plane).ellipse(.6,.75**2/.6).sweep(path)
assembly=cq.Assembly()
pieces=dict(base=base,lid=lid,seal=seal,glass=glass,bond=bond)
for name,p in pieces.items():
    assert p.val().isValid() and p.val().Volume()>0
    assembly.add(p,name=name,color=cq.Color('orange' if name=='seal' else 'gray'))
assert abs(seal.val().Volume()/path.Length()-math.pi*.75**2)<.001
assert base.intersect(seal).val().Volume()<.001
assembly.save(str(out/'R3.step'))
assert len(cq.importers.importStep(str(out/'R3.step')).solids().vals())==5
print('Seal path mm',path.Length())
