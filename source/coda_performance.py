"""The same wizard comes back to speak. Edit in pauses only, at the original speed.
Seconds in rows are absolute in the selected continuous source, then its offset in the coda.
The score and effects use the exact same seed, tempo, pitches and sync as the first print.
"""
from resonance import *
from gate_audio import fit
from gate_casting import loudness
import hashlib,csv,shutil
CREDIT='Fish Audio · 陈平安2.0（Drama 3，片尾第一条）'
VOICE='陈平安2.0'
TAKE='d3b0c5353b14fa3af166f25ebd28c8025fba0fde27319f7e59cd91b4c67dbeac'
INTRO_TAKE='1d9858ce9f9132e75f2b2e38dab62124fe676583d1eec4b94af7a316526805b6'
SOURCE=ROOT/'work'/'gate'/'casting'/'originals'/(TAKE[:16]+'.mp3')
STUDIO=ROOT/'work'/'gate'/'ending'
STUDIO.mkdir(parents=True,exist_ok=True)
SHA=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# src in/out, sync, trim dB, breath-automation windows in original time, heard words
EDIT=[
 (0.,1.83,.315,3.88,[],[('他曾经号令山海。',.12,1.51)]),
 (2.10,5.15,.13,5.05,[(2.915,3.304,-5.65)],[('最后，',2.34,2.75),('却在等一个孩子点头。',3.40,4.72)]),
 (5.405,8.97,-.06,3.9,[(5.41,5.948,-5.3)],[('我最想拍的，',6.03,6.84),('就是他停下来的那一秒。',7.27,8.62)]),
 (9.07,13.067,.195,3.12,[(9.16,9.505,-4.6)],[('一块砖，',9.59,10.19),('嵌进王冠，',10.52,11.4),('就属于一个人。',11.89,12.84)]),
 (13.244,16.356,.136,2.875,[(13.28,13.631,-5.15)],[('放回桥上，',13.67,14.52),('就属于每一个人。',14.99,16.16)]),
 (16.627,19.522,-.04,4.10,[(16.718,17.196,-6.8)],[('GPT 六点三',17.28,18.27),(' Astra 发布之后，',18.39,19.39)]),
 (19.699,23.424,-.19,4.06,[(19.73,19.947,-4.5),(20.64,20.944,-5.75)],[('我相信，',20.01,20.48),('人类的新时代',21.01,22.07),('已经开始了。',22.39,23.28)]),
 (23.536,25.98,-.20,4.34,[],[('AI，',23.75,24.20),('给了我们无限的可能。',24.56,25.84)]),
 (26.404,27.887,-.607,3.91,[(26.410,26.821,-7.1)],[('下一块积木，',26.89,27.77)]),
 (28.129,29.403,-.793,3.91,[],[('你想放在哪儿？',28.29,29.07)])
]
def transcript():return ''.join(LIST[k][0] for f,k in outside)
def make(dst=STUDIO,meta=STUDIO):
    assert SHA(SOURCE)==TAKE
    assert SHA(SOURCE.with_name(INTRO_TAKE[:16]+'.mp3'))==INTRO_TAKE
    raw=readwav(SOURCE)[:,0].astype(np.float64)
    assert abs(len(raw)/S-29.466)<.004
    g=Stage(30,813);g.outro();g.room()
    sheet=[];last=0;prior=0;sub=[]
    for ix,(beg,stop,offset,dbgain,dips,marks) in enumerate(EDIT,1):
        lo=round(beg*S);hi=round(stop*S);i=round((beg+offset)*S)
        assert 0<=prior<=lo<hi<=len(raw) and last<=i and i+hi-lo<=S*30,(ix,lo,hi,i,last)
        if lo>prior:assert np.abs(raw[prior:lo]).max()<.002,('cut',ix,np.abs(raw[prior:lo]).max())
        last=i+hi-lo;prior=hi
        clip=raw[lo:hi].copy()
        for a,b,d in dips:
            assert not any(a<end and b>start for text,start,end in marks)
            start=round(a*S)-lo;end=round(b*S)-lo
            assert 0<=start<end<len(clip)
            t=np.arange(end-start)/S
            clip[start:end]*=10**(d*taper(t,.041,.047)/20.)
        ramp=round(S*.009)
        assert np.abs(clip[:ramp]).max()<.002 and np.abs(clip[-ramp:]).max()<.002
        w=np.sin(np.linspace(0,np.pi/2,ramp))**2
        clip[:ramp]*=w;clip[-ramp:]*=w[::-1];clip*=10**(dbgain/20.)
        g.put('voice',i/S,clip,1.,0.,0.)
        words=[]
        for label,x,y in marks:
            assert beg<x<y<stop
            a=round(x*S)-lo;b=round(y*S)-lo
            assert np.max(np.abs(clip[a:b]-(raw[lo+a:lo+b]*10**(dbgain/20))))<1.e-10
            words.append([label,round(a/S,6),round((b-a)/S,6)])
            sub.append((round((a+i)/S,5),round((b+i)/S,5),label.strip(),ix))
        sheet.append(dict(id='Chen-return-%02d'%ix,speaker=CREDIT,spoken=''.join(w[0] for w in marks),
          source_in_s=beg,source_out_s=stop,source_range_samples=[lo,hi],start_sample=i,
          frame_zero_based=int(i*24//S),tempo=1.,gain_db=dbgain,breath_windows=dips,
          words=words,last_word_s=round(sum(words[-1][1:]),6),original_file_sha256=TAKE))
    assert ''.join(r['spoken'] for r in sheet)==transcript()
    assert max(abs(raw[prior:]))<.002
    v=g.tracks['voice'];score=g.tracks['score'];fx=g.tracks['foley'];space=g.tracks['echo']
    env=np.asarray([np.sqrt(np.mean(seg[:,0]**2)) for seg in np.array_split(v,1200)])
    a=np.convolve(env,np.hanning(19)/9,mode='same')
    duck=np.interp(np.arange(len(v))/(S/40),np.arange(len(a))+.5,a).clip(0,.108)[:,None]/.108
    # No old voice or voice reverb in the room stem. Preserve the old musical density.
    bed=(score*(1.21-.368*duck)+fx*(1.-.22*duck)+space)*1.042
    tail=round(S*1.04);bed[-tail:]*=fade(np.arange(tail)[::-1]/tail,1)[:,None]
    voice=v.copy()
    result=fit(voice+bed,level=.885)
    assert np.isfinite(result).all() and len(result)==30*S and not v[round(28.95*S):].any()
    levels={}
    for role,buf in [('voice',voice),('stage',bed),('final',result)]:
        p=dst/f'epilogue_{role}.wav'
        assert max(abs(buf.ravel()))<.998
        write(p,buf);levels[role]=dict(**loudness(p),sha256=SHA(p))
        print(role,levels[role],flush=True)
    spec=dict(credit=CREDIT,voice=VOICE,head_name=VOICE,model='Fish Audio Drama 3',web_speed=1.,web_volume=0,
       continuous_take=True,script=transcript(),pitch_shift=0.,rate=S,channels=2,
       head_original_sha256=INTRO_TAKE,source_sha256=TAKE,levels=levels,score_seed=813,
       sample_count=len(result),old_voice_used=False,source_duration=len(raw)/S,
       first_word_s=sub[0][0],last_word_s=sub[-1][1],phrase_times=sub)
    for p,dat in [(meta/'epilogue_voice.json',sheet),(meta/'片尾同声复核.json',spec)]:
        p.write_text(json.dumps(dat,indent=1,ensure_ascii=False),'utf8')
    with (dst/'法师回声-片尾对白时间.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        writer=csv.writer(handle);writer.writerow(['片尾入点秒','片尾出点秒','对白','分段','正片入点秒','正片出点秒'])
        for x,y,label,part in sub:writer.writerow([x,y,label,part,f'{6323/24+x:.5f}',f'{6323/24+y:.5f}'])
    print('WIZARD',spec['first_word_s'],spec['last_word_s'],len(result),round(np.max(abs(result)),5),flush=True)
    return result
def commit():
    return make(A,QC)
if __name__=='__main__':
    make()
