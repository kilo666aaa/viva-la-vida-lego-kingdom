"""Locked absolute-frame conform for both native UHD editions."""
from pathlib import Path
from dataclasses import dataclass
import json,struct
from book import ROOT,OUT,MUSIC,END,FPS,BOOK,tc,reels,CUES
PLATES=ROOT/'work'/'large_format'
JOBS=PLATES/'jobs'
CACHE=PLATES/'encoded'
DEST=OUT/'原生4K'
INFO=DEST/'工程资料'
QC=INFO/'检查记录'
for place in [PLATES,JOBS,CACHE,DEST,INFO,QC]:place.mkdir(parents=True,exist_ok=True)
DIM=(3840,2160)
MASTERS=(DEST/'01-Viva-La-Vida-最后一块金砖-原生4K-飞字版.mp4',DEST/'02-Viva-La-Vida-最后一块金砖-原生4K-无字版.mp4')
SOUND_MASTER=DEST/'03-Viva-La-Vida-原生4K-双画轨与原音.mkv'
EDITOR=DEST/'04-最后一块金砖-原生4K剪辑.blend'
SIZES={k['code']:(k['a'],k['b']) for k in reels()}
VARS={k['code']:(k['a'],k['b']) for k in reels(True)}
LAYER=['clean','lyric']
@dataclass(frozen=True)
class Span:
    code:str
    a:int
    b:int
    alt:bool=False
    @property
    def length(self):return self.b-self.a+1
    @property
    def label(self):return f'{self.a:04d}-{self.b:04d}_'+('v_' if self.alt else 'c_')+self.code
    @property
    def spec(self):return ('+' if self.alt else '')+self.code
    @property
    def plate_dir(self):return PLATES/LAYER[int(self.alt)]/self.code
    def file(self,f):return self.plate_dir/f'f{f:04d}.png'
    @property
    def scene(self):return ROOT/('lyric_shots' if self.alt else 'shots')/(self.code+'.blend')
    @property
    def packet(self):return CACHE/(self.label+'.mp4')
    def frames(self):return range(self.a,self.b+1)
    def jobs(self,cap=70):
        # Segments are complete frames and retain the original camera and shutter coordinates.
        total=(self.length+cap-1)//cap
        for j in range(total):
            yield Span(self.code,self.a+j*self.length//total,self.a+(j+1)*self.length//total-1,self.alt)
def spans(verse=True):
    for key,(a,b) in SIZES.items():
        if key not in VARS:
            yield Span(key,a,b)
        else:
            v0,v1=VARS[key];assert a<=v0<=v1<=b
            if a<v0:yield Span(key,a,v0-1)
            yield Span(key,v0,v1,verse)
            if v1<b:yield Span(key,v1+1,b)
def slate():
    yield from spans(True)
    for key,(a,b) in VARS.items():yield Span(key,a,b,False)
def png_ok(p):
    try:
        size=p.stat().st_size
        if size<8000:return False
        with p.open('rb') as h:
            if h.read(8)!=b'\x89PNG\r\n\x1a\n':return False
            h.seek(16)
            if struct.unpack('>II',h.read(8))!=DIM:return False
            h.seek(-8,2)
            return h.read(4)==b'IEND'
    except (OSError,struct.error):return False
def tally():
    names={s.plate_dir for s in slate()}
    ids={(p.parent,p.stem) for d in names for p in d.glob('f*.png') if p.stat().st_size>8000}
    counts={}
    for tag,seq in [('fly',spans(True)),('clean',spans(False)),('unique',slate())]:
        data=[(s.plate_dir,f'f{f:04d}') for s in seq for f in s.frames()]
        ok=[v in ids for v in data]
        counts[tag]=[sum(ok),len(ok),ok.index(False) if False in ok else len(ok)]
    return counts
def test():
    for v in [False,True]:
        entries=list(spans(v))
        assert [f for s in entries for f in s.frames()]==list(range(1,END+1))
        assert sum(s.length for s in entries if s.alt)==(601 if v else 0)
    assert sum(s.length for s in slate())==6396
    assert len({s.file(f) for s in slate() for f in s.frames()})==6396
    print('LOCKED',len(list(spans(True))),len(list(slate())),sum(1 for s in slate() for j in s.jobs()))
    print(tally())
if __name__=='__main__':test()

