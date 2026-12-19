"""The magician of the north stair. The same face and skeleton remain inside the armour."""
import sys,math,os,json,random,bpy
from math import sin,cos,pi,radians as R,degrees,sqrt,exp,atan2
from mathutils import Vector as V,Matrix,Euler
from pathlib import Path
from studio import root,obj,mat,cyl,orb,at,key,stud,prism,box,star,wedge,lathe,line,group,light,ease,lerp,smooth,TAU
import studio as st
from cast import Actor,band,feather
from lamplighter import materialise,voiceprint
from clockworks import ring,phrase
from gate_timing import *
from uhd_book import ROOT
from acting import interp
palette={
 'glaze':('F9F7EA',.052,.274),'fold':('BDD1D6',.113,.327),'edge':('FFE7A0',.68,.215),
 'gold':('DE8D22',.698,.257),'sun':('F9AF2C',.589,.21),'ink':('0B1726',.194,.246),
 'royal':('0A3365',.239,.24),'night':('0A1424',.303,.301),'coal':('18202B',.253,.279),
 'red':('C3182D',.13,.237),'cape':('047588',.103,.312),'tidal':('009D9F',.23,.23),
 'drop':('14D8E8',.118,.145,1.58),'garnet':('FB1428',.23,.16,.56),
 'steel':('A5BDC9',.668,.228),'enamel':('F0F4F0',.597,.213),'deep':('26415A',.713,.272),
 'hair':('2B1720',.047,.293),'curl':('633021',.052,.323),'leather':('662E21',.019,.37),
 'face':('FFBB1B',.032,.305),'star':('FFF3C3',.083,.221,4.5),'sky':('95F4FF',.067,.227,3.77)}
def m(n):return mat('Vesper | '+n,*palette[n])
def flashmat(name,col,intensity):
    o=mat('Pulse | '+name,col,.138,.217,.22)
    t=o.node_tree.nodes.get('Principled BSDF')
    inp=t.inputs['Emission Strength']
    for f,v in intensity:
        inp.default_value=v;inp.keyframe_insert('default_value',frame=f)
    return o
def flypart(o,when,loc=(0,0,0),offset=(.6,0,.8),rot=(0,0,0),length=10):
    # Each piece spins into a real socket over a few exposures and recoils one millimetre.
    base=V(loc)
    for dt,k,size in [(-2,1.1,.00001),(0,1,.00001),(2,.81,.28),(length-3,.15,1),(length,0,1),(length+1,-.017,1),(length+3,0,1)]:
        at(o,when+dt,base+k*V(offset),[v*k for v in rot],size)
def shed(o,f,offset=(0,.28,.7),length=7):
    p=V(o.location);r=o.rotation_euler.copy()
    for dt,k,scale in [(-2,0,1),(0,0,1),(length//2,.31,.94),(length,1,.00001)]:
        at(o,f+dt,p+k*V(offset),[degrees(r[0])+14*k,degrees(r[1])-17*k,degrees(r[2])+23*k],scale)
def gem(parent,loc,size=.1,col='garnet',name='The last gold brick'):
    r=root(name,loc,parent)
    for d,k,depth,c in [(0,1.21,.078,'gold'),(-.046,1.058,.061,'edge'),(-.088,.809,.056,col)]:
        prism('Lozenge',(0,d*size*4,0),[(0,k*size),(k*size,0),(0,-k*size),(-k*size,0)],depth*size*4,m(c),r,.0105*size*4)
    return r
def fit_guide_hair(a):
    """Seat the molded hair inside BOTH pieces of headwear.
    Sculpt hero-only mesh copies in head-local space. The uncompressed
    forehead, sideburns and visible ends of the curls stay below the brim.
    The cap's opening starts at z=.523 and the band at z=.755.
    """
    bpy.context.view_layer.update()
    count=0;top=-2.;upper_radius=0.
    for o in a.head.children_recursive:
        if o.type!='MESH' or not o.name.startswith(('Tress','Quiff','Curl','Cowlick','Hair | nape','Hair • molded','Molded ridge')):
            continue
        matx=a.head.matrix_world.inverted() @ o.matrix_world
        back=matx.inverted()
        old=o.data
        new=old.copy();o.data=new
        new.name='Under brim | '+o.name
        for v in new.vertices:
            q=matx @ v.co
            # A smooth vertical shoulder into the crown. Preserve the
            # forward shape and bevel below the brim.
            if q.z>.493:
                u=q.z-.493
                q.z=.493+.41*u+.028*(1.-exp(-u/.048))
            r=math.hypot(q.x,q.y)
            cap=1.064-.078*ease(q.z,.485,.708)-.178*ease(q.z,.716,.934)
            if r>cap:
                k=cap/r
                q.x*=k;q.y*=k
            if q.z>.69:upper_radius=max(upper_radius,math.hypot(q.x,q.y))
            top=max(top,q.z)
            v.co=back @ q
        new.update();count+=1
    print('UNDER BRIM',count,round(top,4),round(upper_radius,4),flush=True)
    assert count>=15 and top<.91 and upper_radius<1.015
def regalia(a):
    fit_guide_hair(a)
    for o in list(a.base.children_recursive):
        name=o.name
        if name.startswith(('Jacket','Hip','Socket','Sleeve','Cuff','Joint','Leg','Thigh','Gaiter')):materialise(o,m('glaze'))
        if name.startswith(('Turned hem','Piping','Buckle','Belt stud','Tack')):materialise(o,m('gold'))
        if name.startswith(('Face |','Grip','Snap hand')):materialise(o,m('face'))
        if name.startswith(('Hair','Curl','Brow','Quiff','Molded')):materialise(o,m('curl' if name.startswith(('Molded','Curl.00')) else 'hair'))
        if name.startswith(('Lapel','Wool','Scarf','Knot','Badge','Boot welt')):materialise(o,m('royal'))
        if name.startswith('Brow'):o.scale.x=.9
    group('02 | Ivory mantle and constellations')
    a.bmp=[]
    for k in (-1,1):
        p=root('Honey freckles',(.93*sin(R(34*k)),-.93*cos(R(34*k)),-.143),a.head,(0,0,34*k))
        for x,z,w in [(-.046,.027,.014),(.039,.011,.019),(.003,-.046,.011)]:
            cyl('Honey dot',(x*k,0,z),w,.012,mat('Honey','D76917',0,.454),p,(90,0,0),16,.002)
        eye=a.eyes[k]
        cyl('Second catchlight',(.032,-.023,-.038),.015,.006,st.cream,eye,(90,0,0),18,.001)
        # An open, walking robe. Each split panel swings with the leg and exposes the boot.
        h=root('Wool | hinged hem',(0,0,0),a.legs[k])
        wedge('Ivory robe',(0,.017,-.324),(.828,1.018,.721,.948,.709),m('glaze'),h,.05)
        box('Narrow braid',(0,-.484,-.599),(.779,.042,.054),m('gold'),.009,h)
        for j in range(4):
            box('Ladder stitch',(.245*k,-.505,-.197-j*.108),(.036,.042,.055),m('cape'),.007,h)
        box('Shoe tongue',(0,-.515,-.758),(.386,.148,.126),m('leather'),.034,a.legs[k],(-7,0,0))
        box('Boot toe',(0,-.567,-.93),(.71,.152,.17),m('ink'),.04,a.legs[k])
        shed(h,345+int(k)*2,(k*.48,.16,.59),7)
        arm=a.fore[k]
        cyl('Sleeve lacing',(0,-.062,-.179),.307,.041,m('cape'),arm,(-14,0,0),32,.008)
        cyl('Cuff chain',(0,-.071,-.253),.318,.029,m('edge'),arm,(-14,0,0),32,.008)
        cyl('Cuff trim',(0,-.106,-.433),.319,.023,m('gold'),arm,(-14,0,0),32,.008)
        stud('Sapphire clasp',(k*.315,-.079,-.36),.078,.038,m('tidal'),arm,(0,k*90,0),24)
    mantle=a.cape=root('Flying mantle',(0,.441,1.426),a.torso)
    for j in range(-5,6):
        k=j/5
        seg=root('Cloak | swinging section',(k*.82,.244-.162*k*k,.0),mantle,(-1,-4.9*k,0))
        length=2.224-.29*k*k
        wedge('Pleat',(0,.053*cos(j*pi),-length/2),(.262,.162,.212,.167,length),m('glaze' if j%2 else 'fold'),seg,.034)
        wedge('Embroidered hem',(0,.053*cos(j*pi),-length+.082),(.263,.169,.26,.173,.085),m('sun'),seg,.013)
        if j%2==0:
            star('Gold thread',(0,.135+.053*cos(j*pi),-length+.341),.078,m('gold'),seg,4,.296,.044)
        if abs(j)==5:box('Woven piping',(.10*k,.03,-length/2),(.038,.177,length),m('gold'),.011,seg)
        for f in range(1,455,6):
            d=1.1+4.75*ease(f,334,394)+2.64*ease(f,176,193)*(1-ease(f,206,241))
            at(seg,f,rot=(1.68+d*sin(f*.267-j*.323),-4.9*k+.37*d*sin(f*.194-j*.487),.77*d*cos(f*.214+j*.229)))
        shed(seg,360+int(abs(j)*.81),(k*.631,.54,.812),9)
    robes=root('Robe | shoulder knot',(0,0,0),a.torso)
    for k in (-1,1):
        # Diagonal layered fabric with a narrow gold line.
        box('Stole',(k*.41,-.539,.874),(.185,.052,1.19),m('cape'),.013,robes,(0,k*21,0))
        box('Stole braid',(k*.505,-.566,.875),(.031,.028,1.22),m('edge'),.007,robes,(0,k*21,0))
        for j in range(3):
            star('Embroidery',(k*(.311+j*.09),-.582,.612+j*.244),.052,m('edge'),robes,4,.35,.026)
        orb('Ivory hood',(k*.429,.211,1.355),.406,m('glaze'),robes,(1.16,.88,.637))
        line('Chain',(k*.59,-.536,1.318),(k*.053,-.631,1.017),.036,m('edge'),robes,12)
    gem(robes,(0,-.641,1.017),.182)
    shed(robes,358,(0,.21,-.162),5)
    hat=root('The last star | cap',(0,0,0),a.head)
    lathe('Broad folded brim',(0,0,.646),[(.914,-.106),(1.289,-.122),(1.39,-.076),(1.393,-.014),(1.329,.043),(1.096,.11),(.93,.177)],m('glaze'),hat,64)
    ring('Gilt edge',(0,0,.611),1.402,.051,.054,m('sun'),hat,n=88,bv=.015)
    ring('Shade',(0,0,.523),1.304,.18,.014,m('royal'),hat,n=88,bv=.008)
    # The crown of the hat bends at the last three seams.
    for j in range(6):
        rx=1.087-.171*j;z=.721+j*.292
        lathe('Ivory moon | shaped section',(-j*j*.0199,j*.029,z),[(rx-.014,-.043),(rx,.006),(rx,.048),(rx-.145,.324)],m('glaze'),hat,36,(0,-j*3.98,0))
    cyl('Silk headband',(0,0,.846),1.101,.181,m('cape'),hat,n=64,b=.018)
    for z in (.755,.936):cyl('Gilt thread',(0,0,z),1.108,.026,m('edge'),hat,n=64,b=.006)
    star('Astrolabe',(0,-1.108,.874),.303,m('sun'),hat,8,.43,.069)
    gem(hat,(0,-1.153,.874),.115)
    for j in range(-2,3):
        if j==0:continue
        b=R(j*27);stud('Dawn pin',(1.103*sin(b),-1.103*cos(b),.845),.043,.06,m('edge'),hat,(90,0,j*27),16)
    for j,(x,y,z,r) in enumerate([(.26,-.892,1.149,.079),(-.223,-.868,1.219,.098),(.027,-.765,1.41,.128),(-.408,-.621,1.637,.057),(-.134,-.533,1.797,.06)]):
        star('Orion',(x,y,z),r,m('gold'),hat,4,.302,.043)
    orb('First star',(-.612,.165,2.545),.104,m('edge'),hat)
    shed(hat,369,(-.274,.81,.84),9)
    a.hat=hat
def staff(a):
    group('03 | Ivory wand and the ruby')
    o=root('Celestial key | follows the closed hand')
    follow=o.constraints.new('COPY_LOCATION');follow.target=a.hands[1]
    cyl('Obsidian shaft',(0,0,.238),.071,2.86,m('ink'),o,n=24,b=.014)
    cyl('Turned horn',(0,0,.821),.089,1.121,m('glaze'),o,n=32,b=.013)
    cyl('Fluted brass grip',(0,0,.017),.093,.629,m('gold'),o,n=24,b=.009)
    for j in range(-4,5):
        cyl('Twisted thread',(0,0,j*.064),.097,.031,m('leather'),o,n=28,b=.004)
    for j,z in enumerate([-1.172,-.881,-.384,.357,.45,1.327,1.425,1.526]):
        cyl('Astronomical collar',(0,0,z),.112 if j%2 else .125,.066,m('sun' if j%2 else 'gold'),o,n=28,b=.009)
    lathe('Foot',(0,0,-1.163),[(.048,-.137),(.117,-.021),(.098,.052)],m('edge'),o,16)
    crown=root('Magic | lotus',(0,0,1.837),o)
    ring('Luminous setting',(0,0,0),.446,.064,.109,m('gold'),crown,True,64)
    ring('Inner setting',(0,-.012,0),.364,.022,.053,m('edge'),crown,True,56)
    for k in range(8):
        ang=pi*k/4;v=root('Golden point',(.45*sin(ang),0,.45*cos(ang)),crown,(0,k*45,0))
        prism('Astral fin',(0,0,.004),[(-.047,0),(0,.225 if k%2==0 else .111),(.047,0),(0,-.16)],.077,m('sun'),v,.009)
        orb('A grain of light',(0,-.063,.0),.042,m('drop'),v,n=12)
    gem(crown,(0,.02,0),.192)
    p=orb('Light in the ruby',(0,.1,.0),.178,flashmat('Wand','FF813B',[(1,.25),(53,.63),(68,3),(79,14),(92,2),(147,1.7),(162,12),(187,.85),(257,2),(314,.46),(333,7),(345,0)]),crown)
    a.staff=o;a.source=crown
    # Its location follows the grip; the wrist counter-rotates to keep the staff legible.
    poses=[(1,(8,2,-4)),(12,(13,6,-7)),(23,(7,1,-5)),(32,(8,6,-8)),(48,(12,9,-13)),(57,(19,4,-14)),
        (68,(23,26,1)),(73,(24,37,4)),(82,(5,18,3)),(90,(10,13,-2)),(110,(8,9,-8)),(140,(11,4,-11)),(153,(28,12,-6)),(160,(19,19,-2)),
        (170,(1,42,3)),(178,(2,58,5)),(194,(3,53,12)),(213,(1,38,8)),(244,(4,27,5)),(266,(7,9,12)),
        (304,(7,5,23)),(313,(8,11,31)),(326,(3,26,22)),(335,(7,-13,12)),(343,(10,-54,6))]
    for f in range(1,347,2):at(o,f,rot=interp(f,poses))
    for f,v in [(1,1),(332,1),(338,.94),(344,.02),(345,.00001)]:at(o,f,size=v)
    return o

def armour(a):
    group('04 | Field harness • all the pieces lock on the running figure')
    for s in (-1,1):
        leg=root('Greave | catch',(0,0,0),a.legs[s])
        wedge('The knee',(0,-.436,-.43),(.685,.274,.693,.22,.624),m('steel'),leg,.061)
        box('Turned plate',(0,-.561,-.327),(.627,.109,.145),m('enamel'),.031,leg,(8,0,0))
        box('Greave rim',(0,-.553,-.636),(.728,.102,.08),m('gold'),.021,leg)
        box('Steel toe',(0,-.56,-.892),(.751,.282,.232),m('deep'),.052,leg)
        box('The toe catches the gate',(0,-.664,-.892),(.71,.105,.161),m('enamel'),.033,leg)
        for x in [-.24,.24]:stud('Pin',(x,-.597,-.47),.053,.049,m('edge'),leg,(90,0,0))
        flypart(leg,343+s*2,offset=(.78*s,-1.03,.199),rot=(33,46*s,29*s),length=10)
        cuff=root('Bracer',(0,0,0),a.fore[s])
        lathe('Steel gauntlet',(0,-.07,-.289),[(.289,-.254),(.34,-.189),(.346,.167),(.291,.231)],m('steel'),cuff,32,(-14,0,0))
        for z in (-.103,-.43):cyl('Wrist band',(0,z*.246,z),.351,.068,m('edge'),cuff,(-14,0,0),36,.017)
        flypart(cuff,353-s*3,offset=(1.03*s,.164,.617),rot=(-37,-72*s,11*s),length=9)
        pauldron=root('Sunsteel pauldron',(0,0,0),a.arms[s])
        for j in range(3):
            zz=.191-j*.159
            lathe('Lapped plates',(s*(.135+j*.04),0,zz),[(.36-j*.019,-.134),(.457-j*.025,-.086),(.457-j*.025,-.022),(.336-j*.024,.166),(.18,.204)],m('enamel' if j==0 else 'deep'),pauldron,32,(0,15*s,0))
            cyl('Shoulder trim',(.128*s+s*j*.047,0,zz-.088),.467-j*.025,.068,m('gold'),pauldron,(0,15*s,0),32,.016)
        flypart(pauldron,363+s*2,offset=(1.011*s,0,1.637),rot=(19,61*s,38*s))
    chest=root('The breastplate locks',(0,0,0),a.torso)
    wedge('Cuirass',(0,0,.827),(1.525,1.137,1.598,1.067,1.221),m('steel'),chest,.11)
    prism('Blue enamel',(0,-.616,.848),[(-.624,.447),(-.503,-.166),(0,-.523),(.503,-.166),(.624,.447)],.111,m('royal'),chest,.046)
    for s in (-1,1):
        line('Gilt mount',(s*.53,-.693,.724),(0,-.693,.345),.028,m('edge'),chest)
        box('Belt tabs',(.584*s,-.546,.165),(.172,.145,.212),m('gold'),.022,chest)
    star('Bright north star',(0,-.689,.884),.393,m('edge'),chest,8,.53,.099)
    gem(chest,(0,-.742,.882),.133)
    flypart(chest,353,offset=(0,-1.495,.153),rot=(28,11,15))
    cape=root('Indigo half cloak',(0,.533,1.42),a.torso)
    for j in range(-4,5):
        k=j/4;length=1.944-.331*k*k
        seg=root('Cut velvet',(.198*j,.279-.113*k*k,.0),cape)
        wedge('Knight mantle',(0,.052*(j%2),-length/2),(.303,.156,.253,.103,length),m('royal' if j%2 else 'cape'),seg,.038)
        box('Gold guard',(0,.051*(j%2),-length+.11),(.311,.166,.066),m('sun'),.017,seg)
        for f in range(360,457,4):
            bend=interp(f,[(360,11),(367,34),(386,51),(401,58),(411,69),(422,18),(434,9),(447,26),(456,45)])
            at(seg,f,rot=(bend+6.86*sin(f*.315+j*.228),-7*k+2.24*sin(f*.48-j*.296),4.22*cos(.222*f+j*.488)))
    flypart(cape,359,tuple(cape.location),(0,1.353,.661),(-31,18,29))
    h=root('The last clasp | helmet',(0,0,0),a.head)
    lathe('Helmet | spun ivory steel',(0,0,.5),[(1.065,-.182),(1.141,-.112),(1.129,.158),(.958,.456),(.676,.626),(.474,.692),(.143,.741)],m('enamel'),h,56)
    for j,(z,r,c) in enumerate([(.372,1.161,'deep'),(.417,1.172,'gold'),(.519,1.157,'sun')]):
        cyl('Brow rim',(0,0,z),r,.058 if j!=1 else .111,m(c),h,n=56,b=.02)
    from cast import band,feather
    band(h,'Back of helm',(0,0,0),1.109,-.469,.478,m('deep'),62,298,.148,48)
    band(h,'Neckguard',(0,0,0),1.147,-.483,-.398,m('gold'),62,298,.138,48)
    for side in (-1,1):
        box('Cheek piece',(side*.982,-.208,-.148),(.284,.638,.93),m('steel'),.108,h,(7,0,0))
        stud('Hinge',(side*1.124,-.274,.046),.211,.07,m('gold'),h,(0,90*side,0),32)
        stud('Cap',(1.16*side,-.274,.046),.108,.091,m('edge'),h,(0,90*side,0),24)
    star('Star crest',(0,-1.156,.592),.244,m('edge'),h,4,.645,.078)
    gem(h,(0,-1.174,.59),.107)
    cyl('Top spike mount',(0,.075,1.303),.173,.184,m('gold'),h)
    pl=feather(h,(0,.078,1.362),m('red'),(0,-12,90))
    flypart(h,368,offset=(.048,.229,1.719),rot=(8,28,-19),length=12)
    viz=root('Visor | clack',(0,-.21,.12),h)
    band(viz,'Faceplate',(0,.21,0),1.132,-.759,-.346,m('steel'),-66,66,.141,32)
    band(viz,'Guard trim',(0,.21,0),1.151,-.367,-.276,m('gold'),-66,66,.151,32)
    for j in range(-3,4):
        t=R(j*9.5);box('Breath slot',(1.141*sin(t),.206-1.141*cos(t),-.52),(.07,.021,.295),m('ink'),.013,viz,(0,0,j*9.5))
    for f,v in [(373,56),(379,45),(382,42),(385,-4),(387,2),(390,0)]:at(viz,f,rot=(v,0,0))
    a.helmet=h
def facebeats(a):
    # Shape keys fitted to the actual dialogue syllables in each recording.
    data=json.loads((ROOT/'work'/'gate'/'mouth.json').read_text('utf8'))
    poses=[]
    # Sample every 24-Hz lip pose, including single-frame closures of a labial.
    # Keep the lower idle cadence outside the recorded phrases.
    ticks=sorted(set(range(1,324,2)) | {int(k)+delta for k in data for delta in (-1,0,1) if 1<=int(k)+delta<=323})
    for f in ticks+[324,327,329,333,337,341,372,397,421,448]:
        u=interp(f,[(1,.024),(18,.036),(32,.086),(52,.115),(75,.083),(85,.096),(163,.049),
          (193,.064),(244,.078),(267,.103),(311,.094),(317,.045),(323,-.023),(329,-.032),(335,.052),(341,.02)])
        amp,shape=data.get(str(f),[0,.53])
        gap=.006+.173*amp
        if 318<=f<=335:gap+=.008*exp(-((f-326)/3.91)**2)
        w=.189+.025*sin(f*.103)*amp+.018*u-.076*amp*shape
        if 318<=f<=335:w-=.018*exp(-((f-326)/4.23)**2)
        poses.append((f,w,gap,u*(1-.38*amp),.012*sin(f*.102),min(1,amp*2.4)*(.92-.375*shape)))
    voiceprint(a,1,448,poses)
def speech_gestures():
    # Time a handful of physical accents from the selected actor's recorded words.
    # On important words the brows lead, followed by a small nod and shoulder release.
    take=json.loads((ROOT/'work'/'gate'/'lines.json').read_text('utf8'))
    curve=[]
    # cue, syllable, nod size, brow angle, shoulder shift, spread (frames)
    accents=[(0,'嘿',1.29,2.07,-.43,3.31),(0,'这',1.15,1.78,.41,2.67),
             (1,'我',.73,.97,.43,3.65),(1,'Astra',1.49,2.53,-.57,4.22),
             (1,'音乐',1.27,1.31,.53,3.56),(2,'真实',1.381,.8,-.37,4.64),
             (3,'请',.79,1.38,-.42,3.37),(3,'欣赏',1.47,1.16,.28,4.18)]
    for line,word,strength,brow,tilt,spread in accents:
        r=take[line]
        txt=''.join(item[0] for item in r['words']).lower()
        pivot=txt.find(word.lower())
        if pivot<0:continue
        for name,start,d in r['words']:
            if pivot<len(name):
                tm=r['frame_zero_based']+1+24*(start+d*(pivot+.4)/len(name))
                curve.append((tm,strength,brow,tilt,spread));break
            pivot-=len(name)
    def evaluate(f):
        dy=ey=sh=0.
        if not (33<=f<317):return (0.,0.,0.)
        for t,d,b,a,w in curve:
            if abs(t-f)>4*w:continue
            u=(f-t)/w
            dy+=d*(exp(-((u-.58)/.849)**2)-.583*exp(-((u+.84)/.971)**2))
            ey+=b*exp(-((u+.579)/1.114)**2)
            sh+=a*exp(-((u-.955)/1.639)**2)
        weight=ease(f,33,40)*(1.-ease(f,307,317))
        return weight*dy,weight*ey,weight*sh
    return evaluate

def act(a,begin,end):
    inflection=speech_gestures()
    # Slow heel-to-toe entry. Boots touch on 13 and 28. The chest and head settle later.
    footing=[
      (0,(-1.54,2.341,9,16,-18)),(5,(-1.536,2.014,9,8,-10)),(9,(-1.498,1.719,8,-8,9)),
      (13,(-1.457,1.385,6,-19,18)),(16,(-1.43,1.182,5,-15,15)),(21,(-1.439,.851,4,1,-2)),
      (25,(-1.502,.566,1,14,-15)),(28,(-1.532,.351,-1,19,-18)),(32,(-1.521,.188,-1,11,-12)),
      (36,(-1.48,.138,-2,0,0)),(49,(-1.476,.139,-2,0,0)),(68,(-1.43,.142,6,-4,5)),
      (88,(-1.472,.136,12,-4,5)),(105,(-1.458,.132,11,-3,2)),(135,(-1.485,.138,9,-4,4)),
      (151,(-1.588,.198,6,-9,6)),(163,(-1.41,.203,25,7,-5)),(176,(-1.163,.306,63,10,-6)),
      (190,(-1.012,.423,76,-5,6)),(224,(-1.025,.429,81,-6,7)),(249,(-1.049,.448,77,-6,5)),
      (266,(-1.126,.436,54,-8,6)),(301,(-1.148,.402,47,-8,7)),(314,(-1.118,.422,66,-3,3)),
      (321,(-1.041,.449,85,6,-5)),(326,(-.876,.483,88,14,-13)),(331,(-.511,.516,90,-9,12)),(338,(.528,.526,90,-31,31)),(344,(1.474,.529,90,21,-22))]
    # Chest, head, free hand, elbow, wand arm, elbow, brow, cape float.
    blocks=[
      (1,((-4,2,2),(16,-2,3),(-26,12,4),-14,(0,-9,-1),-21,0,12)),
      (12,((-3,-2,-4),(11,-2,8),(9,12,2),-17,(-30,-8,-2),-21,4,13)),
      (21,((-2,0,1),(11,0,4),(-14,10,-2),-15,(-13,-9,1),-26,5,8)),
      (28,((-3,2,4),(6,1,0),(-30,12,-1),-17,(2,-11,2),-19,4,11)),
      (35,((-.4,.6,.5),(1.4,1,0),(-21,16,0),-19,(-8,-11,0),-14,5,9)),
      (38,((1,0,0),(-1.5,1,2),(-40,23,5),-27,(-14,-13,-1),-18,9,7)),
      (44,((1,-2,4),(-3,3,0),(-112,-12,-23),-32,(-17,-12,-2),-17,12,8)),
      (49,((2,-2,2),(1,5,1),(-131,-37,-16),-35,(-17,-10,0),-21,11,8)),
      (54,((1,-1,0),(1,2,-4),(-121,-8,-14),-39,(-14,-9,0),-22,8,9)),
      (59,((1,0,0),(0,1,-6),(-126,-34,-21),-34,(-12,-10,0),-27,7,8)),
      (65,((2,2,3),(1,0,18),(-63,12,-19),-28,(-31,-16,4),-27,9,7)),
      (72,((3,5,8),(-8,-6,27),(-19,12,-6),-13,(-59,-33,14),-21,7,8)),
      (80,((1,-1,-2),(-14,-3,20),(-12,14,-2),-12,(-69,-27,14),-19,11,12)),
      (88,((-1,-1,-4),(-7,0,24),(-17,12,-1),-17,(-41,-19,11),-22,9,10)),
      (97,((1,0,-7),(-3,3,1),(-29,16,0),-27,(-29,-14,8),-23,7,8)),
      (111,((.3,2,-5),(-6,-3,15),(-55,25,3),-31,(-31,-11,6),-22,3,7)),
      (123,((.3,2,-3),(-6,-7,25),(-49,28,6),-19,(-29,-9,6),-23,4,8)),
      (135,((2,-1,-7),(.2,3,-5),(-32,21,-3),-23,(-24,-13,6),-19,9,8)),
      (147,((0,1,-4),(3,3,-8),(-14,13,2),-13,(-24,-12,4),-23,4,8)),
      (154,((4,-7,-13),(3,-2,21),(-29,16,1),-23,(-37,-9,-2),-42,2,12)),
      (164,((3,3,9),(-7,-4,28),(-24,18,3),-14,(-65,-19,2),-21,5,7)),
      (176,((-6,0,11),(-8,4,13),(3,11,0),-14,(-84,-11,2),-9,-6,15)),
      (188,((-2,-1,4),(-5,3,7),(-8,13,-3),-13,(-68,-9,-2),-12,-2,12)),
      (214,((-1,-2,2),(-15,1,7),(-10,13,-1),-13,(-49,-14,-1),-19,2,8)),
      (248,((.5,2,1),(-11,-2,2),(-21,17,0),-19,(-32,-12,0),-24,3,7)),
      (258,((0,1,-6),(-3,1,-24),(-24,15,1),-11,(-22,-11,2),-20,5,7)),
      (270,((1,-2,-22),(1.2,5,-42),(-43,26,1),-31,(-11,-9,4),-19,9,9)),
      (280,((.5,-3,-26),(-2,6,-41),(-68,30,1),-12,(-14,-13,1),-17,5,9)),
      (299,((1,-2,-21),(6,3,-43),(-54,22,3),-22,(-11,-11,1),-19,5,7)),
      (306,((0,1,-18),(-1,0,-45),(-31,12,0),-12,(-21,-14,2),-23,7,8)),
      (316,((.3,1,-3),(-6,-4,12),(-9,12,3),-11,(-25,-11,1),-21,4,7)),
      (321,((5,-2,0),(-6,1,0),(-29,9,1),-19,(-7,-14,2),-19,3,14)),
      (329,((13,2,-5),(-9,-2,7),(-65,15,-2),-42,(4,-19,1),-26,-6,25)),
      (335,((2,0,5),(-3,0,5),(-49,11,2),-25,(14,-13,-4),-13,-9,11)),
      (342,((15,4,6),(-11,0,4),(-65,13,-3),-26,(21,-13,2),-23,-11,17))]
    for f in range(begin,end+1):
        x,y,yaw,l,r=interp(f,footing)
        torso,head,L,el,H,eh,brow,swing=interp(f,blocks)
        speech_nod,expression,shoulder=inflection(f)
        nod=(.74*sin(f*.14)+.24*sin(f*.21))*(1.-.19*ease(f,32,42)*(1.-ease(f,308,315)))
        head=(head[0]+nod+speech_nod,head[1]+.39*sin(.153*f)-.46*shoulder,head[2])
        torso=(torso[0]+.25*speech_nod,torso[1]+shoulder,torso[2])
        brow+=expression
        eye=1
        for k in (23,61,95,131,152,227,261,302,319,333,374,424):
            eye*=1-.938*exp(-((f-k)/1.09)**2)
        # The load alternates across the soles. A small rise compensates the hinge arc.
        theta=R(max(abs(l),abs(r)))
        z=max(0,.47*sin(theta)-1.012*(1.-cos(theta)))+.006
        lean=0
        if f>=326:
            x,y,z,yaw,l,r,torso,head,L,el,H,eh,brow,swing,lean=running(f,(x,y,z,yaw,l,r,torso,head,L,el,H,eh,brow,swing,lean))
        a.pose(f,(x,y,z),yaw,torso,head,L,H,(el,eh),(l,r),brow=brow,blink=eye,swing=swing,grip=(4+15*sin(f*.102)+72*ease(f,36,43)*(1-ease(f,60,69)),-13),lean=lean)
        look=interp(f,[(1,-.021),(37,.0),(58,.0),(63,.048),(84,.044),(93,.0),(103,.0),(109,.044),(126,.041),(133,.002),(144,0.),(150,.044),(170,0.),(249,0.),(258,-.04),(269,.0),(309,.0),(314,.061),(322,0.)])
        for d in (-1,1):key(a.eyes[d],'location',(look,-.003,-.016*exp(-((f-329)/5.)**2)+.017*exp(-((f-77)/12.)**2)),f)
        b=a.brows[-1]
        key(b,'location',(-.011,-.014,b.location.z+.052*exp(-((f-40)/5.4)**2)+.066*exp(-((f-324)/5.47)**2)),f)
    ground_feet(a,begin,end)
    facebeats(a)
def ground_feet(a,begin,end):
    # Measure each sole on its actual articulated hierarchy. Keep the unweighted foot free.
    # A smooth centre-of-mass arc runs above contact in the aerial phases of a stride.
    soles=[o for side in (-1,1) for o in a.legs[side].children_recursive if o.type=='MESH' and o.name.split('.')[0] in {'Boot','Boot welt','Boot toe','Steel toe','The toe catches the gate'}]
    for f in range(begin,end+1):
        if 396<=f<=424:continue
        st.sc.frame_set(f)
        low=min((o.matrix_world@v.co).z for o in soles for v in o.data.vertices)
        pos=a.base.location.copy()
        minzero=-.0057-.0091*ease(pos.x,1.784,3.43)
        planted=pos.z+minzero-low
        if 328<=f<=395:
            t=(f-326)/67.
            stride=sin(TAU*(3.153*t+.75*t*t-.304))
            lift=.057+.136*stride*stride
            weight=ease(f,328,343)*(1.-ease(f,388,395))
            planted+=weight*max(0.,lift-planted)
        if 425<=f<=426:planted=max(planted,pos.z)
        pos.z=planted
        key(a.base,'location',tuple(pos),f)
def make_hero(start,end):
    group('01 | The same guide in both costumes')
    a=Actor('youth')
    regalia(a);staff(a)
    if end>338:armour(a)
    act(a,max(0,start-3),min(456,end+2))
    return a

def running(f,initial):
    # He starts forward on the last syllable. Actual shallow contact and recovery arcs.
    track=[
        (321,(-1.041,.449,.043)),(326,(-.876,.483,.097)),(331,(-.39,.542,.123)),(338,(.51,.561,.169)),
        (348,(2.173,.704,.184)),(361,(4.928,.916,.196)),(376,(8.639,1.101,.206)),(389,(11.908,1.122,.197)),
        (394,(13.108,1.121,.143)),(397,(13.78,1.124,.48)),(401,(14.639,1.151,1.171)),
        (405,(15.224,1.16,1.558)),(410,(15.543,1.141,1.629)),(412,(15.634,1.139,1.598)),
        (415,(15.477,1.131,1.496)),(421,(14.761,1.021,.843)),(426,(14.28,.913,.094)),(430,(14.117,.869,.037)),
        (435,(14.017,.86,.118)),(441,(14.107,.876,.06)),(449,(14.271,.91,.051)),(456,(14.618,.972,.114))]
    x,y,z=interp(f,track)
    # There is space in front of the latch until the sole hits the D and the P on frame 410.
    x+=interp(f,[(396,0.),(402,-.058),(405,-.149),(408,-.211),(409,-.133),(410,-.062),(411,-.063),(412,-.071),(414,-.121),(418,-.035),(421,0.)])
    u=(f-326)/67
    phase=TAU*(3.153*u+.75*u*u-.304)
    step=sin(phase);weight=ease(f,326,343)
    swing=step*(23+24*weight)
    z+=((.132*step*step)-.064)*weight*(1-ease(f,388,395))
    torso=(10+5.42*weight+3.178*cos(2*phase),2.1*step,4.71*step)
    head=(-10-5.441*weight+1.79*cos(2*phase-.7),-1.371*step,2.48-5.11*step)
    sides=sin(phase-.39)
    # Left arm swings behind when the left foot is in front.
    run=(x,y,z,89.3+.7*step,swing,-swing,torso,head,
        (-18-57*sides,12,1.3),-31-11*sides,(-17+56*sides,-13.,-2.),-29+11*sides,-6,20+23*weight,1.7*step)
    if f<=337:
        return lerp_deep(initial,run,ease(f,326,337))
    if f<=389:return run
    # In the air, leg first. The far leg tucks under the body. Hold contact at 410.
    strike=[
      (389,(-39,33,(13,1,-5),(-11,1,-2),(13,19,1),-17,(-56,-16,4),-42,41,-.5)),
      (393,(5,-11,(20,-1,3),(-15,-5,3),(-42,18,-3),-39,(-11,-17,2),-32,40,-1)),
      (396,(19,-38,(14,-3,8),(-17,-4,-3),(-64,18,0),-31,(-15,-18,1),-33,48,-3)),
      (400,(-22,23,(2,-4,12),(-5,2,-12),(-38,27,-1),-28,(-53,-21,4),-42,54,-2.1)),
      (405,(-56,49,(-13,-4,9),(8,2,-10),(1,29,-5),-22,(-67,-23,6),-21,58,-.74)),
      (410,(-89,57,(-28,-1,-7),(18,-2,3),(37,34,-7),-15,(-29,-26,4),-31,64,0)),
      (412,(-92,55,(-27,1,-8),(17,-1,5),(36,34,-7),-13,(-26,-26,5),-33,69,0)),
      (416,(-72,32,(-19,3,-2),(10,-4,1),(31,26,-5),-19,(-11,-19,1),-17,59,1)),
      (421,(-42,5,(-2,2,2),(-5,4,-2),(5,31,0),-22,(-21,-33,3),-16,37,2)),
      (426,(-21,12,(17,-6,8),(-13,4,-9),(-41,18,2),-31,(-32,-26,2),-22,19,3.1)),
      (429,(-14,13,(24,-3,9),(-14,3,-7),(-64,20,3),-22,(-43,-21,4),-19,10,2.3)),
      (435,(-4,3,(4,-1,6),(-7,1,-3),(-26,16,-1),-17,(-24,-18,6),-16,12,1)),
      (445,(-6,6,(-2,3,2),(-9,3,-4),(-11,12,3),-16,(-12,-16,5),-22,26,0)),
      (454,(9,-8,(12,0,-3),(-6,3,2),(-56,14,-2),-19,(12,-14,1),-11,15,0)),
      (458,(12,-13,(13,0,-2),(-7,0,-2),(-49,12,0),-11,(15,-13,2),-11,17,0))]
    l,r,ts,head,L,el,H,eh,cape,lean=interp(f,strike)
    return lerp_deep(run,(x,y,z,90,l,r,ts,head,L,el,H,eh,-8,cape,lean),ease(f,389,394))
def lerp_deep(a,b,u):
    if isinstance(a,(tuple,list,V)):return tuple(lerp_deep(x,y,u) for x,y in zip(a,b))
    return a*(1.-u)+b*u

