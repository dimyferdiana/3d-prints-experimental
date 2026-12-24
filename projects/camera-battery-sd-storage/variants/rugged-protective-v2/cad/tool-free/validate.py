"""Basic mesh and sampled motion checks. Requires OpenSCAD and Python."""
from pathlib import Path
from collections import Counter
import struct,subprocess,tempfile
here=Path(__file__).resolve().parent
def mesh(p,check=False):
 d=p.read_bytes();n=struct.unpack_from('<I',d,80)[0];assert len(d)==84+50*n
 edges=Counter();pts=set();vol=0
 for i in range(n):
  v=struct.unpack_from('<12fH',d,84+i*50)[3:12];vs=[tuple(round(x,5) for x in v[k:k+3]) for k in (0,3,6)]
  pts.update(vs);a,b,c=vs
  vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
  for a,b in zip(vs,vs[1:]+vs[:1]):edges[tuple(sorted((a,b)))]+=1
 if check:assert all(k==2 for k in edges.values()) and vol>0,p
 bounds=tuple(round(max(v[i] for v in pts)-min(v[i] for v in pts),3) for i in range(3))
 return vol,bounds
for p in sorted((here.parent.parent/'exports/tool-free').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)
s=(here/'bayonet-keeper.scad').read_text().split('if(part=="carrier")')[0]
s=s.replace('use <../modular-dovetail-prototype.scad>',f'use <{(here.parent/"modular-dovetail-prototype.scad").resolve()}>')
tests={}
for a in [0,15,30,45,60,75,90]:
 tests[f'pressed-rotation-{a}']=(f'intersection(){{union(){{bayonet_carrier();world_keeper();}}world_key(10,{a},2.4);}}',False)
for z in [2.4,2.7,3.0,3.2]:
 tests[f'locked-lift-{z}']=(f'intersection(){{union(){{bayonet_carrier();world_keeper();}}world_key(10,90,{z});}}',False)
for z in [2.4,3.5,5.5,7.5,10.5,12.5,15]:
 tests[f'insert-key-{z}']=(f'intersection(){{union(){{bayonet_carrier();world_keeper();}}world_key(10,0,{z});}}',False)
tests['locked-rotation-is-blocked']=('intersection(){bayonet_carrier();world_key(10,45,3.2);}',True)
tests['locked-pull-is-blocked']=('intersection(){bayonet_carrier();world_key(10,90,3.7);}',True)
tests['keeper-lift-is-blocked']=('intersection(){translate([0,0,1.4])world_keeper();world_key(10,90,3.2);}',True)
tests['keeper-carrier']=('intersection(){bayonet_carrier();world_keeper();}',False)
tests['plate-carrier-entry']=('intersection(){bayonet_carrier();translate([7,6.8,2.5])baseplate();}',False)
tests['plate-carrier-seated']=('intersection(){bayonet_carrier();translate([7,5,2.5])baseplate();}',False)
tests['plate-keeper']=('intersection(){world_keeper();translate([7,5,2.5])baseplate();}',False)
tests['insert-keeper']=('intersection(){world_keeper();translate([8,8,5.5])insert(1,.3);}',False)
tests['insert-with-raised-keeper']=('intersection(){translate([0,0,1.1])world_keeper();translate([8,18,5.5])insert(1,.3);}',True)
with tempfile.TemporaryDirectory() as td:
 for name,(expr,blocked) in tests.items():
  p=Path(td)/'check.scad';o=Path(td)/'check.stl';o.unlink(missing_ok=True);p.write_text(s+expr)
  r=subprocess.run(['openscad','--export-format','binstl','-o',str(o),str(p)],capture_output=True,text=True)
  if o.exists(): volume=abs(mesh(o)[0])
  elif 'Current top level object is empty' in r.stderr:volume=0
  else:raise RuntimeError((name,r.stderr))
  assert (volume>.001)==blocked,(name,volume,blocked)
  print(name,'PASS',('blocked' if blocked else 'clear'),flush=True)
print(f'PASS {len(tests)} sampled motion/retention intersections',flush=True)
