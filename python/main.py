from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from math import radians, sin, cos, asin, sqrt
app=FastAPI(title='RouteSphere processing')
class Point(BaseModel):
    lat:float=Field(ge=-90,le=90)
    lon:float=Field(ge=-180,le=180)
class Stop(Point):
    name:str
    weight:float=Field(gt=0)
    earliest:float=Field(default=0,ge=0)
    latest:float=Field(default=1440,gt=0)
class Plan(BaseModel):
    start:Point
    capacity:float=Field(gt=0)
    stops:list[Stop]=Field(max_length=200)
def distance(a,b):
    h=sin(radians(b.lat-a.lat)/2)**2+cos(radians(a.lat))*cos(radians(b.lat))*sin(radians(b.lon-a.lon)/2)**2
    return 12742*asin(sqrt(min(1,h)))
@app.get('/health')
def health():return {'ok':True}
@app.post('/optimize')
def optimize(p:Plan):
    if sum(s.weight for s in p.stops)>p.capacity:raise HTTPException(422,'Capacity exceeded')
    remaining=p.stops[:]; current=p.start; total=0; minutes=0; result=[]
    while remaining:
        feasible=[s for s in remaining if max(s.earliest,minutes+distance(current,s)*1.5)<=s.latest]
        if not feasible:raise HTTPException(422,'No feasible next stop')
        s=min(feasible,key=lambda s:distance(current,s));d=distance(current,s);total+=d;minutes=max(s.earliest,minutes+d*1.5);result.append({'name':s.name,'eta_minutes':round(minutes,1)});remaining.remove(s);current=s
    return {'stops':result,'distance_km':round(total,2),'estimated_minutes':round(minutes,1),'method':'greedy straight-line estimate'}
@app.post('/eta')
def eta(start:Point,end:Point):return {'minutes':round(distance(start,end)*1.5,1)}
