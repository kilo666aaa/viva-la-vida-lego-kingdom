"""Assemble only locked resources. Check every archived byte after the zip writer closes."""
import sys,zipfile,hashlib,ast,json,os,shutil
from pathlib import Path
from book import ROOT,OUT,DATA,CHECK,BOOK,reels
DEST=OUT/'07-最后一块金砖-三维源工程.zip'
PACKAGE_FOLDER='最后一块金砖'
def digest_file(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def script_names():
    all_py={p.stem for p in (ROOT/'source').glob('*.py')}
    wanted=set('film render_reels editor original_sound check_models check_editor check_coda coda_master conform_compare reel plaster check_reel export_frames verify cut book pulse restore'.split())
    wanted.update('ch_'+name for name,title,act in BOOK)
    todo=list(wanted)
    while todo:
        name=todo.pop()
        src=ROOT/'source'/(name+'.py')
        tree=ast.parse(src.read_text('utf8'))
        for node in ast.walk(tree):
            children=([node.module] if isinstance(node,ast.ImportFrom) else [entry.name for entry in node.names] if isinstance(node,ast.Import) else [])
            for key in children:
                if key in all_py and key not in wanted:
                    wanted.add(key);todo.append(key)
    return sorted(wanted)
def bundle():
    contents=[]
    for v in (False,True):
        for k in reels(v):
            contents.extend([k['path'],k['path'].with_suffix('.json')])
    contents += [ROOT/'source'/(name+'.py') for name in script_names()]
    contents += [OUT/'04-万家灯火-尾奏长镜头.blend', DATA/'分镜索引.csv', DATA/'镜头与机位.csv',CHECK/'三维工程复开.json',CHECK/'尾奏摄影机.json',CHECK/'幕后时间线.json']
    assert all(p.is_file() for p in contents)
    assert len(contents)==len(set(contents))
    mapping={p.relative_to(ROOT).as_posix():p for p in contents}
    mapping['读我.md']=DATA/'三维源工程说明.md'
    marks={}
    with zipfile.ZipFile(DEST,'w',allowZip64=True) as z:
        for key,p in mapping.items():
            assert p.suffix.lower() in {'.blend','.csv','.json','.py','.md'}
            marks[key]=digest_file(p)
            z.write(p,PACKAGE_FOLDER+'/'+key,compress_type=zipfile.ZIP_STORED if p.suffix=='.blend' else zipfile.ZIP_DEFLATED)
        z.writestr(PACKAGE_FOLDER+'/SHA256SUMS.txt',''.join(val+'  '+key+'\n' for key,val in marks.items()),compress_type=zipfile.ZIP_DEFLATED)
    print('BUNDLE WRITTEN',len(marks),DEST.stat().st_size,flush=True)
    with zipfile.ZipFile(DEST) as z:
        assert len(z.infolist())==len(marks)+1
        assert len([k for k in marks if k.endswith('.blend')])==45
        for key,code in marks.items():
            with z.open(PACKAGE_FOLDER+'/'+key) as f:
                assert hashlib.file_digest(f,'sha256').hexdigest().upper()==code,key
        folder=ROOT/'work'/'reopen_bundle'
        folder.mkdir(exist_ok=True,parents=True)
        for f in z.infolist():
            p=(folder/f.filename).resolve()
            assert p.is_relative_to(folder.resolve())
        z.extractall(folder)
    saved=folder/PACKAGE_FOLDER
    for key,expected in marks.items():assert digest_file(saved/key)==expected,key
    doc=dict(file=DEST.name,bytes=DEST.stat().st_size,sha256=digest_file(DEST),entries=len(marks)+1,main_models=36,alternate_models=8,continuous_coda=1,scripts=len(script_names()),checksums=marks)
    (CHECK/'三维压缩包校验.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf8')
    print('ALL EXTRACTED FILES MATCH',len(marks),doc['sha256'],flush=True)
if __name__=='__main__':bundle()

