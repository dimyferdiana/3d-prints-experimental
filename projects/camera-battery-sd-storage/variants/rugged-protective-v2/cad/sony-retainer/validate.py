"""Basic STL and sampled nominal interference checks; no material simulation."""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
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
 return vol,tuple(round(max(v[i] for v in pts)-min(v[i] for v in pts),3) for i in range(3))
for p in sorted((here.parent.parent/'exports/sony-retainer').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)
s=(here/'retainer.scad').read_text().split('if(part=="lid")')[0]
s=s.replace('use <../sony-fw50/sony-fw50-master.scad>',f'use <{here.parent/"sony-fw50/sony-fw50-master.scad"}>')
# use original modules explicitly in temp source.
s+=f'\nuse <{here.parent/"sony-fw50/sony-fw50-master.scad"}>\n'
tests=[('plate-pads','intersection(){plate();union(){for(i=[0:2])world_pad(i);}}',False),
 ('lid-retainer','intersection(){revised_lid();retainer();}',False)]
for a in [0,-1,-2,-5,-10,-15,-30,-60,-90,-110]:
 tests.append((f'contents-{a}',f'intersection(){{contents();rot_lid({a}){{revised_lid();retainer();}}}}',False))
 tests.append((f'shell-{a}',f'intersection(){{shell();rot_lid({a}){{revised_lid();retainer();}}}}',False))
tests += [('battery-lift-.5','intersection(){world_pad(0);translate([0,0,.5])world_batt_dummy(0);}',True),('sd-lift-.3','intersection(){world_pad(2);translate([0,0,.3])world_sd_dummy(0);}',True)]
def run(test):
 name,expr,expect=test
 with tempfile.TemporaryDirectory() as td:
  p=Path(td)/'check.scad';o=Path(td)/'check.stl';p.write_text(s+expr)
  r=subprocess.run(['openscad','--export-format','binstl','-o',str(o),str(p)],capture_output=True,text=True)
  if o.exists():vol=abs(mesh(o)[0])
  elif 'Current top level object is empty' in r.stderr:vol=0
  else:raise RuntimeError((name,r.stderr))
  result=(vol>.001)==expect
  print('PASS' if result else 'FAIL',name,round(vol,5),flush=True)
  return result
with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(run,tests))
assert all(results)
print('PASS',len(tests),'sampled checks')
