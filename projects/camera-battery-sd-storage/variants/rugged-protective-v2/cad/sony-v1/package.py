"""Build and verify the printable STL package from repository exports."""
import csv, io, re, struct, zipfile, hashlib
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
out=root/'exports/sony-v1/sony-np-fw50-v1-print-package.zip'
# category, name, source, quantity, material
parts=[
 ('01_rigid','01-shell','sony-v1/shell.stl',1,'PETG'),
 ('01_rigid','02-lid','sony-v1/lid.stl',1,'PETG'),
 ('01_rigid','03-baseplate','sony-fw50/fw50-baseplate.stl',1,'PETG'),
 ('01_rigid','04-keeper','sony-fw50/fw50-keeper.stl',1,'PETG'),
 ('01_rigid','05-battery-insert','sony-fw50/fw50-battery.stl',2,'PETG'),
 ('01_rigid','06-sd-insert','sony-fw50/fw50-sd.stl',1,'PETG'),
 ('01_rigid','07-bayonet-key','tool-free/bayonet-key.stl',2,'PETG'),
 ('01_rigid','08-latch','sony-latch/flex-v04-beam.stl',1,'PETG'),
 ('01_rigid','09-retainer-plate','sony-retainer/plate.stl',1,'PETG'),
 ('02_flexible','10-bayonet-washer','tool-free/bayonet-washer.stl',2,'TPU'),
 ('02_flexible','11-battery-pad','sony-retainer/battery-pad.stl',2,'TPU'),
 ('02_flexible','12-sd-pad','sony-retainer/sd-pad.stl',1,'TPU'),
 ('03_test_first','battery-fit-gauge','sony-fw50/fw50-fit-gauge.stl',1,'PLA/PETG'),
 ('03_test_first','battery-dummy','sony-fw50/fw50-battery-dummy.stl',2,'PLA/PETG'),
 ('03_test_first','sd-dummy','sony-fw50/fw50-sd-dummy.stl',4,'PLA/PETG'),
 ('03_test_first','hinge-shell-coupon','sony-hinge-stop/shell-coupon.stl',1,'PETG'),
 ('03_test_first','hinge-lid-coupon','sony-hinge-stop/lid-coupon.stl',1,'PETG'),
 ('03_test_first','latch-shell-fixture','sony-latch/hinged-shell.stl',1,'PETG'),
 ('03_test_first','latch-lid-fixture','sony-latch/hinged-lid.stl',1,'PETG'),
 ('03_test_first','bayonet-carrier-coupon','tool-free/bayonet-carrier.stl',1,'PETG'),
 ('03_test_first','bayonet-keeper-coupon','tool-free/bayonet-keeper.stl',1,'PETG'),
]
def inspect(data):
 n=struct.unpack_from('<I',data,80)[0] if len(data)>84 else 0
 if len(data)==84+50*n:
  vertices=[struct.unpack_from('<3f',data,84+50*i+12+12*j) for i in range(n) for j in range(3)]
 else:
  vertices=[tuple(map(float,m)) for m in re.findall(rb'vertex\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)',data)]
 assert vertices and len(vertices)%3==0
 v=[tuple(round(x,5) for x in p) for p in vertices];edges=Counter();vol=0
 for i in range(0,len(v),3):
  a,b,c=v[i:i+3]
  for j,k in [(a,b),(b,c),(c,a)]:edges[tuple(sorted((j,k)))]+=1
  vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
 assert set(edges.values())=={2} and vol>0,(set(edges.values()),vol)
 bounds=[round(max(p[i] for p in v)-min(p[i] for p in v),3) for i in range(3)]
 return bounds,round(vol,3)
manifest=io.StringIO();w=csv.writer(manifest);w.writerow(['file','quantity','material','bounding_size_mm','solid_volume_mm3','sha256','repository_source'])
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for folder,name,src,qty,material in parts:
  data=(root/'exports'/src).read_bytes();bounds,vol=inspect(data)
  dest=f'{folder}/{name}.stl'
  z.writestr(dest,data)
  w.writerow([dest,qty,material,' x '.join(map(str,bounds)),vol,hashlib.sha256(data).hexdigest(),src])
  print('PASS',name,bounds,vol)
 z.writestr('print-manifest.csv',manifest.getvalue())
 guide=(root/'prototypes/sony-v1-print-guide.md').read_text()
 guide=guide.replace('../assets/renders/','04_reference/').replace('../exports/sony-v1/print-manifest.csv','print-manifest.csv')
 base='https://github.com/dimyferdiana/3d-prints-experimental/blob/main/projects/camera-battery-sd-storage/variants/rugged-protective-v2/'
 guide=re.sub(r'\]\(\.\./([^)]*)\)',lambda m:']('+base+m.group(1)+')',guide)
 guide=re.sub(r'\]\(([^/():]+-test\.md)\)',lambda m:']('+base+'prototypes/'+m.group(1)+')',guide)
 z.writestr('START-HERE.md',guide)
 for name in ['sony-v1-open.jpg','sony-v1-exploded.jpg']:
  z.write(root/'assets/renders'/name,'04_reference/'+name)
 z.write(root/'assets/sony-hinge-stop-operation.svg','04_reference/hinge-stop.svg')
 z.write(root/'assets/flex-v04-operation.svg','04_reference/latch-operation.svg')
(root/'exports/sony-v1/print-manifest.csv').write_text(manifest.getvalue())
with zipfile.ZipFile(out) as z:assert z.testzip() is None
print('PASS zip integrity',out.name,'STLs',len(parts),'assembly qty',sum(p[3] for p in parts if not p[0].startswith('03')))
