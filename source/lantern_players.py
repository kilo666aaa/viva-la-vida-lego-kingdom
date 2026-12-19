"""Fetch CC0 instrument single notes only, by immutable revision and verified Git blobs.
Licence and contents are locked to the same revision. No tools or scripts are fetched."""
from pathlib import Path
import json,urllib.parse,urllib.request,sys,os,hashlib,re,time,concurrent.futures,shutil
from book import ROOT
B=ROOT/'work'/'lantern'
ART=ROOT/'deliver'/'独立预告'/'预告工程'
BANK=B/'VSCO'
REV='440300901dfe9275fd84e0b7763af1f8443ae62e'
REPO='sgossner/VSCO-2-CE'
LEFT='https://raw.githubusercontent.com/'+REPO+'/'+REV+'/'
def entry(path):
    p=path.rpartition('/')[0].lower();f=path.split('/')[-1]
    if p=='strings/harp' and '_mf.' in f:return 'harp'
    if p=='keys/upright nr1' and '_pp_RR1.' in f:return 'piano'
    if p=='brass/f horn/sus' and ('_v2_' in f or ('_v1_' in f and any(x in f for x in ('_D4_','_F4_')))):return 'horn'
    if p=='brass/tenor trombone/sus' and '_v2_' in f:return 'trombone'
    if p=='strings/violin section/susvib' and '_v2.' in f:return 'violin'
    if p=='strings/viola section/susvib' and '_v1_1.' in f:return 'viola'
    if p=='strings/cello section/susvib' and '_v1_1.' in f:return 'cello'
    if p=='strings/cello section/spic' and '_v2_RR' in f:return 'spiccato'
    if p=='strings/solo contrabass/susnv' and '_v1_rr1.' in f:return 'bass'
    if p=='woodwinds/flute/susvib' and '_v1_1.' in f:return 'flute'
    if p=='woodwinds/oboe/vib' and '_v1_' in f:return 'oboe'
    if p=='woodwinds/clarinet/suslong' and '_v2_rr1_' in f:return 'clarinet'
    if p=='percussion/glock':return 'glock'
    if p=='percussion/timpani' and '_v3_rr1_' in f:return 'drum'
def choose(inst,n):
    note_map={'harp':'D2 G3 B3 D4 F4 A4 C5 E5', 'piano':'C2 G2 C3 G3 C4 G4 C5 G5','horn':'D2 F2 A2 C3 D4',
          'trombone':'C#1 F1 A#1 D2 F2 C3','violin':'A2 D3 F#3 A3 C4 E4 G4', 'viola':'C2 E2 G2 B2 D3 F3 A3',
          'cello':'C1 E1 G1 B1 D2 F2 A2 C3','spiccato':'G1 B1 D2 F2 A2 C3 E3 G3','bass':'E0 G0 A#0 D1 E1',
          'flute':'C3 E3 A3 C4 E4 A4','oboe':'D3 F3 A#3 D4','clarinet':'A#2 D3 F3 A#3','glock':'G4 C5 G5',
          'drum':'1 2 3 4 5'}
    return n in note_map[inst].split()
def spec():
    tree=json.loads((B/'sampler_tree.json').read_text('utf8'))
    assert tree['sha']==REV and not tree['truncated']
    result=[]
    for t in tree['tree']:
        if not t['type']=='blob':continue
        path=t['path']
        if path in ('LICENSE','Readme.txt','README.md'):i,n='info','-'
        elif path.endswith('.wav'):
            i=entry(path)
            if not i:continue
            n=re.search(r'_([A-G]#?[0-7])(?:_|\.wav)',path)
            if i=='drum':n=path.split('Timpani')[-1][0]
            else:n=n[1] if n else 'NONE'
            if not choose(i,n):continue
        else:continue
        filename=i+'__'+path.rsplit('/',1)[-1].replace('#','s')
        assert path.count('..')==0 and '/' not in filename
        result.append({'type':i,'note':n,'file':filename,'path':path,'bytes':t['size'],'blob':t['sha']})
    return result
def checked(data,row):
    if len(data)!=row['bytes']:return False
    h=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    return h==row['blob']
def fetch(row):
    path=row['path']
    target=BANK/row['file']
    if target.exists() and checked(target.read_bytes(),row):return True
    link=LEFT+urllib.parse.quote(path,safe='/')
    for attempt in range(3):
        try:
            req=urllib.request.Request(link,headers={'User-Agent':'Kilo-Brick-Kingdom-1.0'})
            with urllib.request.urlopen(req,timeout=14) as stream:
                data=stream.read(row['bytes']+5)
            assert checked(data,row)
            if row['type']!='info':assert data.startswith(b'RIFF') and data[8:12]==b'WAVE'
            target.write_bytes(data)
            return True
        except Exception as error:
            print('FETCH',path,attempt,str(error)[:80],flush=True)
            time.sleep(.282)
    return False
def load():
    BANK.mkdir(exist_ok=True)
    rows=spec()
    lic=next(r for r in rows if r['path']=='LICENSE')
    assert fetch(lic)
    assert 'CC0' in (BANK/lic['file']).read_text('utf8')
    print('OFFICIAL LICENSE AND GIT ID VERIFIED.',REV,len(rows),round(sum(x['bytes']for x in rows)/2**20,3),'MiB',flush=True)
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        outcome=list(pool.map(fetch,rows))
    good=[q for q,o in zip(rows,outcome) if o]
    print('BANK',len(good),'of',len(rows),'samples',flush=True)
    for q in good:q['sha256']=hashlib.sha256((BANK/q['file']).read_bytes()).hexdigest()
    (B/'players.json').write_text(json.dumps(good,ensure_ascii=False,indent=1),'utf8')
if __name__=='__main__':load()

