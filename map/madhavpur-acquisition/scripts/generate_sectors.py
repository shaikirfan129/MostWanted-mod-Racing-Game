#!/usr/bin/env python3
"""Generate a 500 m UTM Zone 44N sector grid for the buffered Madhavpur AOI."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT / "acquisition_spec.json").read_text(encoding="utf-8"))
W, S, E, N = SPEC["studyArea"]["approxBufferedBBoxWsen"]
SIZE = int(SPEC["sectors"]["sizeMeters"])
LON0 = 81.0
K0, A, E2 = 0.9996, 6378137.0, 0.00669437999014
EP2 = E2 / (1 - E2)

def project(lon, lat):
    latr, lonr, lon0 = math.radians(lat), math.radians(lon), math.radians(LON0)
    n = A / math.sqrt(1 - E2 * math.sin(latr)**2)
    t = math.tan(latr)**2
    c = EP2 * math.cos(latr)**2
    aa = math.cos(latr) * (lonr - lon0)
    m = A * ((1-E2/4-3*E2**2/64-5*E2**3/256)*latr
      -(3*E2/8+3*E2**2/32+45*E2**3/1024)*math.sin(2*latr)
      +(15*E2**2/256+45*E2**3/1024)*math.sin(4*latr)
      -(35*E2**3/3072)*math.sin(6*latr))
    x = 500000 + K0*n*(aa+(1-t+c)*aa**3/6+(5-18*t+t*t+72*c-58*EP2)*aa**5/120)
    y = K0*(m+n*math.tan(latr)*(aa**2/2+(5-t+9*c+4*c*c)*aa**4/24+(61-58*t+t*t+600*c-330*EP2)*aa**6/720))
    if lat < 0: y += 10000000
    return x, y

def inverse(x, y):
    x = (x-500000)/K0
    m = y/K0
    mu = m/(A*(1-E2/4-3*E2**2/64-5*E2**3/256))
    e1 = (1-math.sqrt(1-E2))/(1+math.sqrt(1-E2))
    p = (3*e1/2-27*e1**3/32)*math.sin(2*mu)+(21*e1**2/16-55*e1**4/32)*math.sin(4*mu)+(151*e1**3/96)*math.sin(6*mu)+(1097*e1**4/512)*math.sin(8*mu)
    fp = mu+p
    c1=EP2*math.cos(fp)**2; t1=math.tan(fp)**2
    n1=A/math.sqrt(1-E2*math.sin(fp)**2)
    r1=A*(1-E2)/(1-E2*math.sin(fp)**2)**1.5
    d=x/n1
    lat=fp-(n1*math.tan(fp)/r1)*(d*d/2-(5+3*t1+10*c1-4*c1*c1-9*EP2)*d**4/24+(61+90*t1+298*c1+45*t1*t1-252*EP2-3*c1*c1)*d**6/720)
    lon=math.radians(LON0)+(d-(1+2*t1+c1)*d**3/6+(5-2*c1+28*t1-3*c1*c1+8*EP2+24*t1*t1)*d**5/120)/math.cos(fp)
    return math.degrees(lon), math.degrees(lat)

corners = [project(W,S), project(W,N), project(E,S), project(E,N)]
minx, maxx = min(p[0] for p in corners), max(p[0] for p in corners)
miny, maxy = min(p[1] for p in corners), max(p[1] for p in corners)
x0, y0 = math.floor(minx/SIZE)*SIZE, math.floor(miny/SIZE)*SIZE
nx, ny = math.ceil((maxx-x0)/SIZE), math.ceil((maxy-y0)/SIZE)
features=[]
for row in range(ny):
  for col in range(nx):
    x1,y1=x0+col*SIZE,y0+row*SIZE
    ring=[inverse(x1,y1),inverse(x1+SIZE,y1),inverse(x1+SIZE,y1+SIZE),inverse(x1,y1+SIZE),inverse(x1,y1)]
    features.append({"type":"Feature","id":f"madhavpur-{row:02d}-{col:02d}","properties":{"sector_id":f"MAD-{row+1:02d}-{col+1:02d}","row":row+1,"column":col+1,"size_m":SIZE,"crs":"EPSG:32644","playable_initial":False},"geometry":{"type":"Polygon","coordinates":[ring]}})
# Mark the 20 cells nearest the centre of the buffered study area as initial playable.
cx,cy=project((W+E)/2,(S+N)/2)
ranked=sorted(features,key=lambda f: ((sum(p[0] for p in f["geometry"]["coordinates"][0][:4])/4-cx)**2+(sum(p[1] for p in f["geometry"]["coordinates"][0][:4])/4-cy)**2))
for f in ranked[:20]: f["properties"]["playable_initial"]=True
out={"type":"FeatureCollection","name":"Madhavpur 500m UTM44N sectors","crs":{"type":"name","properties":{"name":"EPSG:4326"}},"features":features}
target=ROOT/"sectors"/"madhavpur_500m_sectors.geojson"
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(out,separators=(",",":")),encoding="utf-8")
summary={"sectorSizeMeters":SIZE,"generatedSectorCount":len(features),"gridDimensions":[nx,ny],"initialPlayableCount":20,"workingCRS":"EPSG:32644","output":"sectors/madhavpur_500m_sectors.geojson","coverage":"500 m UTM-aligned squares covering the buffered bounding box; squares are not clipped to an unprovided district polygon"}
(ROOT/"sectors"/"sector_summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
print(json.dumps(summary,indent=2))
