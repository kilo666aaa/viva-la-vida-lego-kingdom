"""Slower entrance. Hinged knees, the balance over each planted boot and the camera are different clocks."""
from math import *
from acting import interp
from studio import ease
from prologue_timing import LEAD,STEP,PLANT,CLOSE
def action(f,seq,body,legs):
    # f is the new exposure (=original clock + 20). The west boot touches on 11, the east on 23.
    original=f-LEAD
    leg=[
        (1, (15.8,-15.1,.088,1.486,10.1)),
        (4, (10.4,-6.5,.084,1.334,9.8)),
        (7, (-4.1,5.6,.042,1.129,9.3)),
        (STEP,(-17.5,16.7,-.026,.884,8.2)),
        (13,(-14.7,14.5,-.052,.787,7.2)),
        (17,(-1.6,1.6,-.009,.584,5.1)),
        (20,(12.2,-12.4,.052,.408,3.1)),
        (PLANT,(16.9,-16.1,.075,.289,.9)),
        (26,(11.1,-10.3,.063,.159,-1.1)),
        (CLOSE,(0,0,.019,.007,-2.3)),
        (33,(0,0,.008,-.004,-2.7)),
        (37,(0,0,.015,.0,-2.8)),
        (44,(0,0,.009,.0,-2.2)),
        (49,(0,0,.0,.0,-1.))]
    leg+=[(t+LEAD,p) for t,p in legs if t>29]
    hinge=interp(f,leg)
    # Shoulder counter-swing and gaze. His face finds the lens first. The spoken line starts after the plant.
    upper=[
        (1,((-4.4,1.5,3.),(13.,-3.,6.),(-28.,11.,-3.),-13.,(11.,-10.,-1.),-1.,16.)),
        (7,((-3.9,.6,-1.),(13.,-2.,10.),(-9.,12.,-3.),-14.,(-14.,-10.,-1.),-.5,16.)),
        (11,((-3.,-2.2,-4.),(12.,-.5,14.),(12.,12.,-3.),-16.,(-33.,-11.,1.),1.,16.)),
        (16,((-3.,-1.,-2.),(10.,1.,11.),(-3.,11.,-3.),-15.,(-23.,-13.,.0),2.,15.)),
        (22,((-2.,2.2,4.),(7.,-.5,7.),(-25.,11.,-4.),-13.,(9.,-13.,-2.),3.,15.)),
        (26,((-3.3,1.8,3.),(3.,-.7,6.),(-22.,12.,-5.),-13.,(5.,-14.,-1.),5.,15.)),
        (30,((-.3,.8,.7),(4.5,1.,8.),(-13.,13.,-6.),-14.,(-7.,-13.,-3.),6.,16.)),
        (33,((.9,.5,-.3),(5.2,2.1,10.),(-11.,13.,-6.),-17.,(-19.,-15.,-4.),9.,17.)),
        (37,((3.,1.1,.9),(4.4,3.1,11.),(-16.,13.,-6.),-21.,(-34.,-21.,-4.),15.,16.))]
    upper.extend((k+LEAD,v) for k,v in seq if k>=20)
    pose=interp(f,upper)
    return hinge,pose
def trackpoint(f):
    # First 1.20 s: less than a quarter of the lens travel. Avoid an ease-stop-ease halfway through his line.
    if f>=42+LEAD:return f-LEAD
    return interp(f,[(1,1.),(9,1.95),(16,3.68),(23,6.14),(30,9.57),(37,14.19),(43,19.74),(49,26.6),(55,33.95),(60,39.86),(65,45.)])
def lighting(o,cues):
    if o=='West silk':return [(1,3.),(8,9.),(13,42.),(18,132.),(24,338.),(31,608.),(38,714.),(46,724.)]+[(t+LEAD,v) for t,v in cues if t>26]
    if o=='Audience':return [(1,7.),(11,22.),(21,81.),(26,172.),(33,251.)]+[(t+LEAD,v) for t,v in cues if t>18]
    if o=='Backlight':return [(1,2241.),(13,2076.),(23,1985.),(34,1835.)]+[(t+LEAD,v) for t,v in cues if t>13]
    if o=='The seam':return [(1,646.),(15,662.),(31,451.)]+[(t+LEAD,v) for t,v in cues if t>13]
    return [(t+LEAD,v) for t,v in cues]

