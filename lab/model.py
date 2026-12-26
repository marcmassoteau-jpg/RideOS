import cadquery as cq,json,itertools
def block(w,h,r,z,t,y=0,x=0):
 return cq.Workplane('XY').box(w,h,t,centered=(True,True,False)).edges('|Z').fillet(r).translate((x,y,z))
parts={}
def add(name,color,level,*p):
 w,h,r,z,t,*xy=p
 parts[name]=(color,level,p,block(*p))
add('Coque','#344451',0,56,92,9,0,17)
add('Cellule','#aab8c6',1,38,52,3,3,5,-10)
add('Carte','#08786b',2,42,24,2,9,4,-24)
add('GNSS','#caa567',2,18,18,2,4,6,26)
add('Afficheur','#172431',3,45,66,3,14,3,6)
add('Joint','#20d5ad',4,54,90,8,17,1)
add('Cadre','#263745',5,56,92,9,18,3)
add('Vitre','#101e29',6,46,66,4,21,1,6)
for i in range(4):add('Touche'+str(i),'#ff7949' if i==3 else '#657889',6,9,7,2,21,2,-35,-18+12*i)
a=cq.Assembly(); shapes={}
for n,(color,l,p,b) in parts.items():
 if n=='Coque':b=b.cut(block(48,84,5,2,16))
 if n=='Joint':b=b.cut(block(50,86,6,16,3))
 if n=='Cadre':b=b.cut(block(42,62,2,17,6,6))
 assert b.val().isValid()
 shapes[n]=b
 a.add(b,name=n,color=cq.Color(*[int(color[i:i+2],16)/255 for i in (1,3,5)]))
 if n in ['Cadre','Coque','Joint']:cq.exporters.export(b,n+'.stl')
for i,j in itertools.combinations(shapes,2):
 assert shapes[i].intersect(shapes[j]).val().Volume()<1e-5,(i,j)
a.save('RideOS.step')
assert len(cq.importers.importStep('RideOS.step').solids().vals())==len(parts)
open('index.html','w').write(open('template.html').read().replace('PARTS',json.dumps([[n,*v[:3]] for n,v in parts.items()])))
print('OK',len(parts))
