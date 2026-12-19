"""An unbroken, full-colour group take with the theatrical wing and clay layers turned off."""
from greeting import *
A=32;B=143;COUNT=B-A+1
STUDY=LOOK/'01A-全城挥手-纯群像-原生4K.mp4'
def cast(f):
    im,row=local_img(f,'ensemble')
    return tone(im),[row]
def make():
    assert all(png_ok(W/'ensemble'/f'f{i:04}.png') for i in range(A,B+1))
    encode_part('curtain_call',A,B,cast,13)
    seg=W/'curtain_call.wav'
    start=round((179+A-1)*44100/24)
    end=start+round(COUNT*44100/24)
    subprocess.run([ff,'-v','error','-xerror','-nostdin','-y','-i',str(W/'welcome.wav'),
        '-af',f'atrim=start_sample={start}:end_sample={end},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=.22'.replace('d=.22','d=0.22'),
        '-c:a','pcm_s16le',str(seg)],check=True)
    join('curtain_call',[(W/'curtain_call.mp4',COUNT)],seg,STUDY,'The Last Gold Brick | A wave from everybody | Native UHD')
    from audit_cut import audit
    audit('wave')
if __name__=='__main__':make()

