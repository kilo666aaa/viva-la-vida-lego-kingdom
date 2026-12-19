"""The vocal track supplied with this project, transcribed against the local FLAC.
Timing values are the original 24 fps recording cues. No translation or captions in the rests.
"""
from uhd_book import *
from dataclasses import dataclass
from amber_book import CAL,ENDS,srtout
from pathlib import Path
import json,csv
STAMPS=INFO/'积木英文'
STAMPS.mkdir(parents=True,exist_ok=True)
TRACK=DEST/'05-Viva-La-Vida-原生4K-英文歌词版.mp4'
SRT=STAMPS/'完整英文歌词-从歌曲起点同步.srt'
RAW=[
("I used to rule the world","world"),
("Seas would rise when I gave the word","rise"),
("Now in the morning I sleep alone","alone"),
("Sweep the streets I used to own","streets"),
("I used to roll the dice","dice"),
("Feel the fear in my enemy's eyes","eyes"),
("Listen as the crowd would sing","sing"),
("Now the old king is dead, long live the king","long live the king"),
("One minute I held the key","key"),
("Next the walls were closed on me","walls"),
("And I discovered that my castles stand","castles"),
("Upon pillars of salt and pillars of sand","sand"),
("I hear Jerusalem bells are ringing","bells"),
("Roman cavalry choirs are singing","choirs"),
("Be my mirror, my sword and shield","mirror"),
("My missionaries in a foreign field","foreign field"),
("For some reason I can't explain","explain"),
("Once you'd gone, there was never","gone"),
("Never an honest word","honest"),
("And that was when I ruled the world","world"),
("It was the wicked and wild wind","wild wind"),
("Blew down the doors to let me in","doors"),
("Shattered windows and the sound of drums","drums"),
("People couldn't believe what I'd become","become"),
("Revolutionaries wait","wait"),
("For my head on a silver plate","silver plate"),
("Just a puppet on a lonely string","puppet"),
("Oh, who would ever want to be king?","king?")]
REF=RAW[12:17]+[
("I know Saint Peter won't call my name","my name"),
("Never an honest word","honest"),
("But that was when I ruled the world","world")]
RAW=RAW+REF+REF
# Larger articulated lines are limited to the narrative turning points.
FEATURES={1:'crown',5:'dice',8:'cheer',13:'chime',21:'wind',28:'question',34:'name',37:'bridge',44:'home'}
@dataclass(frozen=True)
class Cue:
    n:int
    a:int
    b:int
    words:str
    accent:str
    arc:str=''
    @property
    def length(self):return self.b-self.a+1
def sequence():
    for n,(t,(txt,acc)) in enumerate(zip(CAL,RAW),1):
        end=ENDS[n] if n in ENDS else CAL[n]
        q=Cue(n,round(t*24)+1,round(end*24),txt,acc,FEATURES.get(n,''))
        assert q.length>57 and acc in txt
        yield q
SCORE=tuple(sequence())
BYFRAME={f:q for q in SCORE for f in range(q.a,q.b+1)}
assert len(SCORE)==len(CAL)==len(RAW)==44
assert len(BYFRAME)==sum(u.length for u in SCORE)
def affected(a,b):return any(q.a<=b and q.b>=a for q in SCORE)
def export():
    srtout(SRT,[(q.a,q.b,q.words) for q in SCORE])
    # A separate timecode file follows the dialogue-free song section of the film, for optional accessibility.
    from foyer_sound import N_HEAD
    srtout(STAMPS/'完整英文歌词-含电影片头偏移.srt',[(q.a+N_HEAD,q.b+N_HEAD,q.words) for q in SCORE])
    with (STAMPS/'歌词对时表.csv').open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f)
        out.writerow(['Cue','Seconds','First frame','Last frame','Text','Enamel accent','Motion'])
        for q in SCORE:out.writerow([q.n,CAL[q.n-1],q.a,q.b,q.words,q.accent,q.arc])
    for n,(a,b) in VARS.items():assert affected(a,b)
    print('PASS',len(SCORE),'English cues',len(FEATURES),'featured',len(BYFRAME),'active frames',SRT.stat().st_size)
if __name__=='__main__':export()

