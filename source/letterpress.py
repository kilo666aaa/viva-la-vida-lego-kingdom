"""Orthographic sprite proofs for the subtitle edition only.
The 3-D alphabet shares the exact stroke, moulding, bevel and stud builder of the world-space lyric models.
"""
import os,bpy,sys,json,string,math,time,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from uhd_book import ROOT,INFO,QC
from studio import root,box,mat,group,cam,at,sunlight,light
OUT=INFO/'积木英文'
OUT.mkdir(exist_ok=True,parents=True)
W=384
COLS=8
CELL=12.54
ALPH=string.ascii_uppercase+"'?,.!-"
assert len(ALPH)==32
def alphabet():
    s=st.init(1,1,mode='interior')
    import letters as L
    L.SHAPES.update({
       "'":(.689,[[(.483,6.214),(.477,5.439),(-.076,4.697)]]),
       '?':(4.137,[[(.001,5.077),(.903,6.002),(3.019,6.002),(4.137,4.945),(4.137,3.738),(2.133,2.49),(2.133,2.081)],[(2.133,.019),(2.133,-.089)]]),
       ',':(.799,[[(.574,.254),(.57,-.184),(-.014,-.655)]]),
       '.':(.152,[[(0,.034),(.152,.034)]]),
       '!':(.258,[[(.126,6.021),(.126,2.38)],[(.126,.088),(.126,-.005)]]),
       '-':(2.334,[[(.001,2.591),(2.334,2.591)]])})
    for o in s.objects:
        if o.type=='LIGHT':o.hide_render=True
    s.render.film_transparent=True
    slots=[]
    for pal,(rule,on) in enumerate([('pennant',False),('pennant',True),('wind',True)]):
        mats=L.palette0(rule)
        group(['01 | Milk glass','02 | Afternoon gold','03 | Arctic light'][pal])
        for i,letter in enumerate(ALPH):
            r=pal*4+i//8;c=i%8
            x=(c-3.5)*CELL;z=(5.5-r)*CELL
            rig=root('Plate | '+letter,(x,0,z),rot=(-6.579,0,2.987))
            cut,seams=L.engrave(letter,rig,mats,on,308+i,rule)
            slots.append(dict(c=letter,pal=pal,row=r,col=c,adv=L.SHAPES[letter][0],beams=len(seams)))
    group('05 | Copy stand')
    k=cam('The compositor • orthographic',[(1,(0,-149,0),(0,0,0),50,0,149,8)])
    k.data.type='ORTHO';k.data.dof.use_dof=False
    k.data.ortho_scale=CELL*12;k.data.clip_end=500
    sunlight('Top left',(-.53,-1,.929),3.516,'FFF4E3',6.089)
    sunlight('Fill',(.79,-.624,.221),1.065,'BDD4FF',12.203)
    sunlight('Gilded edge',(.05,.26,.99),2.417,'FFD780',5.099)
    s.render.resolution_x=COLS*W;s.render.resolution_y=12*W;s.render.resolution_percentage=100
    s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=32
    s.render.filepath='//移动字模.png';s.render.use_overwrite=True
    s.cycles.adaptive_threshold=.057;s.cycles.samples=12;s.cycles.adaptive_min_samples=4
    s.cycles.max_bounces=2;s.cycles.device='CPU';s.render.threads_mode='FIXED';s.render.threads=6
    s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.render.use_motion_blur=False
    bpy.context.preferences.filepaths.save_version=0
    for scr in bpy.data.screens:
        for ar in scr.areas:
            if ar.type=='VIEW_3D':
                v=ar.spaces.active;v.overlay.show_overlays=False;v.region_3d.view_perspective='CAMERA'
                v.shading.type='SOLID';v.shading.color_type='MATERIAL'
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'英文积木字模.blend'),compress=True,relative_remap=False)
    s.render.filepath=str(OUT/'移动字模.png')
    (OUT/'排字坐标.json').write_text(json.dumps(dict(cell=CELL,px=W,atlas=slots,renderer='Blender Cycles',source='source/letters.py'),indent=1),encoding='utf8')
    print('NEW ALPHABET',len(slots),len(s.objects),flush=True)
    bpy.ops.render.render(write_still=True)
    print('PRINTED',s.render.filepath,flush=True)
if __name__=='__main__':alphabet()

