# Blender: actual prototype meshes, one bayonet key seated and other lifted.
from pathlib import Path
import math,bpy
from mathutils import Matrix,Vector
root=Path(__file__).resolve().parent
src=(root/"render-concept.py").read_text()
exec(src.split("# A long case")[0])
exports=root.parent.parent/"exports"
T=Matrix.Translation
R=lambda axis,a:Matrix.Rotation(math.radians(a),4,axis)
def load(p,name,m,transform):
 f=str(exports/p)
 if hasattr(bpy.ops.wm,"stl_import"):bpy.ops.wm.stl_import(filepath=f)
 else:bpy.ops.import_mesh.stl(filepath=f)
 o=bpy.context.object;o.name=name;o.matrix_world=transform;o.data.materials.clear();o.data.materials.append(m)
 return o
load("tool-free/bayonet-carrier.stl","Carrier",shell,T((0,0,0)))
load("baseplate.stl","Existing baseplate",green,T((7,5,2.5)))
load("module1-0.30.stl","Existing 1U",grey,T((8,8,5.5)))
load("module2.stl","Existing 2U",grey,T((32,8,5.5)))
load("tool-free/bayonet-keeper.stl","New locking bar",amber,T((5,49.5,12.25))@R("X",180))
inv=R("X",180)@T((-6,-3,-16.65))
load("tool-free/bayonet-key.stl","Left key locked",green,T((10,46.8,1.4))@R("Z",90)@inv)
load("tool-free/bayonet-key.stl","Right key lifted",green,T((76,46.8,28))@inv)
load("tool-free/bayonet-washer.stl","Left split washer",rim,T((10,46.8,12.25))@Matrix.Diagonal((1,1,2.6/3,1))@T((-4.8,-4.8,0)))
load("tool-free/bayonet-washer.stl","Right split washer lifted",rim,T((76,46.8,20))@T((-4.8,-4.8,0)))
cube("Ground",(43,26,-.65),(800,800,1),table,0)
world=bpy.context.scene.world;world.use_nodes=True;world.node_tree.nodes["Background"].inputs[0].default_value=(.28,.30,.33,1);world.node_tree.nodes["Background"].inputs[1].default_value=.6
for loc,pow,size,target in [((-40,-60,135),120000,90,(43,26,10)),((150,20,100),90000,65,(43,26,12)),((50,130,120),110000,75,(43,26,15))]:
 bpy.ops.object.light_add(type="AREA",location=loc);o=bpy.context.object;o.data.energy=pow;o.data.shape="DISK";o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add(location=(130,-115,125));cam=bpy.context.object;bpy.context.scene.camera=cam;cam.data.type="ORTHO";cam.data.ortho_scale=125;cam.rotation_euler=(Vector((43,25,13))-cam.location).to_track_quat("-Z","Y").to_euler()
sc=bpy.context.scene;sc.render.engine="CYCLES";sc.cycles.samples=24;sc.cycles.use_denoising=False;sc.render.resolution_x=1000;sc.render.resolution_y=760;sc.render.resolution_percentage=100;sc.render.image_settings.file_format="JPEG";sc.render.image_settings.quality=84;sc.view_settings.view_transform="AgX";sc.render.filepath=str(root/"bayonet-keeper-prototype.jpg");bpy.ops.render.render(write_still=True)
