from amber_book import *
from uhd_book import MUSIC
from cut import ff
import subprocess,wave,numpy as np
hz=16000
pcm=np.frombuffer(subprocess.check_output([ff,'-v','error','-i',str(MUSIC),'-ar',str(hz),'-ac','1','-f','s16le','pipe:1']),'<i2').astype(np.float32)
for slot in range(4):
    data=[]
    for i in range(slot*11,(slot+1)*11):
        at=round(CAL[i]*hz)
        sample=pcm[at-7600:at+12400].copy()
        l=np.arange(670)/hz
        sample[7600:8270]+=11900*np.sin(l*np.pi*2*1760)*np.exp(-l*68)
        data.extend((sample[:7600],np.zeros(2400),sample[7600:7600+7800],np.zeros(3500)))
    path=ROOT/'work'/f'sync{slot}.wav'
    with wave.open(str(path),'wb') as out:
        out.setparams((1,2,16000,0,'NONE','NONE'))
        out.writeframes(np.clip(np.concatenate(data),-32767,32767).astype('<i2').tobytes())
