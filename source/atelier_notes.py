"""Daily notes, timing and provenance for the separate behind-the-scenes film."""
from pathlib import Path
import os,json,sys,csv,shutil,hashlib
from atelier_edit import CHAP,CUTS,ref,segname,R,W,D,T,OUT,FILES
def t(n):
    return f'{n//(24*3600):02d}:{(n//1440)%60:02d}:{(n//24)%60:02d}:{n%24:02d}'
def path(p):return p.relative_to(R).as_posix()
def store(d,n,head,rows):
    with (d/n).open('w',encoding='utf-8-sig',newline='') as f:
        log=csv.writer(f);log.writerow(head);log.writerows(rows)
clips=[(0,48,'王宫初试','旧工程复拍，早期场景','03_reign'),
       (48,152,'王宫重建','同一台摄影机的灰模和彩色画面','03_court'),
       (152,350,'运河长镜头','198 个原始机位和焦距，外部观察镜头同步显示','03_flight'),
       (350,416,'女孩唤醒报信鸟','正片无歌词版','10_guild'),
       (416,468,'试印照','将留存的早期测试帧贴到新建的纸面上','03-Archive-Print'),
       (468,612,'眼睛分解','原模型七件近眼部件重新编排，横竖屏采用不同三维机位','01-Bird-Eye / 04-Portrait-Macro'),
       (612,636,'振翅','彩色转为灰模','10_guild'),
       (636,732,'巨龙','延续右飞方向，由灰模切回彩色','11_gale'),
       (732,876,'金桥','107 个有位移的桥体网格，画面挑选部分轨迹标注','17_bridge'),
       (876,1152,'港口','女孩近景到海港全景，连续原镜头内变速，片尾单独淡出','19_return / 19_coda')]
store(D,'07-镜头清单.csv',['花絮入点','花絮出点（不含）','时长 秒','镜头','内容','场景','原场景首帧','原场景尾帧'],
 [[t(a),t(b),round((b-a)/24,4),n,e,src,ref(a)[1],ref(b-1)[1]] for a,b,n,e,src in clips])
store(D,'08-画面字卡.csv',['花絮入点','花絮出点（不含）','小字','正文'],
 [[t(a),t(b+1),tag,txt.replace('|','')] for a,b,tag,txt in CHAP])
frames=[]
for i in range(1152):
    k,f=ref(i)
    p2=''
    if k=='draft':p=W/'draft'/f'd{f:04d}.png'
    elif k=='print':p=W/'print'/f'a{f:04d}.png'
    elif k=='eye':p=W/'iris'/f'e{f:04d}.png';p2=path(W/'vertical'/f'v{f:04d}.png')
    else:p=FILES[False][f]
    if k=='track':
        p2=path(W/'rig'/f'c{f:04d}.png')
        if 346<=i<350:p2+=' | '+path(FILES[False][2595+i-350])
    if k in ('court','dragon','bird','bridge','city'):
        clay=R/'work'/'premiere'/'clay'/f'p{f:04d}.png'
        if not clay.exists():clay=W/'wax'/clay.name
        if clay.exists():p2=path(clay)
    frames.append([i+1,t(i),segname(i),k,f,path(p),p2])
store(D,'09-1152帧来源索引.csv',['花絮帧（从 1 计）','花絮时码','剪辑段','内容','源帧编号','主画面相对路径','可用对应机位或辅助层'],frames)
C=D/'源码快照';C.mkdir(exist_ok=True)
for p in sorted(list((R/'source').glob('atelier_*.py'))+list((R/'source').glob('atelier_*.cjs'))):
    if p.is_file():
        shutil.copyfile(p,C/p.name)
        assert (C/p.name).read_bytes()==p.read_bytes()
shutil.copyfile(R/'work'/'lantern'/'VSCO'/'info__LICENSE',D/'配乐与音效'/'VSCO-LICENSE.txt')
shutil.copyfile(T/'edit.json',C/'字幕时间点.json')
if 'final' in sys.argv:
    for i,tc,segment,k,f,p,alt in frames:
        assert (R/p).is_file() and (not alt or all((R/k).is_file() for k in alt.split(' | '))),(i,p,alt)
    assert len(list((D/'剪辑片段').glob('*.mp4')))==16
    for p in (W/'refine').glob('*.mp4'):
        assert hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((W/'online'/p.name).read_bytes()).digest()
    assert len(list((D/'交付核查').glob('交付检测.json')))==1
    assert len(list((D/'配乐与音效').glob('*.wav')))==3
    assert len(list((W/'wax').glob('p*.png')))==600
    assert len(list((W/'rig').glob('c*.png')))==198
    assert len(list((W/'vertical').glob('v*.png')))==len(list((W/'iris').glob('e*.png')))==144
    assert len(list((W/'print').glob('a*.png')))==52
    assert len(list(OUT.glob('*.mp4')))==len(list(OUT.glob('*.jpg')))==2
    print('SOURCE MAP VALIDATED')
print('Notes',len(frames),len(clips),len(list(C.iterdir())))
