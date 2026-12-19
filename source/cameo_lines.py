from foreword_voice import record
import sys,asyncio
def say(t,r=0,p=-9,name='Yunxia'):return (t,name,f'{r:+d}%',f'{p:+d}Hz')
W={
 'jh':say('嘿，往这儿看！',0,-10),
 'j01':say('本来，我只是想用乐高，拍一支 MV。',4),
 'j02':say('结果，我和 Codex，一起搭了个王国。',3),
 'j03':say('用的，就是 GPT 六点三 Astra。',4),
 'j04':say('从这只小鸟，到那座王宫，每一处，都真的建了模。',5),
 'j05':say('这四分钟，可真没少折腾。',2),
 'j06':say('观众老爷，赏脸看完呗！',1),
 'j07':say('嘘，盯紧桥上那块金砖。',-3,-13),
 'j08':say('我本来，只想拍支乐高风的 MV。',4),
 'j09':say('没想到，用上 GPT 六点三 Astra，我和 Codex，搭出了整个王国。',4),
 'j10':say('小到一只鸟，大到整座王宫，都是一点一点建模搭出来的。',5),
 'j11':say('观众老爷们，留下看完呗。',1,-7),
 'j12':say('我跟 Codex 说，咱们用乐高拍支 MV 吧。',4),
 'j13':say('好家伙，GPT 六点三 Astra，搭了整整一个王国。',2),
 'j14':say('连鸟的眼睛，我们都改了好几回。',4),
 'j15':say('观众老爷，陪我看到最后呗？',-1,-8),
 'j16':say('你可得盯紧了，那座桥上，有块金砖。',2,-11),
 'j17':say('对了，桥上那块金砖，帮我盯着点儿。',0,-13),
 'j18':say('每条船，每栋房，都是从白模一点点搭起来的。',3,-9),
 'j19':say('哎，别急着走。故事，才刚开始呢。',0,-9)}
async def job(keys):
    for k in keys or W:
        if not await record(k,*W[k]):print('CHECK',k,flush=True)
if __name__=='__main__':asyncio.run(job(sys.argv[1:]))
