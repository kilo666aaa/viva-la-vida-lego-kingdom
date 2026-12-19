"""The people are on the same stairs before the camera reaches them."""
import studio as st
from studio import group,root,at,TAU
from math import sin,cos,pi
import random
def far_company():
    from masonry import Batch
    g=random.Random(9117)
    group('88 | The town steps out to see you')
    colors=[st.teal,st.berry,st.green,st.leaf,st.pearl,st.cream,st.coral,st.red,st.sky,st.ink,st.azure,st.gold,st.navy,st.oak,st.wine]
    # Assemblies use one linked body mesh for each costume. A separate shoulder hinge stays live on every figure.
    bodies=[]
    for j,m in enumerate(colors):
        b=Batch('Citizens | dress %02d'%j)
        s=1 if j%2 else -1
        for q in (-1,1):
            b.b((q*.392,-.044,.497),(.736,1.01,.993),st.ink if j%3 else st.oak)
            b.b((q*.392,-.112,.177),(.753,1.103,.316),st.ink)
        b.b((0,0,1.805),(1.542,1.,1.557),m,cap=(1.263,.921))
        b.b((0,-.543,1.338),(1.509,.091,.19),st.bronze)
        b.b((0,-.558,1.338),(.361,.17,.225),st.bright)
        b.b((s*.941,0,1.914),(.581,.672,1.293),m)
        b.b((s*.942,-.218,1.173),(.487,.495,.482),st.sun)
        b.stud((0,0,2.622),.91,1.66,st.sun,10)
        for k in (-1,1):b.b((.33*k,-.866,3.5),(.173,.109,.221),st.black)
        h=[st.leather,st.oak,st.ink,st.bronze,st.red,st.cream,st.navy][j%7]
        b.stud((0,0,4.02),1.046,.385,h,12)
        b.stud((0,0,4.361),.753,.238,h,10)
        if j in (3,4,6,9,12):
            b.stud((0,0,3.992),1.242,.139,h,12)
            b.stud((0,0,4.599),.391,.256,st.red if j==12 else st.bright,10)
        o=b.finish()
        c=Batch('A wave | %02d'%j);c.b((-s*.084,.001,.457),(.578,.62,1.192),m)
        c.b((-s*.132,-.069,1.082),(.575,.653,.181),st.gold)
        c.b((-s*.151,-.113,1.462),(.402,.492,.524),st.sun)
        q=c.finish()
        o.hide_render=q.hide_render=True
        o.hide_set(True);q.hide_set(True)
        bodies.append((o.data,q.data,-s))
    def one(x,y,z,mul,seed=None):
        j=g.randrange(len(bodies)) if seed is None else seed
        body,arm,side=bodies[j]
        o=st.obj('The welcome',body,(x,y,z),rot=(0,0,g.uniform(-11,10)-.34*x))
        o.scale=(mul,)*3
        u=st.obj('Forearm',arm,(side*.878,-.041,2.331),parent=o)
        phase=g.random()*6.28;rate=g.uniform(.24,.389);lag=g.uniform(0,20)
        for f in range(5610,5727,5):
            a=(f-5610)*rate+phase
            r=st.ease(f,5630+lag,5687+lag)
            at(u,f,rot=(148*(1-r)+15*r+5*r*sin(a),side*(23+20*sin(a+.65))*r,4*r*cos(a)))
    for r in range(6):
        i=19-4*r;y=-8.183-i*1.134 if i>=0 else -4.648
        for j in range(-6,7):
            x0=j*3.696+(.5 if r%2 else 0)*3.696
            if abs(x0)>19.62:continue
            h=-.128-(i+1)*.437 if i>=0 else -.122
            if abs(x0)<4.906:h+=.116
            one(x0*.396,132.85+y*.396,37.78+h*.396,.396*(.754 if not r and abs(j)<2 else g.uniform(.91,1.024)),0 if (j,r)==(0,0) else None)
    for side in (-1,1):
        for i in range(1,66,3):
            for x in (4.631,8.11):
                one(x*side,41.743+i*.99,3.418+i*.466,g.uniform(.289,.382))
        for k in range(11):
            one((15.237+k*1.73)*side,106.426,33.595,g.uniform(.347,.416))
    print('THE BALCONIES',len(bodies),'costumes',flush=True)

