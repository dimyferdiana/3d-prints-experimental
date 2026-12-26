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
for p in sorted((here.parent.parent/'exports/sony-v1').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)

s=(here/'sony-v1.scad').read_text().split('if(part=="shell")')[0]
for f in ['sony-fw50/sony-fw50-master.scad','sony-retainer/retainer.scad','sony-hinge-stop/hinge-stop.scad','sony-latch/flex-v04.scad','tool-free/bayonet-keeper.scad']:
 s=s.replace('use <../'+f+'>',f'use <{here.parent/f}>')
tests=[
 ('latch-rest-closed','intersection(){mounted_latch();final_lid();}',False),
 ('latch-rest-opening','intersection(){mounted_latch();final_top(-1)final_lid();}',True),
 ('latch-shell-rest','intersection(){mounted_latch();final_shell();}',False),
 ('latch-shell-pulled','intersection(){mounted_latch(3.5);final_shell();}',False),
 ('inside-fasteners-contents','intersection(){latch_hardware_inside();final_contents();}',False),
 ('inside-fasteners-shell','intersection(){latch_hardware_inside();final_shell();}',False),
 ('stop-overtravel','intersection(){fixed_stops();final_top(-111)lid_stops();}',True),
 ]
for a in [0,-.25,-.5,-1,-1.5,-2,-3,-4,-5,-6,-8,-10,-15,-20,-45,-70,-100,-110]:
 tests.append((f'latch-pulled-{a}',f'intersection(){{mounted_latch(3.5);final_top({a})final_lid();}}',False))
for a in [0,-1,-5,-15,-30,-60,-90,-110]:
 tests.append((f'full-top-{a}',f'intersection(){{union(){{final_shell();final_contents();latch_hardware_inside();}}final_top({a}){{final_lid();retainer();}}}}',False))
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
