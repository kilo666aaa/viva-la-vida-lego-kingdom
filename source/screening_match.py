"""Prove that the two early viewing options use the same edit and the new take.
Run after screening_hd, screening_notes, cinema foyer and their audio/plane reviews.
"""
from screening_hd import *
from check_editions import picturemap,packetmap
import re,os
from datetime import datetime
def compare():
    view=readjson(PROOF/'放映版画面与声音.json')
    hd=readjson(PROOF/'放映版底片清单.json')
    assert view['sha256']==hash256(FINAL) and view['frames']==len(hd)==TOTAL
    assert view['audio_master']==hash256(MEDIA)
    credits={}
    for key in ('welcome','prologue','foyer'):
        p=audit_cut.program(key)[0]
        src=readjson(QC/(p.stem+'.review.json'))
        assert src['sha256']==hash256(p) and not src['scan']['lost_motion']
        credits[key]=dict(file=p.name,hash=src['sha256'],frames=src['scan']['decoded_frames'],sync=src['sync']['max_abs_delay_samples'])
    assert ready(1,N_HEAD)
    cover=packetmap(FOREWORD)
    assert len(cover)==FOYER_END and cover[:N_HEAD]==packetmap(PREVIEW) and cover[:N_CALL]==packetmap(EARLY)
    assert picturemap(W/'welcome.mp4')+picturemap(W/'workshop.mp4')==picturemap(PREVIEW)
    header=[row for key in ('welcome','workshop') for i,row in readjson(W/(key+'.json'))['frames']]
    assert len(header)==N_HEAD
    body=[]
    for p in movement_rolls():
        assert p.finished()
        for f,path,scene,h,size in readjson(p.side)['frames']:
            assert len(body)+1==f
            body.append([[path,h]])
    combined=header+body
    assert len(combined)==FOYER_END
    for i,refs in enumerate(combined):
        assert [q[:2] for q in hd[i]]==refs,(i+1,refs)
    models={}
    for k,v in readjson(QC/'白袍法师帽带与发束.json').items():
        a,b,_,name,_=SHOTS[k]
        m=INFO/'片头片尾三维'/('序幕 '+name+'.blend')
        assert hash256(m).lower()==v['fitted']['sha256'] and not v['fitted']['piercing_vertices']
        times=[(W/k/f'f{n:04d}.png').stat().st_mtime_ns for n in range(a,b+1)]
        assert min(times)>m.stat().st_mtime_ns
        models[k]=dict(scene=m.name,sha256=v['fitted']['sha256'],first_frame=a,last_frame=b,all_written_after_model=True)
    joined=[]
    for p,result in [(FINAL,PROOF/'穿门与第一拍.json'),(FOREWORD,QC/'片头复检'/'穿门与第一拍.json')]:
        info=readjson(result)
        assert info['source_hash']==hash256(p)
        assert info['percent_of_width']<=1.8 and .85<info['area_ratio']<1.32
        joined.append({k:info[k] for k in ('name','actual_dimensions','percent_of_width','area_ratio')})
    record=dict(screening=FINAL.name,screening_hash=view['sha256'],native=credits,same_source_frames=len(combined),
                same_png_layers=sum(map(len,combined)),first_act_packet_count=len(cover),packet_match_to_prologue=N_HEAD,
                same_fps=FPS,scene_revision=models,cut=joined)
    writejson(PROOF/'放映版与原生第一幕同源复核.json',record)
    print('MATCHED',len(combined),'frames,',record['same_png_layers'],'layers,',N_HEAD,'same prologue video packets.',flush=True)
    return record
def link(doc,p,title):
    assert p.is_file()
    return '['+title+'](<'+os.path.relpath(p,doc.parent).replace('\\','/')+'>)'
def add():
    record=compare()
    doc=PROOF/'放映版说明.md'
    root=OUT/'00-观影与工程说明.md'
    proof=PROOF/'放映版与原生第一幕同源复核.json'
    for p in [root,doc]:
        s=p.read_text(encoding='utf8')
        if FOREWORD.name not in s:
            heading='以下内容对应原曲起点的' if p==root else '| 时间 | 画面 |'
            assert heading in s
            ins=(link(p,FOREWORD,'原生 4K 第一幕')+'　1 分 59.54 秒，包含白袍法师、王宫、运河、市集和月下双龙。'
                +link(p,PREVIEW,'只看 22 秒片头')+'。'+'\n\n')
            if p==doc:
                ins+=f"放映版和原生 4K 第一幕的前 {record['same_source_frames']} 帧采用相同的 {record['same_png_layers']} 张原图与分层，逐张核对了文件路径和 SHA-256。"+link(p,proof,'同源复核')+'。\n\n'
            s=s.replace(heading,ins+heading,1)
            p.write_text(s,encoding='utf8')
        for url in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if not url.startswith(('http','#')):assert (p.parent/url.strip('<>')).exists(),(p,url)
    print('BOOKMARKS VERIFIED',flush=True)
if __name__=='__main__':add()
