"""Restore the missing cross-reference in the original HD delivery without changing its files."""
from cinema import CHECK,OUT,readjson,hash256,report,MUSIC
def verify():
    pic=[]
    for p in sorted(CHECK.glob('*.audit.json')):
        j=readjson(p)
        assert j['sha256']==hash256(OUT/j['file']) and j['music_source_sha256']==hash256(MUSIC)
        assert j['frame_count']==5795 and not j['blank_frames_before_fade'] and not j['repeated_frames_before_fade']
        assert len(j['audio_comparison'])==13 and all(x['lag_samples_at_22050']==0 for x in j['audio_comparison'])
        pic.append(p)
    for n in ['双画轨与无损原音','三维压缩包校验','幕后成片检查']:
        j=readjson(CHECK/(n+'.json'))
        assert j['sha256']==hash256(OUT/j['file'])
    assert len(readjson(CHECK/'三维工程复开.json'))==44
    assert len(readjson(CHECK/'解压后试渲.json'))==2
    doc=CHECK.parent/'复核摘要.md'
    result=f"""# 《最后一块金砖》HD 版复核摘要

## 直接执行

本页对应上一层目录的 1080p 成片。两版 MV、双画轨文件、幕后短片和三维压缩包的 SHA-256 均已与原始检查记录重新核对。带慢入场和王国挥手的电影版保存在[原生 4K 目录](../原生4K/)。

| 检查 | 已核对的结果 | 原始记录 |
| --- | --- | --- |
| 正片画面 | 每版 5795 帧，逐帧解码。片尾渐隐前未检出全黑帧或完全重复帧。 | [飞字](检查记录/{pic[0].name}) · [无字](检查记录/{pic[1].name}) |
| 音画与替换镜头 | 每版取 13 段声音与本机录音比对，检测到的时间差均为零。两版的 AAC 音轨校验一致。 | [逐帧结果](检查记录/两版逐帧比对.json) |
| 无损原音 | 两条画轨都经过解码。FLAC 解出的双声道样本校验与原曲相同。 | [双画轨记录](检查记录/双画轨与无损原音.json) |
| 可编辑性 | 44 份镜头场景重新打开。切换画面、原曲内嵌与单独搬移 3 个剪辑文件的测试均留有记录。 | [模型](检查记录/三维工程复开.json) · [移动测试](检查记录/三文件便携剪辑测试.json) |
| 压缩包 | 包内文件逐项校验，另对两个解压场景做了试渲。 | [文件清单](检查记录/三维压缩包校验.json) · [试渲](检查记录/解压后试渲.json) |

## 深度交互

逐帧检查能发现损坏、意外重复和时间轴偏移。运镜是否从容、人物表演是否自然，需要结合声音看连续画面。片头节奏的两次试拍保存在[试映与对比](../原生4K/工程资料/试映与对比/)。
"""
    if doc.exists():assert doc.read_text('utf8')==result
    else:doc.write_text(result,encoding='utf8')
    report('RESTORED',str(doc))
if __name__=='__main__':verify()

