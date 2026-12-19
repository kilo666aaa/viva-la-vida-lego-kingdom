"""A miniature orrery chapel. The gate itself is a freestanding arch at the far end."""
from gate_forge import *
import re
def world(s):
    for ob in s.objects:
        if ob.type=='LIGHT':ob.hide_render=True
    tree=s.world.node_tree;tree.nodes.clear()
    out=tree.nodes.new('ShaderNodeOutputWorld');bg=tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.047,.081,.172,1)
    tree.links.new(bg.outputs[0],out.inputs[0])
    for f,k in [(1,.043),(26,.095),(62,.147),(178,.197),(203,.219),(415,.223),(445,.61),(477,.76)]:
        bg.inputs[1].default_value=k;bg.inputs[1].keyframe_insert('default_value',frame=f)
    s.render.film_transparent=True
    s.render.use_compositing=False;s.render.use_sequencer=False
    s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=22
    s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.315
    s.render.use_overwrite=False;s.render.use_placeholder=False
    s.cycles.device='CPU';s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.cycles.samples=26;s.cycles.adaptive_threshold=.056
    s.cycles.sample_clamp_direct=66
    s.cycles.sample_clamp_indirect=4.17
    s.cycles.max_bounces=4;s.cycles.glossy_bounces=2
def animate_energy(o,pts):
    for f,e in pts:key(o.data,'energy',e,f)
    return o
def lamp(name,loc,colour,power,soft,parent=None):
    t=bpy.data.lights.new(name,'POINT');t.color=st.srgb(colour)[:3];t.shadow_soft_size=soft
    q=obj(name,t,loc,parent=parent)
    if isinstance(power,list):animate_energy(q,power)
    else:t.energy=power
    return q
def lighting(q,s):
    group('11 | Theatrical light')
    def silk(name,loc,aim,col,width,values):return animate_energy(light(name,loc,aim,1,col,width),values)
    silk('Moon through the cloister',(-5.2,5.69,7.2),(-1.48,0,3.419),'B7DFFF',3.6,
        [(1,913),(15,1137),(37,774),(80,826),(172,936),(223,423),(261,575),(314,694),(349,222),(389,2)])
    silk('Large amber key',(-5.74,-6.163,6.668),(-1.48,0,3.47),'FFE2BC',4.13,
        [(1,2),(8,8),(16,39),(24,251),(32,617),(42,933),(68,887),(103,763),(173,633),(199,314),(247,264),(261,846),(313,805),(343,512),(401,76)])
    silk('Thin gold on the silhouette',(2.65,1.76,8.31),(-1.5,0,3.551),'FFC162',2.58,
        [(1,346),(19,611),(37,883),(73,809),(144,848),(205,857),(247,627),(340,921),(398,92)])
    silk('Folded book of light',(.64,-5.16,2.61),(-1.44,.038,3.1),'B5DBFF',3.28,
        [(1,2),(12,4),(26,73),(36,169),(67,177),(77,63),(133,127),(205,211),(330,134),(373,298),(389,4)])
    if q:
        lamp('Pool from the wand',(0,0,.017),'FFA83D',[(1,1.5),(35,3.5),(65,7),(78,58),(85,23),(110,7),(152,15),(163,61),(173,26),(203,4),(316,3),(330,4),(338,56),(343,0)],.41,q.source)
    if s.frame_end>=188:
        silk('Moonlit aisle',(7.2,6.12,9.83),(8,0,2.2),'B9D8FF',5.73,
           [(185,129),(211,424),(262,483),(335,694),(371,1921),(416,1318),(448,258)])
        silk('Returning off the arch',(12.9,-5.31,8.32),(17.2,.86,5.72),'FFE3BE',5.16,
           [(180,3),(199,41),(224,1427),(241,2078),(316,1814),(339,1728),(411,2331),(439,3172),(464,887)])
        silk('Left edge of the arch',(14.62,6.542,10.31),(16.72,.822,5.52),'90D6FF',4.05,
           [(188,6),(205,186),(234,2176),(320,1893),(401,2617),(440,2414),(472,715)])
        silk('The moon catches the armour',(5.39,-5.27,5.96),(6.32,.02,3.31),'FFE6BC',4.21,[(191,6),(268,212),(336,451),(360,944),(390,1039),(430,1187),(457,613)])
        silk('The stall at the river',(12.47,-5.123,4.71),(13.51,1.11,3.13),'CEE3FF',3.91,[(190,8),(302,124),(356,551),(381,739),(403,732),(431,506),(462,320)])
        lamp('Light escapes between the stones',(15.74,.847,2.779),'FFBC53',[(193,0),(219,29),(245,21),(313,19),(327,1),(392,8),(409,7),(411,316),(416,107),(426,244),(438,871),(452,1419),(459,1277),(468,0)],.82)
        lamp('Sunlight beyond the river',(18.99,.86,6.21),'FFF1CE',[(192,0),(312,3),(321,41),(340,0),(412,3),(423,313),(435,761),(449,3140),(458,2713),(475,0)],1.77)
def nave(s):
    group('10 | Black marble • a dry floor with reflections')
    basalt=mat('Floor | basalt glaze','0C1B29',.354,.278)
    slate=mat('Floor | indigo glaze','12263A',.392,.31)
    moat=mat('Floor | river shade','09111E',.173,.327)
    rim=mat('Floor | aged bronze','93562A',.74,.239)
    p=root('Horologium | mobile stage',(-1.48,.14,-.005))
    cyl('Inlaid dais',(0,0,-.179),4.575,.352,basalt,p,n=128,b=.07)
    for r,w,metal in [(4.4,.114,rim),(4.217,.054,m('sun')),(3.881,.022,rim),(3.656,.026,m('gold')),(3.457,.059,rim),(2.775,.027,rim),(1.637,.042,rim),(1.54,.013,m('sun'))]:
        ring('Bookmatched circle',(0,0,-.002),r,w,.015,metal,p,n=128,bv=.004)
    for j in range(48):
        a=j*TAU/48.;r=3.823
        box('Inlaid stroke',(r*sin(a),-r*cos(a),-.005),(.066 if j%4 else .081,.198 if j%4 else .487,.023),rim if j%4 else m('edge'),.007,p,(0,0,j*7.5))
        if j%4==0:
            stud('Pin of the dial',(4.117*sin(a),-4.117*cos(a),.012),.069,.047,m('gold'),p,n=24)
            star('Charted course',(3.049*sin(a),-3.049*cos(a),-.013),.153,m('sun'),p,4,.313,.034,(90,0,0))
    if s.frame_end>=188:
        box('Shadow below the floor',(-1.08,1.5,-.566),(36.73,29,.765),moat,.081)
        for x in range(-9,9):
            for k in range(-6,8):
                y=1+2*k
                c=basalt if (k+x)%3 else slate
                box('Field tile',(x*1.95+.24,y,-.13),(1.948,1.998,.224),c,.027,seg=3)
        for k in range(-6,8):
            box('Threshold tile',(17.023,1+2*k,-.13),(.414,1.998,.224),basalt,.012,seg=2)
        for i in [-1,1]:
            y=.75+i*2.611
            box('Guide line',(9.642,y,-.012),(14.774,.1,.021),rim,.007)
            box('Second line',(9.642,y+i*.171,-.012),(14.774,.025,.019),m('sun'),.004)
            for k in range(14):
                x=3.493+k*.969
                stud('Border • pearl',(x,y+i*.377,-.009),.088,.084,rim,n=24)
                if k%2:star('Constellation',(x,y-i*.421,-.01),.201,m('gold'),None,4,.35,.018,(90,0,0))
    group('12 | Arches in blue shadow')
    num=8
    dims=[(-18.186+j*4.386,14.379) for j in range(num)]
    dims+=[(16.66,10.52),(20.1,10.64),(9.75,-10.98),(14.21,-10.98),(18.71,-11.44)]
    basalt2=mat('Pillars | ink stone','0D1D2A',.142,.474)
    sconce=flashmat('Votive lamps','FF9F3B',[(1,.00001),(56,.007),(75,.115),(87,1.22),(189,2.653),(415,1.331),(477,.219)])
    for j,(x,y) in enumerate(dims):
        q=root('Pillar of the sky',(x,y,0))
        cyl('Pillar',(0,0,6.86),.531,14,basalt2,q,n=12)
        for i in range(8):
            a=i*TAU/8
            cyl('Reed',(.526*sin(a),.526*cos(a),6.657),.124,13.38,moat,q,n=12)
        for z,h,r in [(.36,.72,1.08),(.861,.27,.813),(1.124,.1,.775),(5.446,.322,.771),(5.733,.068,.806),(12.3,.931,.933)]:
            cyl('Chapiter',(0,0,z),r,h,rim if h<.3 else basalt2,q,n=16)
        for h in (3.22,3.73,4.24):
            cyl('Brass votive',(0,-.683,h),.111,.156,rim,q)
            orb('Fire in the dark',(0,-.69,h+.116),.078,sconce,q,(.97,.97,1.476),n=14)
    for j in range(num-1):
        x=dims[j][0]+2.193;y=14.524
        p=root('Clerestory',(x,y,0))
        for side in [-1,1]:
            for i in range(6):
                a,b=i/6*pi*.484,(i+1)/6*pi*.484
                line('Rib of the vault',(side*(2.18-2.3*(1-cos(a))),0,5.53+4.215*sin(a)),(side*(2.18-2.3*(1-cos(b))),0,5.53+4.215*sin(b)),.184,basalt2,p)
        stone=mat('Window | edge','112338',.127,.397)
        pane=mat('Midnight | silvered glass','0A2035',.147,.51,.066)
        brass=mat('Aged copper | tracery','472E21',.324,.439)
        box('Aisle | low wall',(0,.12,.73),(4.317,.494,1.599),stone,.035,p)
        box('Sill',(0,-.036,1.61),(4.376,.621,.142),brass,.021,p)
        for k in range(-1,2):
            x=k*1.058
            r=.477;h=5.17-.874*abs(k)
            pts=[(-r,-h+.062),(r,-h+.062)]
            for t in range(13):
                a=pi*t/12
                pts.append((r*cos(a),r*2.56*sin(a)))
            prism('Window | high lancet',(x,.163,1.613+h),pts,.063,pane,p,.009)
            for u,v in zip(pts,pts[1:]):
                line('Tracery',(x+u[0],.058,1.613+h+u[1]),(x+v[0],.058,1.613+h+v[1]),.043,stone,p,9)
            cyl('Brass mullion',(x,.097,1.63+.5*(h+1.093)),.021,h+1.093,brass,p,n=8)
            for j in range(3):
                box('Leaded seam',(x,.087,2.319+1.255*j),(.993,.066,.047),stone,.013,p)
            star('A single blue star',(x,.019,h+1.641),.282,brass,p,4,.36,.071)
        ring('Trefoil • quicksilver',(0,.041,8.566),.459,.059,.103,stone,p,True,32,bv=.013)
        star('Lancet | gilt blossom',(0,.032,8.566),.373,brass,p,8,.433,.065)
def blossom(parent):
    # The unchanged, compound white outline in the OpenAI vector kit, with its aspect ratio intact.
    src=ROOT/'work'/'gate'/'blossom_1.svg'
    d=src.read_text('utf8').split('path d="')[1].split('"')[0]
    words=re.findall(r'[A-Za-z]|-?(?:\d*\.\d+|\d+)',d)
    k=0;pos=0j;paths=[]
    def num():
        nonlocal k
        v=float(words[k]);k+=1;return v
    while k<len(words):
        if words[k].isalpha():op=words[k];k+=1
        if op=='M':pos=complex(num(),num());paths.append([pos]);op='L'
        elif op=='C':
            b=complex(num(),num());c=complex(num(),num());tgt=complex(num(),num())
            for i in range(1,19):
                u=i/18;w=1-u;paths[-1].append(w**3*pos+3*w*w*u*b+3*w*u*u*c+u**3*tgt)
            pos=tgt
        elif op in ('L','V','H'):
            if op=='L':pos=complex(num(),num())
            elif op=='H':pos=complex(num(),pos.imag)
            else:pos=complex(pos.real,num())
            paths[-1].append(pos)
        elif op!='Z':raise ValueError(op)
    pts=[z for poly in paths for z in poly]
    x0,x1=min(v.real for v in pts),max(v.real for v in pts)
    y0,y1=min(v.imag for v in pts),max(v.imag for v in pts)
    center=complex((x0+x1)*.5,(y0+y1)*.5)
    curve=bpy.data.curves.new('Blossom | pure white outline','CURVE');curve.dimensions='2D';curve.fill_mode='BOTH'
    for poly in paths:
        if abs(poly[-1]-poly[0])<1e-3:poly.pop()
        c=curve.splines.new('POLY');c.points.add(len(poly)-1);c.use_cyclic_u=True
        for p,z in zip(c.points,poly):
            v=(z-center)*(2.069/(y1-y0));p.co=(v.real,-v.imag,0,1)
    white=bpy.data.materials.new('Mark | paper white');white.use_nodes=True;white.diffuse_color=(1,1,1,1)
    t=white.node_tree;t.nodes.clear();out=t.nodes.new('ShaderNodeOutputMaterial')
    emi=t.nodes.new('ShaderNodeEmission');emi.inputs[0].default_value=(1,1,1,1);emi.inputs[1].default_value=4.17
    t.links.new(emi.outputs['Emission'],out.inputs['Surface']);curve.materials.append(white)
    a=obj('OpenAI | Blossom',curve,(0,0,0),None,parent,(90,0,0))
    return a
def sigil(s):
    group('05 | A word in midair')
    keyhole=root('The traveller')
    blossom(keyhole)
    q=root('The suspended inscription',(0,0,1.588),keyhole)
    ins=phrase('GPT 6.3',(0,0,0),.552,mat('Raised ivory lettering','FFF2C1',.41,.18,1.69),q,1.151,'GARABD.TTF',.034,.004)
    for f in range(63,206,2):
        at(q,f,loc=(0,0,1.568+.036*cos((f-82)*pi/27.)))
    # The hand throws the whole constellation. It rotates towards the catch on the gate.
    trajectory=[
        (69,(.184,-.84,3.663,.00001,-2)),(75,(1.354,-1.041,3.371,.00001,-1.3)),
        (80,(2.107,-.891,3.36,.157,-.85)),(86,(2.476,-.687,3.556,.826,-.3)),
        (94,(2.578,-.466,3.693,1.036,0)),(100,(2.575,-.456,3.619,1.,0)),
        (117,(2.54,-.47,3.529,1.,-1)),(143,(2.446,-.397,3.614,1.,-1.6)),
        (153,(2.289,-.57,3.511,.938,-3.6)),(160,(2.116,-.678,3.263,.838,-6.9)),
        (168,(2.685,-.794,3.649,.917,-14.8)),(176,(4.591,-.777,4.057,.878,-22.4)),
        (188,(8.433,-.372,4.497,.831,-36.7)),(194,(10.697,.025,4.991,.878,-49.3)),
        (202,(14.289,.489,5.791,.778,-67.6)),(209,(16.137,.75,5.862,.341,-75.8)),
        (213,(16.287,.75,5.862,.00001,-80.))]
    for f in range(68,215):
        x,y,z,w,r=interp(f,trajectory)
        # -Y is the original front. A quarter turn clockwise faces the camera near -X.
        at(keyhole,f,(x,y,z),(0,0,r),w)
    for f,w in [(78,.00001),(81,.00001),(90,1.07),(95,1),(205,1),(209,.00001)]:at(q,f,size=w)
    lamp('Cold reflection below the mark',(.218,.169,.068),'7BEFFF',
        [(1,0),(74,0),(84,31),(94,93),(130,78),(165,33),(189,114),(208,266),(215,0)],.78,keyhole)
    # Three chased rails hold the magic outside the clear space of the mark.
    for j in range(19):
        angle=TAU*j/19
        p=root('Orbit | scatter',(0,.066,0),keyhole)
        for f in range(72,214,5):
            a=angle+.0217*(f-80)*(1 if j%2 else -1);radius=1.263+.063*cos(f*.121+j*15.)
            at(p,f,(radius*sin(a),.131+.108*cos(2*a),radius*cos(a)),(0,0,0),.107 if cos(a)>.88 else .913)
        if j%6==0:star('Point of starlight',(0,0,0),.063,m('star'),p,4,.227,.021)
        else:orb('Sky dust',(0,0,0),.011+.008*(j%3),m('drop' if j%3 else 'sun'),p,n=9)
    return keyhole
def camkeys(name,rows):
    a,b=rows[0][0],rows[-1][0]
    poses=[]
    for f in range(a,b+1):
        loc,target,lens,roll,focus,ap=interp(f,rows)
        if name.startswith('I |'):
            u=ease(f,6,46);v=ease(f,35,73)
            target=tuple(V(target)+V((.0,0.,.124*u+.058*v)))
            lens*=.972-.065*u-.029*v
        if name.startswith('II |'):
            u=ease(f,189,221)
            target=tuple(V(target)+V((-.214*u,-.52*u,.231*u)))
            lens*=.878-.041*u
        if name.startswith('IIb |'):
            target=tuple(V(target)+V((.0,0.,.147)))
            lens*=.861
        if name.startswith('III |'):
            arc=ease(f,376,405)*(1-ease(f,414,447))
            high=ease(f,389,407)*(1-ease(f,414,425))
            openup=ease(f,327,355)*(1.-ease(f,395,425))
            easeout=1.-ease(f,413,444)
            loc=tuple(V(loc)+V((3.16*arc,-2.962*arc,.61*arc)))
            target=tuple(V(target)+V((-.755*arc,-.114*arc,.149*easeout+.191*openup+.79*high)))
            lens*=1.-.139*easeout-.066*openup-.052*high
            focus+=1.417*arc
            # Close the last few centimetres across the back of the helmet before the cut.
            occl=ease(f,447.35,455.45)
            loc=tuple(V(loc)+V((.558*occl,.801*occl,-.018*occl)))
            target=tuple(V(target)+V((-.449*occl,.529*occl,.058*occl)))
            focus=focus*(1.-occl)+.932*occl
        poses.append((f,loc,target,lens,roll,focus,ap))
    return st.cam(name,poses)
def entrance(s):
    group('90 | Dolly • sightline • catch')
    camkeys('I | A step out of the dark',[
     (1,((-3.42,-16.803,2.573),(-1.57,1.77,2.923),45.213,-.463,17.83,2.27)),
     (13,((-3.083,-16.446,2.73),(-1.556,1.082,2.947),45.847,-.293,17.02,2.31)),
     (28,((-2.563,-16.007,2.854),(-1.48,.084,2.94),46.921,-.081,15.523,2.024)),
     (38,((-2.213,-15.542,2.969),(-1.461,-.031,3.017),48.237,.067,14.793,1.951)),
     (54,((-1.531,-14.247,3.109),(-1.312,-.072,3.236),51.369,.319,13.393,1.847)),
     (65,((-.826,-13.721,3.124),(-.889,-.136,3.327),51.748,.137,12.773,1.956)),
     (78,((.167,-13.721,3.17),(-.022,-.211,3.326),50.654,-.143,12.508,2.913)),
     (94,((.833,-13.906,3.197),(.377,-.257,3.394),49.417,-.286,13.085,3.154)),
     (119,((.681,-13.621,3.348),(.387,-.144,3.405),49.806,-.154,13.019,3.097)),
     (141,((.052,-13.24,3.277),(.307,-.147,3.385),49.154,.083,12.538,2.912)),
     (155,((-.613,-12.618,3.24),(.211,-.181,3.367),48.023,.32,12.007,2.88)),
     (168,((-1.675,-11.83,3.123),(.583,-.205,3.503),43.057,.913,11.123,2.606)),
     (178,((-3.487,-10.363,3.086),(1.911,-.103,3.589),38.231,1.05,12.262,2.557)),
     (188,((-5.815,-8.14,3.091),(4.883,.193,3.84),33.061,.62,15.359,2.647))])

