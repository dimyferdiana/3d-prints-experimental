"""Basic mesh and sampled nominal intersection checks, not physical validation."""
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
 if check:assert all(k==2 for k in edges.values()) and vol>0,(p,vol)
 bounds=tuple(round(max(v[i] for v in pts)-min(v[i] for v in pts),3) for i in range(3))
 return vol,bounds
for p in sorted((here.parent.parent/'exports/sony-fw50').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)
s=(here/'sony-fw50-master.scad').read_text().split('if(part=="shell")')[0]
for n in ['modular-dovetail-prototype.scad','tool-free/bayonet-keeper.scad']:
 s=s.replace('use <../'+n+'>',f'use <{(here.parent/n).resolve()}>')
tests={}
for a in [0,-5,-15,-30,-60,-90,-110]:
 tests[f'lid-sweep-{a}']=f'intersection(){{shell();moving_lid({a});}}'
for dy in [0,2.5,5,7.5,10]:
 tests[f'batt-slide-{dy}']=f'intersection(){{world_plate();world_batt(0,{dy});}}'
for dy in [0,5,10]:
 tests[f'sd-slide-{dy}']=f'intersection(){{world_plate();world_sd({dy});}}'
tests['battery-pocket']='intersection(){world_batt(0);world_batt_dummy(0);}'
tests['sd-pocket']='intersection(){world_sd();world_sd_dummy(0);}'
tests['shell-plate-entry']='intersection(){shell();translate([7,6.8,2.5])sony_plate();}'
tests['shell-plate-seated']='intersection(){shell();world_plate();}'
tests['shell-keeper']='intersection(){shell();world_keeper();}'
tests['keeper-plate']='intersection(){world_keeper();world_plate();}'
tests['keeper-module']='intersection(){world_keeper();world_batt(0);}'
tests['closed-lid-contents']='intersection(){lid();union(){world_batt_dummy(0);world_batt_dummy(1);for(i=[0:3])world_sd_dummy(i);for(x=key_x)world_key(x);}}'
for a in [0,45,90]:
 tests[f'key-pressed-{a}']=f'intersection(){{union(){{shell();world_keeper();}}world_key(10,{a},2.4);}}'
tests['key-locked']='intersection(){union(){shell();world_keeper();}world_key(10,90,3.2);}'
failures=[]
with tempfile.TemporaryDirectory() as td:
 for name,expr in tests.items():
  p=Path(td)/'check.scad';o=Path(td)/'check.stl';o.unlink(missing_ok=True);p.write_text(s+expr)
  r=subprocess.run(['openscad','--export-format','binstl','-o',str(o),str(p)],capture_output=True,text=True)
  if o.exists():vol=abs(mesh(o)[0])
  elif 'Current top level object is empty' in r.stderr:vol=0
  else:raise RuntimeError((name,r.stderr))
  if vol>.001:
   failures.append((name,vol));print('FAIL',name,vol,flush=True)
  else: print('PASS',name,flush=True)
assert not failures,failures
print(f'PASS {len(tests)} sampled intersections',flush=True)
