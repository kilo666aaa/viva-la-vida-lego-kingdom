"""Render the portrait and landscape key art as separately composed, single-frame movie gates."""
import json,sys,subprocess,os,shutil
from pathlib import Path
from cut import ff,probe
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier';P=W/'press'
D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'/'封面原稿'
O=R/'deliver'/'幕后花絮'/'抖音成片'
D.mkdir(parents=True,exist_ok=True);O.mkdir(parents=True,exist_ok=True)
config=json.loads((P/'list.json').read_text(encoding='utf8'))
def frame(d,f):
    return (R/'work'/'large_format'/'clean'/'03_court'/f'f{f:04d}.png') if d=='beauty' else R/'work'/'premiere'/'clay'/f'p{f:04d}.png'
for name,w,h,f,split,roll,y,tw in config:
    if len(sys.argv)>1 and name not in sys.argv:continue
    srcs=[frame('beauty',f),frame('clay',f),P/(name+'-matte.png'),P/(name+'-ink.png'),W/'title-die.png']
    out=P/(name+'.png')
    x=(3840-w)//2;titwidth=round(w*tw/2)*2
    cmd=[str(ff),'-nostdin','-loglevel','error','-y','-filter_complex_threads','2']
    for fp in srcs:cmd.extend(['-threads','1','-i',str(fp)])
    fg=(f'[0:v]crop={w}:{h}:{x}:0,format=gbrp[king];[1:v]crop={w}:{h}:{x}:0,format=gbrp[clay];'
        f'[2:v]format=gbrp[matte];[king][clay][matte]maskedmerge[m];[m][3:v]overlay=0:0:format=rgb[stage];'
        f'[4:v]scale={titwidth}:-2:flags=lanczos,format=rgba[die];[stage][die]overlay=(W-w)/2:{round(h*y)}-h/2:format=rgb,format=rgb24[out]')
    subprocess.run(cmd+['-filter_complex',fg,'-map','[out]','-frames:v','1','-threads','2','-compression_level','4',str(out)],check=True)
    subprocess.run([str(ff),'-nostdin','-loglevel','error','-y','-threads','2','-i',str(out),'-vf','scale='+('375:-2' if name.startswith('V') else '520:-2'),'-q:v','2','-frames:v','1',str(P/(name+'-small.jpg'))],check=True)
    print(name,out.stat().st_size,flush=True)
    if 'publish' in sys.argv:
        label='03-从白模到王国-竖封面-3比4' if name.startswith('V') else '04-从白模到王国-横封面-4比3'
        shutil.copyfile(out,D/(label+'.png'));dst=O/(label+'.jpg')
        for quality in range(2,8):
            subprocess.run([str(ff),'-nostdin','-loglevel','error','-y','-threads','2','-i',str(out),'-vf','format=yuvj444p','-q:v',str(quality),'-frames:v','1',str(dst)],check=True)
            if dst.stat().st_size<=1950000:break
        inf=json.loads(subprocess.check_output([str(probe),'-v','error','-show_streams','-of','json',str(dst)]))['streams'][0]
        assert (inf['width'],inf['height'])==(w,h) and dst.stat().st_size<2*1024**2
        print('READY',dst.name,w,h,dst.stat().st_size,'q',quality,flush=True)
