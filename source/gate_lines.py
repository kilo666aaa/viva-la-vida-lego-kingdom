"""Speak the new introduction only. No music or video leaves the workstation."""
import asyncio,sys
from foreword_voice import record
LINES=[
('amu_hi','嘿！看这。',-8,2),
('amu_mv','我用 GPT 六点三 Astra，做了一个音乐 MV。',-2,-1),
('amu_model','所有场景，都是有真实建模的。',-3,1),
('amu_end','请大家慢慢欣赏吧。',-7,1),
('amu_hiB','嘿，看这！',-11,2),
('amu_mvB','我用 GPT 六点三 Astra 做了一个音乐 MV。',1,0),
('amu_modelB','这里的每个场景，都是一块一块建模搭出来的。',2,1),
('amu_endB','请大家，慢慢欣赏吧。',-7,2)]
async def main():
    for name,t,r,p in LINES:
        if sys.argv[1:] and name not in sys.argv[1:]:continue
        await record(name,t,'Yunxi',f'{r:+d}%',f'{p:+d}Hz')
if __name__=='__main__':asyncio.run(main())

