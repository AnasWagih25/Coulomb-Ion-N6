"""Coulomb Ion N6 • Facet 01. Millimetres. Origin on table under mount rectangle centre.
X points toward both ribbons, Y toward the battery. Requires CadQuery 2.8.
"""
import cadquery as cq, math, json
from pathlib import Path
from dataclasses import dataclass,asdict

@dataclass(frozen=True)
class ModelParameters:
    width:float=64
    depth:float=43
    height:float=16.8
    roof:float=2
    floor:float=2
    wall:float=1.8
    board_z:float=6.6
    pcb:float=1.6
    bore:float=2.10
    nut_flats:float=3.50
    nut_depth:float=2.4
    head_recess:float=.40
    spring:float=1.20
    contact_z:float=11.
    stop_gap:float=.7
    seam_z:float=7.4
    build_area:float=100.

holes=[(x,y) for x in [-25.975,25.975] for y in [-15.575,15.575]]
def feature_manifest(p):
    return dict(hole_centres=holes,switch_centres=[[-8.78,8.22],[-8.78,-8.22]],
                camera_width=16.3,lcd_main_width=26.5,header_centres=[[2.58,13.82],[-2.5,-13.82]],
                microphone=[17.1,-4.1],status_led=[-22.63,9.72],battery_axis_x=-16.86)
def box(x,y,w,h,z,Z,r=0):
    v=cq.Workplane('XY',origin=(x,y,z)).box(w,h,Z-z,centered=(True,True,False))
    return (v.edges('|Z').fillet(r) if r else v).val()
def disk(x,y,r,z,Z):return cq.Solid.makeCylinder(r,Z-z,(x,y,z))
def cone(x,y,r,R,z,Z):return cq.Solid.makeCone(r,R,Z-z,(x,y,z))
def hull(p,g,z,Z):
    x=p.width/2-g;y=p.depth/2-g
    d=5.8-(2-math.sqrt(2))*g
    pts=[(x-d,y),(-x+d,y),(-x,y-d),(-x,-y+d),(-x+d,-y),(x-d,-y),(x,-y+d),(x,y-d)]
    return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().extrude(Z-z).edges('|Z').fillet(2.3-g*.7)
def build_model(p=ModelParameters()):
    t=p.height;f=p.floor;b=t-p.roof;s=p.seam_z;z=p.board_z
    a=hull(p,0,0,s).faces('<Z').edges().chamfer(.55).faces('>Z').edges().chamfer(.28).val().cut(hull(p,p.wall,f,s+1).val())
    l=hull(p,0,s,t).faces('>Z').edges().chamfer(.65).faces('<Z').edges().chamfer(.28).val().cut(hull(p,p.wall,s-1,b).val())
    # Port entries reach the split line. Both parts grow from flat outer faces.
    a=a.cut(box(-32,0,8,15.4,4.9,10)).cut(box(-16.86,21,11.2,6,6.55,10))
    l=l.cut(box(-32,0,8,15.4,3,b+.01)).cut(box(-16.86,21,11.2,6,3,b+.02))
    # Right-hand edge is open between the service windows.
    for x,y,w,h,r in [(2.58,13.82,30.95,4.15,.55),(-2.50,-13.82,41.11,4.15,.55),(29.1,-5.1,17.8,16.3,.48)]:
        l=l.cut(box(x,y,w,h,4,t+2,r))
    l=l.cut(box(32,1,7,25.8,4,b+.01)).cut(disk(17.1,-4.1,1.42,b-1,t+1)).cut(disk(-22.63,9.72,1.12,b-1,t+1))
    a=a.cut(box(30,-.1,20.2,26.5,-1,s+1,.52))
    # Debug and accessory access, then a graduated grille below the processor.
    a=a.cut(box(-17,13.2,11,7,-1,f+1,1.25)).cut(box(5.9,-9.9,13,6,-1,f+1,1.25))
    for i in range(-4,5):
        a=a.cut(box(-2.7+3.0*i,1.6,1.58,15-abs(i)*1.6,-1,f+1,.77))
    for x,y in holes:
        a=a.fuse(cone(x,y,2.85,1.70,f-.15,4)).fuse(disk(x,y,1.70,3.99,z))
        l=l.fuse(cone(x,y,1.70,2.50,b-2,b+.1)).fuse(disk(x,y,1.70,z+p.pcb,b-1.99))
        # Nut collars locally round off the edges of the underside opening.
        a=a.fuse(disk(x,y,2.85,0,f+.04))
        pilot=disk(x,y,p.bore/2,-1,t+1)
        nut=cq.Workplane('XY',origin=(x,y,-.5)).polygon(6,p.nut_flats*2/math.sqrt(3)).extrude(p.nut_depth+.5).val()
        a=a.cut(nut).cut(pilot)
        l=l.cut(pilot).cut(disk(x,y,2.05,t-p.head_recess,t+1))
    # Trim both retaining collars clear of the LCD latch sweep.
    a=a.cut(box(30,0,19,26.32,-1,5,.6))
    # Two matched cantilevers. A shallow crossbar on each side limits inward travel.
    for y in [8.22,-8.22]:
        x=-8.78
        l=l.cut(box(x+4.2,y,15.6,5.32,b-1,t+1,1.75))
        l=l.fuse(box(x+5,y,15.5,3.76,t-p.spring,t,1.32))
        l=l.fuse(cone(x,y,.82,1.5,p.contact_z,t-p.spring+.05))
        for q in [-1,1]:
            l=l.fuse(box(x,y+q*2.48,2.85,1.90,t-p.spring-p.stop_gap-.90,t-p.spring-p.stop_gap,.29))
        # Short labels in the fixed bezel. The split R has no loose island.
        if y>0:
            lines=[[(-16.9,1.4),(-16.9,-1.45)],[(-15.35,1.4),(-15.1,1.4),(-14.48,.8),(-14.48,.20),(-15.04,-.3),(-16.88,-.3)],[(-15.57,-.3),(-14.4,-1.45)]]
        else:
            lines=[[(-16.90,1.44),(-16.90,-.82),(-16.22,-1.44),(-15.16,-1.44),(-14.48,-.82),(-14.48,1.44)]]
        for line in lines:
            for (u,v),(m,n) in zip(line,line[1:]):
                l=l.cut(cq.Workplane('XY',origin=((u+m)/2,y+(v+n)/2,b-1)).slot2D(math.hypot(m-u,n-v)+.64,.64,math.degrees(math.atan2(n-v,m-u))).extrude(4).val())
    # Coulomb mark and tapered five-slot heat vent.
    x=-23
    ring=disk(x,0,6.10,b-1,t+1).cut(disk(x,0,3.97,b-2,t+2))
    wedge=cq.Workplane('XY',origin=(0,0,b-2)).polyline([(x,0),(x+9,12),(x+9,-12)]).close().extrude(7).val()
    l=l.cut(ring.cut(wedge)).cut(box(x+4.16,0,5.2,1.62,b-1,t+1,.21)).cut(box(x+4.16,0,1.62,5.2,b-1,t+1,.21))
    for i,length in enumerate([4,8,12,8,4]):
        l=l.cut(box(8.90+2.23*i,2.05,1.28,length,b-.2,t+1,.63))
    parts=dict(tray=a.clean(),face=l.clean())
    assembly=cq.Assembly(name='Ion-N6-Facet')
    for k,v in parts.items():
        assert v.isValid() and len(v.Solids())==1 and v.Volume()>0,k
        assembly.add(v,name=k,color=cq.Color('#15151C' if k=='tray' else '#FF492D'))
    return parts,assembly

def export(out=Path('build'),p=ModelParameters(),inspection=False):
    out.mkdir(exist_ok=True)
    parts,assembly=build_model(p)
    assembly.export(str(out/'assembly.step'))
    report={'units':'mm, mm2, mm3','design_parameter':asdict(p),'features':feature_manifest(p),'geometry':{}}
    assert parts['tray'].intersect(parts['face']).Volume()<1e-6
    for k,part in parts.items():
        if inspection:part.exportStep(str(out/(k+'-assembled.step')))
        v=part if k=='tray' else part.rotate((0,0,0),(1,0,0),180).translate((0,0,p.height))
        v.exportStep(str(out/(k+'.step')))
        a=cq.importers.importStep(str(out/(k+'.step'))).val()
        bb=a.BoundingBox()
        assert a.isValid() and len(a.Solids())==1 and abs(v.Volume()-a.Volume())<.01
        assert abs(bb.zmin)<.001 and max(bb.xlen,bb.ylen)<p.build_area
        report['geometry'][k]=dict(volume=round(a.Volume(),3),area=round(a.Area(),3),size=[round(n,3) for n in (bb.xlen,bb.ylen,bb.zlen)])
    (out/'dimensions.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['geometry'])
if __name__=='__main__':export()
