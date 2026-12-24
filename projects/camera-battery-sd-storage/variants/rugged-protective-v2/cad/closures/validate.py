"""Basic mesh and sampled kinematic validation; requires Python and OpenSCAD."""
from pathlib import Path
from collections import Counter
import struct, subprocess, tempfile
HERE=Path(__file__).resolve().parent
def mesh(p, check=False):
 d=p.read_bytes();n=struct.unpack_from('<I',d,80)[0];assert len(d)==84+50*n
 edges=Counter();pts=set();vol=0
 for i in range(n):
  v=struct.unpack_from('<12fH',d,84+i*50)[3:12]
  vs=[tuple(round(x,5) for x in v[k:k+3]) for k in (0,3,6)]
  pts.update(vs);a,b,c=vs
  vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
  for a,b in zip(vs,vs[1:]+vs[:1]):edges[tuple(sorted((a,b)))]+=1
 if check:
  assert all(k==2 for k in edges.values()),(p,sum(k!=2 for k in edges.values()))
  assert vol>0
 bounds=tuple(round(max(v[i] for v in pts)-min(v[i] for v in pts),3) for i in range(3))
 return vol,bounds
for p in sorted((HERE.parent.parent/'exports'/'closures').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)
groups=[
 ('hinge-test.scad',[f'intersection(){{body();moving({a});}}' for a in range(0,181,15)]),
 ('rotary-latch-test.scad',[f'intersection(){{pins();swing({a});}}' for a in range(0,31,5)])]
with tempfile.TemporaryDirectory() as tmp:
 for src,exprs in groups:
  s=(HERE/src).read_text().split('if(part=="body")')[0]
  for i,expr in enumerate(exprs):
   p=Path(tmp)/'check.scad';out=Path(tmp)/'check.stl';out.unlink(missing_ok=True);p.write_text(s+expr)
   r=subprocess.run(['openscad','--export-format','binstl','-o',str(out),str(p)],capture_output=True,text=True)
   if out.exists(): assert abs(mesh(out)[0])<.001,(src,i,mesh(out)[0])
   elif 'Current top level object is empty' not in r.stderr: raise RuntimeError(r.stderr)
  print(src,len(exprs),'sampled overlap checks PASS',flush=True)
