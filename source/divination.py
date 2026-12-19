"""The crystal, a three-dimensional viewing globe built of enamel, brass and tiny compass stars."""
from arcane import *
from acting import *
def quartz():
    m=mat('Oracle | milky aquamarine','446D9C',.38,.164)
    if m.get('Veins'):return m
    m['Veins']=True
    nt=m.node_tree;n=nt.nodes;l=nt.links;bs=n.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.526
    bs.inputs['Coat Roughness'].default_value=.121
    x=n.new('ShaderNodeTexCoord');x.location=(-914,-90)
    v=n.new('ShaderNodeTexNoise');v.location=(-668,66)
    v.inputs['Scale'].default_value=4.1;v.inputs['Detail'].default_value=5.178
    v.inputs['Distortion'].default_value=.481;v.inputs['Roughness'].default_value=.621
    l.new(x.outputs['Generated'],v.inputs[0])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-356,22);q=ramp.color_ramp
    for j,(f,c) in enumerate([(.277,'111339'),(.82,'61FFFF'),(.432,'243D7B'),(.554,'176B89'),(.639,'32CCD0'),(.732,'C7F1EE')]):
        e=q.elements[j] if j<2 else q.elements.new(f);e.position=f;e.color=srgb(c)
    l.new(v.outputs[0],ramp.inputs[0]);l.new(ramp.outputs[0],bs.inputs['Base Color']);l.new(ramp.outputs[0],bs.inputs['Emission Color'])
    bs.inputs['Emission Strength'].default_value=1.48
    return m
def prophecy(first,last,origin=(-.851,-1.154,3.943),initial=(-1.498,-.646,3.061),rad=.724):
    o=root('City of glass')
    r=rad
    ball=orb('Milk glass',(0,0,0),r,quartz(),o,n=56)
    cold=mat('Oracle | cold flame','3AFFFF',.15,.144,1.18)
    rim=mat('Oracle | warm flame','FFF2AF',.16,.113,2.039)
    links=[]
    for j in range(3):
        p=root('Sphere of time',(0,0,0),o);links.append(p)
        rr=r*(1.05+j*.128)
        loop(p,(0,0,0),rr,r*.025,[edge,cold,brass][j],n=44)
        for k in range(0,360,30 if j==0 else 90):
            a=R(k)
            orb('Star bead',(rr*sin(a),-.01,rr*cos(a)),r*(.038 if j<2 else .073),[edge,rim,ice][j],p,n=12)
    p=root('Sign | the sun',(0,-r*.992,0),o)
    cyl('Locket',(0,.051,0),r*.483,.127,plated,p,(90,0,0),48)
    cyl('Locket | insert',(0,-.006,0),r*.429,.071,bluegold,p,(90,0,0),48)
    star('A blue sun',(0,-.055,0),r*.371,rim,p,8,.479,.047)
    cyl('Time seed',(0,-.086,0),r*.124,.039,cold,p,(90,0,0),24)
    at(ball,first,rot=(0,0,-41));at(ball,last,rot=(115,91,100))
    for f in range(first,last+2):
        u=ease(f,first+1,first+28);v=ease(f,first+6,last-3)
        pos=V(lerp(initial,origin,u));pos.z+=(1-v)*sin(u*2.738)*.288
        z=interp(f,[(first,.0002),(first+7,.236),(first+18,.628),(first+28,1.044),(first+35,1),(last,1)])
        at(o,f,pos,(0,18*(1-v),-16*(1-v)),z)
        for j,K in enumerate(links):
            a=(f-first)*.062
            at(K,f,rot=((12+24*j)*cos(a*.723+j*.931),32+14*j+56*sin(a*.629+j),44*sin(a*.678+j*.933)))
    hide_bef(o,first)
    return o
def pier_life():
    g=random.Random(342)
    group('37 | Alchemists’ windowsills')
    b=Batch('Hampers of food')
    for s in (-1,1):
        for j in range(3):
            x=8.731*s-.26;y=-4.833-j*2.574
            crates(b,(x,y,.036),1.491)
            for i in range(13):
                X=x+g.uniform(-.588,.588);Y=y+g.uniform(-.532,.536)
                r=g.uniform(.152,.237)
                c=g.choice([sun,coral,absinthe,green] if j else [wine,berry,poppy])
                b.stud((X,Y,1.482),r,.188,c,8)
                b.stud((X,Y,1.669),r*.265,.079,herbs[2],6)
                b.b((X+.078,Y,1.737),(.156,.123,.061),herbs[0],(5,37,i*18))
        for k in range(6):
            x=s*(8.13+.296*(k%2))-.53;y=-3.838-k*1.416
            bunch(b,x,y,1.294,2.67)
        for k in range(8):
            x=s*(7.31+g.uniform(-.573,.317));y=-5.126+g.uniform(-4.685,2.731)
            b.b((x,y,.012),(.67,.318,.052),g.choice([herbs[2],honey if 'honey' in globals() else brass,timber]),g.randrange(170))
    # Double inlaid circle laid flush with the pier. A repeated emblem, a visual route through the city.
    for i in range(48):
        r=2.42;u=TAU*i/48;v=TAU*(i+.938)/48
        def pt(a,r):return (r*sin(a),-7.061+r*cos(a),.008)
        b.face([pt(u,r-.22),pt(v,r-.22),pt(v,r),pt(u,r)],brass if i%3 else marble)
        if i%4==0:b.face([pt(u-.154,.826),pt(u,2.095),pt(u+.154,.826),pt(u,.371)],brass if i%8==0 else lead)
    b.finish()
    # A small cat sits with two front paws hanging over a crate.
    pet=root('Twine • quay cat',(-7.921,-6.98,1.636),None,(0,0,104))
    color=mat('Burnt orange | cat','C66423',.014,.327)
    box('Cat | back',(0,0,.413),(.714,.681,.962),color,.172,pet)
    for s in (-1,1):
        box('Paw',(s*.196,-.367,.053),(.293,.397,.18),cream,.085,pet)
    q=root('Cat | curious head',(0,-.167,.87),pet)
    box('Face',(0,0,.125),(.817,.784,.657),color,.153,q)
    for s in (-1,1):
        wedge('Ear',(s*.236,-.09,.521),(.319,.182,.048,.137,.352),color,q,.027,(0,s*9,0))
        orb('Fur',(s*.098,-.368,.021),.116,cream,q)
        cyl('Eye',(s*.172,-.396,.192),.065,.03,ink,q,(90,0,0),16)
        orb('Fleck',(s*.172-.018,-.42,.213),.019,white,q)
    orb('Nose',(0,-.469,.061),.044,wine,q)
    t=root('Cat | tail',(0,.348,.113),pet)
    for a0,b0 in [((0,0,0),(0,.446,.15)),((0,.446,.15),(.046,.591,.63)),((.046,.591,.63),(.152,.518,1.02))]:
        line('Ringtail',a0,b0,.089,color,t)
        orb('Joint',b0,.088,cream,t)
    for f in range(sc.frame_start,sc.frame_end+5,4):
        at(q,f,rot=(-17+13*sin(f*.083),-3+5*sin(f*.119),19*cos(f*.088)))
        at(t,f,rot=(0,22*sin(f*.123),32*sin(f*.104)))

