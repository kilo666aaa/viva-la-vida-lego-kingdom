"""The moment the guide takes a step into the light. Native camera portraits for the film."""
from pathlib import Path
import sys, bpy, math, json, random, time
from mathutils import Vector as V, Euler, Matrix
from math import sin,cos,radians as R,degrees,sqrt,pi,exp
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from studio import group,root,obj,mat,orb,star,light,box,cyl,TAU,srgb
from uhd_book import ROOT
D=ROOT/'work'/'portrait'
EXPORT=ROOT/'deliver'/'发布准备'/'抖音'/'白袍法师'
PROJ=ROOT/'deliver'/'发布准备'/'抖音'/'封面工程'/'白袍法师'
for folder in (D,EXPORT,PROJ):folder.mkdir(exist_ok=True,parents=True)
def update():bpy.context.view_layer.update()
def rotate(o,v):o.rotation_euler=tuple(R(a) for a in v)
def em(n,h,strength):
    material=mat(n,h,0,.25)
    nd=material.node_tree
    nd.nodes.clear()
    e=nd.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value=srgb(h)
    e.inputs[1].default_value=strength
    nd.links.new(e.outputs[0],nd.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    return material
def pin(o):
    o.animation_data_clear()
    return o
def hero(s,pose):
    from gate_forge import Actor,regalia,staff,voiceprint,materialise
    group('01 | 白袍引路人')
    a=Actor('youth')
    regalia(a);staff(a)
    voiceprint(a,1,1,[(1,.202,.012,.107,.014,.0)])
    s.frame_set(1)
    pin(a.staff)
    # Offsets are in the same actor space as the walking rig in the prologue.
    # Torso and gaze turn independently. The back heel is allowed to lift.
    poses={
    'R':(-21,(5,-3,7),(-6,-1,15),(-66,24,-25),(-48,-23,29),((-38,-4,1),-22),(16,-20),5,21,(-79,-13),(4,17,-2)),
    'S':(-24,(5,-3,9),(-4,7,17),(-98,14,-19),(-45,-25,29),((-34,-3,0),-24),(14,-19),6,21,(-76,-13),(4,18,-3)),
    'T':(-20,(4,-3,8),(-6,-1,15),(-81,18,-24),(-44,-24,25),((-36,-5,2),-22),(13,-18),4,19,(-65,-13),(6,17,-3)),
    'P':(-18,(5,-3,7),(-7,-2,15),(-83,15,-27),(-41,-27,24),((-33,-6,1),-26),(16,-18),4,18,(-61,-13),(6,17,-2)),
    'Q':(19,(4,2,-5),(-6,-7,-16),(-73,23,-13),(-49,-18,4),((-23,4,14),-25),(-19,13),7,24,(-66,-13),(4,21,-4)),
    'L':(-25,(5,-5,10),(-4,10,19),(-125,-38,-9),(-43,-21,23),((-43,18,4),-26),(11,-22),4,16,(66,-13),(5,20,0)),
    'M':(21,(5,4,-8),(-8,-8,-14),(-124,-39,-18),(-40,-20,12),((-36,10,11),-27),(-19,12),5,23,(57,-8),(2,17,-3)),
    'N':(-19,(6,1,7),(-7,-6,16),(-48,19,-23),(-42,-23,26),((-52,-7,-4),-25),(17,-21),5,24,(-74,-8),(8,17,-5)),
    'J':(-21,(3,-3,8),(-6,2,16),(-61,22,-11),(-47,-29,27),((-24,6,5),-27),(15,-18),5,24,(-62,-13),(5,22,-5)),
    'K':(14,(4,1,-4),(-6,-5,-10),(-49,24,-21),(-46,-20,13),((-41,-8,-2),-32),(-21,8),3,25,(-67,-8),(6,17,-6)),
    'E':(-22,(3,-2,3),(-3,5,20),(-54,15,-5),(-41,-25,23),((-25,0,8),-26),(10,-12),3,16,(-57,-13),(6,23,-4)),
    'F':(-25,(1,-3,8),(-4,-2,20),(-13,22,6),(-42,-21,23),(-18,-34),(8,-16),5,14,(48,-13),(1,19,-5)),
    'G':(18,(4,2,-7),(-6,1,-13),(-48,18,-33),(-45,-18,4),((-36,0,-4),-32),(-13,12),4,23,(-50,-8),(7,19,-6)),
    'A':(-19,(4,-3,6),(-4,7,15),(-17,17,1),(-53,-27,17),(-17,-24),(12,-15),8,15,(64,-10),(5,20,-6)),
    'B':(-27,(3,-4,5),(-4,1,24),(-53,18,11),(-36,-13,14),((-30,-7,18),-34),(-14,13),4,21,(61,-13),(-4,16,-9)),
    'C':(19,(3,1,-6),(-6,-4,-15),(-44,24,-23),(-58,-20,-8),((-32,-3,-9),-26),(13,-11),8,17,(-54,-18),(12,17,-8)),
    'D':(-16,(5,-5,4),(-6,3,15),(7,10,-5),(-76,-19,16),(-14,-25),(13,-19),8,22,(61,-11),(8,24,-8))}
    yaw,ch,head,lo,hi,el,legs,brow,cape,hand,wand=poses[pose]
    a.pose(None,(-1.48,.16,0),yaw,ch,head,lo,hi,el,legs,brow=brow,swing=cape,grip=hand)
    a.brows[-1].location.z+=.034
    a.brows[1].rotation_euler.y-=R(7)
    for side in [-1,1]:
        a.legs[side].location.x+=.040*side
        a.legs[side].rotation_euler.z+=R(5*side)
    rotate(a.staff,wand)
    update()
    # Roll the clip around the staff axis until its opening faces away from the sleeve.
    wrist=a.hands[1]
    slot=a.staff.matrix_world.to_3x3()@V((0,0,1))
    cuff=a.fore[1].matrix_world.translation-wrist.matrix_world.translation
    y=cuff.cross(slot).normalized()
    z=slot.cross(y).normalized()
    orient=Matrix([slot,y,z]).transposed()
    wrist.rotation_euler=(wrist.parent.matrix_world.to_3x3().inverted()@orient).to_euler()
    update()
    soles=[o for side in (-1,1) for o in a.legs[side].children_recursive if o.type=='MESH' and o.name.split('.')[0] in {'Boot','Boot welt','Boot toe'}]
    floor=min((o.matrix_world@p.co).z for o in soles for p in o.data.vertices)
    a.base.location.z+=-.008-floor
    # Cut rubies remain red even in the dark side of the key.
    glass=mat('Ruby | cinnabar','BE0004',.31,.179,.347)
    for o in list(a.base.children_recursive)+list(a.staff.children_recursive):
        if o.type=='MESH' and o.active_material and o.active_material.name=='Vesper | garnet':materialise(o,glass)
    for o in a.staff.children_recursive:
        if o.name=='Light in the ruby':
            o.hide_render=True
    update()
    return a
def camera(s,a,portrait,pose):
    group('90 | 单独取景')
    dat=bpy.data.cameras.new('Portrait lens')
    cam=obj('3x4' if portrait else '4x3',dat,(0,0,0))
    s.camera=cam
    dat.sensor_fit='VERTICAL';dat.sensor_height=27.
    dat.lens=59 if portrait else 57
    height=(8.50 if portrait else 7.96)
    cx=(-1.48+(.484 if portrait else 1.062))
    target=V((cx,.12,3.37 if portrait else 3.15))
    cam.location=target+V((-.23,-dat.lens*height/dat.sensor_height,-.53))
    cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    dat.clip_end=200
    dat.dof.use_dof=True;dat.dof.aperture_fstop=1.29;dat.dof.aperture_blades=9
    dat.dof.focus_distance=(a.head.matrix_world@V((0,-.92,0))-cam.location).length
    update()
    return cam
def view(s,o):
    q=world_to_camera_view(s,s.camera,V(o))
    return (q.x,1-q.y,q.z)
def field(s,u,v,dist):
    c=s.camera;h=c.data.sensor_height/c.data.lens*dist;w=h*s.render.resolution_x/s.render.resolution_y
    return c.matrix_world@V(((u-.5)*w,(.5-v)*h,-dist))
def branding(s,a,portrait):
    from gate_stage import blossom
    import letters as L
    group('04 | 星印与积木字')
    cam=s.camera
    z=view(s,a.head.matrix_world.translation)[2]+2.56
    width=s.render.resolution_x/s.render.resolution_y
    h=z*cam.data.sensor_height/cam.data.lens
    ux,uy,diameter,textw,ty=(.652,.224,.133,.540,.106) if portrait else (.732,.288,.188,.389,.135)
    anchor=root('星印 • 法师身后',field(s,ux,uy,z))
    anchor.rotation_euler=(cam.matrix_world.to_quaternion()@Euler((R(-90),0,0)).to_quaternion()).to_euler()
    anchor.scale=(h*diameter/2.069,)*3
    mark=blossom(anchor);mark.data.extrude=.017;mark.data.bevel_depth=.005;mark.data.bevel_resolution=3
    emission=next(n for n in mark.data.materials[0].node_tree.nodes if n.type=='EMISSION')
    emission.inputs[0].default_value=srgb('D4F6FF');emission.inputs[1].default_value=1.42
    marker=root('GPT 6.3 ASTRA',field(s,ux,ty,z-.027))
    marker.rotation_euler=anchor.rotation_euler
    marker.rotation_euler.x+=R(-3.5)
    L.SHAPES.update({
        '6':(4.39,[[(4.14,5.526),(3.491,6),(1.178,6),(0,4.781),(0,1.147),(1.146,0),(3.361,0),(4.39,1.046),(4.39,2.295),(3.593,3.137),(.064,3.137)]]),
        '.':(.549,[[(.03,.022),(.479,.022)]]),
        '3':(4.187,[[(.0,5.491),(.641,6),(3.297,6),(4.187,5.015),(4.187,3.911),(3.166,3.014),(1.356,3.014)],[(3.161,3.014),(4.187,2.029),(4.187,.976),(3.231,0),(.712,0),(0,.546)]])})
    layout,span=L.layout('GPT 6.3 ASTRA')
    marker.scale=(textw*h*width/span,)*3
    inks=(*L.palette0('ember')[:4],mat('Saffron orange | 6.3','FF8D20',.31,.32,.364))
    for j,(letter,x,k) in enumerate(layout):
        p=root('Block '+letter,(x,0,.0),marker)
        L.engrave(letter,p,inks,4<=k<=6,381+j,'ember')
    for o in marker.children_recursive:
        if o.type=='MESH':o.visible_glossy=False
    for surface in bpy.data.materials:
        if surface.name.startswith(('Lyric •','Saffron orange |')):
            bs=surface.node_tree.nodes.get('Principled BSDF')
            bs.inputs['Roughness'].default_value=.46
            bs.inputs['Specular IOR Level'].default_value=.172
            if any(part in surface.name for part in ['ivory','orange','glazing']):
                bs.inputs['Metallic'].default_value=.083
    return anchor, marker
def stage(s,a):
    from gate_stage import lamp
    group('11 | 侧光与轮廓')
    aim=a.head.matrix_world.translation
    light('Cold moon',(-5.8,4.3,6.4),aim,782,'8FCFFF',3.36)
    light('Warm book light',(2.29,-4.55,5.42),aim,158,'FFDAA2',2.75)
    light('Soft spot',(-4.41,-6.83,4.12),aim,32,'FFE2D1',3.13)
    light('Hair light',(1.54,2.8,7.34),aim,524,'FFAE50',2.48)
    light('Front card',(-2.24,-7.36,2.24),aim,24,'C1E0FF',3.42)
    kick=light('Silver at ground level',(-4.32,-.76,1.13),(-1.58,.28,.076),19,'7DADFF',1.84,'RECTANGLE',.48)
    kick.visible_glossy=False
    lamp('The red heart',(0,-.118,.0),'FC0300',1.57,.33,a.source)
    lamp('Blue pool behind the magician',(-1.4,9.69,4.81),'2C75B8',367,3.9)
    mat0=bpy.data.materials.get('Pulse | Votive lamps')
    if mat0:
        mat0.node_tree.animation_data_clear()
        mat0.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=2.48
    lamp('A narrow shaft behind the portal',(-3.2,11.78,6.92),'72AEDE',383,2.4)
    lamp('The ruby in the brooch',(0,-.842,1.023),'FF1A04',.61,.28,a.torso)
    lamp('Gold on the brim',(0,-1.354,.865),'FF1204',.57,.25,a.hat)
    s.world.node_tree.animation_data_clear()
    bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs[1].default_value=.115
def optics(s):
    s.render.use_compositing=True;s.render.compositor_device='CPU'
    tree=bpy.data.node_groups.new('Glass and fireflies','CompositorNodeTree')
    s.compositing_node_group=tree
    tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    n=tree.nodes;link=tree.links.new
    layers=n.new('CompositorNodeRLayers');layers.location=(-580,100)
    glow=n.new('CompositorNodeGlare');glow.location=(-265,100)
    glow.inputs['Type'].default_value='Fog Glow'
    glow.inputs['Quality'].default_value='High'
    for key,x in [('Threshold',.802),('Size',.425),('Strength',1.15),('Saturation',1.04)]:
        glow.inputs[key].default_value=x
    link(layers.outputs['Image'],glow.inputs['Image'])
    output=n.new('NodeGroupOutput');output.location=(125,100)
    link(glow.outputs['Image'],output.inputs[0])

def faceting(a):
    """The stone is seated inside the original bezel instead of being painted over it."""
    from lamplighter import materialise
    stones=[]
    for o in list(a.base.children_recursive)+list(a.staff.children_recursive):
        if o.type=='MESH' and o.active_material and o.active_material.name.startswith('Ruby |'):
            stones.append(o)
    assert len(stones)==3
    for j,o in enumerate(stones):
        r=max(abs(v.co.x) for v in o.data.vertices)
        edge=min(v.co.y for v in o.data.vertices)
        pts=[(x*r*scale,edge-drop*r,z*r*scale) for scale,drop in [(.939,.007),(.675,.182),(.418,.218)] for x,z in [(1,0),(0,1),(-1,0),(0,-1)]]
        faces=[(i+4*k,(i+1)%4+4*k,(i+1)%4+4*k+4,i+4*k+4) for k in range(2) for i in range(4)]
        faces.append((8,9,10,11))
        mesh=bpy.data.meshes.new('Blood ruby • four cuts');mesh.from_pydata(pts,[],faces);mesh.update()
        for name,colour,base in [('Red sun','FC0006',.582),('Scarlet','C40008',.39),('Heart','FC0003',.679),('Deep ruby','A80004',.18),('Clear red','F70000',.454)]:
            mesh.materials.append(mat('Jeweller | '+name,colour,.162,.187,base))
        for face,mi in zip(mesh.polygons,[0,1,3,4,1,0,4,3,2]):face.material_index=mi
        obj('Cut garnet',(mesh),(0,0,0),None,o)
def bokeh(s,a,portrait,style):
    from gate_stage import lamp
    rng=random.Random(16067)
    group('06 | 稀疏的星尘')
    co=[em('Wick | persimmon','FF790E',3.7),em('Wick | gold','FFC554',4.35),em('Wick | pale','FFE49D',7.32),em('Wick | ice','3FD4FF',3.19)]
    dim=[em('Dim | persimmon','FF9826',.92),em('Dim | gold','FFD481',1.24),em('Dim | ice','7DC3E7',.78)]
    ar=s.render.resolution_x/s.render.resolution_y
    eye=view(s,a.head.matrix_world.translation)
    face_z=eye[2]
    wpos=a.source.matrix_world.translation
    wu,wv,wz=view(s,wpos)
    def dust(p,size,material,point=False):
        if point:
            q=star('Suspended spark',p,size,material,None,4,rng.uniform(.157,.292),.013,(0,rng.uniform(-22,22),rng.uniform(-23,23)))
        else:
            q=orb('Fleck',p,size,material,n=7)
        q.visible_shadow=False
        return q
    for k in range(169):
        u=rng.random();v=rng.random()
        if .028<u<.973 and .036<v<.94:
            if u>.39 and v<.37:continue
            if ((u-eye[0])*ar/.201)**2+((v-eye[1])/.413)**2<1.0:continue
            z=face_z+rng.uniform(1.65,9.5)
            p=field(s,u,v,z)
            mat0=rng.choice(dim)
            rad=.006+rng.random()**4*.021
            dust(p,rad,mat0)
    for k in range(22):
        u,v=rng.uniform(-.04,1.04),rng.random()
        if not (u<.12 or u>.90 or v>.92):continue
        if v<.25 and u>.39:continue
        z=face_z*rng.uniform(.23,.49)
        dust(field(s,u,v,z),rng.uniform(.0025,.013),rng.choice(dim))
    group('07 | 杖尖与星光')
    for j in range(40):
        phi=rng.uniform(-.82*pi,.63*pi)
        dist=.48+.271*rng.random()**.7
        p=wpos+V((dist*cos(phi),rng.uniform(-.191,.46),dist*sin(phi)))
        u,v,_=view(s,p)
        if u<wu-.05 or v<.329:continue
        dust(p,rng.uniform(.006,.016) if j%11 else .053,rng.choice(co[:3]),j%11==0)
    # Faint magic spirals fade into the dark before reaching the actor's face.
    group('08 | 金线')
    def trace(pts,name,tint,weight):
        line=bpy.data.curves.new(name,'CURVE');line.dimensions='3D'
        line.bevel_depth=weight;line.resolution_u=1;line.bevel_resolution=2
        spline=line.splines.new('POLY');spline.points.add(len(pts)-1)
        for i,p in enumerate(pts):
            vert=spline.points[i];vert.co=(*p,1.)
            vert.radius=(sin(pi*i/(len(pts)-1))**.682)*.98+.025
        line.materials.append(tint)
        q=obj(name,line,(0,0,0));q.visible_shadow=False
        return q
    def path(t,jitter=0):
        start=wu+.015/ar;bottom=wv+.009;depth=wz+.19
        # The trace recedes behind the arm on the return pass.
        u=start+(.137 if portrait else .194)*sin(t*1.42*pi)+.035*t
        v=bottom+.364*t-.032*sin(1.57*t*pi)+.66*jitter*sin(pi*t)
        z=depth+.57*sin(t*pi)+3.47*t*t
        return field(s,u+jitter*sin(pi*t),v,z)
    def sweep(t,jitter=0):
        u=(.061 if portrait else .118)+.256*t-.055*sin(t*pi)
        v=.484+.323*t+.038*sin(1.331*t*pi)+jitter*cos(pi*t)
        z=face_z+1.23+.72*sin(t*pi)+1.6*t
        return field(s,u+jitter,v,z)
    diffuse=em('Wick | thread','FFAD26',1.73)
    for trajectory in ([path,sweep] if style!='minimal' else []):
        if style=='traces' and trajectory==path:
            for lean in [0]:
                trace([trajectory(.072+.847*j/110,lean) for j in range(111)],'Casting arc',diffuse if lean else co[1],.0016 if lean else .0027)
        for j in range((70 if trajectory==path else 36)):
            t=rng.random();width=.022+.163*t
            p=trajectory(t,rng.uniform(-.023,.023))+V(tuple(rng.gauss(0,width) for k in range(3)))
            u,v,z=view(s,p)
            if u>.97 or u<.025 or v<.30 or v>.87:continue
            k=rng.random()
            kind=rng.choice(co if j%4==0 else co[:3])
            if k>.958:dust(p,rng.uniform(.024,.063),kind,True)
            else:dust(p,rng.uniform(.0035,.014),kind if k>.45 else rng.choice(dim))
    group('09 | 印记下的萤光')
    for i in range(21):
        u0=.677 if portrait else .745
        v0=.221 if portrait else .287
        angle=rng.uniform(-.47,3.46);r=(.096 if portrait else .124)+.049*rng.random()
        u=u0+r/ar*cos(angle);v=v0+r*sin(angle)
        if v>wv-.015 and abs(u-wu)<.10:continue
        if v<v0-.039 or ((u-(.658 if portrait else .737))*ar)**2+(v-(.223 if portrait else .287))**2<(.087 if portrait else .118)**2:continue
        dust(field(s,u,v,face_z+2.46+rng.uniform(-.23,.28)),rng.uniform(.005,.017) if i%9 else .047,rng.choice(co[1:]),i%9==0)
    lamp('Amber in the glass lantern',(.12,-.097,.04),'FF7221',3.54,.486,a.source)
    lamp('Pool under the seal',tuple(field(s,.677 if portrait else .745,.24 if portrait else .29,face_z+3.6)),'4FCFFF',69,1.45)



def air(s,a,portrait,logo):
    """Shadowed pools of cool light and haze inside the nave."""
    from gate_stage import lamp
    group('10 | 空气透光')
    fog=bpy.data.materials.new('The air after rain');fog.use_nodes=True
    net=fog.node_tree;net.nodes.clear()
    volume=net.nodes.new('ShaderNodeVolumeScatter')
    volume.inputs['Density'].default_value=.00182
    volume.inputs['Anisotropy'].default_value=.235
    volume.inputs['Color'].default_value=srgb('99BEF9')
    net.links.new(volume.outputs[0],net.nodes.new('ShaderNodeOutputMaterial').inputs['Volume'])
    case=box('Air in the gallery',(0,3.55,5.3),(25.0,16.14,10.72),fog,0);case.display_type='WIRE'
    lamp('The pale blue veil',tuple(logo.matrix_world.translation+V((0,.557,0))),'49CCFF',136,.64)
    lamp('Behind the brim',(-2.87,4.43,5.77),'429DDC',324,1.98)
    lamp('A distant candle',(2.49,4.45,1.61),'FFA140',42,.685)
    # Narrow tinted projector from the far clerestory.
    b=bpy.data.lights.new('High window','SPOT');b.energy=864;b.color=srgb('51B7ED')[:3]
    b.spot_size=R(41);b.spot_blend=.94;b.shadow_soft_size=.227
    l=obj('High window',b,(-5.11,4.0,8.1))
    l.rotation_euler=(V((-1.47,-1.459,.1))-l.location).to_track_quat('-Z','Y').to_euler()
    l.visible_glossy=False
    l.hide_render=True
    for o in list(s.objects):
        if o.type=='LIGHT' and o.name.startswith(('Behind the brim','A distant candle','The pale blue veil','High window','Pool under the seal','Blue pool behind the magician','A narrow shaft')):o.visible_glossy=False


def filename(layout):
    return ('01-横版4比3' if layout=='H' else '02-竖版3比4')+'-白袍法师-GPT-6.3-ASTRA'
def save_scene(s,layout):
    stamp=filename(layout)
    bpy.context.preferences.filepaths.save_version=0
    s['封面字样']='GPT 6.3 ASTRA'
    s['设计说明']='片头出场的下一步，白袍法师向前伸手。杖环随握柄定位，背后的标志与积木字是独立物体。'
    s['原始素材']='片头白袍法师、红宝石星杖、拱廊与星盘。字模沿用英文飞字。'
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                vp=area.spaces.active;vp.camera=s.camera
                vp.overlay.show_overlays=False;vp.region_3d.view_perspective='CAMERA'
                vp.shading.type='SOLID';vp.shading.color_type='MATERIAL'
    s.camera.data.show_passepartout=True;s.camera.data.passepartout_alpha=1
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16'
    last=s.render.filepath
    s.render.filepath='//重新渲染/'+stamp+'.png'
    bpy.ops.wm.save_as_mainfile(filepath=str(PROJ/(stamp+'.blend')),compress=True,relative_remap=False)
    s.render.filepath=last
def export_jpeg(s,layout):
    target=EXPORT/(filename(layout)+'.jpg')
    s.render.image_settings.file_format='JPEG';s.render.image_settings.color_mode='RGB'
    s.render.image_settings.quality=97
    solution=bpy.data.images.get('Render Result')
    solution.save_render(str(target),scene=s)
    if target.stat().st_size>1975000:
        for quality in (95,93,91):
            s.render.image_settings.quality=quality
            solution.save_render(str(target),scene=s)
            if target.stat().st_size<=1975000:break
    print('JPEG',target,s.render.image_settings.quality,target.stat().st_size,flush=True)

def render():
    version,pose,layout,res,sp,*options=st.read_args()
    portrait=layout=='V'
    s=st.init(1,1,mode='interior')
    from gate_stage import world,nave
    gpu=s.cycles.device=='GPU'
    world(s);nave(s)
    s.render.resolution_x=int(res) if not portrait else int(res)*3//4
    s.render.resolution_y=int(res) if portrait else int(res)*3//4
    s.render.resolution_percentage=100
    a=hero(s,pose)
    c=camera(s,a,portrait,pose)
    logo,letters=branding(s,a,portrait)
    stage(s,a)
    faceting(a)
    air(s,a,portrait,logo)
    bokeh(s,a,portrait,options[0] if options else 'traces')
    optics(s)
    s.cycles.volume_bounces=0
    if hasattr(s.cycles,'volume_step_rate'):s.cycles.volume_step_rate=1.42
    s.name='初见 · '+('竖版' if portrait else '横版')
    s.render.film_transparent=False;s.render.use_motion_blur=False
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    s.render.image_settings.color_depth='8';s.render.image_settings.compression=40
    s.cycles.device='GPU' if gpu else 'CPU'
    s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    if hasattr(s.cycles,'denoising_quality'):s.cycles.denoising_quality='HIGH'
    s.cycles.samples=int(sp);s.cycles.adaptive_threshold=.082 if int(sp)<24 else (.046 if int(sp)<50 else .017)
    s.cycles.adaptive_min_samples=3 if int(sp)<24 else (7 if int(sp)<50 else 14)
    s.cycles.seed=675
    s.render.dither_intensity=.62
    s.render.use_overwrite=True;s.render.use_persistent_data=False
    out=D/(version+'_'+pose+'_'+layout+'.png')
    if 'save' in options:out=PROJ/(filename(layout)+'.png')
    s.render.filepath=str(out)
    update()
    for name,o in [('face',a.head),('staff',a.source),('hand',a.hands[-1]),('floor',a.base),('logo',logo),('title',letters)]:
        print('PLACE',name,[round(v,3) for v in view(s,o.matrix_world.translation)],flush=True)
    stamp=time.monotonic()
    print('RENDER',s.name,len(s.objects),s.cycles.device,out.name,flush=True)
    if 'save' in options:save_scene(s,layout)
    bpy.ops.render.render(write_still=True)
    if 'save' in options:export_jpeg(s,layout)
    print('DONE',out.name,out.stat().st_size,round(time.monotonic()-stamp,2),flush=True)
if __name__=='__main__':render()
