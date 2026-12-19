"""Two new physical sets for THE LAST GOLD BRICK. XY is the desk, -Y the audience.
A brass escapement, a royal seal and a clockwork model of Vesper. All text is solid geometry.
blender -b --factory-startup --python-exit-code 1 -P source/clockworks.py -- seal proof 72 1 34 129
"""
from pathlib import Path
import sys,math,random,bpy,bmesh,time,os,json
from mathutils import Vector
from math import sin,cos,pi,radians as rad,exp
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from book import ROOT
from uhd_book import INFO,QC
from uhd_camera import prepare,png_is_4k
from studio import box,cyl,stud,prism,line,star,orb,wedge,lathe,brick,group,root,at,steps,ease,light,mat,cam,srgb,meshdata,obj,TAU
HOME=ROOT/'work'/'premiere'
MODEL=INFO/'片头片尾三维'
MODEL.mkdir(exist_ok=True)
NAMES={'seal':'01-王城的印记-片名.blend','town':'02-下一块积木-尾声.blend'}
COUNTS={'seal':129,'town':324}
def register(scene):
    global midnight,obsidian,jade,indigo,cobalt,gilt,brass,honey,ivory,pin,glass,warm,steel,coral,rich,scarlet,bronze,pearl,powder,mist,pale,black,lamp,ink
    midnight=mat('Celestial • ground','071831',.29,.386)
    obsidian=mat('Celestial • edge','060E1E',.31,.399)
    jade=mat('Deep green enamel','096269',.19,.283)
    indigo=mat('Collar • lapis','143460',.318,.319)
    cobalt=mat('Azure inlay','0D5180',.284,.284)
    gilt=mat('Foil | warm gilt','FCC04D',.72,.238,.035)
    honey=mat('Foil | bright bevel','FFDC80',.58,.243,.115)
    brass=mat('Movement | satin brass','AD5922',.745,.312)
    ivory=mat('Lettering | ivory','FFF0C6',.08,.277,.32)
    pin=mat('Tick | evening','FDBF5A',.4,.266,.378)
    glass=mat('Tick | dawn','8AF1E2',.18,.253,1.12)
    pearl=mat('Pearl | face','FFF1D9',.03,.28,.028)
    warm=mat('Home light','FFC047',.114,.284,3.99)
    steel=mat('Escapement • steel','506680',.71,.27)
    scarlet=mat('Banner • red silk','A60F26',.14,.33)
    coral=mat('Banner • copper','DE3C1C',.31,.35)
    bronze=mat('Relief • antique gold','70401E',.62,.34)
    powder=mat('Dome • blue slate','3065AA',.19,.294)
    rich=mat('Dome • midnight','0B2351',.23,.311)
    mist=mat('Carved stone • ochre','D9A45E',.07,.381)
    pale=mat('Carved stone • white','FFE1AE',.02,.296)
    black=mat('Unlit openings','161221',.02,.38)
    lamp=mat('Glass • refracted flame','FFDE98',.06,.28,2.5)
    ink=mat('Engraving • petrol','0C384E',.323,.29)
    for o in list(scene.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o,do_unlink=True)
    w=scene.world;nodes=w.node_tree.nodes
    bg=nodes.get('Background')
    for l in list(bg.inputs[0].links):w.node_tree.links.remove(l)
    bg.inputs[0].default_value=srgb('91B8EA');bg.inputs[1].default_value=.238
    scene.render.use_motion_blur=True;scene.render.motion_blur_shutter=.29
    scene.render.dither_intensity=.877
def resources():
    import cast,letters
    for module in (cast,letters):
        for k in ['sc','coll','bright','gold','bronze','gem','cream','navy','ink','glow','red','sky','leaf']:
            setattr(module,k,getattr(st,k))
    return cast,letters
def ring(name,loc,r,wd,height,m,p=None,vertical=False,n=112,bv=.013):
    """True closed ring with bevelled inside and outside walls and a void through its centre."""
    sig=('Annulus',round(r,5),round(wd,5),round(height,5),n,bv)
    mesh=st.geometry.get(sig)
    if mesh is None:
        b=min(bv,wd*.42,height*.428)
        rs=[(r-wd+b,-height/2),(r-b,-height/2),(r,-height/2+b),(r,height/2-b),(r-b,height/2),(r-wd+b,height/2),(r-wd,height/2-b),(r-wd,-height/2+b)]
        verts=[(x*cos(i*TAU/n),x*sin(i*TAU/n),z) for x,z in rs for i in range(n)]
        faces=[(j*n+i,j*n+(i+1)%n,((j+1)%len(rs))*n+(i+1)%n,((j+1)%len(rs))*n+i) for j in range(len(rs)) for i in range(n)]
        mesh=meshdata(sig,verts,faces,smooth_faces=True)
    return obj(name,mesh,loc,m,p,(90,0,0) if vertical else None)
def cog(where,r,N,mat0,speed,p,vertical=True,inner=.73):
    gear=root('Fulcrum %02d' % N,where,p,(90,0,0) if vertical else None)
    g=root('Movement • pinned flywheel',parent=gear)
    ring('Machined teeth', (0,0,.0),r*.922,r*(.922-inner),.21,mat0,g,n=96,bv=.022)
    ring('Hairline',(0,0,.114),r*.867,r*.021,.038,honey if mat0==brass else brass,g,n=104)
    cyl('Rotor',(0,0,.016),r*.212,.23,mat0,g,n=56,b=.018)
    cyl('Socket',(0,0,.142),r*.15,.088,obsidian,g,n=48)
    cyl('Pin',(0,0,.213),r*.089,.094,gilt,g,n=12)
    for i in range(8):
        a=i*pi/4
        box('Spoke',(r*.487*sin(a),r*.487*cos(a),0),(r*.087,r*.668,.148),mat0,.02,g,(0,0,-45*i))
        cyl('Index rivet',(r*.795*sin(a),r*.795*cos(a),.118),r*.034,.082,bronze,g,n=16)
    for i in range(N):
        phi=TAU*i/N
        box('Driven tooth',(r*.958*sin(phi),r*.958*cos(phi),0),(2.89*r/N,r*.148,.173),mat0,.021,g,(0,0,-360*i/N))
    at(g,1,rot=(0,0,0));at(g,st.sc.frame_end,rot=(0,0,speed))
    return g
def coin(p,x,y,z,r,facemat):
    cyl('Back of coin',(x,y,z),r,.107,brass,p,(90,0,0),36)
    cyl('Front of coin',(x,y-.053,z),r*.836,.06,facemat,p,(90,0,0),36)
def phrase(text,loc,height,mat0,p,tracking=1.16,font='GARABD.TTF',depth=.034,bev=.005):
    ft=bpy.data.fonts.load(str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/font),check_existing=True)
    d=bpy.data.curves.new('Inlaid capitals • '+text,'FONT');d.body=text
    d.align_x='CENTER';d.align_y='CENTER';d.space_character=tracking;d.font=ft
    d.size=height;d.extrude=depth;d.bevel_depth=bev;d.bevel_resolution=2;d.resolution_u=8
    d.materials.append(mat0)
    o=bpy.data.objects.new(text,d);st.coll.objects.link(o)
    o.location=loc;o.rotation_euler=(pi*.5,0,0);o.parent=p
    bpy.context.view_layer.update()
    data=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    data.name='Engraved relief | '+text
    if not data.materials:data.materials.append(mat0)
    dst=bpy.data.objects.new(text+' | solid',data);st.coll.objects.link(dst)
    dst.parent=p;dst.location=loc;dst.rotation_euler=(pi*.5,0,0)
    bpy.data.objects.remove(o,do_unlink=True);bpy.data.curves.remove(d)
    return dst
def glassbeads(p,x,y,z,r,ang,N,count):
    for j in range(count):
        a=TAU*(j+ang)/N
        stud('Celestial pin',(x+r*sin(a),y,z+r*cos(a)),.031 if j%5 else .051,.037,pin,p,(90,0,0),16)
def launch(o,place,angle,t0,offset,n=16,spin=21):
    x,y,z=place
    for f in range(t0,t0+n+8):
        u=ease(f,t0,t0+n);e=1-u
        ring0=0 if f<t0+n else sin((f-t0-n)*.85)*exp(-.479*(f-t0-n))
        at(o,f,(x+offset[0]*e,y+offset[1]*e-.13*ring0,z+offset[2]*e+.063*ring0),(angle[0]+spin*e,angle[1]-spin*.7*e,angle[2]+spin*.5*e))
def bed():
    group('01 | Case • enamel clock face')
    d=root('Cobalt instrument')
    box('Deep blue case',(0,2.28,0),(33,.51,24),obsidian,.131,d)
    for j in range(-6,7):
        for i in range(-5,6):
            x=i*2.97+(j%2)*1.49;z=j*1.48
            if abs(x)>15:continue
            mat0=[midnight,indigo,ink][(j*137+i*9+11)%3]
            box('Setting block',(x,1.87,z),(2.959,.258,1.47),mat0,.027,d)
            for s in (-1,1):
                if abs(x)<4.4 and abs(z)<4:continue
                stud('Blue glazed peg',(x+s*.737,1.671,z),.421,.182,mat0,d,(90,0,0),24)
    for s in (-1,1):
        cog((s*8.259,.613,2.268),2.603,38,brass,-s*41,d)
        cog((s*8.364,.826,-2.983),2.728,42,steel,s*39,d)
        cog((s*5.414,.45,-4.428),1.16,24,brass,-s*93,d)
    cyl('Blue vitreous dial',(0,.579,0),6.18,.485,midnight,d,(90,0,0),156,.062)
    ring('The sundial',(0,.201,0),6.44,.301,.38,brass,d,True,178,.048)
    ring('Outer edge',(0,-.011,0),6.431,.083,.111,gilt,d,True,176)
    ring('Outer relief',(0,.026,0),6.226,.074,.115,honey,d,True,170)
    ring('Rehaut',(0,.26,0),6.10,.665,.244,ink,d,True,164)
    ring('Fine rule',(0,.115,0),5.465,.02,.05,gilt,d,True,144,.005)
    ring('Fine rule',(0,.117,0),5.542,.011,.034,bronze,d,True,150,.004)
    tick=root('Engraved minutes',parent=d)
    for k in range(120):
        phi=TAU*k/120.;major=k%5==0
        x=sin(phi)*5.814;z=cos(phi)*5.814
        box('Minute carriage',(x,.085,z),(.072 if major else .026,.118 if major else .081,.431 if major else .185),honey if major else brass,.013,tick,(0,3*k,0))
        if major:coin(tick,sin(phi)*6.324,-.044,cos(phi)*6.324,.08,indigo)
    at(tick,1,rot=(0,-23,0));at(tick,129,rot=(0,6,0))
    group('02 | Constellation of the crown')
    for r,m,w in [(5.296,bronze,.018),(4.74,ink,.013),(4.409,ink,.034),(3.715,ink,.013)]:
        ring('Compass hairline',(0,.321,0),r,w,.031,m,d,True,168,.004)
    for k in range(60):
        a=k*TAU/60
        if abs(cos(a))>.13:
            x=sin(a)*5.09;z=cos(a)*5.09
            if k%3==0:star('Evening star',(x,.285,z),.125,gilt,d,4,.412,.037,(0,k*6,0))
            else:stud('Dial peg',(x,.297,z),.046,.035,bronze,d,(90,0,0))
    for k in range(44):
        a=k*TAU/44.
        r=3.69
        if abs(cos(a))<.41:continue
        box('Engraved ray',(sin(a)*r,.309,cos(a)*r),(.012,.019,1.31 if k%2 else .61),ink,.004,d,(0,360.*k/44,0))
    return d
def title_letters():
    cast,letters=resources()
    group('03 | The jewel and winged escutcheon')
    relay=root('Two hinges',(0,-.041,2.194))
    for j,(r,d,m) in enumerate([(1.77,.145,bronze),(1.69,.135,gilt),(1.603,.102,ink),(1.519,.083,midnight)]):
        cyl('Bezel',(0,.234-j*.111,0),r,d,m,relay,(90,0,0),96,.024)
    ring('Gold circle',(0,-.156,0),1.43,.035,.051,gilt,relay,True,96,.009)
    for k in range(24):
        a=TAU*k/24;r=1.253
        if abs(cos(a))<.572:continue
        box('Sun ray',(r*sin(a),-.172,r*cos(a)),(.052,.068,.323 if k%2 else .192),honey,.012,relay,(0,15*k,0))
    for s in [-1,1]:
        p=root('Wing | '+str(s),(s*1.28,-.174,0),relay)
        for j in range(3):
            l=2.76-.52*j
            outline=[(0,-.135),(l*.82,-.084),(l,.165),(l-.24,.165),(.064,.13)]
            g=root('Swan quill',(0,0,.22-j*.357),p,(0,-s*8,0))
            prism('Rolled brass',(0,0,0),[(s*x,z) for x,z in outline],.13,gilt,g,.016)
            box('Aqua enamel',(s*l*.445,-.071,.023),(l*.74,.055,.084),jade,.017,g)
            for k in range(3-j):stud('Pin',(s*(.385+.459*k),-.105,.014),.054,.042,honey,g,(90,0,0))
        for f in range(1,47,2):
            u=ease(f,5,44)
            at(p,f,rot=(0,s*(1-u)*39,-s*52*(1-u)))
        star('Star of the strait',(s*4.138,-.261,0),.239,pin,relay,4,.382,.107)
    relic=cast.jewel(relay,(0,-.607,-.016),2.071)
    for f in range(1,130,2):
        u=ease(f,2,36)
        at(relic,f,(0,-.607-(1-u)*.725,-.016+.081*(1-u)),(7.-6.5*u,0,13.32*(1-u)))
    group('04 | Ten pieces of the title')
    mats=letters.palette0('pennant')
    mats=(*mats[:3],mat('Title | ivory enamel','FFF2D5',.13,.32,.204),mat('Title | amber enamel','F7A619',.26,.294,.275))
    layout,extent=letters.layout('VIVA LA VIDA')
    block=root('VIVA LA VIDA',(0,-.167,-.087));block.scale=(.146,)*3
    for j,(c,x,word) in enumerate(layout):
        cap,parts=letters.engrave(c,block,mats,word==2,912+j,'pennant')
        z=1.52*(x/extent)**2
        sign=1 if x>0 else -1
        launch(cap,(x,0,z),(-4.,-sign*1.75,0),12+j*2,(sign*(32-abs(x)*.4),-24.,-27.-4*cos(j)),18+j%3,38*sign)
        for n,(p,loc,theta,k) in enumerate(parts):
            start=13+2*j
            at(p,start,tuple(v+3.83*sin(k*29+q*11) for q,v in enumerate(loc)),(32*sin(k),theta-27*cos(k*5),21*cos(n*8)))
            at(p,start+17,loc,(0,theta,0))
    group('05 | Inlaid dedication')
    for s in (-1,1):
        box('Lower rule',(s*4.192,-.034,-1.704),(1.738,.091,.033),gilt,.011)
        star('Tiny compass',(s*3.296,-.105,-1.704),.108,honey,None,4,.41,.068)
    line1=phrase('THE LAST GOLD BRICK',(0,-.09,-1.705),.536,ivory,None,1.284,depth=.017,bev=.005)
    line2=phrase('COLDPLAY',(0,-.044,-2.587),.398,honey,None,1.756,'constan.ttf',.016,.005)
    for i,o in enumerate((line1,line2)):
        p=tuple(o.location)
        for f in range(33+4*i,62+4*i):
            u=ease(f,33+4*i,51+4*i)
            overshoot=sin((f-51-4*i)*.62)*exp(-.324*(f-51-4*i)) if f>51+4*i else 0.
            at(o,f,(p[0],p[1]-.164*(1-u),p[2]-.335*(1-u)+.044*overshoot),(90+74*(1.-u),0,0),max(.001,u*(1+.02*overshoot)))
    for s in [-1,1]:
        for k in range(3):
            stud('Three witness marks',(s*(1.72+k*.169),-.003,-2.593),.063-.012*k,.067,honey,None,(90,0,0),24)
    star('The lowest star',(0,.021,-3.486),.285,gilt,None,8,.415,.108)
    stud('Drilled jewel',(0,-.047,-3.486),.089,.061,glass,None,(90,0,0))
def seal():
    bed();title_letters()
    group('06 | Silk light across the enamel')
    light('Main window',(-4.8,-8.6,8.971),(0,0,0),1416,'FFE2B0',6.62,'RECTANGLE',3.1)
    light('Indigo bounce',(7.3,-5.451,1.4),(0,0,1.),719,'85C7FF',4.1,'RECTANGLE',5.8)
    light('Gold return',(-7.5,-1.784,-2.84),(-1.,0.,-1),588,'FF9346',2.25,'RECTANGLE',3.5)
    light('Reflected skyline',(1.1,-5.85,-6.31),(0,0,1),385,'D2E7FF',4.63,'RECTANGLE',1.)
    l=light('A blade of daylight',(0,-5,2),(0,0,0),498,'FFF7DA',.575,'RECTANGLE',5.5)
    for f in range(1,130,2):
        u=ease(f,25,111)
        at(l,f,(-10+21*u,-6.6,4.84-4.91*u))
        l.rotation_euler=(Vector((-.8+u*1.6,0,0))-l.location).to_track_quat('-Z','Y').to_euler()
        l.keyframe_insert(data_path='rotation_euler',frame=f)
    group('07 | The seal opens')
    keys=[]
    for f in range(1,130):
        e=(1.-ease(f,-4,65))**1.15
        r=ease(f,52,143)
        pivot=(.1*e,0,2.16*e-.046)
        xyz=(-1.65*e+.19-.42*r,-25.75+18.06*e+1.18*r,1.363+1.03*e-.827*r)
        focus=(0,-.4-1.58*e,pivot[2])
        keys.append((f,xyz,pivot,57+9.8*e,-6.2*e+.36*r,focus,1.61-.46*e))
    cam('The seal • a hand wound title',keys)
def make(name):
    s=st.init(1,COUNTS[name],mode='interior')
    register(s);resources()
    if name=='seal':seal()
    else:
        import toytheatre
        toytheatre.town()
    prepare(s,22 if name=='seal' else 24)
    s.cycles.adaptive_threshold=.067;s.cycles.adaptive_min_samples=4;s.render.use_overwrite=False
    s.name='The guild seal' if name=='seal' else 'The next brick'
    s.render.filepath=f'//../../../../work/premiere/{name}/f'
    s.frame_set(81 if name=='seal' else 222)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces.active;sp.overlay.show_overlays=False
                sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=7.5
                sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
    bpy.context.preferences.filepaths.save_version=0
    path=MODEL/NAMES[name]
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
    report=dict(file=path.name,cameras=[c.name for _,c in st.camera_tracks],frame_count=COUNTS[name],objects=len(s.objects),unique_meshes=len(bpy.data.meshes),materials=len(bpy.data.materials),size=[3840,2160])
    (QC/(name+'_models.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf8')
    print('CREATED SET',report,flush=True)
    return s
def proof(name,frames,width=1184):
    s=make(name);s.render.resolution_x=width;s.render.resolution_y=round(9*width/16)
    s.render.use_overwrite=True;s.cycles.device='CPU';s.cycles.samples=5;s.cycles.adaptive_min_samples=2
    s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.render.threads_mode='FIXED';s.render.threads=int(os.getenv('PROOF_THREADS','5'))
    s.render.use_persistent_data=True
    for f in frames:
        s.frame_set(int(f));s.render.filepath=str(HOME/f'{name}_p{int(f):04d}.png')
        bpy.ops.render.render(write_still=True)
        print('FRAME PROOF',name,f,flush=True)
def render_model(name):
    path=MODEL/NAMES[name]
    assert path.is_file(),path
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    target=HOME/name;target.mkdir(exist_ok=True)
    wanted=[f for f in range(1,COUNTS[name]+1) if not png_is_4k(target/f'f{f:04d}.png')]
    if not wanted:return
    prepare(s,22 if name=='seal' else 24);s.cycles.adaptive_threshold=.067;s.cycles.adaptive_min_samples=4
    s.render.filepath=str(target/'f')
    s.frame_start=wanted[0];s.frame_end=wanted[-1];s.frame_set(s.frame_start)
    print('NEW SET',name,wanted[0],wanted[-1],s.render.resolution_x,s.render.resolution_y,flush=True)
    t=time.monotonic()
    bpy.ops.render.render(animation=True)
    for f in wanted:assert png_is_4k(target/f'f{f:04d}.png'),f
    from bookend_pass import journal
    journal(action=name,source=path.relative_to(ROOT).as_posix(),frames=wanted,samples=s.cycles.samples,seconds=round(time.monotonic()-t,3),resolution=[3840,2160],engine=s.render.engine)
    print('NEW SET DONE',name,round(time.monotonic()-t,2),flush=True)
if __name__=='__main__':
    sys.modules['clockworks']=sys.modules[__name__]
    argv=st.read_args();action=argv[1]
    if action=='proof':proof(argv[0],argv[2:],int(os.getenv('PROOF_W','1184')))
    elif action=='build':make(argv[0])
    elif action=='render':render_model(argv[0])

