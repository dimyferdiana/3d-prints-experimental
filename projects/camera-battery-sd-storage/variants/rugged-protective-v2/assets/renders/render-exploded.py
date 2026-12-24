# Blender: exploded visualization derived from the V2 styling script.
# This is a presentation model, not an engineering assembly or final STL.
import os, math
from pathlib import Path
root=Path(__file__).resolve().parent
src=(root/"render-concept.py").read_text()
# Reuse the same concept geometry and materials; bypass the original render loop.
exec(src.split("# studio")[0])
# Layers: shell (fixed), removable baseplate, independent modules,
# rear keeper / mounting hardware, detached lid and hinge pins.
for obj in list(bpy.context.scene.objects):
 if obj.name.startswith("Baseplate"):obj.location.z+=4.8
 elif obj.name.startswith(("Module ","Card divider")):obj.location.z+=8.5
 elif obj.name.startswith(("Shared removable keeper","Keeper screw")):
  obj.location.z+=9.15;obj.location.y+=.45
 elif obj.name.startswith("Hinge pin"):
  obj.location.x += -1.7 if obj.location.x<0 else 1.7;obj.location.y+=.6;obj.location.z+=.55
 elif obj.name.startswith(("Latch boss","Latch pivot","Latch lever")):
  obj.location.y-=1.65
# Dovetail heads are deliberately exaggerated in this visualization so the
# local interfaces are visible; exact dimensions remain those of the test coupon.
for i,x in enumerate([-6.9,-4.14,-1.38,1.38,4.14,6.9]):
 z=5.44
 verts=[(x+xx,yy,z+zz) for yy in [-.2,.8] for xx,zz in [(-.35,0),(.35,0),(.52,.34),(-.52,.34)]]
 faces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
 mesh=bpy.data.meshes.new("Rail mesh");mesh.from_pydata(verts,[],faces);mesh.update()
 ob=bpy.data.objects.new("Short dovetail %d"%(i+1),mesh);bpy.context.collection.objects.link(ob);ob.data.materials.append(green)
pivot.location.z=16.2
pivot.location.y=4.1
pivot.rotation_euler=(0,0,0)
# Neutral studio background with soft shadows.
cube("Ground",(0,0,-.25),(200,200,.45),table,0)
world=bpy.context.scene.world;world.use_nodes=True;world.node_tree.nodes["Background"].inputs[0].default_value=(.28,.30,.33,1);world.node_tree.nodes["Background"].inputs[1].default_value=.55
def area(loc,power,size,target):
 bpy.ops.object.light_add(type="AREA",location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape="DISK";o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
area((-12,-16,30),4700,17,(0,0,8));area((15,-4,25),3100,14,(0,0,8));area((0,16,28),3600,13,(0,0,8))
bpy.ops.object.camera_add(location=(21,-40,31));cam=bpy.context.object;bpy.context.scene.camera=cam;cam.data.type="ORTHO";cam.data.ortho_scale=31.5
cam.rotation_euler=(Vector((0,0,8.4))-cam.location).to_track_quat("-Z","Y").to_euler()
sc=bpy.context.scene;sc.render.engine="CYCLES";sc.cycles.samples=24;sc.cycles.use_denoising=False
sc.render.resolution_x=1100;sc.render.resolution_y=1000;sc.render.resolution_percentage=100
sc.render.image_settings.file_format="JPEG";sc.render.image_settings.quality=85;sc.view_settings.view_transform="AgX"
sc.render.filepath=str(root/"rugged-v2-exploded.jpg");bpy.ops.render.render(write_still=True)
