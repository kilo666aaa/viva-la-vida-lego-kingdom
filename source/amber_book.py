"""The supplied FLAC. Musical intervals stay free of explanatory subtitles.
Times are measured in seconds from the first PCM sample, then quantised once to the 24 fps camera roll."""
from dataclasses import dataclass
from uhd_book import FPS,ROOT,END,DEST,INFO
import json
CAL=[12.94,16.51,19.54,23.45,
     40.74,44.39,47.55,51.33,54.46,58.21,61.27,65.26,
     69.25,72.67,76.17,79.32,83.02,86.60,89.87,93.17,
     110.22,113.99,117.00,120.85,124.04,127.86,130.99,134.78,
     138.81,142.23,145.71,148.89,152.60,156.09,159.39,162.73,
     194.45,197.89,201.36,204.55,208.24,211.77,215.06,218.35]
ENDS={4:26.96,20:97.19,36:166.67,44:222.89}
# Character spacing in the video is designed separately from plain-text SRT.
WORDS=[
    ('我曾君临天下','天下'),
    ('我一声令下　海潮便翻涌','海潮'),
    ('如今清晨　我独自醒来','独自'),
    ('清扫着曾属于我的街巷','街巷'),
    ('我曾掷下命运的骰子','骰子'),
    ('看见敌人眼里的恐惧','恐惧'),
    ('听人群齐声高唱','高唱'),
    ('旧王已死　新王万岁','新王万岁'),
    ('前一刻　钥匙还在我手里','钥匙'),
    ('转眼间　四壁向我合围','合围'),
    ('我才发现　我的城堡','城堡'),
    ('竟立在盐柱与沙柱之上','盐柱与沙柱'),
    ('我听见耶路撒冷的钟声','钟声'),
    ('罗马骑兵的歌声在回荡','歌声'),
    ('做我的明镜　我的剑与盾','明镜'),
    ('去遥远的异乡为我传道','异乡'),
    ('有件事我始终说不清','说不清'),
    ('自你离去　我再没听过','离去'),
    ('没听过一句真话','真话'),
    ('那时　我还君临天下','天下'),
    ('那是一阵肆虐的狂风','狂风'),
    ('吹开了大门　放我进来','大门'),
    ('窗户碎裂　鼓声四起','鼓声'),
    ('人们不敢相信我变成了这样','这样'),
    ('起义的人在等','等'),
    ('等银盘盛上我的头颅','银盘'),
    ('我不过是个孤独的提线木偶','提线木偶'),
    ('谁还愿意为王？','为王'),
]
REFRAIN=WORDS[12:17]+[('圣彼得不会唤我的名字','我的名字'),('从未有过一句真话','真话'),('那时　我还君临天下','天下')]
WORDS+=REFRAIN+REFRAIN
assert len(WORDS)==len(CAL)==44
# Every hero line is also the single Chinese subtitle for that phrase. No competing English row.
FLIGHTS={1:'crown',5:'dice',8:'cheer',13:'chime',21:'wind',28:'loss',34:'name',37:'bridge',44:'home'}
@dataclass(frozen=True)
class Cue:
    num:int
    a:int
    b:int
    words:str
    accent:str
    motion:str=''
    @property
    def length(self):return self.b+1-self.a
    @property
    def text(self):return self.words.replace('　','，')
def sequence():
    for j,(t,(msg,word)) in enumerate(zip(CAL,WORDS)):
        a=round(t*FPS)+1
        b=round((ENDS[j+1] if j+1 in ENDS else CAL[j+1])*FPS)
        assert word in msg and b-a>=60 and 1<=a<b<=END
        yield Cue(j+1,a,b,msg,word,FLIGHTS.get(j+1,''))
SCORE=list(sequence())
BYFRAME={f:u for u in SCORE for f in range(u.a,u.b+1)}
assert len(BYFRAME)==sum(u.length for u in SCORE)
def srtclock(i):
    h,r=divmod(round(i*1000/FPS),3600000);m,r=divmod(r,60000);s,ms=divmod(r,1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
def srtout(path,rows):
    ss='\n\n'.join(f'{j}\n{srtclock(a-1)} --> {srtclock(b)}\n{t}' for j,(a,b,t) in enumerate(rows,1))
    path.write_text(ss+'\n',encoding='utf-8-sig')
if __name__=='__main__':
    print(len(SCORE),len(FLIGHTS),len(BYFRAME),[(q.num,q.a,q.b) for q in SCORE if q.motion])

