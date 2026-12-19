"""Editorial making-of. Compare an animated workbench pass and the finished render at the same source frame.
The reveal is an animated vector matte. No scaling, interpolation or retiming of the animation.
"""
import sys,subprocess,os,json,math
from pathlib import Path
from book import ROOT,OUT,BRANCHES,MUSIC,CHECK
from cut import ff,probe
from reel_plan import REEL,TOTAL,SOUND_IN,ranges,boundaries,visible
D=ROOT/'work'/'process'
D.mkdir(exist_ok=True,parents=True)
FILE=OUT/'06-最后一块金砖-从模型到成片.mp4'
HEADER="""[Script Info]
Title: The Last Gold Brick / Matched Camera
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: None
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: V,Arial,32,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: S,Bahnschrift,26,&H00A4DBFF,&H00A4DBFF,&H00140F09,&H70120D09,-1,0,0,0,100,100,2.15,0,1,0,1.15,7,0,0,0,1
Style: Z,Microsoft YaHei,51,&H00F7FCFF,&H00F7FCFF,&H00140F09,&H700C0A08,-1,0,0,0,100,100,1.0,0,1,0,1.35,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def when(f):
    ct=max(0,round((f-.5)*100/24))
    return f'{ct//360000}:{ct//6000%60:02d}:{ct//100%60:02d}.{ct%100:02d}'
def cue(layer,a,b,style,text):
    return f'Dialogue: {layer},{when(a)},{when(b)},{style},,0,0,0,,{text}\n'
def polygon(l,r,tilt=35):
    return f'm {l+tilt} 0 l {r+tilt} 0 {r-tilt} 1080 {l-tilt} 1080'
def surface(l,r,co='FFFFFF',alpha='00',tilt=35):
    clip=polygon(l,r,tilt)
    return r'{\an7\pos(0,0)\p1\bord0\shad0\1c&H'+co+r'&\1a&H'+alpha+r'&\clip('+clip+r')}m 0 0 l 1920 0 1920 1080 0 1080'
def labels():
    # Source scene and a single observation. Keep the centre of the screen clear throughout.
    annotations=[
    (0,81,'01    /    03_COURT', '从国王身前拉到王宫全景',False),
    (87,245,'02    /    03_FLIGHT','沿运河俯冲，落到炼金摊前',False),
    (252,332,'03    /    10_GUILD','眼睛、鸟喙和双翼各自运动',False),
    (336,415,'04    /    11_GALE','小鸟一振翅，巨龙接上下一拍',False),
    (420,498,'05    /    17_BRIDGE','断桥从水面一块块拼回去',False),
    (562,652,'06    /    18_HEAL','每个字母都由立体积木拼成',True),
    (701,835,'07    /    19_RETURN  +  19_CODA','从甲板到群山，18.7 秒一镜到底',False)]
    result=[]
    for start,end,line,title,top in annotations:
        y=74 if top else 913
        # Use a soft optical backing instead of an opaque subtitle box.
        fy=-110 if top else 878
        fy2=242 if top else 1190
        backing=r'{\an7\pos(-155,'+str(fy)+r')\fad(210,288)\p1\1c&H180F08&\1a&H40&\bord0\shad0\blur81}m 0 0 l 942 0 942 '+str(fy2-fy)+' 0 '+str(fy2-fy)
        result.append(cue(3,start,end,'V',backing))
        result.append(cue(4,start,end,'S',r'{\fad(186,248)\pos(84,'+str(y)+r')\blur0.25}'+line+'    ·    BLENDER'))
        result.append(cue(4,start+1,end,'Z',r'{\fad(210,251)\pos(82,'+str(y+36)+r')\blur0.19}'+title))
    return ''.join(result)
def generate():
    ma=[HEADER];line=[HEADER];i=0;source=[]
    for (n,a,b,vid,keys),(src,lo,hi) in zip(REEL,ranges()):
        source.append(dict(source=n,start_inclusive=a,end_inclusive=b,model_start=lo,model_end=hi,edit_in=i+1,edit_out=i+b-a+1,picture=BRANCHES[vid]))
        for f in range(a,b+1):
            x,y=boundaries(keys,f);l=round(x*1920);r=round(y*1920)
            if visible(keys,f):
                ma.append(cue(0,i,i+1,'V',surface(l,r)))
                for pos in [l,r]:
                    if -42<pos<1962:
                        line.append(cue(1,i,i+1,'V',surface(pos-3,pos+3,'20160F','62')))
                        line.append(cue(2,i,i+1,'V',surface(pos-1,pos+1,'A3DAFF','06')))
            i+=1
    assert i==TOTAL
    (D/'matte.ass').write_text(''.join(ma),encoding='utf8')
    (D/'label.ass').write_text(''.join(line)+labels(),encoding='utf8')
    (CHECK/'幕后时间线.json').write_text(json.dumps({'fps':24,'frames':i,'music_first_frame':SOUND_IN,'music_last_frame':5795,'takes':source},ensure_ascii=False,indent=2),encoding='utf8')
def render(limit=TOTAL,preview=False):
    generate()
    args=[ff,'-hide_banner','-y','-loglevel','error','-nostdin','-xerror','-filter_complex_threads','6']
    layers=[];stacks=[];seq=[];nc=0
    for j,((n,a,b,vid,keys),(src,lo,hi)) in enumerate(zip(REEL,ranges())):
        if nc>=limit:break
        dt=b-a+1
        # Cut at the original PTS. Padding in the fully masked zone never reaches screen.
        args+=['-ss',f'{(a-1)/24:.8f}','-t',f'{(dt+.01)/24:.8f}','-threads','2','-i',str(OUT/BRANCHES[vid])]
        args+=['-framerate','24','-start_number',str(lo),'-t',f'{(hi-lo+1+.01)/24:.8f}','-threads','2','-i',str(ROOT/'work'/'plaster'/'final'/'p%04d.png')]
        layers.append(f'[{2*j}:v]trim=end_frame={dt},setpts=N/(24*TB),setsar=1,format=yuv420p[v{j}]')
        layers.append(f'[{2*j+1}:v]trim=end_frame={hi-lo+1},setpts=N/(24*TB),setsar=1,format=rgb24,tpad=start={lo-a}:stop={b-hi}:start_mode=clone:stop_mode=clone[p{j}]')
        stacks.append(f'[v{j}]');seq.append(f'[p{j}]')
        nc+=dt
    k=len(seq)
    args+=['-ss',f'{(SOUND_IN-1)/24:.9f}','-i',str(MUSIC)]
    layers += [''.join(stacks)+f'concat=n={k}:v=1:a=0,trim=end_frame={limit},settb=1/24,setpts=N,scale=in_color_matrix=bt709:out_range=full,format=rgb24[film]',
        ''.join(seq)+f'concat=n={k}:v=1:a=0,trim=end_frame={limit},settb=1/24,setpts=N,format=rgb24[sculpt]',
        f'color=c=black:s=1920x1080:r=24:d={limit/24+.03:.6f},format=rgb24,ass=matte.ass,format=gray[mask]',
        '[sculpt][mask]alphamerge=shortest=1[clay]',
        '[film][clay]overlay=format=rgb:shortest=1,ass=label.ass,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[out]']
    (D/'composite.ffgraph').write_text(';\n'.join(layers),encoding='utf8')
    target=(D/'rough.mp4') if preview else FILE
    args+=['-/filter_complex','composite.ffgraph','-map','[out]','-map',f'{k*2}:a:0','-af','afade=t=in:st=0:d=0.075','-t',f'{limit/24:.8f}',
      '-metadata','title=最后一块金砖 · 从模型到成片','-metadata','comment=Blender 5.3 | Matched camera and animation passes',
      '-c:v','libx264','-preset','fast' if preview else 'slow','-threads','8','-crf','16' if preview else '14','-g','48','-r','24','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','320k','-movflags','+faststart',str(target)]
    result=subprocess.run(args,cwd=D,check=True)
    info=json.loads(subprocess.check_output([probe,'-v','error','-show_entries','stream=codec_name,width,height,nb_frames,start_time,duration,r_frame_rate,sample_rate,channels:format=duration,size','-of','json',str(target)]))
    print(info,flush=True)
    assert int(info['streams'][0]['nb_frames'])==limit
    subprocess.run([ff,'-v','error','-nostdin','-xerror','-i',str(target),'-f','null','NUL'],check=True)
    return info
if __name__=='__main__':
    if len(sys.argv)>1:render(int(sys.argv[1]),True)
    else:render()

