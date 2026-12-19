"""Flash forward: the same awning, brass planetarium and empty street."""
from arcane import *
from acting import *
def aftermath(passage=False):
    guild_lane(True)
    group('38 | Splintered storefronts')
    g=random.Random(721)
    b=Batch('Glass | scattered slate')
    for j in range(349):
        x=g.uniform(-9,10)
        y=g.uniform(-5.94,11.2)
        if -1.673<x<4.316 and -5.76<y<.317:continue
        if passage and 2.6<x<7.24 and -5.72<y<.73:continue
        h=g.uniform(.078,.451 if abs(x)>4 or y>3.72 else .156)
        s=h*g.uniform(1.5,3.06)
        m=g.choice([*granite,*planks,slate,roofsets[1][1],lead])
        b.b((x,y,h*.365),(s,h*1.388,h),m,(g.uniform(-22,23),g.uniform(-11,13),g.randrange(179)))
        if j%3:b.stud((x,y,h*.764),.292*h,.327*h,m,9)
    for j in range(56):
        x=g.uniform(-6.13,6.095);y=g.uniform(-5.616,.654)
        if .274<x<4.9 and -5.65<y<-1.422:continue
        b.b((x,y,.037),(g.uniform(.071,.298),.096,.036),g.choice([brass,slate,linen,ashlar]),g.uniform(7,178))
    for j in range(9):
        x=-1.93+j*.514;z=3.67-.368*j
        b.b((x,5.898,z),(.977,.156,1.952),strut if j%2 else timber,(0,-27,0))
        b.b((x,5.798,z+.513),(.139,.232,.139),brass)
    b.beam((-3.611,5.79,4.372),(2.63,5.793,.083),.241,brass)
    b.finish()
    # Faded, damaged awning and street clutter. A trace of the old festival lies on the stones.
    for o in list(sc.objects):
        if o.type=='MESH' and o.name.startswith('Trade |'):
            o.animation_data_clear();o.rotation_euler.y=R(31);o.location.z-=3.147
    for x,y,ang,i in [(-4.242,-2.61,78,0),(5.61,-1.58,121,1),(-2.771,-3.465,-14,2),(-1.413,-2.611,-42,3)]:
        q=phial(None,(x,y,.212),luminous[i],1.021,True,i%3)
        q.rotation_euler=(R(83),R(4),R(ang))
    post=lightpost(None,(5.789,1.76,.056),1.276)
    if post:post.rotation_euler.y=R(-39)
    dust(39,7,7,6,.012,(0,1,0),True)
