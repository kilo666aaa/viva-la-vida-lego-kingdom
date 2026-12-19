"""Check the split-screen against both moving sources, avoiding the separator and caption footprints."""
from book import *
from cut import ff,probe
from reel import FILE,REEL,TOTAL,SOUND_IN
from reel_plan import boundaries
from verify import hash256
def pcm(p):
    return np.frombuffer(subprocess.check_output([ff,'-v','error','-xerror','-nostdin','-i',str(p),'-map','0:a:0','-ac','1','-ar','44100','-f','f32le','pipe:1']),dtype='<f4')
from conform_compare import decoded_frames,read
import cv2,numpy as np,json,subprocess
def check():
    base=list(decoded_frames(FILE))
    assert len(base)==TOTAL
    changes=[float(cv2.absdiff(base[i],base[i-1]).mean()) for i in range(1,len(base))]
    assert min(changes[:-48])>.01
    s=pcm(MUSIC);b=pcm(FILE);s=s[round((SOUND_IN-1)/24*44100):];matches=[]
    for at in [.61,4.12,8.4,14.32,18.27,23.17,31.54,36.7,42.4,44.61]:
        i=round(at*44100);w=2553;l=round(1.45*44100)
        c=cv2.matchTemplate(b[i-w:i+w+l].reshape(1,-1),s[i:i+l].reshape(1,-1),cv2.TM_CCOEFF_NORMED).ravel()
        matches.append([at,int(c.argmax()-w),round(float(c.max()),7)])
    assert all(abs(k[1])<=1 for k in matches)
    print('MUSIC',matches,flush=True)
    ma=[];offset=0
    for n,a,end,k,keys in REEL:
        count=end-a+1
        raw=subprocess.check_output([ff,'-v','error','-nostdin','-xerror','-ss',f'{(a-1)/24:.8f}','-threads','4','-i',str(OUT/BRANCHES[k]),'-map','0:v:0','-frames:v',str(count),'-vf','scale=384:216:flags=area,format=gray','-pix_fmt','gray','-f','rawvideo','pipe:1'])
        clean=np.frombuffer(raw,np.uint8).reshape(count,216,384)
        diffs=[[],[]];positions=[]
        for i in range(count):
            # A central band always excludes the small text at the top or bottom, and the moving edge.
            row=base[offset+i][59:157]
            x,y=boundaries(keys,a+i)
            l=round(x*384);r=round(y*384);grid=np.arange(384)
            right=(grid<=l-7)|(grid>=r+7)
            left=(grid>=l+7)&(grid<=r-7)
            if right.sum()>30:diffs[0].append([a+i,cv2.absdiff(clean[i][59:157],row)[:,right].mean().item()])
            if left.sum()>30 and (i%5==0 or i==count-1):
                p=ROOT/'work'/'plaster'/'final'/f'p{a+i:04d}.png'
                fr=read(p)
                y0=cv2.resize(fr,(384,216),interpolation=cv2.INTER_AREA).astype('f')
                grey=(y0[:,:,0]*.0722+y0[:,:,1]*.7152+y0[:,:,2]*.2126).round().astype('uint8')
                diffs[1].append([a+i,cv2.absdiff(grey[59:157],row)[:,left].mean().item()])
        for kind,d in zip(['master','clay'],diffs):
            assert d
            item=dict(scene=n,plate=kind,visible_test_frames=len(d),mean_luma_error=round(float(np.mean([v for f,v in d])),4),peak_error_frame=max(d,key=lambda x:x[1]))
            print(item,flush=True)
            ma.append(item)
        offset+=count
    assert offset==TOTAL
    test={'file':FILE.name,'sha256':hash256(FILE),'decoded_frames':len(base),'duration':round(TOTAL/24,6),'minimum_motion_before_fade':round(min(changes[:-48]),4),'audio_matches_at_44100':matches,'plate_checks':ma}
    (CHECK/'幕后成片检查.json').write_text(json.dumps(test,ensure_ascii=False,indent=2),encoding='utf8')
    assert max(v['mean_luma_error'] for v in ma)<3
    print('MAKING OF VERIFIED')
if __name__=='__main__':check()

