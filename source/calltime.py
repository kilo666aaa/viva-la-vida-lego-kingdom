"""A curtain call within the story. The guild waits on the actual steps of the imperial forecourt.
Each actor has a timed recognition, an eye-line to the travelling camera and an independent wave.
"""
import studio as st
from studio import root,group,at,box,stud,orb,light,mat,cam,sunlight,TAU,ease,star,prism
from cast import Actor
from arcane import apothecary,conjurer,knight
from honour import imperial,gardens
from acting import interp,driftcam
from air import vista
from scenery import dust
from math import sin,cos,atan2,degrees,pi,sqrt,exp
from mathutils import Vector as V
from lamplighter import WORK
from glidepath import HANDLE,stage
SHIFT=HANDLE-1
import random,json
FORM=[
  'guard florist gardener knight alchemist girl child boy mage sailor builder baker guard'.split(),
  'watch vendor weaver queen king knight runner merchant musician watch'.split(),
  'sailor youth mother elf advisor wizard prince baker porter watch guard'.split(),
  'guard lady builder minstrel gardener watch elder smith porter girl weaver queenward'.split(),
  'sailor guard mother florist boy vendor baker sailor lady builder watch'.split(),
  'guard watch guard watch guard watch guard watch guard watch'.split()]
def mark(r,j):
    m=len(FORM[r]);x=(j-(m-1)*.5)*3.699
    if r==0:x=[-21.34,-17.87,-14.29,-10.641,-6.879,-3.31,.0,3.392,7.096,10.981,14.361,17.852,21.411][j]
    i=19-r*4
    if i<0:return x,-4.592,-.009 if abs(x)<4.56 else -.121
    y=-8.183-i*1.134
    z=-.128-(i+1)*.437
    if abs(x)<(8.977+i*.137)*.5:z+=.1165
    return x,y-.039,z+.001
def member(k,pos,yaw,factor):
    if k=='alchemist':a=apothecary(pos,yaw)
    elif k=='mage':a=conjurer(pos,yaw)
    elif k=='knight':a=knight(Actor('guard',pos,yaw),1)
    else:
        model={'minstrel':'musician','smith':'merchant','elder':'old','queenward':'advisor'}.get(k,k)
        a=Actor(model,pos,yaw)
    a.scale*=factor;a.base.scale=(a.scale,)*3
    a.face('smile')
    return a
def audience_cam():
    return [
        (1,(4.24,-103.821,14.171),(.206,-16.722,3.418),35.617,-.258,(0,-21,-.559),4.56),
        (9,(3.377,-93.181,13.464),(.014,-18.993,1.701),34.028,-.44,(0,-22.957,-1.313),4.331),
        (19,(1.615,-81.24,11.773),(-.71,-22.567,.016),33.651,-.737,(0,-25.186,-2.743),4.223),
        (31,(-.881,-69.74,9.182),(-1.256,-24.113,-1.122),34.352,-.413,(0,-26.351,-3.14),4.762),
        (43,(-2.896,-61.322,6.591),(-1.481,-25.763,-2.035),36.019,.181,(0,-27.292,-3.456),5.352),
        (56,(-3.686,-55.46,4.653),(-1.204,-26.169,-2.843),38.337,.556,(0,-27.32,-3.613),5.859),
        (69,(-3.252,-51.469,2.978),(-.721,-26.321,-3.406),40.613,.459,(0,-27.785,-3.791),6.241),
        (82,(-2.107,-48.644,1.112),(.158,-26.678,-3.955),41.889,.183,(.117,-27.906,-4.015),6.424),
        (94,(-.263,-46.433,-.464),(.534,-27.771,-4.417),43.538,-.272,(.104,-28.313,-4.559),6.737),
        (106,(1.532,-44.882,-1.659),(.539,-28.371,-4.822),45.217,-.318,(.01,-28.613,-5.156),6.301),
        (112,(2.424,-44.264,-2.056),(.697,-28.517,-4.967),46.879,-.248,(.017,-28.74,-5.324),6.137)]
def perform_for_lens(a,k,r,j,org,yaw,rng):
    # The front child starts it. As the crowd catches up the greeting ripples up the steps.
    lead=k=='child'
    juvenile=k in ['boy','girl','child','runner']
    x,y,z=org
    step=rng.uniform(0,2.1)
    sign=(-1 if j%2 else 1) if k!='child' else 1
    if k=='king':sign=-1
    if k in ('girl','mage','elf'):sign=1
    if k=='alchemist':sign=-1
    # Space the hands between faces. Children and four members of the chorus lift both.
    double=lead or (r==2 and j in (1,8)) or (r==3 and j in (0,4,10))
    inner=3.9 if lead else rng.uniform(10,17.75)+.58*abs(x)+2.33*r
    if k=='girl' and r==0:inner=9.4
    if k=='king':inner=15.7
    if k=='mage':inner=13.8
    speed=TAU/rng.uniform(14.1 if juvenile else 18.3,20.7 if juvenile else 30.4)
    am=rng.uniform(14.63,23.72)
    phase=rng.uniform(0,TAU)
    side=1 if rng.random()>.5 else -1
    blink_a=rng.uniform(21,56);blink_b=rng.uniform(72,118)
    if lead:blink_a=26.3;blink_b=68.6
    anticipation=rng.uniform(-4,2)
    headlook=(1 if x<0 else -1)*rng.uniform(9,21)
    base_brow=rng.uniform(2.77,10.51)
    times=sorted(set(range(1,113,2 if r<3 else 3))|{1,112}|set(range(1-SHIFT,1,4)))
    if lead:a.face('gasp',SHIFT+5);a.face('smile',SHIFT+13)
    if r==0 and k=='girl':a.face('gasp',SHIFT+11);a.face('smile',SHIFT+18)
    tab=[(row[0],row[1]) for row in audience_cam()]
    for f in times:
        travel=ease(f,inner-8,inner+7)
        e=ease(f,inner-9,inner+2);hello=ease(f,inner,inner+(9.1 if juvenile else 12.8))
        h=phase+(f-inner)*speed
        bob=sin(h*.51+.55)
        counter=cos(h-.356)
        nod=exp(-((f-inner+1)/3.73)**2)
        camx,camy,camz=interp(f,tab)
        face_z=z+3.541*a.scale
        distance=max(1,sqrt((camx-x)**2+(camy-y)**2))
        pan=max(-44,min(44,degrees(atan2((camx-x),y-camy))))
        pitch=max(-27,min(22,-degrees(atan2(camz-face_z,distance))))
        look=pan-yaw+headlook*(1-e)
        if lead:look+=7*exp(-((f-43)/5.8)**2)-8*exp(-((f-79)/7.4)**2)
        # Arms salute on the way up and then turn at the wrist. No shimmy of the planted hips.
        def lift(s):
            wave=sign==s or double
            delay=0 if s==sign else 2.27+step
            u=ease(f,inner+delay,inner+delay+(9.7 if juvenile else 13.6))
            p=h-.857*delay+.27*s
            wave1=sin(p)+.109*sin(2.02*p+1.07)
            if not wave:
                return (-14.2-6.1*cos(p*.539)-7.45*nod,(-10.6-4.7*sin(p*.42))*s,3*sin(p*.6)),(-14.9+5.9*sin(p*.36),0,0),-14.1*s
            settle=exp(-((f-(inner+delay+12.331))/3.5)**2)
            dip=21.6*max(0,sin(.523*p+phase))**6 if not lead else 7.2*max(0,sin(p*.5))**5
            high=-142.65-9.2*cos(p-.422)-3.*sin(p*.5)-settle*5.83+dip
            out=s*(23.47+am*.68*wave1+3.5*settle)
            xx=-17.28+3.948*sin(h*.7)
            rot=((1-u)*xx+u*high,(1-u)*(-11.882*s)+u*out,s*(6.+4.388*sin(p-.52))*u)
            elbow=(-11.-(7.97+6.*cos(p+.642))*u,s*(11.3*sin(p-.69)+3)*u,s*(3.+8.5*cos(p-.438))*u)
            wrist=s*(-6.+u*(82.+17.*sin(p-.63)))
            return rot,elbow,wrist
        l,e0,w0=lift(-1);rt,e1,w1=lift(1)
        angle=sign*hello*2.724*sin(h-.64)+side*1.133*sin(h*.418)
        lean=nod*5.96+1.36*hello*cos(h*.892)-2.09*hello+anticipation*(1-hello)
        torque=.224*look+sign*hello*3.312*cos(h-.82)
        torso=(lean,angle,torque)
        head=(pitch-lean+3.7*nod+1.26*sin(h*.521),side*(3.14+2.323*bob)-angle*.81,look-torque+.642*cos(h*.8))
        blink=1.-.952*max(exp(-((f-blink_a)/1.107)**2),exp(-((f-blink_b)/1.23)**2))
        lift_z=0.
        if lead or r==0 and k=='boy':
            for ti,dur,mag in ([(22.4,11.3,.366),(42.6,9.8,.191),(83.4,11.5,.267)] if lead else [(28.,10.,.2),(55.,11.,.144)]):
                u=(f-ti)/dur
                if 0<u<1:lift_z+=4*u*(1-u)*mag
        a.pose(f+SHIFT,pos=(x,y,z+lift_z),yaw=yaw,torso=torso,head=head,l=l,r=rt,el=(e0,e1),brow=base_brow+8.*nod+1.849*counter,blink=blink,swing=7+3.169*bob,grip=(w0,w1))
        if hasattr(a,'visor'):
            raised=ease(f,inner-3,inner+10) if r==1 else 0.
            at(a.visor,f+SHIFT,loc=(0,-.137*raised,.011+.025*raised),rot=(-53.8*raised-1.1*bob,0,0))
        if lead:
            wink=1.-.959*exp(-((f-102.05)/2.54)**4)
            at(a.eyes[1],f+SHIFT,size=(1,1,min(blink,wink)))
            at(a.brows[1],f+SHIFT,rot=(0,5.14+12*(1-wink),0))
    if lead or (r==0 and k in ('boy','girl','mage')) or (r==2 and k in ('mother','baker','prince')):
        from lamplighter import voiceprint
        if lead:
            row=[(1,.195,.009,.091,.003,.03),(32,.193,.012,.074,.005,0),(37,.105,.147,.013,.002,.07),(43,.149,.142,.055,.01,.52),(52,.208,.17,.066,.016,.84),(66,.236,.047,.119,.01,.71),(81,.231,.138,.079,.004,.91),(96,.221,.043,.101,.009,.96),(111,.203,.077,.101,.013,.73),(121,.211,.132,.089,.008,1),(132,.248,.02,.115,.022,.36),(137,.233,.027,.109,.024,.27),(143,.219,.109,.095,.011,.94)]
        else:
            kk=j%4;row=[(1,.188,.008,.089,.002,0),(42+kk,.192,.005,.093,.003,0),(56+kk*3,.224,.078+.012*kk,.088,.023,.74),(69+kk*4,.215,.013,.086,.009,.08),(94+kk*3,.198,.117,.071,.002,.81),(109+kk,.22,.041,.104,.012,.55),(129+kk,.211,.102-.013*kk,.067,.006,.88),(143,.203,.016+.01*kk,.087,.013,.47)]
        voiceprint(a,1,143,row)
    return dict(start=round(inner+SHIFT,3),side='both' if double else sign,period=round(TAU/speed,3),row=r+1,position=org,role=k)
def ensemble(s):
    rng=random.Random(371465)
    vista('gold',145,791,.199,(-1.167,-.574,1.003),3.97,5.671)
    imperial()
    gardens()
    group('16 | Gilded causeway')
    # Flush paving, inset at the sides of the royal runner.
    for side in [-1,1]:
        for i in range(16):
            y0=-36.235-3.82*i
            for j in range(6):
                box('Grain in the stone',(side*(8.35+4.117*j),y0,-10.646),(4.086,3.782,.118),mat('Portico | pale stone','D1B99C',.016,.45) if (i+j)%3 else mat('Portico | sunlit stone','DFCFBC',.014,.423),.018)
            if i%3==0:
                star('Compass point',(side*8.705,y0,-10.524),.723,st.gold,None,4,.29,.035,(90,0,0))
    dust(113,26,21,18,.035,(0,-10.133,-6.14))
    light('Parade | gold scrim',(-6.734,-32.444,12.244),(-2,-24.142,-4.2),3531,'FFF4D7',15.743)
    light('Parade | silver scrim',(9.81,-39.115,5.034),(0,-25.4,-4.113),2013,'E9F5FF',12.427)
    light('Wings',(-.114,-18.073,8.86),(0,-27.377,-5.24),5164,'FFD794',9.63)
    info=[]
    for r,roles in enumerate(FORM):
        group(f'2{r} | Applause • row {r+1}')
        for j,k in enumerate(roles):
            x,y,z=mark(r,j);pos=(x,y,z)
            rot=-x*.546+rng.uniform(-5.3,5.3)
            factor=1 if r<2 and abs(x)<8.2 else rng.uniform(.92,1.029)
            a=member(k,pos,rot,factor)
            info.append(perform_for_lens(a,k,r,j,pos,rot,rng))
    (WORK/'cast_marks.json').write_text(json.dumps(info,indent=1),encoding='utf8')
    group('90 | Steadicam • the answer')
    rows=[stage(i) for i in range(1,HANDLE)]+[(j+SHIFT,*v) for j,*v in audience_cam()]
    c=driftcam('03 • Rise to greet you',rows)
    if c:c.data.clip_end=1280
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.295
    print('SPEAKING PARTS',len(info),len({v['role'] for v in info}),flush=True)

