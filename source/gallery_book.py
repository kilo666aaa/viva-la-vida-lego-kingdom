"""A portable shot directory. Extract each entry from the actual UHD output node of its own shot."""
from cinema import *
from shelf import MODELS,SHELF
from uhd_guide import contact,jpg
from collections import defaultdict
import zipfile,io,shutil,hashlib,re
CLIPS=SHELF/'镜头小样'
TOC=SHELF/'从画面找分镜.md'
ALBUM=DEST/'06-最后一块金砖-可编辑三维分镜.zip'
KITS={*SHOTS,'kingdom_pov','breath','town'}
def ref(m):
    if m.key in KITS:
        pos=m.film+m.frame-m.a
        if pos<=N_CALL:name,a='welcome',1
        elif pos<=N_HEAD:name,a='workshop',1+N_CALL
        else:name,a='epilogue',1+N_HEAD+END
        return W/(name+'.mp4'),pos-a+1
    for p in cuts('fly' if m.key.startswith('+') else 'clean'):
        if p.a<=m.frame<=p.b:return p.packet,m.frame-p.a+1
    raise KeyError(m)
def picture(j,m,probe=False):
    from audit_vse import decoded
    p,frame=ref(m)
    sample=CLIPS/f'{j:02d}.jpg'
    if not p.exists():
        if probe:return None
        raise FileNotFoundError(p)
    note=ROOT/'work'/'check_4k'/f'capture_{j:02d}.json'
    key=dict(id=m.key,src=p.name,movie_frame=frame,model_frame=m.frame,mtime=p.stat().st_mtime_ns)
    if not (sample.exists() and note.exists() and readjson(note)==key):
        im=decoded(p,frame)
        h=cv2.resize(im,(768,432),interpolation=cv2.INTER_AREA)
        jpg(sample,h)
        writejson(note,key)
    x=cv2.imdecode(np.fromfile(str(sample),np.uint8),cv2.IMREAD_COLOR)
    assert x.shape==(432,768,3) and x.mean()>4,(str(sample),x.mean())
    return sample
def card(path,m):
    return ('[!['+m.title+']('+path.relative_to(SHELF).as_posix()+')](<'+m.location()+'>)<br>'
      +'['+m.title+'](<'+m.location()+'>)<br>第 '+str(m.frame)+' 帧 · '+tc(m.film+m.frame-m.a))
def gallery(probe=False):
    CLIPS.mkdir(exist_ok=True)
    cards=defaultdict(list);samples=[];labels=[]
    for j,m in enumerate(MODELS,1):
        path=picture(j,m,probe)
        if not path:continue
        samples.append(path);labels.append(j)
        cards[m.dst.parent.name].append(card(path,m))
    root=ROOT/'work'/'check_4k'
    for i in range(0,len(samples),18):
        contact(samples[i:i+18],labels[i:i+18],root/f'camera_group_{i//18}.jpg',3,313)
    report('THUMBNAILS',len(samples),len(MODELS))
    if probe:return
    assert len(samples)==len(MODELS)==51
    text=['# 最后一块金砖 · 三维分镜','',
      '## 直接执行','',
      '点击下方画面或片名，在 Blender 中打开该镜。每份工程会停在图示帧。小图取自成片或无字底片，宽 768 像素。渲染尺寸设为 3840 × 2160，每秒 24 帧。','',
      '帧号使用分镜文件内的计数，时码对应 00 电影版。飞字替换和无字镜头占用相同的时间。片头第 423 至 528 帧使用前景和王都两层。完整范围见[分镜索引](分镜索引.csv)。','',
      '在 Blender 中按小键盘 0 切换摄影机和自由视角。按 F12 渲染当前帧。选择一个空文件夹再导出动画，便于保留已完成的版本。','']
    for name,items in cards.items():
        text+=['### '+name,'','| 镜头 | 镜头 | 镜头 |','| --- | --- | --- |']
        for i in range(0,len(items),3):
            subset=items[i:i+3]
            text.append('| '+' | '.join(subset+['']*(3-len(subset)))+' |')
        text.append('')
    from sign_clock import SIGN_BLEND
    dest=SHELF/'04 尾声'/SIGN_BLEND.name
    if not dest.is_file() or hash256(dest)!=hash256(SIGN_BLEND):shutil.copy2(SIGN_BLEND,dest)
    assert hash256(dest)==hash256(SIGN_BLEND)
    text+=[f'### 黑幕之后的星印','',f'[打开落款场景](<04 尾声/{SIGN_BLEND.name}>)。第 7 帧文字、标志与粒子一起点亮，第 31 帧星屑向下散落。音效在声音分轨目录里。','']
    text+=['## 深度交互','',
        '### 从法杖跟到桥心','',
        '打开「白袍与星印」，看第 13、28、36 帧的落脚与停步，再看第 44 帧抬手。图案和 GPT 6.3 字样有独立的三维位置，法杖顶端的光跟着杖尖移动。','',
        '打开「唤醒魔法门」看第 189 至 258 帧，门上的装饰按顺序合拢。切到「从法师到骑士」的第 410 帧，靴底接触门闩。字牌开始分开，光沿着裂缝向外走。','',
        '「纵身入王国」保留护腕、双手和碎片。门后的港口和桥在「王都与金砖的俯冲」。两层在成片中叠加，远景工程帧号等于电影帧号加 5227。对比远景工程第 5755 帧和正片「桥上那道刻痕」第 1 帧，能找到同一块金砖。','',
        '### 同一块砖的两个去处','',
        '先看「桥上那道刻痕」里工匠等待国王的表情，再看「这次由孩子点头」和尾声的「等孩子点头」。三段镜头都围绕同一件事展开。决定这块砖去向的权力，慢慢从一个人手里交还给了大家。','',
        '### 复渲差异','',
        '这些副本保留建模、材质、灯光、人物动画和摄影机。视口使用材质色实体预览。单帧渲染包含三维布光，还可以继续做调色、光晕、透明前景合成和片尾淡出。副本设置了独立的复渲目录，采样与降噪策略也和发布流水线有所不同。','',
        '这些镜头按各自的机位搭景，比例和坐标会随景别变化。整片以摄影机和剪辑连接，不包含角色控制或游戏地图。','']
    TOC.write_text('\n'.join(text),encoding='utf8')
def verify_bundle(dest,assets):
    with zipfile.ZipFile(dest) as z:
        assert len(z.namelist())==len(assets)+1
        for name,h in assets.items():
            with z.open(name) as f:assert hashlib.file_digest(f,'sha256').hexdigest().upper()==h,name
    return True
def package():
    assert TOC.is_file()
    index=readjson(QC/'三维分镜复开与机位.json')
    assert len(index)==len(MODELS)
    paths={}
    for j,(m,k) in enumerate(zip(MODELS,index,strict=True),1):
        assert m.location()==k['saved'] and hash256(m.dst).lower()==k['sha256']
        paths[m.location()]=m.dst
        sample=CLIPS/f'{j:02d}.jpg'
        paths[sample.relative_to(SHELF).as_posix()]=sample
    paths[TOC.name]=TOC
    paths['分镜索引.csv']=SHELF/'分镜索引.csv'
    for rel in ['英文积木字模.blend','移动字模.png','排字坐标.json']:
        paths['05 英文字模/'+rel]=INFO/'积木英文'/rel
    for rel in ['overture_voice.wav','overture_foley.wav','overture_stage.wav','overture_final.wav','epilogue_voice.wav','epilogue_stage.wav','epilogue_final.wav']:
        paths['06 对白与拟音/'+rel]=INFO/'片头片尾声音'/rel
    from sign_clock import SIGN_SOUND,SIGN_BLEND
    paths['04 尾声/'+SIGN_BLEND.name]=SIGN_BLEND
    paths['06 对白与拟音/星印重现-独立音效.wav']=SIGN_SOUND
    paths['工程复核/黑幕星印时序.json']=QC/'黑幕星印时序.json'
    paths['工程复核/黑幕落款与原电影核对.json']=QC/'黑幕落款与原电影核对.json'
    paths['06 对白与拟音/法师回声-片尾对白时间.csv']=INFO/'片头片尾声音'/'法师回声-片尾对白时间.csv'
    paths['06 对白与拟音/片尾分句与增益.json']=QC/'epilogue_voice.json'
    paths['工程复核/片尾同声复核.json']=QC/'片尾同声复核.json'
    paths['工程复核/电影换声前后对比.json']=QC/'电影换声前后对比.json'
    paths['06 对白与拟音/片头对白时间.csv']=INFO/'片头对白时间.csv'
    paths['06 对白与拟音/对白逐字时间.json']=QC/'overture_voice.json'
    paths['工程复核/对白与口型.json']=QC/'片头对白与口型.json'
    paths['工程复核/对白与三维面部动作.json']=QC/'对白与三维面部动作.json'
    paths['工程复核/原曲入点.json']=QC/'片头无配乐与正片入点.json'
    paths['工程复核/摄影机与场景.json']=QC/'三维分镜复开与机位.json'
    for rel in ['电影版章节.csv','电影片头剪辑表.csv','电影尾声剪辑表.csv']:
        paths['工程复核/'+rel]=INFO/rel
    names={'最后一块金砖/'+k:v for k,v in paths.items()}
    assert sum(x.suffix=='.blend' for x in paths.values())==len(MODELS)+2
    hashes={};tmp=ALBUM.with_suffix('.stage.zip')
    with zipfile.ZipFile(tmp,'w',allowZip64=True) as z:
        for name,p in names.items():
            assert p.is_file() and '..' not in Path(name).parts
            hashes[name]=hash256(p)
            z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix in ['.blend','.jpg','.png'] else zipfile.ZIP_DEFLATED)
        z.writestr('最后一块金砖/SHA256SUMS.txt',''.join(h+'  '+i.split('/',1)[1]+'\n' for i,h in hashes.items()),compress_type=zipfile.ZIP_DEFLATED)
    verify_bundle(tmp,hashes)
    tmp.replace(ALBUM)
    out=dict(file=ALBUM.name,bytes=ALBUM.stat().st_size,sha256=hash256(ALBUM),all_entries_verified=True,
        scenes=len(MODELS),alphabet=1,signet=1,entries=len(hashes)+1,hashes=hashes)
    writejson(QC/'三维分镜压缩包.json',out)
    report('PORTABLE',ALBUM.name,len(hashes),out['bytes'])
if __name__=='__main__':
    gallery('--probe' in sys.argv)
    if '--archive' in sys.argv:package()

