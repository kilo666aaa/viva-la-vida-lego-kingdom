"""Pack the verified portrait, both covers and post copy for a local phone transfer."""
import pathlib,hashlib,json,zipfile,os
base=pathlib.Path(__file__).resolve().parents[1]/'deliver'/'幕后花絮'
post=base/'抖音成片'
report=base/'制作资料'/'拆镜现场'/'交付核查'
audit=json.loads((report/'交付检测.json').read_text(encoding='utf8'))
selection={i['file']:i['sha256'] for i in audit if i['file'][:3] in ('01-','03-','04-','05-')}
assert len(selection)==4 and len([n for n in selection if n.endswith('.mp4')])==1
def digest(h):
    d=hashlib.sha256()
    for chunk in iter(lambda:h.read(2**20),b''):d.update(chunk)
    return d.hexdigest()
out=base/'手机发布包-竖版和双封面及文案.zip'
staging=out.with_suffix('.zip.working')
with zipfile.ZipFile(staging,'w',compression=zipfile.ZIP_STORED) as z:
    for n in selection:z.write(post/n,arcname=n)
with zipfile.ZipFile(staging) as z:
    assert sorted(z.namelist())==sorted(selection)
    for n,h in selection.items():
        with z.open(n) as f:assert digest(f)==h,n
        print('MATCH',n)
os.replace(staging,out)
with out.open('rb') as f:sig=digest(f)
(report/'手机发布包校验.txt').write_text(sig+'  '+out.name+'\n',encoding='utf8')
print('PHONE PACKAGE VERIFIED',out.name,out.stat().st_size,sig)
