"""The mason's crossing. Each stone has a permanent home address used again in the final act."""
from parade import *
from mathutils import Quaternion
def daisy(loc=(0,0,0),parent=None,s=1):
    p=root('A flower for a missing brick',loc,parent);p.scale=(s,)*3
    line('Stalk',(0,0,.008),(.031,.012,.588),.048,leaf,p)
    for i in (-1,1):
        pet=orb('Blade',(.095*i,-.017,.184+.047*i),.127,leaf if i>0 else green,p,(1.35,.32,.592),16)
        pet.rotation_euler.y=R(-31*i)
    q=root('Daisy',(.033,-.046,.574),p,(-17,6,9))
    for j in range(8):
        a=TAU*j/8
        o=orb('Petal',(.162*sin(a),.006,.162*cos(a)),.096,white,q,(.825,.551,1.355),16)
        o.rotation_euler.y=a
    cyl('Pollen',(0,-.056,0),.118,.105,gold,q,(90,0,0),24,b=.028)
    stud('Sun in miniature',(0,-.121,0),.063,.042,bright,q,(90,0,0),16)
    return p
def bolt(points,t0,t1,width=.02,m=None):
    # A fissure between the real bricks. Segments grow from their starting vertex.
    if m is None:m=mat('Fissure | fire','FF5A19',.12,.32,3.24)
    for i,(a,b) in enumerate(zip(points,points[1:])):
        p=V(a);d=V(b)-p;o=root('Fissure',a)
        o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        h=cyl('Black seam',(0,0,.5*d.length),width*1.92,d.length+.018,coal,o,n=6,b=.005)
        cyl('Hot seam',(0,-width*.855,.5*d.length),width*1.278,d.length+.02,m,o,n=6,b=.005)
        x=mix(t0,t1,i/(len(points)-1));y=mix(t0,t1,(i+1)/(len(points)-1))
        for f,u in [(x-.2,.0001),(x,.002),(y,1)]:at(o,f,size=(u**.575,u**.575,u))
def crack(t):
    hot=mat('Fault | molten','FF7C20',.159,.32,5.61)
    for (sx,sy,sz),(ex,ey,ez),w,d in [
        ((0,-1.544,1.102),(.036,-1.944,1.102),.024,7),
        ((.036,-1.944,1.102),(.161,-1.937,.686),.024,9),
        ((.161,-1.937,.686),(-.246,-1.932,.228),.024,11),
        ((-.246,-1.932,.228),(-.161,-2.06,-.171),.021,9),
        ((-.161,-2.06,-.171),(-.412,-2.302,-.202),.021,3),
        ((-.412,-2.302,-.202),(-.119,-2.305,-.574),.017,6)]:
        pts=[(sx,sy,sz),((sx+ex)/2-.073,min(ey,sy)-.013,(sz+ez)/2),((sx+ex*2)/3+.061,min(ey,sy)-.009,(sz+ez*2)/3),(ex,ey,ez)]
        bolt(pts,t,t+d,w,hot);t+=d
    bolt([(.03,-1.949,1.049),(.29,-1.959,1.022),(.45,-1.954,1.081),(.77,-1.954,.982),(1.103,-1.955,1.082),(1.43,-1.959,.998),(1.801,-1.947,1.051)],t-35,t-23,.014,hot)
    bolt([(-.01,-1.946,.501),(-.278,-1.943,.584),(-.471,-1.939,.437),(-.683,-1.937,.487),(-.935,-1.93,.314),(-1.245,-1.936,.421),(-1.451,-1.924,.318)],t-26,t-9,.015,hot)
    g=random.Random(2481)
    for i in range(17):
        f=t+g.randint(-38,15)
        o=box('Sliver • breaking',(0,0,0),(g.uniform(.038,.108),g.uniform(.041,.116),g.uniform(.047,.124)),g.choice([pearl,gold,stone,slate]),.011,seg=2)
        a=g.random()*TAU
        for j in range(8):
            u=j/7
            at(o,f+u*21,(.19*sin(i*11)+u*.92*cos(a),-1.953-.835*u,.947+.147*sin(i*2)+.968*u-5.47*u**2),(u*257,u*456,a*17),min(1,u*7.06,(1-u)*3.57))
def unpack_bridge(p):
    # Flatten only independent pieces. Pegs remain parented to the bricks which carry them.
    parts=[]
    for o in list(p.children_recursive):
        if not o.type=='MESH' or not o.parent or o.parent.type=='MESH':continue
        if o.name.startswith(('Foundation','Stair','Dais','Carpet','Scarlet','Court','Banner','Bright finial')):continue
        loc=worldpt(o)
        if abs(loc.x)>4.631 or loc.y>3.02:continue
        o.parent=p;o.location=loc
        parts.append((o,loc.copy(),tuple(math.degrees(q) for q in o.rotation_euler)))
    return parts
def stress(p,start=1416):
    # The seam does not widen until the masonry actually starts moving.
    for o in p.children:
        if o.type!='MESH' or abs(o.location.x)>3.248 or o.name.startswith(('Anchor','Arch stone')):continue
        loc=o.location.copy();l=abs(loc.x);s=1 if loc.x>=0 else -1
        A=1-l/3.32
        for j,(f,u) in enumerate([(0,0),(5,.194),(8,.154),(16,.48),(23,.397),(34,.84),(51,1),(56,.871),(62,.963)]):
            at(o,start+f+int(l*4),loc+V((.138*s*u*A,-.047*u*A,-.096*u*A)),(-2*u*A,-7.342*s*A*u,-1.3*u*s))
def warning(bridge,flower,frames):
    group('32 | The price')
    aurify(list(bridge.children_recursive)+list(flower.children_recursive),(9,2.011,0),frames,.481,1.217,True,exclude=['Firefly','Candle','Midnight'])
def shoal():
    # A passing skiff gives a waterline and parallax under the bridge.
    water(-3.1,detail=74)
    return boat((-7,-5.1,-3.12),.83,16,leather,2)
def remove_pin(p):
    for ob in p.children:
        if ob.name.startswith('Anchor') and ob.location.x<0:ob.scale.z=.287
def witness(k,x,y,u,i=0):
    a=Actor(k,(x,y,.015),u)
    listen(a,sc.frame_start,sc.frame_end,(4,0,i*2-11),(10,1,-u*.581),sc.frame_start+34+i*6,i*.91,-17,True)
    return a

