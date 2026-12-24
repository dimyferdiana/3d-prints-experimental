# Blender procedural concept visualization, not production CAD.
import bpy, math, os
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,c,rough=.45,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 n=m.node_tree.nodes.get("Principled BSDF");n.inputs["Base Color"].default_value=(*c,1);n.inputs["Roughness"].default_value=rough;n.inputs["Metallic"].default_value=metal
 return m
shell=mat("Charcoal polymer",(.035,.043,.052),.52)
rim=mat("Rim dark",(.018,.024,.03),.58)
grey=mat("Slate insert",(.30,.38,.45),.54)
green=mat("Muted green insert",(.25,.38,.32),.55)
amber=mat("Keeper ochre",(.40,.23,.07),.55)
silver=mat("Brushed hardware",(.45,.48,.51),.28,.8)
foam=mat("Lid padding",(.07,.085,.09),.92)
table=mat("Studio",(.26,.28,.28),.75)
def cube(name,loc,size,material,bevel=.08):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new("Soft edges","BEVEL");mod.width=bevel;mod.segments=4
  bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name)
  for p in o.data.polygons:p.use_smooth=True
  n=o.modifiers.new("Normals","WEIGHTED_NORMAL")
 o.data.materials.append(material);return o
def hollow(name,loc,size,inner_size,material,bevel=.16):
 o=cube(name,loc,size,material,bevel);c=cube("cutter",(loc[0],loc[1],loc[2]+(size[2]-inner_size[2])/2+.12),inner_size,material,bevel*.65)
 mod=o.modifiers.new("Interior","BOOLEAN");mod.operation='DIFFERENCE';mod.object=c
 bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(c,do_unlink=True)
 return o
def cyl(name,loc,r,dep,material,axis='x'):
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=dep,location=loc,rotation=(0,math.pi/2,0) if axis=='x' else (0,0,0))
 o=bpy.context.object;o.name=name;o.data.materials.append(material)
 for p in o.data.polygons:p.use_smooth=True
 b=o.modifiers.new("Round metal ends","BEVEL");b.width=.035;b.segments=3
 o.modifiers.new("Normals","WEIGHTED_NORMAL");return o
# A long case with independently removable cavities. Enclosure proportions illustrative.
hollow("Outer shell",(0,0,1.75),(18,7.4,3.5),(17.25,6.65,3.15),shell,.28)
# inside floor and rear keeper
cube("Baseplate",(0,-.03,.46),(16.95,6.25,.30),rim,.09)
cube("Shared removable keeper",(0,2.65,2.8),(16.65,.75,.55),amber,.10)
for x in [-7.95,7.95]:cyl("Keeper screw",(x,2.65,3.12),.16,.10,silver,"z")
# individual tray cells with finger access and walls
for i,x in enumerate([-6.9,-4.14,-1.38,1.38,4.14,6.9]):
 m=grey if i<4 else green
 hollow("Module %d"%(i+1),(x,-.45,1.77),(2.60,4.65,2.46),(2.19,4.20,2.20),m,.13)
 if i>=4:
  for y in [-1.55,-.45,.65]:
   cube("Card divider",(x,y,1.65),(2.14,.13,1.80),m,.025)
# vertical bumper ribs
for x in [-7.65,-5.1,-2.55,2.55,5.1,7.65]:
 cube("Front rib",(x,-3.72,1.68),(.40,.43,2.88),shell,.10)
 cube("Rear rib",(x,3.72,1.68),(.40,.4,2.88),shell,.10)
for x in [-8.98,8.98]:
 for y in [-2.1,0,2.1]:cube("End rib",(x,y,1.65),(.42,.40,2.9),shell,.10)
# hinge knuckles along the rear
for x in [-5.6,5.6]:
 cyl("Hinge barrel",(x,3.83,3.42),.4,2.30,shell)
 cyl("Hinge pin",(x,3.83,3.42),.19,2.62,silver)
# front latch mount and hook (stylized)
cube("Latch boss",(0,-3.8,2.18),(2.65,.46,1.55),shell,.13)
cyl("Latch pivot",(0,-4.04,2.2),.22,2.25,silver)
cube("Latch lever",(0,-4.04,2.92),(2.2,.38,1.48),shell,.12)
# lid objects in local coordinates, pivot back edge
lid=[]
lid.append(hollow("Lid shell",(0,-3.7,.42),(18,7.4,.84),(17.3,6.7,.64),shell,.23))
# cavity on inside of lid when closed: flip lid local shell; inner surface visible when lid open.
# use a shallow dark pad on underside (local z negative)
lid.append(cube("Lid inner lining",(0,-3.7,-.04),(16.8,6.2,.12),foam,.16))
for x in [-5.6,5.6]: lid.append(cyl("Lid hinge knuckle",(x,0,0),.38,1.1,shell))
lid.append(cube("Lid catch",(0,-7.35,.05),(2,.36,.55),shell,.08))
# top lid panel
lid.append(cube("Subtle top panel",(0,-3.7,.88),(16.8,6.2,.12),rim,.18))
pivot=bpy.data.objects.new("Lid pivot",None);bpy.context.collection.objects.link(pivot);pivot.location=(0,3.7,3.5)
for o in lid:o.parent=pivot
# studio
cube("Ground",(0,0,-.25),(200,200,.45),table,0)
world=bpy.context.scene.world;world.use_nodes=True;world.node_tree.nodes["Background"].inputs[0].default_value=(.28,.30,.33,1);world.node_tree.nodes["Background"].inputs[1].default_value=.45
def area(name,loc,power,size,target):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area("Key",(-10,-15,20),3300,14,(0,0,2));area("Fill",(12,-1,14),2200,10,(0,0,2));area("Rim",(0,15,15),2800,10,(0,0,4))
bpy.ops.object.camera_add(location=(18,-27,22));camera=bpy.context.object;bpy.context.scene.camera=camera;camera.data.type='ORTHO'
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=False
scene.render.resolution_x=1000;scene.render.resolution_y=720;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=85
scene.view_settings.view_transform='AgX'
root=os.path.dirname(os.path.abspath(__file__))
for name,angle,target,scale in [('rugged-v2-open',-105,(0,.4,5.2),29),('rugged-v2-closed',0,(0,0,1.9),21)]:
 if os.environ.get('RENDER_ONLY') and name != os.environ['RENDER_ONLY']: continue
 pivot.rotation_euler=(math.radians(angle),0,0)
 camera.rotation_euler=(Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.ortho_scale=scale
 scene.render.filepath=os.path.join(root,name+'.jpg');bpy.ops.render.render(write_still=True)
