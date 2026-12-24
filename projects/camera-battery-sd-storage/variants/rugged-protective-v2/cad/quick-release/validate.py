"""Basic STL checks and sampled nominal planar motion; no physical validation."""
from pathlib import Path
from collections import Counter
import struct,subprocess,tempfile,math
here=Path(__file__).resolve().parent
def mesh(p,check=False):
 d=p.read_bytes();n=struct.unpack_from('<I',d,80)[0];assert len(d)==84+50*n
 edges=Counter();pts=set();vol=0
 for i in range(n):
  v=struct.unpack_from('<12fH',d,84+i*50)[3:12]
  vs=[tuple(round(x,5) for x in v[k:k+3]) for k in (0,3,6)];pts.update(vs);a,b,c=vs
  vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
  for a,b in zip(vs,vs[1:]+vs[:1]):edges[tuple(sorted((a,b)))]+=1
 if check:assert all(k==2 for k in edges.values()) and vol>0,p
 bounds=tuple(round(max(v[i] for v in pts)-min(v[i] for v in pts),3) for i in range(3))
 return vol,bounds
for p in sorted((here.parent.parent/'exports/quick-release').glob('*.stl')):
 print(p.name,mesh(p,True),'PASS',flush=True)
s=(here/'overcenter-latch.scad').read_text().split('if(part=="body")')[0]
L=40.8; nominal=32.5
tests={}
for a in [100,110,120,130,140,150,160,170,180,190,196]:
 tests[f'lever-stop-{a}']=f'intersection(){{body();moving_lever({a});}}'
# Test actual keeper shank against hook, with <=0.5mm modeled radial play.
# Simulated lateral compliance allows crossing dead center. Actual compression
# and preload depend on printer, material and assembled fixture.
max_compression=0;end_t=0
for a in [196,190,185,180,175,170,165,160,150,140,130,120,110,100]:
 ax=9*math.cos(math.radians(a));ay=9*math.sin(math.radians(a))
 g=min(nominal,ax+math.sqrt((L+.45)**2-ay**2))
 max_compression=max(max_compression,nominal-g)
 d=math.hypot(g-ax,ay);t=0
 if d<L:
  # Solve radius of the diagonal open slot centerline.
  end=math.hypot(L-6,-9)
  if d<end:continue
  lo,hi=0,1
  for _ in range(50):
   t=(lo+hi)/2
   if math.hypot(L-6*t,-9*t)>d:lo=t
   else:hi=t
  t=(lo+hi)/2
 rot=math.degrees(math.atan2(-ay,g-ax)-math.atan2(-9*t,L-6*t))
 end_t=max(end_t,t)
 tests[f'keeper-path-{a}']=f'intersection(){{pin(cx({g}),pivot[1],11.5,4);moving_link({a},{g},{rot});}}'
 print(f'a={a:3d} gap={g:.3f} slot={t:.3f} rot={rot:.3f}',flush=True)
with tempfile.TemporaryDirectory() as td:
 for name,expr in tests.items():
  p=Path(td)/'check.scad';o=Path(td)/'check.stl';o.unlink(missing_ok=True);p.write_text(s+expr)
  r=subprocess.run(['openscad','--export-format','binstl','-o',str(o),str(p)],capture_output=True,text=True)
  if o.exists():assert abs(mesh(o)[0])<.001,(name,mesh(o)[0])
  elif 'Current top level object is empty' not in r.stderr:raise RuntimeError((name,r.stderr))
 print(f'PASS {len(tests)} sampled overlaps; nominal compliance model up to {max_compression:.3f} mm; slot travel sampled to {end_t:.3f}',flush=True)
