"""Write viewer and editor notes from the verification reports for the actual deliverables."""
from gallery_book import *
from sign_clock import N_SIGN,SIGN_BLEND,SIGN_SOUND,SIGN_CLIP,SIGN_PRINT
from audit_cut import program
from english_cues import SRT
from pathlib import Path
from collections import Counter
import re,os,hashlib
DOC=DEST/'00-观影与工程说明.md'
ART=INFO/'从镜头到工程.md'
LAST=INFO/'交付复核.md'
def local(file,base):
    return os.path.relpath(file,base).replace('\\','/')
def link(label,f,base=DEST):
    assert f.exists(),f
    return f'[{label}](<{local(f,base)}>)'
def node(k):return next(m for m in MODELS if m.key==k)
def size(p):return f'{p.stat().st_size/1e9:.2f} GB' if p.stat().st_size>1e9 else f'{p.stat().st_size/1e6:.1f} MB'
def check_md(doc):
    missing=[]
    for dest in re.findall(r'\]\(([^)]+)\)',doc.read_text('utf8')):
        dest=dest.strip('<>')
        if dest.startswith(('http','#')):continue
        if not (doc.parent/dest).exists():missing.append(dest)
    assert not missing,(doc,missing)
from gate_performance import SELECTED
def home():
    second=INFO/'积木英文'/'完整英文歌词-含电影片头偏移.srt'
    chosen=readjson(SELECTED)
    notes=f"""# 最后一块金砖  ·  VIVA LA VIDA

## 直接执行

**{link('从电影版开始',FILM)}**　4 分 56.96 秒。白袍法师邀你穿过一道门。门后的第一块砖，后来成了国王最难放手的东西。

{link('只看新片头',PREVIEW)}　22 秒，只有对白、脚步和魔法音效。{link('第一幕 · 从魔法门到月下双龙',FOREWORD)}长 1 分 59.54 秒，从法师出场一直看到巨龙飞过山城，收在第一段副歌的尾音。想直接听歌，打开{link('飞字版',MASTERS[0])}。

| 文件 | 适合这样看 | 大小 |
| --- | --- | --- |
| {link('00　电影版',FILM)} | 法师引路，原唱完整播放，尾声回到桥上，落款在黑幕后亮起。共 21 章。 | {size(FILM)} |
| {link('01　飞字版',MASTERS[0])} | 从原曲开始的 4 分 01.46 秒。八处英文飞字与城市和人物同框。 | {size(MASTERS[0])} |
| {link('02　无字版',MASTERS[1])} | 完整原曲与无歌词画面，适合观察人物和运镜。 | {size(MASTERS[1])} |
| {link('03　双画轨与原音',SOUND_MASTER)} | 在播放器里切换飞字和无字画轨，保留 FLAC 原音与 19 章。 | {size(SOUND_MASTER)} |
| {link('04　Blender 剪辑工程',EDITOR)} | 可单独剪片头、MV 和片尾，可切换英语歌词。 | {size(EDITOR)} |
| {link('05　英文歌词版',TRACK)} | 44 句歌词对齐人声，器乐间奏留白。 | {size(TRACK)} |
| {link('06　可编辑三维分镜',ALBUM)} | 51 份动画场景、落款工程、英文积木字模、对白与拟音分轨。解压后打开「从画面找分镜.md」。 | {size(ALBUM)} |

所有成片均为原生 3840 × 2160、24 帧/秒。MP4 为 H.264。主片不烧录中文歌词。想开关完整英文字幕时，给 02 加载{link('原曲版英文 SRT',SRT)}。使用 00 的时间线时，选{link('已计入 22 秒片头的 SRT',second)}。

### 选一个镜头细看

- {link('白袍法师出场',EARLY)}　7.83 秒。看他站定、招手，再把目光移到杖尖。
- {link('尾声',program('tail')[0])}　33.5 秒。国王把决定权交还给孩子。
- {link('最后一句与星印',SIGN_CLIP)}　7.67 秒。{link('只看黑幕落款',SIGN_PRINT)}　3.5 秒，含独立音效。
- 要看具体模型，打开{link('按画面选分镜',TOC)}。要改剪辑，先看{link('从镜头到工程',ART)}。另附{link('电影版章节表',INFO/'电影版章节.csv')}、{link('33 张电影定帧',INFO/'试映与对比'/'电影定帧')}与{link('交付复核',LAST)}。

## 深度交互

片头有两次交接。法师先把你的视线从自己移到悬浮的标志上，标志飞远，唤醒了魔法门。他跑起来，白袍变成铠甲。靴底踢中 COLDPLAY 门闩，裂缝透出光。第二次交接发生在镜头贴近头盔时。再看见双手，跃进去的人已经成了你。

进城后，可以只跟着那块镶红宝石、带三道刻痕的金砖看。开头工匠在等国王点头，孩子说什么都没用。后来等答案的人换成了国王。金砖嵌在王冠上属于一个人，落回桥心，才把两岸重新连起来。

中文片头使用{chosen['credit']}合成。片尾由同一个白袍法师讲完。沿用「陈平安 2.0」和 Drama 3，选用片尾第一条录音，保留说话原速与音高。最后一个字落下约 0.16 秒后，金砖扣回底座。{link('另听原配音对照',INFO/'试映与对比'/'旧版对比'/'下一块积木-原配音-原生4K.mp4')}。片中有关 AI 与新时代的表述是创作者的感想。{chosen.get('notice','')}
"""
    DOC.write_text(notes,encoding='utf8')
def handoff():
    L=lambda label,p:link(label,p,INFO)
    X=lambda label,key:L(label,node(key).dst)
    manual=f"""# 从镜头到工程

## 直接执行

在 Blender 5.3.1 里打开 {L('04 剪辑工程',EDITOR)}。帧号从 1 开始，起止帧都在区间内，一秒 24 帧。

| 时间线 | 帧范围 | 可编辑内容 |
| --- | --- | --- |
| 01 电影版 | 1–7127 | 片头 1–528，原曲 529–6323，尾声对白 6324–7043，黑幕后落款 7044–7127。第五轨放置片头、尾声和独立落款音效。 |
| 02 原曲 MV | 1–5795 | 第一轨内嵌原曲，第二轨是无字画面，第三轨是八处飞字，第四轨是逐句英文。 |
| 03 相机原始渲染 | 1–5795 | 读取项目的 6396 张正片原生 PNG，第三轨切换场景飞字。统一调色、闪白、过渡与渐隐在后期完成。 |

前两条时间线默认显示飞字。想看无字画面，关闭第三轨和第四轨。想逐句看英语，关闭第三轨，打开第四轨。复制剪辑工程时保留同目录的 00、01、02 和 05 四部影片。第三条时间线还需要原项目的 work/large_format 文件夹。

想改模型，点开{L('图示分镜',TOC)}。视频条带的「三维工程」自定义属性也会给出相对路径。时间表另见{L('片头',INFO/'电影片头剪辑表.csv')}、{L('片尾',INFO/'电影尾声剪辑表.csv')}、{L('英文歌词',INFO/'积木英文'/'歌词对时表.csv')}。

### 按动作打开三维场景

| 工程 | 建议停在哪一帧 |
| --- | --- |
| {X('白袍与星印','incantation')} | 13、28 帧两只脚依次落地，36 帧站定。看第 44 帧的招手，再看 112 帧的法杖与悬浮标志。 |
| {X('唤醒魔法门','keystone')} | 189 帧接住杖尖送出的光，209 帧锁芯亮起，225 帧可读出门闩上的乐队名。259 帧回切法师正面。 |
| {X('从法师到骑士','gallop')} | 322 帧转身起跑。盔甲按部位扣合。410–412 帧靴底触碰字牌，随后沿裂缝透光。 |
| {X('纵身入王国','through')} | 455 帧起是第一视角。护腕、手和碎片使用带透明通道的三维前景。 |
| {X('王都与金砖的俯冲','kingdom_pov')} | 5650–5755 帧对应电影 423–528 帧。与前景同看时加 5227 帧。穿门后在桥心收住。 |
| {X('桥上那道刻痕','01_vow')} | 正片第 1 帧等于电影第 529 帧，可以与远景工程第 5755 帧比机位。 |
| {X('王都晨光','03_court')}、{X('沿河入市','03_flight')} | 正片 339–640 帧，镜头从王宫移向运河和市集。 |
| {X('这次由孩子点头','18_home')}、{X('等孩子点头','breath')} | 对照正片与尾声怎样切换人物视线。 |
| {X('万家灯火','19_coda')}、{X('下一块积木','town')} | 前者收束原曲，后者是星印前的 324 帧。 |
| {L('星印重现',SIGN_BLEND)} | 第 7 帧标志、字和星屑同时亮起，第 31 帧看星屑下落，第 57 帧看清完整落款。{L('独立音效',SIGN_SOUND)}与该工程第一帧对齐。 |

## 深度交互

### 换配音时保留节奏

{L('声音分轨',INFO/'片头片尾声音')}中 overture 指片头，epilogue 指尾声对白，signet 是黑幕落款的音效。voice 是对白，foley 是原始拟音，stage 为去掉对白的背景混音，final 为完整混音。要重配对白，保留 stage，替换 voice。foley 已经混在 stage 中，避免重复叠加。镜头不改时，片头保持 970200 个双声道采样位置，每秒 44100 个，最后 0.125 秒留白。

{L('对白时间表',INFO/'片头对白时间.csv')}逐字列出片中时间。{L('对白与口型',QC/'overture_voice.json')}记录选用的合成音频片段、字词与口型时间。每条的 frame_zero_based 从零计数。加 1 后得到 Blender 里的起始帧，words 以该段开头为零点，用秒记录词的开始和时长。角色的嘴由紧贴头部的三层曲面组成，形态键分别控制唇线、牙齿和舌头。仅替换剪辑轨上的声音不会改变三维口型。

### 从模型重新出图

分镜工程保留了相机、灯光、材质、动作与开场标志几何。合成时另加体积感、辉光、尘埃、门后景与最终调色，单独 F12 预览只会显示该层。改动后请另选输出目录渲染成相同编号的 PNG 序列。透明前景使用 RGBA。第四个片头工程和第五个片头工程按上表同步。

在本项目内调试可以查阅{L('制作脚本',ROOT/'source')}。gate_forge.py、gate_arch.py、gate_show.py、gate_flight.py 构建和渲染序幕，gate_finish.py 分层合成。gate_performance.py、gate_audio.py 和 foyer_sound.py 处理口型、音效和原曲边界。coda_performance.py 沿用片头音色，sign_camera.py 生成三维落款和粒子动画，sign_score.py 合成音效，sign_glass.py 处理辉光，sign_print.py 合片。uhd_book.py 检查正片进度，uhd_encode.py 生成段落，cinema.py 组接影片，uhd_editor.py 输出时间线。渲染环境使用 Blender 5.3.1、NVIDIA OptiX、Python、NumPy、OpenCV 与 FFmpeg。已有的有效帧会被渲染队列跳过，修改工程后请在新目录单独复渲。

[标志来源](https://openai.com/brand/)为 OpenAI 的公开素材。门、服装、场景、角色和分镜由本项目搭建。各版原片仅使用完成材质与灯光的镜头。建模对照单独成片，未编入任何一条时间线。
"""
    ART.write_text(manual,encoding='utf8')

def review():
    L=lambda txt,p:link(txt,p,INFO)
    proof=readjson(QC/'帧来源'/'核验.json')
    series=readjson(QC/'各版剪辑与原音对应.json')
    project=readjson(QC/'剪辑工程画面与混音.json')
    mobile=readjson(QC/'五文件独立剪辑复验.json')
    archive=readjson(QC/'三维分镜压缩包.json')
    ptest=readjson(QC/'电影版原生素材与画面包.json')
    assert ptest['all_packets_matched'] and not ptest['clay_hashes'] and ptest['movie_sha256']==hash256(FILM)
    assert ptest['song_sha256']==hash256(MASTERS[0])
    matched=readjson(QC/'放映版与原生电影对应.json')
    assert matched['aligned_video_frames']==TOTAL and matched['matching_chapters']==21
    assert matched['native']==hash256(FILM)
    assert proof['song_unique']==6396 and proof['all_sha256_identical']
    assert series['exact_film_song_packets']==END
    assert archive['all_entries_verified'] and archive['sha256']==hash256(ALBUM)
    assert project['sha256']==hash256(EDITOR) and mobile['content_sha256']==project['sha256'].lower()
    isolation=readjson(QC/'电影与花絮分离核验.json')
    assert isolation['stage']=='actual' and isolation['clay_content_hits']==isolation['clay_path_hits']==0 and isolation['all_frame_source_hashes_confirmed']
    mix=readjson(QC/'片头无配乐与正片入点.json')
    lip=readjson(QC/'对白与三维面部动作.json')
    fitting=readjson(QC/'白袍法师帽带与发束.json')
    assert set(fitting)=={'incantation','keystone','gallop'}
    for key,row in fitting.items():
        assert row['fitted']['piercing_vertices']==0 and row['fitted']['sha256']==hash256(node(key).src).lower()
    gate=readjson(QC/'穿门与第一拍.json')
    assert gate['source_hash']==hash256(FILM) and gate['handover']==[528,529]
    assert gate['actual_dimensions']==[3840,2160] and gate['percent_of_width']<1.8 and .85<gate['area_ratio']<1.32
    dub=readjson(QC/'片头对白与口型.json')
    assert lip['visemes_sha256']==dub['mouth_sha256']
    assert lip['max_error']<.0002 and lip['visible']>93
    assert dub['print_master_hash']==hash256(INFO/'片头片尾声音'/'overture_final.wav').lower()
    assert dub['score_sha256']==hash256(SELECTED).lower()
    for key,readout in zip(['incantation','keystone'],lip['scenes'],strict=True):
        assert hash256(node(key).src).lower()==readout['sha256']
    assert mix['first_music_sample']==970200 and mix['first_music_frame']==529 and mix['intro_score_tracks']==0
    assert mix['source_pcm_sha256']==mix['film_music_pcm_sha256'] and mix['voice_and_effects_only']
    assert series['exact_foyer_packets']==FOYER_END and series['exact_prologue_packets']==528
    assert TOTAL==7127 and N_SIGN==84 and N_HEAD==528 and N_TAIL==720 and len(MODELS)==51
    records=[]
    for k,label in [('feature','00 电影版'),('fly','01 飞字版'),('clean','02 无字版'),('eng','05 英文歌词版'),
                    ('welcome','白袍出场'),('prologue','魔法门独立片头'),('foyer','第一幕 · 月下双龙'),('tail','电影尾声'),('signature','最后一问与星印'),('signet','独立落款')]:
        f=program(k)[0];d=QC/(f.stem+'.review.json')
        t=readjson(d);s=t['scan'];a=t['sync']
        assert t['sha256']==hash256(f) and not s['lost_motion']
        assert t['packets']['packets']==s['decoded_frames']
        records.append(f"| {L(label,d)} | {s['decoded_frames']} | {s['avg_diff']:.3f} | {s['max_diff']:.3f} | {a['matched_intervals']} | {a['max_abs_delay_samples']} |")
    renders=sum(len(d['renders']) for d in project['scenes'])
    isolated=sum(len(x['matching_pixels']) for x in mobile['scenes'])
    maxdelta=max(abs(s['mix']['actual_song_start']-(N_HEAD*44100//24 if i==0 else 0)) for i,s in enumerate(project['scenes'][:2]))
    summary=f"""# 成片和工程复核

## 直接执行

下表所列 MP4 均为 H.264、3840 × 2160、24 帧/秒，带 44.1 kHz 立体声 AAC。先用 FFprobe 核对帧数、时间戳、音画时长与颜色标记，再用 FFmpeg 解码整条片。每一帧的亮度都与编码前的参考图比较。音频栏来自对指定时间窗的相关性检验。

| 文件与详细记录 | 解码帧数 | 全片亮度平均误差 | 单帧平均误差最大值 | 声音抽检段数 | 最大偏移（采样点） |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(records)}

亮度以 0 至 255 计。比对时将每帧缩成 256 × 144 的亮度图，另行逐张核对原始图像的全尺寸、字节数和 SHA-256。这个缩小步骤仅用于复核。声音每秒有 44100 个采样点。片头从黑暗中开始，正片结尾和尾声末端渐暗。

### 原生尺寸与剪辑

- 正片实际使用 {proof['song_unique']} 张不同路径的原生渲染，其中 5194 张在飞字版与无字版间共用，另有 601 个帧位各渲染两种画面。片头和尾声还使用了 {proof['other_native_png']} 张独立画面或图层。{L('逐张来源',QC/'帧来源'/'原生像素与相机来源.csv')}记录了所用工程、原始 PNG、采样上限和校验值。
- 片头使用五份新三维工程。尾声使用新镜头以及正片中的回忆画面。全部图层见{L('逐层对应表',QC/'帧来源'/'片头片尾逐层对应.csv')}。{L('电影版逐段复核',QC/'电影版原生素材与画面包.json')}覆盖了电影使用的 {ptest['plate_count']} 个原图与分层记录。全部版本中有 {proof['evidence_from_resumed_logs']} 张正片图像来自曾被中断的渲染批次，查验时使用了 Blender 写入图像后的逐帧记录，其余采用完整批次记录。
- 电影版的歌曲段落与 01 的 5795 个 H.264 画面包逐一一致。独立片头与电影前 528 个画面包一致，第一幕选段与电影前 {FOYER_END} 个画面包一致。三份纯歌曲 MP4 的 AAC 内容一致。英文字幕的两套时码分别按歌曲和第 529 帧进入的电影版核对。{L('各版本对照',QC/'各版剪辑与原音对应.json')}
- 早先交付的 1080p 放映版与原生 4K 电影版有相同的 21 个章节和 {TOTAL} 帧剪辑顺序。两版的 AAC 声音数据校验值一致。放映版中 {matched['matching_original']} 帧取自同一批原生 4K 图像，另外 {matched['rerendered_native']} 帧在电影版中使用了对应的原生 4K 新渲染。{L('两版复核',QC/'放映版与原生电影对应.json')}
- 双画轨 MKV 中的两条画面轨均已完整解码，压缩画面与对应 MP4 一致。FLAC 解码后的双声道样本与本机原曲校验值相同。{L('无损原音记录',QC/'双画轨与无损原音.json')}

- 电影片头、正片、尾声和三条纯歌曲版的素材记录，均已与 303 张幕后白模按路径和文件校验值核对。重合帧数为零。{L('素材分离记录',QC/'电影与花絮分离核验.json')}
- 重新打开片头前两个三维工程，逐帧量取法师嘴部网格中央的开合。对白区间共 {lip['spoken']} 帧，其中 {lip['visible']} 帧嘴部朝向镜头并落在画面内。与对白动作表核对，开合量的最大偏差为 {lip['max_error']:.6f}。这项测量用于检查动画是否写入模型。{L('三维口型',QC/'对白与三维面部动作.json')} · {L('发音时间',INFO/'片头对白时间.csv')}
- 法师的发束在三个镜头中重新贴合。沿帽带高度检查发束顶点，没有检测到穿出帽带的顶点。{L('发束与帽带',QC/'白袍法师帽带与发束.json')}
- 穿门时跟随桥心的红宝石。将成片缩到 640 × 360 检查，第 528 帧与第 529 帧之间，宝石红色区域的重心移了画宽的 {gate['percent_of_width']:.2f}%，面积变为前一帧的 {gate['area_ratio']:.3f} 倍。{L('穿门与第一拍',QC/'穿门与第一拍.json')}
- 原电影淡至全黑后追加 84 帧。两部完整版前 7043 帧和独立片尾前 720 帧逐包相同。第 7050 帧，OpenAI 标志、GPT 6.3 ASTRA 与魔法粒子一同亮起，音效也从该帧开始。{L('原片与落款核对',QC/'黑幕落款与原电影核对.json')} · {L('动作与轮廓',QC/'星印三维动作与轮廓.json')} · {L('成片落款时序',QC/'黑幕星印时序.json')}
- 片头与片尾使用同款「陈平安 2.0」音色。换声前后，两部电影版各 7043 帧的画面包逐一相同。片尾独立短片的 720 帧也逐一相同。母带前 11618512 个立体声采样点保持一致。{L('片尾对白时间',INFO/'片头片尾声音'/'法师回声-片尾对白时间.csv')} · {L('同声与混音',QC/'片尾同声复核.json')} · {L('画面与原声对照',QC/'电影换声前后对比.json')}
- 片头来自对白、拟音两层，独立声轨相加后经总线限幅，与电影母带逐样本比较的最大绝对差为 {mix['voice_effects_sum_max_error']:.7f}。正式歌曲从第 970200 个采样位置开始，首样本按 0 计。{L('原曲边界与校验值',QC/'片头无配乐与正片入点.json')}

### 可编辑性

- 51 个分镜副本都已用 Blender 重新打开。核对了镜头帧范围、取样机位、物体、使用中的网格和动画数据块。{L('机位记录',QC/'三维分镜复开与机位.json')}
- 在三条剪辑时间线上切换画轨，实际输出并比较 {renders} 张 4K 静帧。两个成片场景的混音对齐后，原曲的 10646916 个双声道采样逐一相同。Blender 的混音起点与理论位置最多相差 {maxdelta} 个采样点。{L('混音和画面',QC/'剪辑工程画面与混音.json')}
- 在独立目录只放入 00、01、02、04、05，重新打开并渲染 {isolated} 张静帧，像素和混音均与原目录测试一致。仅第三条原始序列时间线依赖完整渲染目录。{L('五文件复验',QC/'五文件独立剪辑复验.json')}
- 06 压缩包内含 51 个可编辑分镜、一份三维落款和一份积木字模工程，合计 {archive['entries']} 项。文件内容逐项读取并核对 SHA-256。{L('压缩包校验',QC/'三维分镜压缩包.json')}

## 深度交互

这些检查能验证实际出图尺寸、画面来源、版本间的对应关系、解码完整性和时间同步。判断表演可以先关声音，看手势、视线和脚落地的时间，再开声音听。重点是「嘿，看这」是否像当面招呼，踢到字牌后裂缝是否从接触点出现，以及从头盔到第一视角再到桥心是否能一路跟住金砖。
"""
    LAST.write_text(summary,encoding='utf8')
def publish():
    handoff();review();home()
    for f in [TOC,ART,LAST,DOC]:check_md(f)
    previous=OUT/'00-观影与工程说明.md'
    s=previous.read_text('utf-8')
    if '原生4K/00-观影与工程说明.md' not in s:
        title,rest=s.split('\n',1)
        s=title+'\n\n> [原生 4K 观影与工程说明](原生4K/00-观影与工程说明.md) 包含无字版、英文歌词版、分轨原音、剪辑工程、51 个分镜和片尾落款工程。\n'+rest
        previous.write_text(s,encoding='utf-8')
    check_md(previous)
    check_md(CHECK.parent/'复核摘要.md')
    items=[DOC,FILM,*MASTERS,SOUND_MASTER,EDITOR,TRACK,ALBUM,EARLY,PREVIEW,FOREWORD,program('tail')[0],ART,TOC,LAST]
    voice=readjson(QC/'电影换声前后对比.json')
    assert voice['equal_samples_before_coda']==11618512 and [q['equal_video_packets'] for q in voice['clips']]==[7043,7043,720]
    signed=readjson(QC/'黑幕落款与原电影核对.json')
    checks=readjson(QC/'黑幕星印时序.json')
    assert checks['name']=='GPT 6.3 ASTRA' and checks['main_onset_frame']==7050 and len(checks['checks'])==5
    assert all(x['new_sha256']==y['prior_sha256'] for x,y in zip(voice['clips'],signed['verified'],strict=True))
    assert signed['verified'][0]['final_sha256']==hash256(FILM) and signed['verified'][2]['final_sha256']==hash256(program('tail')[0])
    items.extend([SIGN_PRINT,SIGN_CLIP,SIGN_SOUND,SIGN_BLEND,QC/'黑幕星印时序.json',QC/'黑幕落款与原电影核对.json',QC/'星印三维动作与轮廓.json'])
    items += [INFO/'片头片尾声音'/'法师回声-片尾对白时间.csv',QC/'片尾同声复核.json',QC/'电影换声前后对比.json']
    digests=[]
    for p in items:digests.append(hash256(p)+'  '+local(p,DEST))
    (DEST/'SHA256SUMS.txt').write_text('\n'.join(digests)+'\n',encoding='utf8')
    report('GUIDES AND LINKS',len(items),DOC)
if __name__=='__main__':publish()

