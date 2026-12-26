import bpy as B, math, os, sys
from mathutils import Vector
from math import sin,cos,pi
B.ops.wm.read_factory_settings(use_empty=True)
sc=B.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=12
sc.cycles.use_denoising=False
sc.cycles.max_bounces=4
sc.render.resolution_x=1400
sc.render.resolution_y=1140
sc.render.resolution_percentage=100
sc.world=B.data.worlds.new('Studio')
sc.world.color=(.26,.29,.34)
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
def material(name,col,rough=.38,metal=0,grain=0):
    m=B.data.materials.new(name);m.use_nodes=True
    n=m.node_tree.nodes;l=m.node_tree.links
    p=n.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*col,1)
    p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    if grain:
        a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=grain
        b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.23;b.inputs['Distance'].default_value=.058
        l.new(a.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
    return m
body=material('Basalt',(.046,.061,.076),.42,.25,420)
edge=material('Titanium',(.17,.204,.23),.28,.8,550)
rubber=material('Soft touch',(.013,.017,.02),.55,0,140)
glass=material('Obsidian',(.005,.009,.014),.17,.22)
silver=material('Ink',(.64,.72,.75),.38,.3)
lime=material('Acid',(.53,.89,.039),.36,.14,90)
def smooth(o,m):
    o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=True
    return o
def loft(name,levels,m,n=128):
    verts=[];faces=[]
    for j,(z,w,h,r,shift) in enumerate(levels):
        for i in range(n):
            a=i*2*pi/n
            def curve(x):return math.copysign(abs(x)**(2/r),x)
            verts.append((w*curve(cos(a))/2,h*curve(sin(a))/2+shift,z))
            if j:
                k=(j-1)*n;u=k+i;v=k+(i+1)%n
                faces.append((u,v,v+n,u+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    mesh=B.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
    o=B.data.objects.new(name,mesh);sc.collection.objects.link(o);smooth(o,m)
    for p in mesh.polygons[-2:]:p.use_smooth=False
    return o
def cube(name,loc,dims,rad,m):
    B.ops.mesh.primitive_cube_add(size=1,location=loc);o=B.context.object;o.name=name
    o.dimensions=dims;B.ops.object.transform_apply(location=False,rotation=False,scale=True)
    smooth(o,m)
    b=o.modifiers.new('Radii','BEVEL');b.width=rad;b.segments=6
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def cyl(name,r,z,h,m,x=0,y=0):
    B.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=h,location=(x,y,z))
    o=B.context.object;o.name=name;smooth(o,m)
    b=o.modifiers.new('Edge','BEVEL');b.width=min(.35,h*.24);b.segments=4
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
loft('Aero lower',[(0,37,62,3,0),(.55,42,72,3,0),(2,48,86,3.6,1),(6,55,98,4.2,1),(10,58,103,4.8,0),(13.8,58,104,5,0),(14,57.5,103.5,5,0)],body)
loft('Seal shadow',[(14,57,103,5,0),(14.6,57,103,5,0)],rubber)
loft('Shoulder',[(14.6,57.6,103.6,5,0),(15,58,104,5,0),(16,57.9,103.8,5,0),(18.6,54,99,5,0),(19,52,97,5,0)],body)
loft('Machined rim',[(18.7,53.3,98,5,0),(19.3,51.9,96.6,5,0)],edge)
loft('Lens',[(19.3,51.5,96.2,5,0),(19.55,51.2,95.9,5,0),(19.7,50.6,95.3,5,0)],glass)
scr=material('Ride telemetry',(.02,.03,.04),.25)
nodes=scr.node_tree.nodes;links=scr.node_tree.links
p=nodes.get('Principled BSDF');tex=nodes.new('ShaderNodeTexImage')
tex.image=B.data.images.load(os.path.abspath('dial.png'))
links.new(tex.outputs[0],p.inputs['Base Color']);links.new(tex.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.48
B.ops.mesh.primitive_plane_add(size=2,location=(0,2,19.72))
o=B.context.object;o.name='Panel';o.scale=(18,30,1);o.data.materials.append(scr)
def label(s,y,size):
    B.ops.object.text_add(location=(0,y,19.74))
    o=B.context.object;o.data.body=s;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=size
    o.data.font=B.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    o.data.materials.append(silver);B.ops.object.convert(target='MESH')
label('RideOS',-37.3,5.4)
for x in [-3,0,3]:
    bar=cube('Signal',(x,39,19.76),(1.6,3,.09),.04,lime);bar.rotation_euler.z=-.43
for sign in [-1,1]:
    for y in [-14,10]:
        x=sign*28.9
        cube('Gasket',(x,y,10),(1.8,17,6.6),.85,rubber)
        m=lime if sign==1 and y==-14 else edge
        cube('Key',(x+sign*.75,y,10),(2.3,14.8,5),1.1,m)
        for i in range(-3,4):cube('Knurl',(x+sign*1.9,y+i*1.38,10),(.21,.48,3),.1,m)
for z,r,h,m in [(-.5,18,1,body),(-1.5,15,1.5,rubber),(-3,12.5,2,body)]:cyl('Hub',r,z,h,m)
for k in [-1,1]:
    cube('Bayonet',(k*13,0,-3.5),(6,12,1.7),.65,body)
    cyl('Bolt',1.65,-4,.3,edge,0,8*k)
    cube('Slot',(0,8*k,-4.19),(2.3,.5,.12),.03,rubber)
for i in range(4):cyl('Contact',1,-.05,.3,edge,(i-1.5)*4,-23)
B.context.preferences.filepaths.save_version=0
sc.tool_settings.transform_pivot_point="CURSOR"
for item in list(sc.objects):
    B.context.view_layer.objects.active=item
    for mod in list(item.modifiers):B.ops.object.modifier_apply(modifier=mod.name)
B.ops.object.select_all(action='SELECT')
B.ops.object.transform_apply(location=True,rotation=True,scale=True)
B.ops.transform.resize(value=(.001,.001,.001))
B.ops.object.transform_apply(location=True,rotation=True,scale=True)
B.ops.export_scene.gltf(filepath=os.path.abspath('RideOS-R4.glb'),export_apply=True)
B.ops.transform.resize(value=(1000,1000,1000))
B.ops.object.transform_apply(location=True,rotation=True,scale=True)
def orient(o):o.rotation_euler=(Vector((0,0,8))-o.location).to_track_quat('-Z','Y').to_euler()
for xyz,w,length,power in [((-70,0,120),34,180,210000),((100,80,65),20,210,280000),((25,-100,75),80,80,95000)]:
    B.ops.object.light_add(type='AREA',location=xyz)
    a=B.context.object;orient(a);a.data.shape='RECTANGLE';a.data.size=w;a.data.size_y=length;a.data.energy=power
B.ops.mesh.primitive_plane_add(size=1400,location=(0,0,-4.4))
ground=B.context.object;ground.data.materials.append(material('Porcelain',(.51,.55,.58),.72))
B.ops.object.camera_add(location=(97,-132,222))
sc.camera=cam=B.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=151;orient(cam)
B.ops.file.pack_all()
B.ops.wm.save_as_mainfile(filepath=os.path.abspath('RideOS-R4.blend'))
for name,pt,scale in [('aero',(97,-132,222),151),('back',(112,-74,-167),152),('profile',(186,-64,64),136)]:
    ground.location.z=20 if name=='back' else -4.4
    for lamp in [l for l in sc.objects if l.type=="LIGHT"]:
        lamp.location.z=abs(lamp.location.z)*(-1 if name=="back" else 1);orient(lamp)
    cam.location=pt;orient(cam);cam.data.ortho_scale=scale
    sc.render.filepath=os.path.abspath(name+'.png')
    B.ops.render.render(write_still=True)
