"""Articulated wing rigs, wind, miniature weather, parallax."""
from scenery import *
def flock(start=(-17,9,10),end=(25,17,17),count=7,span=1,seed=37,frames=None):
    group('05 | Swifts')
    rng=random.Random(seed);f0,f1=frames or (sc.frame_start,sc.frame_end)
    m=mat('Swifts | navy','172235',.07,.39)
    Fgroup=root('Murmuration',start)
    at(Fgroup,f0,start);at(Fgroup,f1,end)
    for i in range(count):
        d=(i+1)//2
        offset=1 if end[0]>start[0] else -1
        x=(-1.14*d+rng.uniform(-.3,.3))*span*offset
        y=((1 if i%2 else -1)*d*1.406+rng.uniform(-.1,.1))*span
        z=rng.uniform(-1.03,1.276)*span
        p=root('Swift',(x,y,z),Fgroup,(0,0,0 if offset>0 else 180))
        t=rng.uniform(.62,1.147)*span;p.scale=(t,)*3
        box('Back',(0,0,0),(.736,.197,.19),m,.074,p)
        box('Brow',(.367,0,.047),(.204,.208,.191),m,.064,p)
        box('Beak',(.484,0,.035),(.164,.126,.075),gold,.03,p)
        phase=rng.uniform(0,6);period=rng.uniform(10,16)
        for s in (-1,1):
            wing=root('Wing',(.069,s*.063,0),p)
            prism('Feathers',(0,0,0),[(-.259,0),(-.274,s*.382),(-.619,s*1.114),(-.069,s*.67),(.151,s*.434),(.16,0)],.084,m,wing,.012,(-90,0,0),2)
            box('Fork',(-.387,.089*s,.02),(.364,.081,.062),m,.018,p,(0,0,-24*s),2)
            for f in range(f0,f1+4,3):
                u=f*TAU/period+phase;glide=sin(f*.043+phase)
                at(wing,f,rot=(s*(16+(41*sin(u) if glide>-.31 else 6*sin(u))),0,s*6*cos(u)))
        for f in range(f0,f1+7,6):
            at(p,f,(x+.429*sin(.077*f+phase),y+.663*sin(.053*f+phase),z+.417*cos(.05*f+phase)),(13*sin(f*.094+phase),6*cos(phase+f*.07),20*cos(.033*f+phase)+(0 if offset>0 else 180)))
    return Fgroup
def dragon(keys,scale=1,phase=0,period=67,close=True):
    group('06 | Vael • a storm dragon')
    body=mat('Dragon | petroleum','182A42',.19,.297)
    scale2=mat('Dragon | lapis','284865',.29,.271)
    membrane=mat('Dragon | sail','7A172E',.16,.316)
    edge=mat('Dragon | horn','A26436',.32,.299)
    throat=mat('Dragon | belly','973729',.1,.327)
    eye=mat('Dragon | iris','FF8B10',.19,.197,6.57)
    f0,f1=keys[0][0],keys[-1][0]
    beast=root('Storm dragon • steering');beast.scale=(scale,)*3
    for row in keys:at(beast,*row)
    torso=root('Lift',(0,0,0),beast)
    for f in range(f0,f1+5,4):
        a=f*TAU/period+phase
        at(torso,f,(0,.037*sin(a*.493),.383*sin(a+1.625)),(3*cos(a*.7341),-5*cos(a),2*cos(a*.51)))
    for j in range(6):
        x=(j-2.5)*.384;w=1.356-abs(j-2)*.126;z=.268-.029*(j-3)**2
        box('Chest',(x,0,z),(.482,w,w*.831),body if j%2 else scale2,.139,torso,seg=4)
        box('Breastplate',(x,0,z-w*.386),(.455,w*.724,w*.306),throat,.115,torso)
        prism('Spine',(x,0,z+w*.375),[(-.279,.0),(-.366,.581),(.226,0)],.196,edge,torso,.027)
        for s in (-1,1):stud('Shoulder peg',(x,w*.5*s,z),.136,.078,scale2,torso,(90,0,0),16)
    neck=torso
    for j in range(5):
        neck=root('Cervical %02d'%j,(1.095 if j==0 else .391,0,.141 if j==0 else 0),neck)
        rad=.515-j*.031
        cyl('Throat',(0,0,0),rad,.502,body if j%2 else scale2,neck,(0,90,0),12,.051)
        box('Scute',(0,0,-rad*.787),(.461,rad*1.113,.22),throat,.058,neck)
        prism('Spine',(0,0,rad*.726),[(-.248,0),(-.364,.46),(.142,0)],.125,edge,neck,.023)
        for f in range(f0,f1+9,8):
            base=[-19,-16,6,12,21][j]
            at(neck,f,rot=(0,base+3.3*cos(f*.05+phase+j*.5),5.17*sin(f*.031+j*.39+phase)))
    head=root('Dragon | head',(.386,0,.061),neck)
    box('Brow',(0,0,0),(.881,.972,.809),body,.168,head,seg=4)
    box('Snout',(.56,0,-.084),(.875,.739,.395),scale2,.093,head)
    jaw=root('Jaw',(.059,0,-.284),head)
    box('Jaw',(.448,0,-.084),(.926,.689,.204),throat,.064,jaw)
    for f in range(f0,f1+8,7):at(jaw,f,rot=(0,4+16*max(0,cos(.065*f+phase)),0))
    for s in (-1,1):
        prism('Horn',(-.3,.297*s,.246),[(-.124,-.101),(-.922,.767),(.226,.265),(.27,.058)],.206,edge,head,.028,(s*12,0,-s*10))
        prism('Whisker',(-.265,.426*s,-.071),[(-.592,-.23),(-.236,.05),(.355,.19),(.24,-.08)],.108,body,head,.025)
        box('Nostril',(.862,.271*s,.114),(.161,.103,.055),ink,.017,head)
        box('Iris',(.216,s*.482,.115),(.229,.049,.118),eye,.019,head,(0,-20,0))
        box('Brow',(.121,.463*s,.233),(.541,.158,.16),scale2,.05,head,(0,19,0))
        for i in range(3):wedge('Fang',(.56+.159*i,.301*s,-.301),(.021,.021,.098,.076,.209 if i==2 else .159),pearl,head,.008)
        for j in range(2):
            upper=root('Folded leg',(-.768+j*1.371,.487*s,-.058),torso,(0,-29*s,0))
            beam((0,0,0),(.29,.313*s,-.537),.352,body,upper,.329,'Drum',.091)
            beam((.29,.313*s,-.537),(-.269,.277*s,-.738),.254,scale2,upper,.213,'Hock',.053)
            for c in (-1,0,1):box('Talon',(-.166,s*.277+.117*c,-.837),(.391,.099,.137),edge,.035,upper,(0,17,0))
            for f in range(f0,f1+9,8):at(upper,f,rot=(6*cos(phase+f*.079),30+21*sin(.044*f+j*2.2+phase),8*s))
        a=root('Humerus',(.316,.421*s,.461),torso)
        b=root('Wing finger',(.715,2.16*s,.0),a)
        for pp,pts in [(a,[(.046,0),(.715,2.179),(-1.387,2.244),(-1.454,1.652),(-1.883,.689),(-2.262,.056)]),(b,[(.026,0),(-.122,.804),(-.717,2.123),(-1.375,3.283),(-2.804,4.613),(-2.693,4.117),(-2.989,3.542),(-2.486,3.377),(-2.327,2.906),(-2.426,2.541),(-2.767,2.293),(-2.468,1.986),(-2.314,1.275),(-2.506,.835),(-2.101,.326),(-2.097,.0)])]:
            prism('Sail',(0,0,0),[(x,y*s) for x,y in pts],.105,membrane,pp,.019,(-90,0,0),2)
        beam((0,0,.017),(.715,s*2.183,.017),.198,scale2,a,.192,'Leading edge',.056)
        for i,(x,y) in enumerate([(-2.129,.063),(-2.506,.836),(-2.788,2.297),(-3.007,3.552),(-2.771,4.609)]):
            if i<4:beam((0,0,.017),(x,y*s,.017),.109,body,b,.153,'Ray',.029)
            else:
                beam((0,0,0),(-.868,s*2.48,0),.148,scale2,b,.186,'Leading edge',.038)
                beam((-.868,s*2.48,0),(x,y*s,0),.154,body,b,.161,'Wing tip',.04)
        cyl('Shoulder',(0,0,0),.245,.267,scale2,b,n=16)
        stud('Elbow pin',(0,0,.174),.119,.103,edge,b,n=12)
        for f in range(f0,f1+4,3):
            u=f*TAU/period+phase
            at(a,f,rot=(s*(14+36*sin(u)),0,4*s*cos(u)))
            at(b,f,rot=(s*(-11+28*sin(u-1.341)),2*sin(u),s*(13+10*cos(u))))
    tail=torso
    for j in range(13):
        tail=root('Tail | %d'%j,(-1.169 if j==0 else -.395,0,.023 if j==0 else 0),tail)
        rad=.428-j*.025
        cyl('Joint',(0,0,0),rad,.478,scale2 if j%2 else body,tail,(0,90,0),12,.048)
        if j%2==0:prism('Blade',(0,0,rad*.79),[(-.208,0),(-.345,.29),(.097,0)],.098,edge,tail,.021)
        for f in range(f0,f1+7,6):
            u=f*.055-j*.552+phase
            at(tail,f,rot=(0,6.36*sin(u)-1.5,7.33*cos(u)))
    prism('Rudder',(-.291,0,0),[(-.667,.077),(.086,.285),(.389,.0),(.191,-.241)],.113,membrane,tail,.021)
    return beast
def mountains(bgheight=-6):
    group('04 | Folded mountains')
    rng=random.Random(173)
    mist=(('BECDE3','9BB9CD','82A3BC') if style=='day' else ('CFA2AD','947FA2','665D87') if style in ('sunset','gold','dawn') else ('686E8C','474968','31385C'))
    for j in range(3):
        col=mat('Glacier '+str(j),mist[j],0,.68,.594-j*.137)
        snow=mat('Ice '+str(j),('FFDAC3' if style in ('sunset','dawn','gold') else 'D9E9FF' if style=='day' else '9299B5'),0,.72,.38)
        for i in range(15):
            x=(i-7)*17.261+rng.uniform(-4,4)
            y=132-j*22+rng.uniform(-5,5)
            h=rng.uniform(15,29)-j*5.4+(4.2 if abs(x)>32 else -3)
            q=root('Ridge',(x,y,bgheight),None,(0,0,rng.uniform(-14,14)))
            h=max(6.51,h);d=18+rng.uniform(.5,7)
            for k in range(5):
                u=k/5;w=(1-u)*d*1.46
                wedge('Escarpment',(u*5,0,(u+.1)*h),(w,19-13*u,w-4.6,15-13*u,h/5+.024),snow if j<2 and k==4 and h>22 else col,q,.206)
    return True
def storm(keys=(40,),lightning=True):
    group('07 | Cumulus & forked light')
    rng=random.Random(255)
    mat1=mat('Thunder','242840',0,.66,.38)
    mat2=mat('Deep underside','384361',0,.633,.43)
    for i in range(23):
        x=rng.uniform(-93,93);y=rng.uniform(48,96);z=rng.uniform(21,35)
        p=root('Storm front',(x,y,z))
        for j in range(5):
            ob=box('Storm bricks',(rng.uniform(-9,9),rng.uniform(-3,3),rng.uniform(-3,3)),(rng.uniform(8,22),8.3,rng.uniform(2,5)),rng.choice([mat1,mat2]),.401,p,seg=3)
            ob.visible_shadow=False
        move(p,-duration/24*2.83)
    if not lightning:return
    for i,key0 in enumerate(keys):
        x,y,z=key0[1];f=key0[0];h=key0[2] if len(key0)>2 else 26.
        bolt=root('Blue fire',(x,y,z))
        m=mat('Lightning | white','CBDFFF',0,.359,16)
        end=(0,0,0)
        for j in range(12):
            p=(end[0]+rng.uniform(-2.423,2.094),end[1]+rng.uniform(-1,1),-h*(j+1)/12)
            beam(end,p,.144 if j<7 else .082,m,bolt,name='Lightning',bevel=.012)
            if j in (2,4,7):
                o=p
                for a in range(4):
                    nxt=(o[0]+rng.uniform(.59,2.5)*(-1 if j==4 else 1),o[1],o[2]-rng.uniform(1.07,2.697))
                    beam(o,nxt,.053,m,bolt,name='Fork',bevel=.009);o=nxt
            end=p
        flash=sunlight('Lightning bounce',(-16,25,18),0,'BFDCFF',6)
        flare=light('Silver lining',(x,y-1.5,z-6),(x,y+8,z),0,'DFEBFF',19)
        for t,v in [(-1,0),(0,.65),(1,1),(2,.265),(3,0),(4,.71),(5,.332),(7,.065),(9,0)]:
            at(bolt,f+t,size=1 if v>.23 else .0001)
            key(flash.data,'energy',v*5.714,f+t);key(flare.data,'energy',v*73640,f+t)

