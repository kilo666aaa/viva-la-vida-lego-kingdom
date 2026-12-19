"""Build the four dialogue cues and derive the mouth shapes from the actual recording."""
from gate_timing import *
from resonance import *
D=ROOT/'work'/'gate';D.mkdir(exist_ok=True,parents=True)
def speech():
    from gate_performance import SELECTED,score_mix
    if SELECTED.exists():
        x,records,visemes=score_mix(SELECTED,save=True)
        return x,records
    stage=Stage(GATE/24,873)
    for start,stem in CAST_AT:
        LIST[stem]=tuple(json.loads((ROOT/'work'/'voices'/(stem+'.json')).read_text(encoding='utf8'))['params'])
    records=stage.voice(CAST_AT);stage.room()
    x=stage.tracks['voice']*1.063+stage.tracks['echo']
    entry={}
    for d in records:
        for txt,t,length in d['words']:
            off=d['frame_zero_based']+round(t*24);num=round(length*24)
            for f in range(off-1,off+num+1):
                seg=x[max(0,round((f-1.21)*S/24)):round((f+.82)*S/24),0]
                level=min(1.,max(0.,(float(np.sqrt((seg**2).mean()))-.021)/.138))
                roundness=.61 if any(c in txt for c in '我用有做所') else .27
                if txt=='MV':roundness=.87 if f-off<6 else .12
                entry[f]=[level,roundness]
    write(D/'spoken.wav',x)
    (D/'mouth.json').write_text(json.dumps(entry,separators=(',',':')),encoding='utf8')
    (D/'lines.json').write_text(json.dumps(records,ensure_ascii=False,indent=1),encoding='utf8')
    return x,records
if __name__=='__main__':speech()

