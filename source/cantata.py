"""Street orchestra and the travelling white bird. Motions follow the recorded beat grid."""
from crossing import *
from arcane import loop
from mathutils import Matrix
def dove(rows,scale=1,phase=0,per=12.22,land=None):
    # Beak points +X, feather tips are separately hinged.
    group('26 | The errand of the white bird')
    p=root('Little courier')
    body=root('Plumage',parent=p)
    orb('Breast',(.031,0,.083),.274,white,body,(1.655,.864,1.041))
    orb('Neck',(.268,0,.214),.239,cream,body,(.8,.826,1.127))
    hd=root('Dove | Head',(.355,0,.411),body)
    orb('Dove | face',(0,0,0),.195,white,hd,(1,.96,1.02))
    wedge('Bill',(.224,0,-.029),(.183,.143,.106,.083,.097),gold,hd,.014,(0,18,0))
    for s in (-1,1):
        cyl('L eye' if s==-1 else 'R eye',(.055,.184*s,.033),.041,.029,coal,hd,(90,0,0),16,.004)
        cyl('Glimmer',(.073,.202*s,.042),.013,.014,white,hd,(90,0,0),8,.003)
        l=root('Dove | Toes',(.013,.113*s,-.083),body)
        cyl('Ankle',(0,0,-.079),.032,.194,bronze,l,n=10)
        for j in range(2):
            box('Foot',(.034,.041*j*s,-.176),(.157,.041,.051),gold,.014,l,(0,2,-21*j*s))
        w0=root('Fan | Shoulder',(.044,.141*s,.107),body)
        orb('Mantle',(-.019,s*.194,.023),.199,white,w0,(1.66,1.473,.511))
        for j in range(3):
            box('Covert',(-.21+j*.151,.288*s,0),(.169,.577-.042*j,.094),cream if j==1 else white,.042,w0,(0,2,-s*(j-1)*7))
        w1=root('Fan | Wrist',(-.027,.466*s,.041),w0)
        for j in range(5):
            v=.421+.078*j
            o=root('Primary',(-.216+.098*j,.022*s,0),w1,(0,0,s*(24-j*4.521)))
            box('Primary feather',(-.071,.408*v*s,.041*j*.26),(.142,.914*v,.071),white if j%2 else cream,.034,o)
            box('Pinion tip',(-.077,.85*v*s,.041*j*.25),(.137,.241*v,.069),porcelain if j%2 else white,.031,o)
        box('Tail feather',(-.457,.068*s,.075),(.568,.191,.113),cream if s<0 else white,.042,body,(0,6,-13*s))
        for f in range(rows[0][0],rows[-1][0]+3,2):
            u=(f-rows[0][0])*TAU/per+phase
            t=0 if not land else ease(f,land[0]-6,land[0]+2)*(1.-ease(f,land[1]-3,land[1]+3))
            at(w0,f,rot=(s*mix(12+56*sin(u),-27,t),mix(8*cos(u),0,t),s*mix(6+9*sin(u-.21),68,t)))
            at(w1,f,rot=(s*mix(-28*cos(u),-12,t),6*sin(u-.513)*(1-t),s*mix(7,12,t)))
            at(l,f,rot=(0,mix(52,0,t),0))
    rows2=[(r[0],(r[1],r[2])) for r in rows]
    for f in range(rows[0][0],rows[-1][0]+1):
        pos,rot=interp(f,rows2)
        u=(f-rows[0][0])*TAU/per+phase
        t=0 if not land else ease(f,land[0]-6,land[0]+2)*(1.-ease(f,land[1]-3,land[1]+3))
        at(p,f,pos,rot,scale)
        at(body,f,(0,0,.092*(1-t)*sin(u+1.64)),(0,(1-t)*3.81*cos(u),0))
        at(hd,f,rot=(2.65*sin(u*.738),-8+6*cos(u*.32)+t*26*sin(u*.419),-4+8*sin(u*.244)+t*23*sin(u*.292)))
    return p

def cello(base):
    p=root('Tenor viol',(.147,-1.361,.256),base,(-4,-18.7,0))
    varnish=surf('Varnished maple','B74213','wood',.271,.162)
    maple=surf('Maple | sun','E17C2D','wood',.317)
    rosewood=surf('Pegbox rosewood','421A12','wood',.337)
    half=[(0,0),(.373,.001),(.509,.066),(.647,.226),(.671,.49),(.604,.701),(.464,.783),(.344,.796),(.281,.947),(.344,1.091),(.486,1.172),(.517,1.366),(.457,1.583),(.277,1.691),(.143,1.754),(0,1.752)]
    body=half+[(-x,z) for x,z in half[-2:0:-1]]
    for y,s,m in [(0,1,rosewood),(-.02,1.005,varnish),(-.144,1.018,pearl),(-.158,.974,rosewood),(-.171,.935,maple)]:
        prism('Soundboard',(0,y,.861*(1-s)),[(x*s,z*s) for x,z in body],.251 if not y else .063 if y<-.1 else .227,m,p,.029,seg=3)
    box('Fingerboard',(0,-.14,2.188),(.193,.172,1.984),rosewood,.044,p)
    box('Ebony',(0,-.213,2.041),(.216,.071,1.766),ink,.022,p)
    box('Bridge',(0,-.253,.861),(.362,.169,.116),pearl,.023,p)
    prism('Tailpiece',(0,-.21,.039),[(-.081,.026),(.081,.026),(.156,.532),(-.156,.532)],.138,ink,p,.021)
    orb('Scroll',(0,-.166,3.23),.168,bronze,p,(1,.935,1.116))
    stud('Button',(0,-.312,3.232),.094,.071,bright,p,(90,0,0))
    for s in (-1,1):
        for i in range(2):
            line('Tuning peg',(.05*s,-.187,2.717+i*.249),(.311*s,-.187,2.713+i*.256),.043,tobacco,p,10)
            orb('Head',(.291*s,-.187,2.727+i*.249),.083,edge,p,(.967,1,1.162),12)
        line('Resonator',(.202*s,-.209,.711),(.241*s,-.21,1.097),.026,rosewood,p)
        for j in (-1,1):cyl('Sound hole',(.224*s+.036*j*s,-.213,.904+.196*j),.051,.038,rosewood,p,(90,0,0),14,b=.01)
    for j in range(4):
        x=(j-1.5)*.042
        line('Wire',(x,-.294,.411),(x,-.365,.872),.009,cream,p,8)
        line('Wire',(x,-.365,.872),(x*.801,-.266,3.096),.009,cream,p,8)
    line('Spike',(0,0,-.262),(0,0,.093),.043,iron,p)
    r=root('Fiddle bow',parent=base)
    cyl('Stick',(0,0,1.11),.029,2.934,tobacco,r,n=12)
    cyl('Horsehair',(.086,.0,1.071),.021,2.688,pearl,r,n=12)
    for t in (-.211,2.434):box('Frog',(.043,.0,t),(.163,.119,.129),bronze,.029,r)
    return p,r
def strings(x,y,z,ang,k='musician',shift=.0,tone=None):
    a=Actor(k,(x,y,z),ang);a.face('smile')
    if tone:
        for q in a.base.children_recursive:
            if q.type!='MESH' or not q.material_slots:continue
            if q.material_slots[0].material==a.coat:
                q.material_slots[0].link='OBJECT';q.material_slots[0].material=tone
    p,r=cello(a.base)
    prev=None
    for f in range(sc.frame_start-1,sc.frame_end+3,2):
        t=((f-1)/24-.151)*138/60+shift
        w=sin(pi*t-1.46);b=sin(pi*t*.5)
        step=cos(pi*t)
        nod=(1+sin(TAU*t-.667))**2*.25
        sx=.51*sin(t*2.578)
        # Hold one hand on the neck, let the other drive the stick. Its direction is solved in the cellist's local space.
        a.pose(f,torso=(3.231+1.42*nod,2.246*b,2.833*w),head=(8.49+5*nod,-6*b,-13+12*sin(t*.613+shift)),l=(-88+6*cos(t*TAU+.311),-1,13),r=(-63+4.517*step,22*w,7*w),el=(-15+8*sin(pi*t),-18-5*step),brow=6*sin(t*pi*.5))
        at(p,f,rot=(-4,-18.7+1.232*b,1.046*b))
        rt=Matrix.Rotation(-R(ang),3,'Z')
        hand=rt@(worldpt(a.hands[1],(0,-.02,-.041))-V((x,y,z)))
        hit=rt@(worldpt(p,(0,-.386,1.016+.043*sin(pi*t)))-V((x,y,z)))
        d=(hit-hand).normalized()
        rot=d.to_track_quat('Z','Y').to_euler('XYZ',prev) if prev is not None else d.to_track_quat('Z','Y').to_euler()
        prev=rot.copy()
        at(r,f,tuple(hand),tuple(map(math.degrees,rot)))
    a.blink(sc.frame_start+22+int(21*shift));a.blink(sc.frame_start+115+int(21*shift))
    return a
def drum(x,y,z,ang,start,end):
    a=Actor('watch',(x,y,z),ang);a.face('smile')
    p=root('Field drum',(0,-1.324,1.268),a.base,(4,0,0))
    cyl('Tabor',(0,0,0),.834,.818,silk,p,b=.044)
    for t in (-1,1):
        cyl('Rim',(0,0,.418*t),.867,.106,bright,p,n=32,b=.021)
        cyl('Skin',(0,0,.476*t),.797,.031,linen,p,n=32,b=.008)
    for j in range(12):
        u=pi*j/6
        for s in (-1,1):
            v=u+pi/12*s
            line('Cording',(.855*sin(u),.855*cos(u),.416),(.855*sin(v),.855*cos(v),-.415),.022,pearl,p,8)
    sticks=[]
    for s in (-1,1):
        q=root('Mallet',parent=a.base);sticks.append(q)
        cyl('Rod',(0,0,.36),.037,1.111,oak,q,n=12)
        orb('Head',(0,0,.911),.105,pearl,q,n=16)
    for f in range(start-1,end+2):
        t=pi*((f-1)/24-.151)*138/60
        v=cos(t)
        a.pose(f,head=(6+6*cos(2*t),4*v,17*sin(.16*t)),torso=(2.37+1.133*v,2.511*v,4.13*v),l=(-55+18*v,8,8),r=(-55-18*v,-8,-8),el=(-32+11*v,-32-11*v),brow=3+4*v)
        for i,s in enumerate((-1,1)):
            pt=Matrix.Rotation(-R(ang),3,'Z')@(worldpt(a.hands[s])-V((x,y,z)))
            u=(1-s*v)*.5
            at(sticks[i],f,pt,(-2-6*u,-s*(96-69*u),6*v))
    a.blink(start+67);return a
def sing(a,shift,turn=0):
    t0=sc.frame_start;t1=sc.frame_end
    d=root('Songbook',(0,-1.227,.82),a.torso,(-27,2,0))
    for s in (-1,1):
        q=root('Spine',(.02*s,0,0),d,(0,0,-s*22))
        box('Binding',(.37*s,0,0),(.734,.081,.804),teal if shift%2 else wine,.022,q)
        box('Pages',(.37*s,.064,0),(.677,.069,.727),cream,.021,q)
        star('Border',(.37*s,-.043,0),.152,bright,q,6,.61,.027)
        for y in (-.326,.326):box('Gilded line',(.37*s,-.047,y),(.61,.011,.027),bright,.009,q)
    a.face('smile')
    for f in range(t0,t1+3,3):
        t=((f-1)/24-.151)*138/60
        v=cos(pi*t*.5+shift*.391);w=sin(pi*t*.5+shift*.391)
        u=ease(f,t0+65+int(shift*1.3),t0+76+int(shift*1.3))
        a.pose(f,torso=(.891+2*v,3.935*w,2.617*v),head=(-8+7.4*v+u*(-11),4.133*w,turn*u+8*cos(t*.6+shift)),l=(-58+2.43*v,-2,11),r=(-58-2.43*v,2,-11),el=(-17,-17),brow=6+6*sin(t*.937))
    for j in range(7):
        f=t0+5+int(shift%4)+int(j*20.874)
        a.face('gasp',f);a.face('smile',f+11+j%3*2)
    a.blink(t0+16+int(shift*4.2));a.blink(t0+108+int(shift*4.2))
    return a

