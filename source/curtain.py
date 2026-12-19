"""A hand that gave commands learns to wait. The last shot leaves the old stone in the bridge.
The close-up and the theatre are new Blender rolls. No scaled, repeated or reversed frames.
"""
from greeting import *
from sign_clock import N_SIGN
ENDCARD=LOOK/'03-下一块积木-电影尾声-原生4K.mp4'
# In / out are inclusive in both clocks.
REPRISE=[
 (1,16,'body',323,'王的目光'),
 (17,58,'body',1215,'俯瞰众人'),
 (59,130,'body',5001,'谁来做决定'),
 (131,243,'breath',1,'等孩子点头'),
 (244,323,'body',213,'一个人的王冠'),
 (324,396,'body',5114,'所有人的桥'),
 (397,720,'town',1,'下一块积木')]
def rolls(f):
    for a,b,source,start,title in REPRISE:
        if a<=f<=b:return source,start+f-a
    raise ValueError(f)
def view(f):
    source,k=rolls(f)
    if source=='body':im,asset=load_frame(k,False)
    else:
        raw,asset=local_img(k,source);im=tone(raw)
    if f<=13:
        # The long song ends in black. The first toll of the coda returns a single face.
        im=cv2.convertScaleAbs(im,alpha=.014+.986*ramp(f,1,13))
    if f>698:im=cv2.convertScaleAbs(im,alpha=1.-ramp(f,698,719))
    return im,[asset]
def export_plan():
    assert [a for a,b,s,i,t in REPRISE]==[1]+[b+1 for a,b,s,i,t in REPRISE[:-1]]
    assert REPRISE[-1][1]==N_TAIL==720
    with (INFO/'电影尾声剪辑表.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        w=csv.writer(handle);w.writerow(['镜头','尾声首帧','尾声尾帧','电影首帧','电影尾帧','来源','来源帧首','来源帧尾'])
        for a,b,src,i,title in REPRISE:w.writerow([title,a,b,N_HEAD+END+a,N_HEAD+END+b,src,i,i+b-a])
        w.writerow(['黑幕后星印重现 · GPT 6.3 ASTRA',N_TAIL+1,N_TAIL+N_SIGN,N_HEAD+END+N_TAIL+1,N_HEAD+END+N_TAIL+N_SIGN,'signet',1,N_SIGN])
def prepare():
    export_plan()
    missing={}
    for f in range(1,N_TAIL+1):
        s,k=rolls(f)
        p=FILES[False][k] if s=='body' else W/s/f'f{k:04d}.png'
        if not png_ok(p):missing[s]=missing.get(s,0)+1
    print('Missing exposures',missing,flush=True)
    return missing
def finish():
    assert not prepare()
    encode_part('epilogue',1,N_TAIL,view,13)
    join('epilogue',[(W/'epilogue.mp4',N_TAIL),(W/'signet.mp4',N_SIGN)],W/'epilogue_signed.wav',ENDCARD,'The Last Gold Brick | In the pause | Native UHD')
if __name__=='__main__':
    if 'finish' in sys.argv:finish()
    else:prepare()

