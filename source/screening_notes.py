"""Add a verified screening link without replacing the earlier HD edition."""
from screening_hd import *
import re
def annotate():
    rec=readjson(PROOF/'放映版画面与声音.json')
    assert rec['sha256']==hash256(FINAL) and rec['frames']==TOTAL==7127
    assert rec['audio_master']==hash256(MEDIA)
    assert rec['scan']['decoded_frames']==TOTAL
    hdr=rec['sizes']['UHD'];std=rec['sizes']['HD']
    cd=readjson(QC/'对白与三维面部动作.json')
    music=readjson(QC/'片头无配乐与正片入点.json')
    assert music['intro_frames']==528 and music['intro_score_tracks']==0
    assert music['unchanged_music_float32'] and music['first_music_sample']==970200
    assert sum(rec['sizes'].values())==TOTAL
    sound=rec['sync']
    txt=f"""# 最后一块金砖　·　放映版

## 直接执行

[从法师出场开始看](../../{FINAL.name})　4 分 56.96 秒，1920 × 1080，24 帧/秒，立体声。播放器里可以直接选择 21 个章节。

| 时间 | 画面 |
| --- | --- |
| 00:00 | 白袍法师走到你面前。 |
| 00:13 | 法师转身，向魔法门跑去。 |
| 00:17 | 骑士踢中 COLDPLAY 门闩。 |
| 00:19 | 第一视角跃入港湾。 |
| 00:22 | 《Viva La Vida》响起。桥心有一块带三道刻痕的金砖。 |
| 00:36 | 王宫广场、运河与街角的炼金摊。 |
| 04:23.46 | 结尾回到桥上，国王在等一个答案。 |
| 04:53.46 | 全黑。四分之一秒后，法杖上出现过的星印和 GPT 6.3 ASTRA 同时亮起，星屑散落。 |

八处英文飞字进入场景。片头和片尾有中文对白，全片没有中文字幕歌词。白模对照单独存放。

## 深度交互

可以留意片中两次点头。开头工匠取走金砖前，等的是谁的同意？故事快结束时，曾经发号施令的人停了下来。这一次，该谁点头？

### 画面与声音

从独立渲染的彩色原图合成，共 {TOTAL} 帧。其中 {hdr} 帧取自 3840 × 2160 的渲染并缩至全高清，另 {std} 帧取自 1920 × 1080 的原图。片头全部使用五个新建三维工程的 4K 画面。输出为 1080p，没有放大低分辨率预演。

白袍法师使用{rec['voice']}。保留原速，把三处换气声压低，留出魔法杖点亮和回头发出邀请的停顿。片尾由同一位法师再开口。沿用 Fish Audio「陈平安 2.0」和 Drama 3，使用片尾第一条录音，保留原有台词和语速。正式音乐从第 529 帧开始。混音工程里的歌曲段与原始 FLAC 解码结果逐采样一致，MP4 为 AAC 立体声。

### 复核记录

- 全片逐帧解码 {rec['scan']['decoded_frames']} 帧。与对应底片缩略参考图比对，平均亮度差 {rec['scan']['avg_diff']:.3f}，尺度为 0 至 255。画面里有意保留了暗场与渐隐。
- 重新打开三维文件，复核了法师的 {cd['spoken']} 帧口型，其中 {cd['visible']} 帧嘴部朝向摄影机且在画面内。
- 混音抽检最大偏移 {sound['max_abs_delay_samples']} 个采样点，另与歌曲原音比对，最大偏移 {sound['song']['max_abs_delay_samples']} 个采样点。采样率为 44100 Hz。
- [画面和声音记录](放映版画面与声音.json) · [底片清单](放映版底片清单.json) · [逐帧比对](放映版逐帧复核.csv) · [章节表](../../原生4K/工程资料/电影版章节.csv)
"""
    doc=PROOF/'放映版说明.md'
    doc.write_text(txt,encoding='utf-8')
    root=OUT/'00-观影与工程说明.md'
    original=root.read_text(encoding='utf-8')
    if FINAL.name not in original:
        keep=FOLDER/'观影说明-修改前.md'
        if not keep.exists():shutil.copyfile(root,keep)
        s=original.replace('第一次看，建议从头播放 [01 飞字版]', '直接听原曲，可以播放 [01 飞字版]',1)
        pos=s.index('## 直接执行')+len('## 直接执行')
        s=s[:pos]+f"""

**[00　最后一块金砖 · 完整电影版]({FINAL.name})**　4 分 56.96 秒，1080p。白袍法师带你穿门入城。前 22 秒只有对白与拟音，接着完整播放原曲，最后 30 秒回到桥上。[章节和画面复核](工程资料/电影版放映检查/放映版说明.md)

以下内容对应原曲起点的 4 分 01.46 秒版。"""+s[pos:]
        s=s.replace('**Viva La Vida · Coldplay**　｜　积木奇幻短片　｜　04:01.458','**Viva La Vida · Coldplay**　｜　电影版 04:56.958　｜　原曲版 04:01.458')
        assert FINAL.name in s
        root.write_text(s,encoding='utf-8')
    current=root.read_text('utf8')
    if '03-下一块积木-电影尾声-原生4K.mp4' not in current:
        where=current.index('**[全高清放映版]')
        current=current[:where]+"""[单看最后 30 秒](<原生4K/工程资料/试映与对比/03-下一块积木-电影尾声-原生4K.mp4>)　片头和片尾都由白袍法师讲述。两部电影版已换成同一款「陈平安 2.0」音色。另存[换声前的对照版](<原生4K/工程资料/试映与对比/旧版对比/下一块积木-原配音-原生4K.mp4>)。

"""+current[where:]
        root.write_text(current,'utf8')
    current=root.read_text('utf8')
    current=current.replace('4 分 53.46 秒','4 分 56.96 秒').replace('04:53.458','04:56.958').replace('32 张电影定帧','33 张电影定帧')
    current=current.replace('最后 30 秒回到桥上','尾声回到桥上，黑幕后星印重现').replace('单看最后 30 秒','单看最后 33.5 秒')
    if SIGN_CLIP.name not in current:
        where=current.index('[单看最后 33.5 秒]')
        current=current[:where]+f"""[最后一句与黑幕落款 · 7.67 秒](<原生4K/工程资料/试映与对比/{SIGN_CLIP.name}>)　[独立落款 · 3.5 秒](<原生4K/工程资料/试映与对比/{SIGN_PRINT.name}>)　[Blender 落款工程](<原生4K/工程资料/片头片尾三维/{SIGN_BLEND.name}>)

"""+current[where:]
    root.write_text(current,'utf8')
    for d in [root,doc]:
        for url in re.findall(r'\]\(([^)]+)\)',d.read_text('utf-8')):
            url=url.strip('<>')
            if not url.startswith(('http','#')):assert (d.parent/url).exists(),(d,url)
    print('VERIFIED GUIDE',doc)
if __name__=='__main__':annotate()
