"""A reader-oriented set of native camera files, kept separate from the render queue's inputs."""
from uhd_book import *
from gate_timing import GATE,SHOTS
from gate_route import FIRST,LAST,CLOCK_SHIFT
from dataclasses import dataclass
from functools import lru_cache
SHELF=INFO/'可编辑三维'
SOURCE=INFO/'片头片尾三维'
NHEAD=GATE
END0=NHEAD+END
@dataclass(frozen=True)
class Model:
    src:Path
    dst:Path
    title:str
    note:str
    a:int
    b:int
    frame:int
    film:int
    key:str
    def location(self):
        return self.dst.relative_to(SHELF).as_posix()
def build():
    notes=[
      '白袍法师从黑暗中迈出两步，招手说「嘿，看这！」。悬浮的图案和 GPT 6.3 字样都随法杖移动。',
      '镜头跟到法师身后，落到拱门中央的红宝石上。门柱、拱石、花窗和 COLDPLAY 门闩逐件合拢。',
      '法师在奔跑中换上铠甲。第 410 帧靴底碰上门闩，裂纹沿着门面延伸，镜头追到头盔后面。',
      '第一视角先沉下重心，再向前一跃。护腕、手和碎片在透明前景层，王都在下一份工程里。']
    for j,(key,(a,b,s,label,f)) in enumerate(SHOTS.items(),1):
        p=SOURCE/json.loads((QC/(key+'_models.json')).read_text('utf8'))['file']
        title=label.split(' ',1)[1];f=[112,242,407,483][j-1]
        yield Model(p,SHELF/'01 片头'/(label+'.blend'),title,notes[j-1],a,b,f,a,key)
    key='kingdom_pov'
    p=SOURCE/json.loads((QC/(key+'_models.json')).read_text('utf8'))['file']
    yield Model(p,SHELF/'01 片头'/'05 王都与金砖的俯冲.blend','王都与金砖的俯冲',
      '王都在门后逐步显现。摄影机穿过港湾，掠过桥上的人群，在正片第一镜的金砖前落下。',FIRST+CLOCK_SHIFT,LAST+CLOCK_SHIFT,491+CLOCK_SHIFT,FIRST,key)
    for j,(key,title,a,b,f,offset,note) in enumerate([
     ('breath','等孩子点头',1,113,39,END0+131,'从孩子肩后看老国王。目光落到他摊开的手上。'),
     ('town','下一块积木',1,324,173,END0+397,'时钟城的齿轮、整座王国和最后一块金砖。')],1):
        p=SOURCE/json.loads((QC/(key+'_models.json')).read_text('utf8'))['file']
        yield Model(p,SHELF/'04 尾声'/f'{j:02d} {title}.blend',title,note,a,b,f,offset,key)
    marks=[85,310,367,555,706,785,912,1024,1149,1240,1423,1620,1741,1912,2080,2323,2441,2649,
        2717,2926,3094,3302,3467,3590,3771,3951,4081,4291,4421,4607,4773,4988,5053,5241,5450,5702]
    for alt in (False,True):
        for k in reels(alt):
            a,b=k['a'],k['b']
            index=k['n'];title=k['title']
            f=(a+b)//2 if alt else marks[index-1]
            assert a<=f<=b
            cat='03 飞字替换' if alt else '02 正片'
            end=' · 飞字' if alt else ''
            path=SHELF/cat/f'{index:02d} {title}{end}.blend'
            yield Model(k['path'],path,title+end,k['desc'],a,b,f,NHEAD+a,('+' if alt else '')+k['code'])
MODELS=tuple(sorted(build(),key=lambda m:m.location()))
assert len(MODELS)==len({m.src for m in MODELS})==len({m.dst for m in MODELS})==51
ALIAS={m.src:m.dst for m in MODELS}
def editable(p):
    return ALIAS.get(p,p)
if __name__=='__main__':
    print(len(MODELS),all(m.src.is_file() for m in MODELS),[(m.title,m.frame) for m in MODELS[:6]])

