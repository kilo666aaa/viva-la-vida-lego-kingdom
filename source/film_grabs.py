"""Extract large stills at presentation time. No crop, upsample, synthetic image or painted label."""
from audit_vse import *
from gallery_book import SHELF
from uhd_guide import contact
GALLERY=INFO/'试映与对比'/'电影定帧'
def marks():
    entries=[
        ('暗处的两步',17),('嘿看这',49),('悬浮的星印',109),('魔法门',242),
        ('变装',386),('踢开门闩',410),('光从门里来',441),('纵身一跃',478)]
    body=[('桥上的孩子',43),('王冠',245),('宫殿与卫队',422),('运河',468),('集市',606),
        ('清扫旧街',706),('钟声',1730),('林中的访客',2080),('山城上空',2323),
        ('街角的小鸟',2662),('龙翼与飞字',2714),('倾覆',3094),('落钟',3467),
        ('一朵白花',4279),('众人起桥',4777),('让砖回家',5144),('老朋友',5249),
        ('甲板上的重逢',5394),('满帆',5556),('万家灯火',5701)]
    tail=[('等待',161),('手里的答案',220),('机械剧场',568),('下一块积木',696),('星印重现',733)]
    return entries+[(n,f+N_HEAD) for n,f in body]+[(n,f+N_HEAD+END) for n,f in tail]
def make():
    GALLERY.mkdir(exist_ok=True)
    rows=[];paths=[]
    for i,(name,f) in enumerate(marks(),1):
        p=GALLERY/f'{i:02d}-{name}.jpg'
        if not p.is_file() or p.stat().st_mtime_ns<FILM.stat().st_mtime_ns:
            im=decoded(FILM,f)
            assert im.shape[:2]==(2160,3840)
            cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])[1].tofile(str(p))
        q=cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_COLOR)
        assert q.shape==(2160,3840,3)
        paths.append(p);rows.append([p.name,f,tc(f),3840,2160,hash256(p)])
        if i%6==0:report('GALLERY',i,f)
    with (GALLERY/'电影帧号.csv').open('w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h);w.writerow(['从电影提取的文件','电影版帧号','时码','宽','高','SHA256']);w.writerows(rows)
    for start in [0,16]:contact(paths[start:start+16],[s[1] for s in rows[start:start+16]],ROOT/'work'/'check_4k'/f'feature_grabs{start}.jpg',4,260)
    report('GALLERY OK',len(rows))
if __name__=='__main__':make()

