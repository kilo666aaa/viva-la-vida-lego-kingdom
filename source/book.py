"""Locked picture. Frame numbers are one-based, inclusive and shared by every scene."""
from pathlib import Path
import json
import csv
from refrain import CUES
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'deliver'
DATA=OUT/'工程资料'
CHECK=DATA/'检查记录'
FPS=24
END=5795
MUSIC=ROOT/'audio'/'Viva la Vida.flac'
BRANCHES=('01-Viva-La-Vida-最后一块金砖-飞字版.mp4','02-Viva-La-Vida-最后一块金砖-无字版.mp4')
EDITOR='03-最后一块金砖-剪辑总工程.blend'
BOOK=[
('01_vow','桥上那道刻痕','孩子拦住工匠。工匠回头等国王点头，取走桥上的红宝金砖。'),
('02_ascend','加冕','带刻痕的金砖从桥心升入王冠。'),
('03_court','王都晨光','镜头越过仪仗与人群，向后升起，露出整座王宫。'),
('03_flight','沿河入市','从水道、灯串和沿街阳台间俯冲，跟到炼金术士、魔法师与骑士身边。'),
('04_sweeper','清扫旧街','一抹星光把繁华的街市切到废墟，老人的扫帚遇见蓝色骰子。'),
('04_past','满帆的港湾','记忆里的城仍在阳光下，船队从王都驶出。'),
('05_lane','街角的戏法','一颗骰子转到孩子眼前。'),
('05_fortune','孤注一掷','国王把骰子投向掌中的城，金色开始蔓延。'),
('06_trade','金色代价','金色爬上手掌，王后退开。'),
('06_chant','欢呼的人群','面包师挥手，女孩举起小鸟，街上的人还在庆祝。'),
('07_sign','裂缝里的花','孩子把雏菊插进缺口，一道金色的裂纹从脚下经过。'),
('07_keep','失落的钥匙','钥匙脱手，齿轮转动，宫门落下。'),
('08_bells','暮钟','钟楼在夕照中回响，屋顶一路铺向山谷。'),
('08_song','合唱与白鸽','琴弓、歌声和振翅的白鸽接住钟声。'),
('09_parade','林中王庭','白鸽飞向精灵王，白袍巫师察觉异变。'),
('09_omen','群山预兆','灯火指向远山，月光下两条龙越过山脊。'),
('10_divide','断桥','桥面断开，骑士伸手救下孩子。'),
('10_guild','小鸟苏醒','魔药洒出光点，女孩的积木鸟展开翅膀。'),
('11_gale','风暴中的翼','小鸟的拍翼接上巨龙的转身，雷云压向港湾。'),
('11_lock','封港','运河凝固，船长在被困的帆船上抬起头。'),
('12_fall','高塔倾覆','闪电落下，塔顶崩塌。'),
('12_crown','失冠','王冠脱手，一张脸在废墟前老去。'),
('13_tide','接住落钟','巨龙托住坠落的钟，绿松石色的星光照亮水面。'),
('13_wing','重新起航','封锁消退，船重新动了起来。'),
('14_echo','废墟回声','老人从瓦砾间站起，伸向落在地上的王冠。'),
('14_ruby','只取一砖','他认出三道刻痕，留下王冠，收好当年取走的金砖。'),
('15_mercy','重逢旧街','扫帚把骰子拦在孩子鞋旁，骑士向老人点头。'),
('15_kneel','残缺的雏菊','老人蹲下来，孩子把缺了一瓣的花递给他。'),
('16_hands','拆下王座','王后摘下头饰，巫师拆开王座，工匠接住另一颗宝石。'),
('16_gift','从手到手','宝石经过工匠、面包师、炼金术士与花商，骑士接过后掷向河面。'),
('17_bridge','拱桥升起','宝石落入水中，桥拱一层层搭起，桥心还空着。'),
('17_chain','桥心相遇','两岸的人走向彼此，老人解下金砖，把它递给孩子。'),
('18_home','这次由孩子点头','老人停下来等孩子点头，两人一起把金砖嵌回原处。'),
('18_heal','最后一片花瓣','花瓣复归，小鸟停在孩子手上，随后飞向镜头。'),
('19_return','小鸟归来','同一只鸟飞回三桅船，女孩闭眼迎接它，领航员抬手致意。'),
('19_coda','万家灯火','沿原来的轨迹退到海上，天灯从城中升起，双龙越过重建的王都。')]
def tc(f):
    t,r=divmod(f-1,FPS)
    return f'{t//3600:02d}:{(t//60)%60:02d}:{t%60:02d}:{r:02d}'
def span(f):
    return f'{(f-1)//1440:02d}:{((f-1)%1440)/24:06.3f}'
def reels(verse=False):
    place='lyric_shots' if verse else 'shots'
    last=0
    for j,(name,title,desc) in enumerate(BOOK,1):
        if verse and name not in CUES:continue
        path=ROOT/place/(name+'.blend')
        meta=json.loads(path.with_suffix('.json').read_text(encoding='utf-8'))
        a,b=meta['first'],meta['last']
        assert path.is_file() and meta['chapter']==name and meta['total']==b-a+1,(path,meta)
        if verse:assert (a,b)==CUES[name][1:3] and a>last
        else:assert a==last+1,(name,last,a)
        last=b
        yield dict(n=j,code=name,title=title,desc=desc,a=a,b=b,path=path,meta=meta)
    if not verse:assert last==END
def publish():
    for folder in (DATA,CHECK):folder.mkdir(exist_ok=True,parents=True)
    main=list(reels());alts=list(reels(True))
    assert len(main)==36 and len(alts)==8 and sum(k['b']-k['a']+1 for k in alts)==601
    with (DATA/'分镜索引.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        o=csv.writer(fp)
        o.writerow(['顺序','段落','画面与动作','开始时码（24帧）','结束时码（含）','首帧','尾帧','秒数','三维源文件（相对项目根目录）','飞字版三维源文件','飞字首帧','飞字尾帧','物体数','网格数','材质数'])
        for k in main:
            n=k['code'];a,b=k['a'],k['b'];m=k['meta']
            ext=[f'lyric_shots/{n}.blend',*CUES[n][1:3]] if n in CUES else ['','','']
            o.writerow([k['n'],k['title'],k['desc'],tc(a),tc(b),a,b,round((b-a+1)/FPS,4),f'shots/{n}.blend',*ext,m['objects'],m['meshes'],m['materials']])
    with (DATA/'镜头与机位.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        o=csv.writer(fp)
        o.writerow(['帧号','时码','所在段落','Blender 摄影机','三维源文件'])
        for k in main:
            for m in k['meta']['camera_keys']:
                if k['a']<=m['at']<=k['b']:
                    o.writerow([m['at'],tc(m['at']),k['title'],m['name'],f"shots/{k['code']}.blend"])
    chapters=[';FFMETADATA1','title=Viva La Vida · 最后一块金砖','comment=The Last Gold Brick | 24 fps']
    labels=['取砖','加冕','王都与集市','旧街与往昔','命运之骰','金色代价','裂缝','暮钟','山间来客','断桥','风暴','失冠','落钟','刻痕','重逢','众人的手','起桥','归还','万家灯火']
    for i,title in enumerate(labels,1):
        ks=[k for k in main if int(k['code'][:2])==i]
        chapters+=['[CHAPTER]','TIMEBASE=1/24',f"START={ks[0]['a']-1}",f"END={ks[-1]['b']}",f'title={i:02d}  {title}']
    (CHECK/'chapters.ffmeta').write_text('\n'.join(chapters)+'\n',encoding='utf-8')
    print('Locked',len(main),len(alts),main[-1]['b'],tc(END+1),len(labels),'sections')
if __name__=='__main__':publish()

