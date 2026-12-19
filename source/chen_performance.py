"""Cue sheet of the second, right-hand Fish Audio export. No resynthesis.
The clock below is in absolute seconds of the downloaded nine-second take.
All variable clip gains return to unity before the first onset of the line.
"""
from gate_casting import form,TAKES,digest
import json
CREDIT='Fish Audio · 陈平安2.0（Drama 3，第二条）'
NOTE='用户选定的 Fish Audio 平台音色，保留网页原速。用于本地合片，未在平台公开发布。'
def cue():
    assert json.loads((TAKES/'Chen2.json').read_text('utf8'))['original_file_sha256']=='1d9858ce9f9132e75f2b2e38dab62124fe676583d1eec4b94af7a316526805b6'
    return form('Chen2',CREDIT,[
       (41,0.,1.059,[('嘿',.079,.297),('看',.482,.698),('这',.698,.895)],dict(trim_db=-.19,pan=.012)),
       (78,1.132,4.795,[('我',1.697),('用',1.795),('G',1.934),('P',2.142),('T',2.276),
          ('六',2.391),('点',2.534),('三',2.657),('As',2.831),('tra',3.114,3.344),
          ('做',3.552),('了',3.706),('一',3.777),('个',3.857),('音',3.984),('乐',4.143),('M',4.278),('V',4.471,4.662)],
          dict(inhale=[1.640,1.690,-5.8],pan=-.069)),
       (185,4.850,7.356,[('所',5.180),('有',5.396),('场',5.514),('景',5.723,5.969),
          ('都',6.084),('是',6.194),('有',6.290),('真',6.413),('实',6.607),('建',6.785),('模',6.890),('的',7.014,7.193)],
          dict(inhale=[5.141,5.179,-12.0],pan=-.098,trim_db=.12)),
       (260,7.426,9.662,[('请',7.838),('大',8.011),('家',8.113,8.358),
          ('慢',8.507),('慢',8.686),('欣',8.813),('赏',8.951),('吧',9.128,9.391)],
          dict(inhale=[7.767,7.824,-6.4],pan=-.015,trim_db=.6))],NOTE,direct=True)
if __name__=='__main__':print(cue())
