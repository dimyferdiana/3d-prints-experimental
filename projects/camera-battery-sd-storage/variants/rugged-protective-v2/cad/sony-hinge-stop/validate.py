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
for p in sorted((here.parent.parent/'exports/sony-hinge-stop').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)

s=(here/'hinge-stop.scad').read_text().split('if(part=="shell")')[0]
for f in ['sony-fw50/sony-fw50-master.scad','sony-retainer/retainer.scad']:
 s=s.replace('use <../'+f+'>',f'use <{here.parent/f}>')
tests=[]
for a in [0,-1,-5,-15,-30,-60,-90,-100,-105,-108,-109,-109.5,-110]:
 tests.append((f'full-shell-{a}',f'intersection(){{stopped_shell();rotate_top({a}){{stopped_lid();retainer();}}}}',False))
for a in [0,-5,-15,-30,-60,-90,-110]:
 tests.append((f'contents-{a}',f'intersection(){{contents();rotate_top({a}){{stopped_lid();retainer();}}}}',False))
for a in [-110.5,-111,-115]:
 tests.append((f'overtravel-{a}',f'intersection(){{fixed_stops();rotate_top({a})lid_stops();}}',True))
for x in [4.5,77]:
 tests.append((f'paired-stop-{x}',f'intersection(){{fixed_stops();rotate_top(-111)lid_stops();translate([{x},80,30])cube([4.5,25,30]);}}',True))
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
