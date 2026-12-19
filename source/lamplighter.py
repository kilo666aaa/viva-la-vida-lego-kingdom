"""An invitation at the edge of the picture. The mapmaker walks from the wings.
Front and vista use conjugate cameras. The turn, point and focus transfer share a clock.
"""
from pathlib import Path
import bpy,sys,os,json,math,time,random
from math import sin,cos,radians as rad,pi,atan2,sqrt,exp
from mathutils import Vector as V, Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from book import ROOT
from uhd_book import INFO,QC
from uhd_camera import prepare,png_is_4k
from studio import obj,mat,box,group,cyl,orb,lathe,star,light,key,root,prism,line,at,stud,brick,cam,ease,TAU
from clockworks import ring
from prologue_timing import LEAD
OUT=INFO/'片头片尾三维'
WORK=ROOT/'work'/'premiere'
NAMES={'portico':'00b2-从港口到宫门-同一座庭院.blend','pace':'00a2-引路人-慢入场.blend','host':'00a-引路人-嘿看这儿.blend','vista':'00b-引路人-全城灯火.blend','ensemble':'00c-全城挥手.blend','quay':'00d-码头应答.blend','hosttail':'00e-请看完呗.blend'}
LIMIT={'portico':(5708,5761,23),'pace':(1,83+LEAD,26),'host':(1,83,26),'vista':(5612,5761,23),'ensemble':(1,143,22),'quay':(1,64,20),'hosttail':(1,84,24)}
def materialise(a,m):
    if a.type=='MESH':
        a.material_slots[0].link='OBJECT';a.material_slots[0].material=m
def outfit(a):
    # Custom coat, crested cuffs, marking pencil, clockmaker's loup, brass pins and enamel director's card.
    jacket=mat('Presenter | kingfisher blue','087281',.069,.298)
    tangerine=mat('Presenter | persimmon scarf','EF4E21',.027,.327)
    chest=mat('Presenter | midnight quiff','271722',.031,.325)
    chest2=mat('Presenter | copper curls','572B23',.054,.318)
    slate=mat('Presenter | slate trousers','102339',.083,.325)
    rim=mat('Presenter | gilt','FFA936',.62,.269)
    shine=mat('Presenter | engraved detail','FFE8AF',.46,.25)
    leather=mat('Presenter | dark oxblood','4D181F',.085,.34)
    for o in list(a.base.children_recursive):
        if o.name.startswith(('Face |','Grip','Snap hand')):materialise(o,st.sun)
        if o.name.startswith(('Jacket |','Socket','Sleeve','Joint','Cuff')):materialise(o,jacket)
        if o.name.startswith(('Hair','Curl','Brow','Quiff','Molded')):materialise(o,chest if 'ridge' not in o.name and o.name not in ['Quiff.001','Quiff.002','Curl.004'] else chest2)
        if o.name.startswith(('Hip.','Leg','Thigh','Gaiter','Lapel')):materialise(o,slate)
        if o.name.startswith(('Wool','Scarf','Knot')):materialise(o,tangerine)
        if o.name.startswith(('Piping','Buckle.','Turned hem')):materialise(o,rim)
        if o.name.startswith('Badge'):o.hide_render=True;o.hide_set(True)
        if o.name.startswith('Brow'):o.scale.x=.91
    for s in (-1,1):
        h=a.head
        cheek=root('Amber printing | cheek',(.928*sin(rad(s*33)),-.928*cos(rad(s*33)),-.154),h,(0,0,s*33))
        for x,z,d in [(-.041,.021,.018),(.043,.037,.022),(.005,-.048,.014)]:
            cyl('Freckle',(x*s,-.002,z),d,.011,mat('Honey freckles','C96913',0,.388),cheek,(90,0,0),20,.003)
        eye=a.eyes[s]
        cyl('Reflected starlight',(.031,-.022,-.044),.014,.006,st.cream,eye,(90,0,0),20,.001)
        t=a.legs[s]
        box('Boot rim',(0,-.508,-.779),(.704,.189,.082),st.leather,.023,t)
        box('Shoe tongue',(0,-.463,-.659),(.288,.064,.194),leather,.014,t,(-10,0,0))
        for z in [-.638,-.708]:box('Boot seam',(0,-.519,z),(.279,.025,.02),st.bronze,.007,t)
        q=a.fore[s]
        cyl('Double cuff',(0,-.078,-.284),.304,.038,slate,q,(-14,0,0),36,.009)
        cyl('Double cuff',(0,-.046,-.176),.306,.024,st.bright,q,(-14,0,0),36,.008)
        stud('Cuff stud',(.310*s,-.094,-.382),.051,.03,shine,q,(0,90,0),24)
    # The film badge is 3-D down to the sprocket holes.
    t=a.torso
    q=root('Film badge',(.421,-.572,.815),t)
    box('Frame',(0,0,0),(.436,.068,.324),rim,.021,q)
    box('Projection field',(0,-.034,0),(.398,.023,.26),slate,.01,q)
    prism('Play emblem',(.014,-.061,.002),[(-.064,-.075),(.063,.003),(-.064,.082)],.022,st.cream,q,.008)
    for x in (-.154,.154):
        for z in [-.088,0,.088]:box('Perforation',(x,-.05,z),(.033,.027,.046),shine,.006,q)
    for x in [-.50,.506]:
        box('Belt loop',(x,-.53,.178),(.093,.085,.241),st.bronze,.026,t)
        for z in [.111,.241]:stud('Stitch',(x,-.583,z),.015,.015,shine,t,(90,0,0),12)
    for i in range(5):
        box('Coat | top stitching',(-.093,-.516,.442+.122*i),(.017,.031,.054),shine,.007,t)
    # A short golden pencil above one ear.
    p=root('Pencil behind ear',(.988,-.01,.192),a.head,(-52,7,10))
    cyl('Hex pencil',(0,0,0),.068,.774,st.bright,p,n=6,b=.008)
    cyl('Ferrule',(0,0,.362),.076,.127,st.bronze,p,n=24)
    cyl('Rubber',(0,0,.458),.07,.09,tangerine,p,n=24)
    lathe('Cedar',(0,0,-.381),[(.015,-.124),(.074,.007)],st.pearl,p,12)
    lathe('Point',(0,0,-.488),[(.004,-.042),(.021,.009)],st.ink,p,12)
    # A flash of bronze at the back is recognisable during the turn.
    for x in (-1,1):
        box('Harness',(x*.409,.482,.887),(.156,.062,1.178),leather,.021,t,(0,x*23,0))
        stud('Jacket stud',(x*.29,.539,.604),.057,.038,rim,t,(90,0,0))
    box('Satchel',(.007,.598,.617),(1.073,.31,.815),leather,.081,t)
    box('Satchel flap',(.007,.767,.765),(1.077,.095,.446),st.leather,.047,t)
    box('Satchel clasp',(.007,.813,.579),(.181,.078,.266),rim,.029,t)
    for s in (-1,1):stud('Pin',(.398*s,.82,.803),.037,.015,rim,t,(90,0,0))
def voiceprint(a,start,end,beat):
    # Printed shapes hug the curved head under a macro lens. Continuous jaw/teeth poses, no floating mouth cards.
    from acting import interp
    for p in a.mouths.values():
        for obj0 in p.children_recursive:obj0.hide_render=True;obj0.hide_set(True)
    keys=[(k[0],tuple(k[1:])) for k in beat]
    N=32;curves=[]
    for which,m in enumerate([st.black,st.white,mat('Speech | tongue','D85438',.007,.353)]):
        def vtx(q):
            w,g,arc,bias,teeth=q;out=[]
            for j in range(N+1):
                u=j/N*2-1;wave=1-u*u
                x=u*w
                if which==1:x*=.784
                if which==2:x*=.656
                t=x/w;d=max(0,1-t*t)
                centre=-.276+arc*(t*t-.44)+bias*t-.19*g*d
                top=centre+(.014+.34*g*d)*max(.04,d**.3)
                bot=centre-(.021+.66*g*d)*max(.04,d**.3)
                if which==1:
                    gap=max(.0002,min(.043,g*.34)*teeth)*max(.006,wave**.4)
                    top-=.013;bot=top-gap
                if which==2:
                    gap=max(.00012,(g-.074)*.58)*max(.004,wave**.58)
                    bot+=.012;top=bot+gap
                for z in (bot,top):out.append((x,-sqrt((.929+.0018*which)**2-x*x),z))
            return out
        me=bpy.data.meshes.new('Curved ink')
        me.from_pydata(vtx(keys[0][1]),[],[(j*2,j*2+2,j*2+3,j*2+1) for j in range(N)])
        me.materials.append(m)
        ob=obj(['Printed smile','Ivory smile','Spoken vowel'][which],me,(0,0,0),parent=a.head)
        ob.shape_key_add(name='Basis')
        for n,(k,values) in enumerate(keys):
            shape=ob.shape_key_add(name=f'Viseme • {k:03d}',from_mix=False)
            for pt,p in zip(shape.data,vtx(values)):pt.co=p
            if n>0:shape.value=0;shape.keyframe_insert('value',frame=keys[n-1][0])
            shape.value=1;shape.keyframe_insert('value',frame=k)
            if n+1<len(keys):shape.value=0;shape.keyframe_insert('value',frame=keys[n+1][0])
    return a
def track(o,channel,values):
    for t,k in values:key(o,channel,k,t)
def theatre(s,a,lead=0):
    group('09 | Darkroom • lacquer and brass')
    for ob in s.objects:
        if ob.type=='LIGHT':ob.hide_render=True
    env=s.world.node_tree;env.nodes.clear();out=env.nodes.new('ShaderNodeOutputWorld');bg=env.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.042,.058,.122,1);bg.inputs[1].default_value=.148
    env.links.new(bg.outputs[0],out.inputs[0])
    # The softly lit island ends behind the performer, so the city can be seen beneath his arm.
    varnish=mat('Studio | black lacquer','0A1926',.418,.276)
    border=mat('Studio | midnight rim','162734',.427,.403)
    gold=mat('Studio | warm patina','985828',.729,.285)
    starlit=mat('Studio | the first spark','FFC055',.54,.22,.136)
    r=root('The compass stage')
    cyl('Blue hour',(0,0,-.109),4.202,.211,varnish,r,n=192,b=.039)
    ring('Incised inner ring',(0,0,.001),2.56,.021,.011,gold,r,n=180,bv=.002)
    ring('Incised inner ring',(0,0,.001),2.632,.011,.011,gold,r,n=180,bv=.002)
    ring('Outer ring',(0,0,-.013),4.211,.097,.081,gold,r,n=180,bv=.014)
    ring('Rostrum',(0,0,-.153),4.425,.202,.229,border,r,n=180,bv=.024)
    for i in range(72):
        u=i*TAU/72;p=root('A division',(.0,.0,.0),r,(0,0,5*i))
        box('A stroke of midnight',(0,2.87,.001),(.047 if not i%6 else .024,.353 if not i%6 else .136,.013),gold,.005,p)
        if not i%6:
            star('North',(0,3.484,.011),.226,starlit,p,4,.38,.016,(90,0,0))
            for j in [-1,1]:stud('Winding pin',(j*.445,3.479,.046),.083,.095,gold,p,n=32)
    for idx,(name,loc,focus,co,dia,cues) in enumerate([
        ('West silk',(-4.27,-3.43,7.7),(0,0,2.4),'FFEAC8',3.841,[(1,7),(5,14),(12,371),(17,674),(26,724),(38,507),(62,396),(83,221)]),
        ('Audience',(3.6,-5.72,3.95),(0,.2,2.47),'D7E8FF',4.671,[(1,11),(8,32),(18,258),(32,235),(51,106)]),
        ('Backlight',(-1.28,4.74,6.497),(0,1.06,3.201),'FFA747',3.578,[(1,2153),(13,1876),(31,1842),(45,981),(73,449)]),
        ('The seam',(4.151,3.241,4.018),(0,.8,2.65),'81CDFF',2.59,[(1,626),(13,414),(32,579),(43,841),(57,2142),(83,1482)]),
        ('A skylight opens',(5.818,-.242,7.63),(.5,.2,2.561),'FFE0A0',4.325,[(1,2),(35,17),(44,624),(53,2678),(64,1289),(83,774)])]):
        o=light(name,loc,focus,cues[0][1],co,dia)
        if lead:
            from downbeat import lighting
            cues=lighting(name,cues)
        track(o.data,'energy',cues)
    if lead:
        # Very low side strips. They separate the two soles from their reflections without lifting the whole face.
        kick=light('Footlights | the path in',(-3.593,-1.953,.774),(-.27,.831,.467),101,'FFC88A',1.186,'RECTANGLE',.338)
        kick.data.spread=rad(57)
        track(kick.data,'energy',[(1,8.5),(11,16.5),(18,19.2),(26,11.8),(37,6.7),(52,0)])
        kick=light('Footlights | blue edge',(2.854,.324,.53),(.25,.428,.443),69,'5B96ED',1.001,'RECTANGLE',.291)
        kick.data.spread=rad(58)
        track(kick.data,'energy',[(1,7.1),(10,14.8),(23,10.2),(36,6.2),(48,0)])
    lamp=bpy.data.lights.new('Projection | palm light','POINT');lamp.color=st.srgb('FFC260')[:3];lamp.shadow_soft_size=.326
    o=obj('Projection | palm light',lamp,(0,-.14,-.315),parent=a.hands[-1])
    track(lamp,'energy',[(k+lead,u) for k,u in [(1,0),(37,0),(42,7.55),(48,44),(54,103),(65,18),(73,0)]])
    s.render.film_transparent=True
def choreography(a,lead=0):
    from acting import interp
    # The front foot rolls through its heel. Hinge motion and root height are solved together.
    leg=[(1,(18,-22,.08,1.77,9)),(5,(-19,23,.018,1.184,8)),(9,(-5,5,-.072,.787,6)),(13,(19,-20,-.016,.384,2)),(17,(9,-10,.061,.124,-1)),(21,(-2,3,.043,-.018,-3)),(24,(0,0,.018,0,-3)),(29,(0,0,0,0,-1)),(35,(-6,3,-.073,.024,9)),(41,(-8,8,-.067,.114,31)),(48,(3,-5,-.01,.147,66)),(55,(0,0,.046,.123,87)),(67,(0,0,.079,.13,94)),(83,(0,0,.074,.133,93))]
    # Upper body, gaze, left shoulder, elbow, right shoulder, brows, wrist.
    B=[
        (1,(-6,1,5),(12,-3,4),(-39,12,-6),-13,(19,-11,-3),-4,17),
        (6,(-3,-3,-6),(12,1,9),(21,14,-1),-17,(-36,-12,2),1,16),
        (12,(-2,2,6),(11,0,7),(-31,12,-7),-16,(15,-12,-1),7,14),
        (16,(3,2,5),(5,4,4),(-24,13,-7),-24,(-33,-18,-8),16,17),
        (20,(5,1,-2),(3,5,4),(-17,14,-6),-25,(-54,-28,8),12,9),
        (25,(1,-2,-5),(4,2,8),(-8,17,-11),-14,(-36,-19,6),9,16),
        (29,(-3,-4,-3),(4,2,5),(2,16,-12),-9,(-22,-21,1),1,14),
        (33,(-5,-2,3),(-3,-5,22),(-25,21,-8),-31,(-9,-22,-7),4,18),
        (37,(-1,0,12),(-6,-6,28),(-55,28,8),-44,(-2,-15,1),10,29),
        (42,(4,3,18),(-11,-6,29),(-84,16,14),-35,(7,-17,8),12,42),
        (47,(4,6,11),(-13,-3,26),(-97,4,14),-16,(9,-22,3),9,68),
        (51,(1,4,5),(-10,3,17),(-94,0,9),-9,(-1,-17,-5),9,81),
        (56,(-1,1,4),(-8,4,9),(-91,2,3),-9,(-8,-12,-9),6,84),
        (64,(-3,-2,2),(-7,1,-2),(-96,6,-1),-8,(-13,-11,-6),8,77),
        (73,(-1,-2,-3),(-6,-2,-4),(-94,8,-4),-8,(-12,-13,-4),5,73),
        (83,(1,0,0),(-4,-1,1),(-83,7,-2),-13,(-9,-14,-1),6,76)]
    p=[(r[0],r[1:]) for r in B]
    for i in range(1,84+lead):
        f=i-lead
        if lead:
            from downbeat import action
            (l,k,x,y,yaw),(torso,head,L,el,R,br,g)=action(i,p,B,leg)
        else:
            l,k,x,y,yaw=interp(f,leg)
            torso,head,L,el,R,br,g=interp(f,p)
        def ht(ang):
            q=rad(ang);return max(0,1.059*cos(q)+(.622 if q>0 else -.446)*sin(q)-1.06)
        z=max(ht(l),ht(k))+.001
        b=1-.94*exp(-((f-29)/1.046)**2)
        if lead:b*=1.-.918*exp(-((i-20.5)/1.123)**2)
        a.pose(i,(x,y,z),yaw,torso,head,L,R,(el,-16-6*sin(f*.28)),(l,k),brow=br,blink=b,grip=(g,-16))
        q=a.brows[-1];st.key(q,'location',(.011*-1,-.014,q.location.z+.044*exp(-((f-18)/6.)**2)),i)
        for d in (-1,1):
            eye=a.eyes[d]
            st.key(eye,'location',(.042*ease(f,27,34)-.024*ease(f,46,60),-.003,.017*ease(f,32,39)),i)
    voiceprint(a,1,83+lead,[(t+lead,*vis) for t,*vis in [(1,.151,.009,.036,-.008,0),(10,.192,.008,.081,.006,0),
        (13,.197,.031,.080,.01,.1),(15,.178,.112,.059,.002,.8),(17,.195,.161,.055,.004,1),
        (20,.217,.107,.075,.008,1),(23,.224,.037,.101,.002,.38),(25,.211,.005,.111,.012,0),
        (29,.199,.014,.081,.019,0),(31,.137,.048,.056,.007,.1),(33,.173,.152,.074,.002,.64),
        (35,.209,.177,.07,.011,.91),(37,.18,.061,.073,.006,.74),(39,.129,.068,.025,-.002,.78),
        (41,.158,.123,.039,.007,.56),(44,.19,.088,.079,.011,.83),(47,.218,.019,.1,.014,.01),
        (56,.221,.01,.11,.011,0),(83,.202,.008,.087,.016,0)]])

def axes(f):
    from acting import interp
    # In the performer's local space. Distance, azimuth, camera height, aim height, lead, lens, roll, rack, aperture.
    rows=[(1,12.669,-24,1.061,2.206,.116,37.71,.34,12.904,1.21),
        (7,11.026,-19.396,1.287,2.281,.061,37.313,.074,11.244,1.277),
        (13,9.507,-13.764,1.812,2.471,-.083,36.156,-.577,9.036,1.411),
        (19,8.052,-7.229,2.443,2.764,-.161,37.322,-.642,7.143,1.396),
        (25,6.922,-1.355,2.987,3.024,-.038,39.158,-.328,6.044,1.241),
        (31,6.209,6.171,3.295,3.211,.113,39.511,.099,5.348,1.052),
        (36,5.827,16.144,3.356,3.231,.320,37.977,.716,5.116,.983),
        (42,5.457,31.279,3.37,3.244,.721,35.09,1.039,5.119,.939),
        (48,5.17,46.111,3.445,3.236,1.216,32.647,.671,5.368,1.039),
        (54,4.663,57.496,3.596,3.113,1.501,30.48,-.191,5.208,1.182),
        (60,3.892,65.664,3.701,3.028,1.647,28.722,-.647,4.997,1.51),
        (67,2.662,72.161,3.72,3.093,1.734,27.691,-.712,6.092,1.467),
        (73,1.207,75.963,3.664,3.383,1.893,27.451,-.417,9.361,1.316),
        (78,.024,78.353,3.498,3.494,2.035,27.712,-.194,15.406,1.235),
        (83,-1.1,80.075,3.242,3.438,2.153,28.346,-.102,22.335,1.206)]
    d,a,z,h,x,mm,r,fd,iris=interp(f,[(u[0],u[1:]) for u in rows])
    az=rad(a)
    v=V((sin(az),cos(az),0))
    pos=-d*v+x*V((cos(az),-sin(az),0))+V((0,0,z))
    # Safe pitch as the optical centre passes abreast of the presenter.
    el=rad(interp(f,[(1,5.172),(7,6.139),(13,6.284),(19,5.232),(25,2.571),(31,.532),(36,-.134),(42,-1.06),(48,-2.313),(54,-5.924),(60,-9.312),(67,-9.89),(73,-9.071),(78,-8.271),(83,-7.54)]))
    aim=pos+V((sin(az)*cos(el),cos(az)*cos(el),sin(el)))*10
    return pos,aim,mm,r,fd,iris,a,math.degrees(el)
def host(s,lead=0):
    from cast import Actor
    group('01 | House lights')
    a=Actor('youth')
    outfit(a);choreography(a,lead)
    theatre(s,a,lead)
    group('90 | First camera')
    if lead:
        from downbeat import trackpoint
        def setpoint(f):
            eye,target,mm,roll,focus,iris=axes(trackpoint(f))[:6]
            offset=V((0,0,.159*ease(f,42,59)*(1.-ease(f,61,77))))
            return (f,eye+offset,target+offset,mm,roll,focus,iris)
        c=cam('01 • Two quiet steps',[setpoint(f) for f in range(1,84+lead)])
    else:c=cam('01 • From the wings',[(f,*axes(f)[:6]) for f in range(1,84)])
    c.data.clip_start=.077
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.314
    # Projection of the lifted palm, eye and body for the matched light and inspection.
    from bpy_extras.object_utils import world_to_camera_view as project
    rows=[]
    for f in range(1,84+lead):
        s.frame_set(f)
        pts=[a.hands[-1].matrix_world.translation,a.head.matrix_world@V((0,-.92,.01)),a.base.matrix_world.translation]
        arr=[project(s,c,p) for p in pts]
        rows.append([f,*[[round(v.x,5),round(1.-v.y,5),round(v.z,5)] for v in arr]])
    (WORK/('eyeline_slow.json' if lead else 'eyeline.json')).write_text(json.dumps(rows),encoding='utf8')
    return s
def scene(name):
    a,b,sp=LIMIT[name]
    if name=='vista':
        s=vista()
    else:
        s=st.init(a,b,mode='interior')
        if name in ('host','pace'):host(s,LEAD if name=='pace' else 0)
        else:
            import calltime
            getattr(calltime,name)(s)
    s.name={'pace':'01 | First the feet, then the eyes','host':'01 | Look here','vista':'02 | The reveal','ensemble':'03 | From every corner','quay':'04 | Down at the wharf','hosttail':'05 | One last thing'}[name]
    prepare(s,sp);s.cycles.adaptive_threshold=.053 if name in ('host','pace') else .071
    s.cycles.adaptive_min_samples=5
    if name in ('host','pace'):s.render.image_settings.color_mode='RGBA'
    s.render.filepath=f'//../../../../work/premiere/{name}/f';s.frame_start=a;s.frame_end=b
    s.frame_set((2*a+b)//3)
    for screen in bpy.data.screens:
        for ar in screen.areas:
            if ar.type=='VIEW_3D':
                v=ar.spaces.active;v.overlay.show_overlays=False
                v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=8.4
                v.shading.type='SOLID';v.shading.color_type='MATERIAL'
    bpy.context.preferences.filepaths.save_version=0
    path=OUT/NAMES[name]
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
    row=dict(file=path.name,camera=s.camera.name,range=[a,b],objects=len(s.objects),meshes=len(bpy.data.meshes),materials=len(bpy.data.materials),size=[3840,2160])
    (QC/(name+'_models.json')).write_text(json.dumps(row,ensure_ascii=False,indent=1),encoding='utf8')
    print('MADE',row,flush=True)
    return s
def proof(s,name,frames,wd=832):
    s.render.resolution_x=wd;s.render.resolution_y=round(wd*9/16)
    s.render.use_overwrite=True;s.cycles.device='CPU';s.cycles.samples=4;s.cycles.adaptive_min_samples=2
    s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.render.threads_mode='FIXED';s.render.threads=int(os.getenv('PROOF_THREADS','5'));s.render.use_persistent_data=True
    s.render.image_settings.compression=17
    if hasattr(s.render,'compositor_device'):s.render.compositor_device='CPU'
    if os.getenv('PROOF_AA'):s.cycles.samples=int(os.environ['PROOF_AA'])
    for f in frames:
        s.frame_set(int(f));s.render.filepath=str(WORK/f'{name}{os.getenv("PROOF_TAG", "")}_p{int(f):04d}.png')
        bpy.ops.render.render(write_still=True)
        print('PROOF',name,f,flush=True)
def take(name):
    d=WORK/name;d.mkdir(exist_ok=True)
    path=OUT/NAMES[name]
    assert path.is_file(),path
    a,b,sp=LIMIT[name]
    ids=[f for f in range(a,b+1) if not png_is_4k(d/f'f{f:04d}.png')]
    if not ids:return
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=bpy.context.scene;prepare(s,sp)
    s.cycles.adaptive_min_samples=5
    s.cycles.adaptive_threshold=.053 if name in ('host','pace') else .071
    if name in ('host','pace'):s.render.image_settings.color_mode='RGBA'
    s.render.filepath=str(d/'f');s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    start=time.monotonic()
    print('INVITATION',name,len(ids),sp,s.camera.name,flush=True)
    bpy.ops.render.render(animation=True)
    for f in range(a,b+1):assert png_is_4k(d/f'f{f:04d}.png'),f
    from bookend_pass import journal
    journal(action=name,source=path.relative_to(ROOT).as_posix(),frames=ids,samples=sp,seconds=round(time.monotonic()-start,3),resolution=[3840,2160],engine=s.render.engine)
    print('TOOK',name,len(ids),round(time.monotonic()-start,2),flush=True)
def vista():
    # Everything beyond the island is a live second camera in the final harbour set.
    # The world is never pasted from a smaller render. Rise above the actor as the lens clears the wrist.
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/'shots'/'19_coda.blend'),load_ui=False,use_scripts=False)
    s=st.sc=bpy.context.scene;st.coll=s.collection
    st.camera_tracks.clear();st.geometry.clear();st.links.clear();st.mat.cache_clear();st.palette()
    s.timeline_markers.clear();s.camera=None
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    from acting import interp
    from festival import far_company
    far_company()
    group('97 | Sky also turns')
    a,b,sp=LIMIT['vista']
    path=[
        (42,(-102.6,-407.45,102.118,-31.61,-1.05,35.09,1.039,67.,.407)),
        (48,(-97.61,-405.381,101.188,-19.101,-2.313,32.647,.671,81.,.565)),
        (54,(-92.15,-401.53,99.876,-7.284,-5.924,30.48,-.191,131.,.657)),
        (60,(-86.321,-396.13,98.117,.851,-9.312,28.722,-.647,252.,1.021)),
        (67,(-78.76,-387.926,95.011,6.997,-9.89,27.691,-.712,360.,1.787)),
        (73,(-72.247,-379.701,92.73,9.528,-9.071,27.451,-.417,376.,3.071)),
        (78,(-66.847,-371.879,90.513,9.682,-8.271,27.712,-.194,386.,4.068)),
        (83,(-61.112,-363.329,88.227,9.165,-7.54,28.346,-.102,381.,4.727)),
        (96,(-45.563,-337.564,81.178,7.306,-6.188,30.377,.084,345.,5.412)),
        (108,(-32.367,-309.711,74.591,5.947,-5.021,32.97,.347,319.,5.847)),
        (120,(-20.352,-276.711,67.134,4.243,-3.951,35.372,.613,314.,6.078)),
        (132,(-10.291,-239.714,58.164,2.436,-2.314,38.829,.457,284.,6.421)),
        (143,(-3.448,-202.644,52.023,.881,-.521,42.979,-.124,262.,6.764)),
        (149,(-.628,-182.971,49.33,.26,.623,46.338,-.246,247.,6.731))]
    arr=[]
    for f in range(42,150):
        x,y,z,az,el,lens,bank,d,ap=interp(f,path)
        if f<74:
            _,_,ml,roll,_,_,aim,pitch=axes(f)
            lens=ml;el=pitch;bank=roll
        v=V((x,y,z));q=V((sin(rad(az))*cos(rad(el)),cos(rad(az))*cos(rad(el)),sin(rad(el))))
        arr.append((f+5570,v,v+q*100,lens,bank,d,ap))
    from glidepath import harbor,END
    for f in range(150,END+1):arr.append(harbor(f))
    c=st.cam('02 • A world through a tiny door',arr)
    c.data.clip_end=3400
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.273
    return s


def main():
    name,action,*frames=st.read_args()
    if action=='take':take(name)
    elif action=='review':
        bpy.ops.wm.open_mainfile(filepath=str(OUT/NAMES[name]),load_ui=False,use_scripts=False)
        proof(bpy.context.scene,name,frames,int(os.getenv('PROOF_W','832')))
    else:
        s=scene(name)
        if action=='proof':proof(s,name,frames,int(os.getenv('PROOF_W','832')))
if __name__=='__main__':
    sys.modules['lamplighter']=sys.modules[__name__]
    main()


