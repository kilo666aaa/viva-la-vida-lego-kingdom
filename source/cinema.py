"""Conform the long edition with the same already approved, individually checked AVC camera rolls."""
import csv
from greeting import *
from foyer_sound import S
from gold_score import TRACK
from book import CHECK
from pathlib import Path
from fractions import Fraction
import original_sound
from sign_clock import N_SIGN,LIT,SIGN_DIR,SIGN_BLEND,SIGN_SOUND,SIGN_CLIP,SIGN_PRINT,SIGN_PREFIX
SIGNAL_AT=N_HEAD+END+N_TAIL
TOTAL=SIGNAL_AT+N_SIGN
HDR=N_HEAD
SONG_END=N_HEAD+END
# The first movement closes on the resolving vocal and the dragon
# crossing the moon. Do not truncate the first sung phrase at the coronation.
FIRST_MOVEMENT=2341
FOYER_END=N_HEAD+FIRST_MOVEMENT
def movement_rolls():
    parts=[p for p in cuts('fly') if p.b<=FIRST_MOVEMENT]
    assert parts[-1].b==FIRST_MOVEMENT and sum(q.length for q in parts)==FIRST_MOVEMENT
    return parts
def meta_rows(film=False):
    # Use the same chapter names as the cut log, with the exact new frame-zero offset.
    rows=[]
    if film:rows.append((0,N_HEAD,'序  嘿，看这！ · 魔法门'))
    shift=N_HEAD if film else 0
    tags=(CHECK/'chapters.ffmeta').read_text(encoding='utf8').split('[CHAPTER]')[1:]
    assert len(tags)==19
    for block in tags:
        k=dict(t.split('=',1) for t in block.strip().splitlines())
        assert k['TIMEBASE']=='1/24'
        rows.append((int(k['START'])+shift,int(k['END'])+shift,k['title']))
    if film:rows.append((SONG_END,TOTAL,'跋  下一块积木 · 星印重现'))
    assert rows[0][0]==0 and all(a[1]==b[0] for a,b in zip(rows,rows[1:]))
    assert rows[-1][1]==(TOTAL if film else END)
    return rows
def chapters(film=False):
    rows=meta_rows(film)
    p=QC/('cinema.ffmeta' if film else 'chapters.ffmeta')
    lines=[';FFMETADATA1','title=Viva La Vida · 最后一块金砖','comment=The Last Gold Brick | 3840 x 2160 | 24 fps']
    for a,b,title in rows:lines+=['[CHAPTER]','TIMEBASE=1/24',f'START={a}',f'END={b}','title='+title]
    p.write_text('\n'.join(lines)+'\n',encoding='utf8')
    if film:
        with (INFO/'电影版章节.csv').open('w',newline='',encoding='utf-8-sig') as h:
            t=csv.writer(h);t.writerow(['章','开始时码','结束时码（不含）','首帧','尾帧','时长（秒）'])
            for a,b,title in rows:t.writerow([title,tc(a+1),tc(b+1),a+1,b,f'{(b-a)/FPS:.6f}'])
    return p
def verify_chapters(p,film):
    src=meta_rows(film)
    data=json.loads(subprocess.check_output([probe,'-v','error','-show_entries','chapter=start_time,end_time:chapter_tags=title','-of','json',str(p)]))
    assert len(data['chapters'])==len(src)
    for expect,k in zip(src,data['chapters']):
        a,b,t=expect
        assert abs(float(k['start_time'])-a/FPS)<.002 and abs(float(k['end_time'])-b/FPS)<.002,(k,expect)
        assert k['tags']['title']==t
    writejson(QC/(p.stem+'.chapters.json'),data)
def card(name,n):
    p=W/(name+'.mp4');meta=readjson(p.with_suffix('.json'))
    assert len(meta['frames'])==n and p.stat().st_size==meta['bytes'] and meta['sha256']==hash256(p)
    assert np.load(str(p.with_suffix('.npy')),mmap_mode='r').shape==(n,144,256)
    return p,n
def headcards():return [card('welcome',N_CALL),card('workshop',N_HEAD-N_CALL)]
def assemble(film=True):
    rows=headcards()
    body=list(cuts('fly'))
    if not film:body=movement_rolls()
    assert body[0].a==1 and all(c.finished() for c in body)
    rows.extend((c.packet,c.length) for c in body)
    if film:rows.extend([card('epilogue',N_TAIL),card('signet',N_SIGN)])
    n=sum(c for p,c in rows)
    out=FILM if film else FOREWORD
    if film:
        assert n==TOTAL
        sound=W/'assembled_signed.wav'
        join('feature',rows,sound,out,'最后一块金砖 · The Last Gold Brick | Viva La Vida · Film | Native UHD',chapters(True))
        verify_chapters(out,True)
    else:
        assert body[-1].b==FIRST_MOVEMENT and n==FOYER_END
        sound=W/'foyer_short.wav'
        subprocess.run([ff,'-y','-v','error','-xerror','-i',str(W/'assembled.wav'),'-af',f'atrim=end_sample={round(n*S/FPS)},afade=t=out:st={n/FPS-.38541667:.7f}:d=0.38541667:curve=qsin','-c:a','pcm_f32le',str(sound)],check=True)
        join('foyer',rows,sound,out,'最后一块金砖 | 第一幕 · 从魔法门到月下双龙 | Native UHD')
    return out
def dual():
    chapters()
    original_sound.OUT=DEST;original_sound.CHECK=QC
    original_sound.BRANCHES=tuple(p.name for p in MASTERS)
    original_sound.MKV=SOUND_MASTER.with_suffix('.stage.mkv')
    original_sound.build()
    doc=QC/'双画轨与无损原音.json'
    d=readjson(doc)
    assert d['decoded_both_streams']
    for stream in d['probe']['streams'][:2]:
        assert stream['width']==3840 and stream['height']==2160 and stream['r_frame_rate']=='24/1'
    verify_chapters(original_sound.MKV,False)
    (QC/(original_sound.MKV.stem+'.chapters.json')).replace(QC/(SOUND_MASTER.stem+'.chapters.json'))
    original_sound.MKV.replace(SOUND_MASTER)
    d['file']=SOUND_MASTER.name;writejson(doc,d)
    report('TWO UHD STREAMS AND LOSSLESS AUDIO',SOUND_MASTER.name)
def details():
    for k in [False,True]:chapters(k)
    print('Frames 24 fps',N_CALL,N_HEAD,END,N_TAIL,N_SIGN,TOTAL)
    print('Durations',N_CALL/FPS,N_HEAD/FPS,TOTAL/FPS,'start offset',N_HEAD*S//FPS,'samples')
    print('Body segment lengths',[x.length for x in movement_rolls()])
    print('WAV samples',outputinfo(W/'assembled_signed.wav')['streams'][0]['duration'])
if __name__=='__main__':
    for t in sys.argv[1:] or ['details']:
        if t=='details':details()
        elif t=='dual':dual()
        elif t=='feature':assemble(True)
        elif t=='foyer':assemble(False)
        else:raise ValueError(t)

