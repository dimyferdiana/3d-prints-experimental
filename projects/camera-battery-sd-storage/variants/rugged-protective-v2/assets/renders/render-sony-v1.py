# Actual STL visualization; hardware illustrative; no physical validation.
from pathlib import Path
import math, os, bpy
from mathutils import Matrix, Vector
root=Path(__file__).resolve().parent
exec((root/"render-concept.py").read_text().split("# A long case")[0])
exports=root.parent.parent/"exports"
T=Matrix.Translation
R=lambda axis,a:Matrix.Rotation(math.radians(a),4,axis)
mode=os.environ.get("RENDER_MODE","open")
explode=mode=="exploded"
def load(path,name,m,transform):
 f=str(exports/path)
 if hasattr(bpy.ops.wm,"stl_import"):bpy.ops.wm.stl_import(filepath=f)
 else:bpy.ops.import_mesh.stl(filepath=f)
 o=bpy.context.object;o.name=name;o.matrix_world=transform;o.data.materials.clear();o.data.materials.append(m)
 return o
def rise(z):return T((0,0,z if explode else 0))
load("sony-v1/shell.stl","Shell",shell,T((0,0,0)))
load("sony-fw50/fw50-baseplate.stl","Dovetail baseplate",rim,rise(49)@T((7,5,2.5)))
load("sony-fw50/fw50-keeper.stl","Bayonet keeper",amber,rise(78)@T((5,84.2,12.25))@R("X",180))
for i in [0,1]:
 load("sony-fw50/fw50-battery.stl","Battery insert",grey,rise(78)@T((8+24*i,8,5.5)))
 if not explode:load("sony-fw50/fw50-battery-dummy.stl","NP-FW50 nominal envelope",shell,T((8+24*i+1.75,10.5,10)))
load("sony-fw50/fw50-sd.stl","SD module",green,rise(78)@T((56,8,5.5)))
if not explode:
 for i in range(4):load("sony-fw50/fw50-sd-dummy.stl","SD envelope",rim,T((56+4.4*(i+1)-1.05,21,10)))
for x in [10,76]:
 load("tool-free/bayonet-key.stl","Bayonet key",green,rise(99)@T((x,77.5,1.4))@R("Z",90)@R("X",180)@T((-6,-3,-16.65)))
 load("tool-free/bayonet-washer.stl","Flexible washer",rim,rise(93)@T((x,77.5,12.25))@Matrix.Diagonal((1,1,2.6/3,1))@T((-4.8,-4.8,0)))
axis=Vector((0,91.5,44.8));rot=T(axis)@R("X",0 if explode else -110)@T(-axis)
inv=R("X",180)@T((0,-95.5,-49.5))
load("sony-v1/lid.stl","Lid with stop and catch",shell,rise(156)@rot@inv)
load("sony-retainer/plate.stl","Removable retainer",grey,rise(124)@rot@T((7,6,44.6)))
for i in [0,1]:load("sony-retainer/battery-pad.stl","TPU battery pad",amber,rise(105)@rot@T((11+24*i,18,42.1)))
load("sony-retainer/sd-pad.stl","TPU SD pad",amber,rise(105)@rot@T((57,23,42.1)))
load("sony-latch/flex-v04-beam.stl","Captive flex latch",amber,T((28,-15 if explode else 0,15.5))@R("X",-90)@T((8,-40.5,-8)))
if not explode:
 for x in [21.5,64.5]:cyl("Illustrative hinge pin",(x,91.5,44.8),1.5,28,silver)
 for x in [39,47]:
  o=cyl("Illustrative M3 latch screw head",(x,-9,23.5),2.8,1.5,silver,"z");o.rotation_euler=(math.pi/2,0,0)
cube("Ground",(43,44,-.65),(800,800,1),table,0)
world=bpy.context.scene.world;world.use_nodes=True;world.node_tree.nodes["Background"].inputs[0].default_value=(.28,.30,.33,1);world.node_tree.nodes["Background"].inputs[1].default_value=.65
for loc,pow,size,target in [((-50,-80,250),300000,120,(43,43,65)),((180,10,200),260000,110,(43,43,75)),((40,180,230),240000,100,(43,43,80))]:
 bpy.ops.object.light_add(type="AREA",location=loc);o=bpy.context.object;o.data.energy=pow;o.data.shape="DISK";o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add(location=(155,-215,250) if not explode else (190,-245,290))
cam=bpy.context.object;bpy.context.scene.camera=cam;cam.data.type="ORTHO";cam.data.ortho_scale=235 if not explode else 300;cam.rotation_euler=(Vector((43,48,62 if not explode else 105))-cam.location).to_track_quat("-Z","Y").to_euler()
sc=bpy.context.scene;sc.render.engine="CYCLES";sc.cycles.samples=18;sc.cycles.use_denoising=False;sc.render.resolution_x=1000;sc.render.resolution_y=1000 if not explode else 1200;sc.render.resolution_percentage=100
sc.render.image_settings.file_format="JPEG";sc.render.image_settings.quality=84;sc.view_settings.view_transform="AgX";sc.render.filepath=str(root/f"sony-v1-{mode}.jpg");bpy.ops.render.render(write_still=True)
