"""On the second sounding, the clapper is suspended just over the golden canal.
The course and position of the one spark are carried forward into the next shot.
"""
from weight import *
from riverlock import ore,honey,scalegold,ship,silkblue
from campanile import gantry
P=V((31.6,-31.7,46.12))
def damaged_hall():
    p=next(o for o in sc.objects if o.name.startswith('CITADEL •'))
    q=next(x for x in p.children if x.name.startswith('House of Vesper'))
    obj=next(x for x in q.children if x.name.startswith('Lantern of a thousand lights'))
    low,dome,roof=split_hall(obj,[45.59,76.349],'The broken lantern')
    for c in q.children:
        if c.name.startswith('Wind vane'):c.hide_render=True
    for c,pos,rot in [(roof,(-73.51,-12,-138),(-9,-147,12)),(dome,(47,2.85,-79.77),(1,71,3)),(low,(11.812,9.73,-27.14),(3,21,5))]:
        c.location+=V(pos);c.rotation_euler=tuple(map(R,rot))
    for j,o in enumerate(v for v in p.children if v.name.startswith('Watchtower')):
        x,y,z=o.location;s=1 if x>0 else -1
        if abs(x)>114 or abs(x)<32 or (abs(x)>102 and s>0):continue
        h={32:72.362,47:91.714,84:67.868,107:82.152,71:39.659}.get(int(abs(x)))
        if h is None:continue
        obj=next(v for v in o.children if v.name.startswith('Ashlar'))
        for v in o.children:
            if v.name.startswith('Wind vane'):v.hide_render=True
        low,high=split_hall(obj,[h*1.051],'The roof below')
        high.location+=V((s*(19.51+j%6),-17.12,-h-2.84));high.rotation_euler.y=R(s*(87+j*2.83))
        low.location+=V((s*3.531,2.355,-h*(.16+.13*(j%2))));low.rotation_euler=tuple(map(R,(3.24,s*(9.7+j%6),4)))
def river():
    # The next camera is 0.46 metres ahead of this one. Keep the same boat, paving, rig and people.
    from riverlock import wharves, sunlark, goldflow, streetbank
    wharves(True)
    goldflow(True)
    sunlark(True)
    b=Batch('The basin beyond the turn',rng=897)
    from shipwright import postlight,sailor,granite,ashlar
    for side in (-1,1):
        x=side*10.136
        for i in range(30):
            y=-44.136-i*1.443
            b.b((x+side*19.469,y,-.481),(39.51,1.457,4.997),ashlar)
            for k in range(6):
                b.b((side*9.964,y,.137+k*.341),(.411,1.424,.324),b.rng.choice(granite))
            b.b((x+side*2.168,y,2.06),(5.044,1.421,.179),warmstone)
            if i%2==0:
                b.stud((side*9.593,y,-.472),.177,3.122,timber)
                b.stud((side*9.593,y,2.539),.213,.147,brass)
            if i%4==1:postlight(b,x,y,2.13,.42)
            if i%5:sailor(b,(side*(11.229+.431*sin(i)),y,2.152),b.rng.choice([wine,teal,sky,navy]),-74*side,.928,i%3==0)
        for k in range(3):
            from masonry import facade
            facade(131+k*72+side,(side*19.763,-49.747-k*11.877,2.031),-90*side,4+k%2,11.345,11.455,1,store=True)
    for j in range(-55,-38):
        y=-17.745+j*.869
        for i in range(-6,7):
            x=i*1.608+.774*(j%2)
            m=b.rng.choice([ore,honey,scalegold,ore,brass])
            b.b((x,y,.021),(1.571,.832,.218),m,cap=(1.523,.789))
            for d in (-1,1):b.stud((x+d*.396,y,.11),.206,.095,m,10)
    b.finish()
def build():
    vista('storm',11,217,.542,(-.93,.372,.627),2.613,5.037)
    moonglow((-92,377,141),19.87,1.038)
    sound(False,False,False)
    for c in list(sc.objects):
        if c.type=='LIGHT' and c.name.startswith(('Lantern district','The crown under','Navigator','Backwash')):
            light_track(c,[(3344,c.data.energy),(3460,c.data.energy),(3506,0)])
    damaged_hall();river()
    light('Moon on the canvas',(1.654,-55.413,31.822),(0,-17.688,10.583),1437,'B6E1FF',1.921)
    light('New day',(-6.172,-24.353,7.281),(1.873,-18.99,3.224),76,'FFD799',8.662)
    q,bell=gantry(P)
    bell.animation_data_clear()
    t=next(c for c in bell.children if c.name.startswith('Tongue'));t.animation_data_clear()
    path0=[
        (3344,((31.6,-31.7,45.723),(1.9,-.5,-.63))),
        (3354,((31.6,-31.7,45.723),(-7.4,1.7,0))),
        (3368,((31.6,-31.7,45.723),(14.561,8,1))),
        (3381,((31.6,-31.7,45.723),(-17.1,-10.7,-.14))),
        (3392,((31.6,-31.7,45.723),(11,-4,1.94))),
        (3401,((31.6,-31.7,45.723),(-28.5,4.173,1))),
        (3409,((31.48,-35.274,45.408),(-32.747,9.112,1))),
        (3417,((30.727,-40.933,44.116),(-24.637,14.237,-6))),
        (3426,((27.756,-45.133,41.054),(-10.629,16.683,-12))),
        (3436,((21.643,-48.271,35.712),(3.254,24.691,-22))),
        (3447,((13.757,-49.034,27.118),(12.417,14.679,-44))),
        (3456,((7.856,-47.51,18.152),(7.291,-8.236,-64))),
        (3464,((3.166,-46.784,10.741),(1.573,-14.774,-83))),
        (3469,((1.62,-46.087,7.892),(-1.266,-5.61,-91))),
        (3473,((1.331,-45.996,8.269),(-2.457,4.284,-96))),
        (3479,((1.368,-45.929,9.762),(2.841,8.511,-93))),
        (3489,((1.45,-45.933,9.014),(2.032,-6.841,-87))),
        (3500,((1.447,-45.957,8.539),(-1.263,1.634,-89))),
        (3511,((1.45,-45.956,8.693),(-.317,1.385,-90)))]
    def bow(f,z=-3.772):
        pos,r=interp(f,path0)
        return V(pos)+Euler(tuple(map(R,r))).to_matrix()@V((0,0,z))
    for f in range(3343,3513):
        pos,r=interp(f,path0)
        at(bell,f,V(pos)-P,r)
        at(t,f,rot=(12.39*sin(.178*(f-3344)),14.87*sin(.212*(f-3345)),0))
    # The rivet lets go. All debris leaves the nave before the bell passes its balcony.
    storm_line([(3362,(-91,112,172),151),(3398,(52,-23,116),65,(31.6,-31.703,47.8)),(3461,(-38,71,116),87)],912,.819,.783)
    scatter((31.607,-35.113,46.889),3398,72,712,.531,(.563,-1.31,0),True,.882,8,3.2,.71)
    scatter((31.903,-33.16,46.813),3401,56,713,.526,(.76,-.747,0),False,.847,11,4.714,.837)
    air=[(3344,(-75,5.67,45.71),(-11,-4,6)),(3393,(-34,-17.51,51.397),(-23,11,-26)),(3417,(-6.33,-33.37,41.89),(-11,14.671,-17)),(3437,(3.49,-37.314,34.41),(9,17.277,-19.362)),(3449,(7.023,-40.736,29.117),(24,14.627,-34)),(3460,(10.243,-43.187,27.69),(31,5.847,-68.364)),(3476,(9.761,-48.471,27.451),(43,-6.719,-134.518)),(3491,(-.014,-53.538,29.637),(17,-16.726,-169.615)),(3511,(-19.471,-54.728,35.743),(-4,-5.67,-188))]
    v=vael(air,1.539,1.47,43.151);vael_light(v,1.581)
    group('61 | The catch')
    vpath=[(3434,(7.66,-38.637,34.08)),(3440,(9.779,-40.926,30.386)),(3448,(11.703,-43.341,24.116)),(3455,(8.68,-46.164,14.693)),(3463,(3.81,-46.136,4.273)),(3468,(1.477,-45.744,.644))]
    dart(lambda f:interp(f,vpath),3434,3469,.522,114,22,1047)
    spell((1.46,-45.944,.753),3457,3506,5.677,1.,103,(90,0,0))
    # Concentric shock fronts grow outwards, then run between the quay walls.
    for j in range(3):
        b=Batch('Capillary wave %d'%j)
        for i in range(96):
            a=TAU*i/96;d=a+.058
            b.rod((cos(a),sin(a),0),(cos(d),sin(d),0),.018 if not j else .011,azurefire if j!=1 else fleck,7)
        o=b.finish()
        for dt,r in [(-1,.001),(3,1.722),(8,3.416),(16,6.26),(28,9.762),(40,14.59),(51,20.68)]:
            at(o,3467+5*j+dt,(1.45,-45.94,.373-.065*j-.581*ease(dt,21,35)),(0,0,3*dt),(r,r,1.691))
    for i in range(10):
        a=TAU*i/10
        splash((1.45+3.933*cos(a),-45.94+3.949*sin(a),.194),3468+i%2,1.153,13,136+i,[scalegold,deep,foam,azurefire,honey],.859)
    skybeam=luminary('Turquoise arpeggio',(1.548,-46.34,1.24),'39FFFF',0,2.473)
    light_track(skybeam,[(3344,0),(3452,5),(3464,552),(3469,4827),(3473,1166),(3482,413),(3503,15),(3508,0)])
    draught=luminary('Lightning on the bronze',(31,-38,42.2),'CFE1FF',6,3.784)
    light_track(draught,[(3344,284),(3363,741),(3396,634),(3399,6284),(3402,571),(3413,388)])
    b=light('Burnished bronze',(0,0,0),(0,1,0),1361,'FFCA77',6.378)
    for f in range(3344,3513,4):
        c=bow(f)
        at(b,f,c+V((-4.362,-7.651,3.551)))
        b.rotation_euler=V((4.362,7.651,-3.551)).to_track_quat('-Z','Y').to_euler()
    light_track(b,[(3344,455),(3388,1341),(3421,2076),(3467,1373),(3497,341),(3509,23)])
    squall((0,-12.552,8.24),28,27,21,514,1.138,455)
    squall((18,-42,32),51,36,38,441,1.902,616)
    from homing import guide
    guide()
    group('90 | What the wind could not take')
    # Match from the crown's four-sided gemstone to the diamond carved on the copper bell.
    def look(f,off,tgt,lens,roll,iris):
        a=bow(f)
        return (f,a+V(off),a+V(tgt),lens,roll,a+V((0,-1.7,-.339)),iris)
    driftcam('13a • Let go',[
        look(3344,(-.474,-5.448,.046),(-.0,-2.129,.061),48.364,.783,2.447),
        look(3358,(.141,-9.377,.271),(.241,-1.671,-.068),41.239,.126,2.631),
        look(3374,(2.155,-14.331,.676),(-.133,-.163,-.335),34.317,-1.977,2.856),
        look(3395,(2.213,-21.369,2.716),(-1.279,.289,.38),30.821,-2.811,3.737),
        look(3404,(-.536,-19.378,4.798),(-.381,-.242,-.314),29.072,.77,3.863),
        look(3416,(-.748,-19.264,6.681),(-3.357,.517,-.229),26.45,3.114,3.441),
        look(3428,(-.411,-22.191,7.156),(-7.122,1.371,.649),24.834,4.214,3.896),
        look(3442,(-2.87,-22.87,6.437),(-5.762,1.846,.949),25.087,3.617,3.716),
        look(3455,(-4.317,-20.053,5.644),(-1.763,1.316,.806),26.561,1.741,3.157),
        look(3465,(-3.626,-16.343,4.831),(-.42,-.713,-1.561),28.539,-2.314,3.013),
        look(3470,(-3.373,-15.477,3.688),(-.17,-.727,-1.037),28.142,-1.613,3.161),
        (3479,(-2.426,-60.345,5.289),(1.243,-45.861,3.767),28.617,.16,(1.381,-48.522,4.114),2.681),
        (3489,(-4.176,-56.611,3.027),(-1.478,-48.381,2.46),30.724,1.311,(-2.727,-50.131,1.591),2.197),
        (3498,(-5.731,-51.259,2.21),(-4.351,-46.916,1.576),31.868,1.161,(-4.569,-47.013,1.472),1.926),
        (3506,(-4.111,-47.477,1.946),(-2.817,-43.172,1.416),32.277,.233,(-3.13,-43.533,1.27),1.849),
        (3511,(-3.356,-44.915,2.05),(-2.166,-40.158,1.593),32.339,-.17,(-2.241,-40.391,1.451),1.837)])
    sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.241
    distant_clip()
