"""Run from facet-3010. Conservative boxes include all populated CAD model extents."""
from facet import *
import csv, itertools
p=ModelParameters()
parts,other=build_model(p); a={**parts,**other}
rev=cq.importers.importStep('assembly.step').val()
assert len(rev.Solids())==len(a) and rev.isValid()
def dist(a,b):
 return a.distance(b)
cache={}
def bb(a):
 if a not in cache:cache[a]=a.BoundingBox()
 return cache[a]
def low(a,b):
 r=bb(a);s=bb(b)
 return sum(max(0,getattr(r,z+'min')-getattr(s,z+'max'),getattr(s,z+'min')-getattr(r,z+'max'))**2 for z in 'xyz')**.5
err=[]
def collide(k,l,u,v):
 vol=u.intersect(v).Volume()
 if vol>1e-5:err.append([k,l,vol]);print('Collision',k,l,vol,flush=True)
for (k,u),(l,v) in itertools.combinations(a.items(),2):
 if low(u,v)<1e-5:collide(k,l,u,v)
pcb=box(0,0,55.8,35,6.6,8.2,1.925).fuse(box(-28.4,0,1.4,12.7,6.6,8.2)).clean()
for x,y in holes:pcb=pcb.cut(disk(x,y,.90,6,9))
for k,u in a.items():
 if low(pcb,u)<1e-5:collide(k,'board',u,pcb)
def components():
 for r in csv.DictReader(open('envelopes.csv')):
  x,X,y,Y,z,Z=map(float,list(r.values())[2:8])
  yield r['ref'],box((x+X)/2-127.9,(y+Y)/2+111.43,X-x,Y-y,z+p.board_z,Z+p.board_z)
c=dict(components())
assert len(c)==211
rows=[]
for k,u in a.items():
 md=1e4;mk=''
 for l,v in sorted(c.items(),key=lambda item:low(u,item[1])):
  d=low(u,v)
  if d>md+1e-6:break
  if d<1e-6:collide(k,l,u,v)
  if k=='bondline' and l=='U2':continue
  d=dist(u,v)
  if d<md:md=d;mk=l
 print(k,mk,round(md,4),flush=True);rows.append([k,mk,round(md,4)])
assert dist(c['U2'],a['bondline'])<.0001
for x,y in fasteners(p):
 collide('fan','pin bore',a['fan-envelope'],disk(x,y,1.44,16,26))
for x,y in holes:
 for k in ('face','tray','lid'):collide(k,'M1.6 passage',a[k],disk(x,y,1.049,-1,27))
cap=disk(p.fan_x,0,p.cutout/2,27.0,27.5)
op=(cap.Volume()-cap.intersect(a['lid']).Volume())/.5
print('Aperture, clear intake, lateral, mm2',cap.Volume()*2,op,20*2.8*5.38)
l=parts['lid']
for y in [8.22,-8.22]:
 assert l.intersect(disk(-8.78,y,.60,10.69,10.999)).Volume()<1e-7
 assert l.intersect(disk(-8.78,y,.60,11,11.1)).Volume()>.1
 assert dist(l.intersect(box(-12.3,y,.75,1.,15,19)),a['face'])>.44
for x,y in holes:
 collide('tray','M1.6 head',a['tray'],disk(x,y,1.89,0,1.70))
 collide('lid','M1.6 sliding nut',a['lid'],box(x,y-math.copysign(1.5,y),3.2,3.0,24.96,26.32))
items=[{'name': 'J1 exterior flex insertion corridor', 'bounds_mm': [[27.05, -10.875, 8.9], [42, 0.675, 9.24]]}, {'name': 'J1 latch and vertical service opening', 'bounds_mm': [[21, -12.65, 10.2], [27.25, 2.45, 19]]}, {'name': 'J2 exterior flex insertion corridor', 'bounds_mm': [[27, -10.9, 5.38], [42, 9.52, 5.72]]}, {'name': 'USB plug shoulder', 'bounds_mm': [[-54.55, -6.75, 6.08], [-29.55, 6.75, 13.58]]}, {'name': 'Battery plug', 'bounds_mm': [[-21.36, 15.54, 7.69], [-12.36, 31.99, 14.19]]}, {'name': 'LCD latch', 'bounds_mm': [[20.76, -12.74, -1], [27.14, 11.36, 4.5]]}]
access=[]
for g,ref in zip(items,['J1','J1','J2','USBC1','CN2','J2']):
 (x,y,z),(X,Y,Z)=g['bounds_mm'];tool=box((x+X)/2,(y+Y)/2,X-x,Y-y,z,Z)
 # J1 is serviced with the entire upper assembly lifted away.
 servicing=g['name'].startswith('J1 latch')
 fitted={'tray':parts['tray']} if servicing else a
 for n,obj in c.items():
  if n!=ref and low(obj,tool)<.001:collide(g['name'],n,tool,obj)
 gap=min(dist(obj,tool)for obj in fitted.values()if low(obj,tool)<4)
 assert gap>.01,(g['name'],gap)
 print(g['name'],round(gap,4),'open case' if servicing else 'closed',flush=True)
 access.append([g['name'],g['bounds_mm'],round(gap,4),'upper parts removed' if servicing else 'assembled'])
assert not err,err
Path('fit.json').write_text(json.dumps(dict(revision='D32',boxes=len(c),parts=len(a),port_gauges=access,common_volume_flags=err,intake_open_mm2=round(op,2),slot_area_mm2=round(20*2.8*5.38,2),minimum_gaps_mm=rows,exception='Intended U2 bond excluded from gap ranking',method='Nominal axis-aligned component envelopes and KiCad stepped and rounded profile, nominal 1.6 mm. Static gauges only. No tolerance or swept bends.'),indent=2)+'\n')
