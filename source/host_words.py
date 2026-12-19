"""Conversation recorded for the miniature presenter. No singing or outside dialogue."""
from foreword_voice import record
import asyncio,sys
V='Yunxi'
def x(t,r=2,p=0,name=V):return (t,name,f'{r:+d}%',f'{p:+d}Hz')
LINES={
'hi1':x('嘿！往这儿看。',-1,4),
'hi2':x('嘿，看这儿！',0,5),
'hi3':x('嘿，你看！',-6,3),
'hi4':x('嘿！看这儿。',-4,0,'Yunjian'),
'hi5':x('嘿，往这儿看！',-3,-3,'Yunyang'),
'hi6':x('嘿，往这儿看！',0,-10,'Yunxia'),
'hi7':x('嘿，往这儿看！',-4,7),
'hi8':x('诶！看这儿！',-6,2),
'hstart':x('我本来啊，只想用乐高，拍支 MV。',5,1),
'hbuild':x('结果，跟 Codex 一起，搭了整座城。',1,3),
'hgpt':x('用的，就是 GPT 六点三，Astra。',4,1),
'hreal':x('从屋檐下的鸟，到山脚下的王宫，都是一点一点建模搭出来的。',6,0),
'hplease':x('观众老爷，赏个脸，看完呗。',3,3),
'hwait':x('这四分钟，来得可不容易。',5,1),
'hlook':x('对了，盯紧桥上那块金砖。',-2,-2),
'htry':x('我就问了 Codex 一句，能用乐高拍支 MV 吗？',5,0),
'hand':x('结果，GPT 六点三 Astra，给我搭了个王国！',3,2),
'htiny':x('你看，小到这只鸟，大到整座王宫，都是实打实的三维模型。',5,0),
'hstay':x('观众老爷，留下看完呗。',1,4),
'hfirst':x('本来，我只想用积木拍一支 MV。',3,2),
'hby':x('我让 Codex 用 GPT 六点三 Astra，搭了个王国。',3,2),
'hreal2':x('小到一只鸟，大到整座王宫，就这么一点一点，建模搭了出来。',5,1),
'hline':x('观众老爷，陪我看完呗。',-3,2),
}
async def job(keys):
    for key in keys or LINES:
        if not await record(key,*LINES[key]):print('CHECK',key,flush=True)
if __name__=='__main__':asyncio.run(job(sys.argv[1:]))
