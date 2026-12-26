"""Mechanical floorplan with keep-in boxes on User.Drawings. No electrical footprints."""
from pathlib import Path
s=['(kicad_pcb (version 20241229) (generator "rideos") (general (thickness 1)) (paper "A4")',
   '(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (44 "Edge.Cuts" user) (40 "Dwgs.User" user))']
stroke='(stroke (width 0.1) (type solid))'
for x,y,X,Y in [(83,55,117,55),(122,60,122,140),(117,145,83,145),(78,140,78,60)]:
    s.append(f'(gr_line (start {x} {y})(end {X} {Y}){stroke}(layer "Edge.Cuts"))')
for x,y,a,b in [(83,60,-1,-1),(117,60,1,-1),(117,140,1,1),(83,140,-1,1)]:
    s.append(f'(gr_arc (start {x+a*5} {y})(mid {x+a*3.535534} {y+b*3.535534})(end {x} {y+b*5}){stroke}(layer "Edge.Cuts"))')
for x,y,w,h,name in [(0,36,16,16,'GNSS'),(0,-33,16,21,'S3'),(-11,0,17,22,'POWER'),(11,0,17,22,'SD'),(0,19,26,6,'LCD FPC')]:
    x,y=100+x,100-y
    s.append(f'(gr_rect (start {x-w/2} {y-h/2})(end {x+w/2} {y+h/2}){stroke}(fill none)(layer "Dwgs.User"))')
    s.append(f'(gr_text "{name}" (at {x} {y})(layer "Dwgs.User")(effects(font(size 1 1)(thickness 0.15))))')
Path(__file__).with_name('R5.kicad_pcb').write_text('\n'.join(s)+')\n')
