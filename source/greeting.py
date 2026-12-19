"""A walk in the dark • the spell • kick through the lock • a first-person landing.
Only native 4K camera passes from the five new Blender files are read here."""
from uhd_encode import *
from overture import W,LOOK,encode_part,smooth
from foyer_sound import N_HEAD,N_CALL,N_TAIL
from gate_timing import *
from gate_route import CLOCK_SHIFT,FIRST as AIR_START
from gate_finish import segment,enrich
from math import cos,sin,exp,pi
from functools import lru_cache
EARLY=LOOK/'00-白袍法师出场与施法-原生4K.mp4'
FILM=DEST/'00-最后一块金砖-电影版-原生4K.mp4'
PREVIEW=LOOK/'01-白袍法师与魔法门-独立片头-无配乐-原生4K.mp4'
FOREWORD=LOOK/'02-第一幕-从魔法门到月下双龙-原生4K.mp4'
def local_img(f,group,alpha=False):
    p=W/group/f'f{f:04d}.png'
    if alpha:
        assert png_ok(p),p
        vec=np.fromfile(str(p),np.uint8)
        im=cv2.imdecode(vec,cv2.IMREAD_UNCHANGED)
        assert im.shape==(2160,3840,4),p
        h=hashlib.sha256(vec).hexdigest()
    else:im,h=rawfile(p)
    return im,[p.relative_to(ROOT).as_posix(),h]
def ramp(x,t0,t1):return smooth((x-t0)/(t1-t0))
def plate(i):
    k=segment(i)
    front,record=local_img(i,k,True)
    refs=[record];back=None
    if i>=AIR_START:
        back,city=local_img(i+CLOCK_SHIFT,'kingdom_pov',False)
        refs.append(city)
    return enrich(i,front,back),refs
def welcome(i):
    assert 1<=i<=N_CALL
    return plate(i)
def workshop(i):
    assert N_CALL<i<=N_HEAD
    return plate(i)
def ready(a,b):
    # A Blender session keeps its loaded scene in memory. Reject the entire old
    # take even for images saved after a new .blend was put in place.
    generations={}
    for key,(start,end,_,name,_) in SHOTS.items():
        if end<a or start>b:continue
        scene=INFO/'片头片尾三维'/('序幕 '+name+'.blend')
        frame0=W/key/f'f{start:04d}.png'
        if not scene.is_file() or not png_ok(frame0):return False
        gen=scene.stat().st_mtime_ns
        if frame0.stat().st_mtime_ns<=gen:return False
        generations[key]=gen
    for i in range(a,b+1):
        key=segment(i);fg=W/key/f'f{i:04d}.png'
        if not png_ok(fg) or fg.stat().st_mtime_ns<=generations[key]:return False
        if i>=AIR_START and not png_ok(W/'kingdom_pov'/f'f{i+CLOCK_SHIFT:04d}.png'):return False
    return True
def showfirst():
    join('welcome',[(W/'welcome.mp4',N_CALL)],W/'welcome.wav',EARLY,'白袍法师 | 嘿，看这！ | Native UHD')
def finish_head():
    cards=[(W/'welcome.mp4',N_CALL),(W/'workshop.mp4',N_HEAD-N_CALL)]
    join('prologue',cards,INFO/'片头片尾声音'/'overture_final.wav',PREVIEW,'穿过魔法门 · 片头 | Native UHD')
def main():
    for t in sys.argv[1:]:
        if t=='welcome':
            assert ready(1,N_CALL)
            encode_part('welcome',1,N_CALL,welcome,13)
            showfirst()
        elif t=='workshop':
            assert ready(N_CALL+1,N_HEAD)
            encode_part('workshop',N_CALL+1,N_HEAD,workshop,13)
            finish_head()
        elif t=='head':finish_head()
        elif t=='early':showfirst()
        elif t=='check':print(ready(1,N_CALL),ready(N_CALL+1,N_HEAD))
        else:raise ValueError(t)
if __name__=='__main__':main()

