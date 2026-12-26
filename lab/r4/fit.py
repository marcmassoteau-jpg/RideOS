"""R4 exterior and provisional keep-outs. Dimensions mm."""
import cadquery as cq
from pathlib import Path
from math import pi,cos,sin,copysign
from itertools import combinations
def profile(z,w,h,n,dy):
    def f(x):return copysign(abs(x)**(2/n),x)
    pts=[cq.Vector(w*f(cos(i*pi/48))/2,dy+h*f(sin(i*pi/48))/2,z) for i in range(96)]
    return cq.Wire.assembleEdges([cq.Edge.makeSpline(pts,periodic=True)])
def box(x,y,z,w,h,t):
    return cq.Workplane().box(w,h,t).translate((x,y,z+t/2)).val()
levels=[(0,37,62,3,0),(.55,42,72,3,0),(2,48,86,3.6,1),(6,55,98,4.2,1),(10,58,103,4.8,0),(14,58,104,5,0),(16,57.9,103.8,5,0),(18.6,54,99,5,0),(19.7,50.6,95.3,5,0)]
shell=cq.Solid.makeLoft([profile(*p) for p in levels],ruled=True)
assert shell.isValid()
out=Path(__file__).parent
shell.exportStep(str(out/'envelope.step'))
parts={'LCD':box(0,2,16,44,65,2),'Cell':box(0,-5,4,37,61,7.5),
       'PCB':box(0,-1,12,45,76,.8),'GNSS':box(0,37,5,16,16,7),
       'S3':box(0,-15,13,16,21,2.6)}
for x in (-1,1):
    for y in (-14,10):parts[f'SW_{x}_{y}']=box(24.5*x,y,9,3,5,4)
a=cq.Assembly()
for k,p in parts.items():
    a.add(p,name=k)
    assert p.cut(shell).Volume()<.001,k
for i,j in combinations(parts,2):
    assert parts[i].intersect(parts[j]).Volume()<.001,(i,j)
a.save(str(out/'keepouts.step'))
print('9 keep-outs contained, 36 pairs checked')
