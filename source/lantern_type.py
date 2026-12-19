"""The private screening and the independent 59.5 second trail have separate end cards.
This one uses only the bridge stone and its three diagonal scratches from shot 01."""
import os,sys,math,random,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector as V
import studio as st
from studio import mat,root,group,box,star,light,at,key,obj,orb,TAU,srgb
from math import pi,sin,cos,exp
from book import ROOT
from sign_camera import pure,setlev,beam,shoot
from sign_clock import curve
BASE=ROOT/'work'/'lantern'
DIR=BASE/'type';DIR.mkdir(exist_ok=True,parents=True)
EXTRA=ROOT/'deliver'/'独立预告'
ART=EXTRA/'预告工程';ART.mkdir(exist_ok=True,parents=True)
TARGET=ART/'红宝石与片名.blend'
NT=67
def build(trial=False):
    s=st.init(1,NT,mode='interior')
    from cast import jewel
    from clockworks import phrase
    for o in list(s.objects):bpy.data.objects.remove(o,do_unlink=True)
    s.name='最后一块金砖  ·  桥心石'
    s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100
    s.render.image_settings.color_depth='16';s.render.image_settings.compression=38
    s.render.use_sequencer=False;s.render.use_compositing=False
    s.render.threads=7;s.render.threads_mode='FIXED';s.render.filepath='//镜头输出/f'
    s.render.dither_intensity=.08
    cy=s.cycles;cy.device='CPU';cy.samples=26;cy.use_adaptive_sampling=True;cy.adaptive_min_samples=4
    cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_use_gpu=False
    cy.use_animated_seed=False;cy.adaptive_threshold=.048;cy.seed=519
    cy.max_bounces=2;cy.diffuse_bounces=1;cy.glossy_bounces=2;cy.caustics_reflective=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.164
    t=s.world.node_tree;t.nodes.clear()
    bg=t.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=srgb('1F3356');bg.inputs[1].default_value=.091
    t.links.new(bg.outputs[0],t.nodes.new('ShaderNodeOutputWorld').inputs[0])
    group('01 | 按在桥上的那块砖')
    parent=root('最后一次落锁')
    brick=jewel(parent,(0,0,1.215),1.87)
    group('02 | 铸字')
    gold=mat('Ivory metal | 日照','FFE4AC',.719,.228,.657)
    pale=mat('Fine gold | 窗灯','F8D08C',.592,.249,.61)
    def engraved(name,face,tracking,width,height,ink,bevel):
        q=phrase(name,(0,0,0),1,ink,parent,tracking,face,.026,bevel)
        v=[p.co for p in q.data.vertices]
        x0=min(p.x for p in v);x1=max(p.x for p in v);y0=min(p.y for p in v);y1=max(p.y for p in v)
        sc=width/(x1-x0);q.scale=(sc,)*3;q.location=(-(x0+x1)/2*sc,.085,height-(y0+y1)/2*sc)
        print('LETTERING',name,len(v),width,sc*(y1-y0),flush=True)
        return q
    han=engraved('最后一块金砖','Source Han Serif SC Heavy (TrueType).ttf',1.22,7.965,-.284,gold,.0038)
    english=engraved('THE LAST GOLD BRICK','NotoSerif-Bold.ttf',1.52,5.059,-1.435,pale,.0062)
    group('03 | 细银流光')
    streak=light('金漆上缓过的窗',(0,-3.7,1.65),(0,0,1),175,'FFF5DD',1.62,'RECTANGLE',4.088)
    deck=light('暖天幕',(-2.13,-4.985,4.85),(0,0,.92),345,'FFF3DB',4.3,'RECTANGLE',1.932)
    lower=light('水面反光',(3.91,-3.54,-1.889),(0,0,.6),103,'A9D7FF',2.9,'RECTANGLE',.876)
    edge=light('后轮廓金边',(1.34,1.589,3.171),(0,0,1.338),218,'FFD07F',3.811,'RECTANGLE',1.605)
    for i in range(1,NT+1):
        k=curve((i-.5)/8)*(1-curve((i-53)/12))
        phase=curve((i-2)/40)
        v=V((-5.8+11.08*phase,-3.566,1.039+.388*sin(phase*3.14159)))
        key(streak,'location',v,i)
        key(streak,'rotation_euler',(V((v.x*.719,.0,.483))-v).to_track_quat('-Z','Y').to_euler(),i)
        key(streak.data,'energy',k*104,i);key(deck.data,'energy',k*315,i)
        key(lower.data,'energy',k*81,i);key(edge.data,'energy',k*239,i)
        setlev(beam(gold),i,k*.781);setlev(beam(pale),i,k*1.04)
        frac=1-curve((i-1)/13)
        overshoot=0 if i<13 else .047*exp(-.282*(i-13))*sin(.8*(i-13))
        at(brick,i,(0,0,1.201+frac*.522-overshoot),(6.68+17*frac,2.*sin(i*.086)*frac,-8.2*frac),1.89)
        at(parent,i,(0,0,-.045+.039*curve(i/63)),(0,0,0),1-.030*(1-curve((i+.7)/59)))
    group('04 | 河面残留的灯火')
    rng=random.Random(1268)
    for j in range(68):
        x0=rng.uniform(-5.95,5.95);z0=rng.uniform(-2.93,2.75)
        if (abs(x0)<4.39 and -1.972<z0<.672) or (abs(x0)<1.567 and z0>=.4):continue
        rz=rng.uniform(.0053,.017);v=rng.uniform(.078,.259);phi=rng.random()*TAU
        q,beam0=pure('留在风里的光·%02d'%j,rng.choice(['F6C17F','FFE0AB','ACEAFF']))
        if j%6==2:ob=star('被吹起的星屑',(0,0,0),rz*3.97,q,parent,4,.19,.016)
        else:ob=orb('灯芯',(0,0,0),rz,q,parent,n=9)
        for i in range(1,NT+1):
            a=i/24;lev=.631*curve(i/12)*(1-curve((i-33)/23))*(.592+.399*sin(4.118*a+phi))
            setlev(beam0,i,lev)
            at(ob,i,(x0+.118*sin(phi+2.49*a),.643,z0+v*a),(0,11*sin(phi+a),0),.723+lev*.67)
    group('00 | 摄影机')
    c=bpy.data.cameras.new('留住答案');c.type='ORTHO';c.ortho_scale=13.02;c.clip_start=.05;c.clip_end=91
    s.camera=obj('签名 · 影院',c,(0,-13,0),rot=(90,0,0))
    s.frame_set(24);bpy.context.view_layer.update()
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            space=a.spaces.active;space.camera=s.camera;space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False;space.shading.light='FLAT';space.shading.color_type='MATERIAL'
            space.shading.background_type='WORLD';s.world.color=(0,0,0)
    for f,label in [(1,'黑幕后'),(13,'金砖落位'),(25,'反光经过宝石'),(53,'归黑')]:s.timeline_markers.new(label,frame=f)
    for ft in list(bpy.data.fonts):
        if ft.users==0 and ft.name!='Bfont':bpy.data.fonts.remove(ft)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str((DIR/'test.blend') if trial else TARGET),compress=True,relative_remap=False)
    return s
if __name__=='__main__':
    cmd=sys.argv[sys.argv.index('--')+1]
    if cmd=='test':
        s=build(True);s.render.resolution_percentage=25;s.render.image_settings.color_depth='8';s.cycles.samples=12
        for i in [7,15,24,45,59]:shoot(s,i,DIR/f'test{i:02d}.png')
    elif cmd=='shoot':
        s=build()
        for i in [24,13]+[k for k in range(1,NT+1) if k not in [24,13]]:shoot(s,i,DIR/f'f{i:04d}.png')
    elif cmd in ['study','native']:
        bpy.ops.wm.open_mainfile(filepath=str(TARGET));s=bpy.context.scene
        s.cycles.use_denoising=False;s.cycles.samples=32;s.cycles.adaptive_threshold=.054
        s.cycles.adaptive_min_samples=4;s.cycles.max_bounces=2
        s.render.threads=6
        print('ACTUAL NEGATIVE',s.cycles.device,s.cycles.samples,s.render.resolution_x,s.render.resolution_y,flush=True)
        if cmd=='native':
            bpy.context.preferences.filepaths.save_version=0
            s['取样说明']='原生四千像素级渲染，金砖表面在后期局部处理反光杂点'
            bpy.ops.wm.save_as_mainfile(filepath=str(TARGET),compress=True,relative_remap=False)
        for i in ([24,13] if cmd=='study' else range(1,NT+1)):
            shoot(s,i,DIR/(('look%04d.png' if cmd=='study' else 'f%04d.png')%i))
    elif cmd=='resume':
        bpy.ops.wm.open_mainfile(filepath=str(TARGET));s=bpy.context.scene
        for i in range(1,NT+1):
            p=DIR/f'f{i:04d}.png'
            if not p.is_file() or p.stat().st_mtime_ns<TARGET.stat().st_mtime_ns:shoot(s,i,p)
    else:raise ValueError(cmd)
