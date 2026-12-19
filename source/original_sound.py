"""Two switchable picture tracks and the supplied 16-bit stereo FLAC. No video or audio re-encode."""
from pathlib import Path
import sys,subprocess,json
from book import OUT,CHECK,ROOT,BRANCHES,END,MUSIC
from cut import ff,probe
from verify import hash256
MKV=OUT/'05-Viva-La-Vida-双画轨与原音.mkv'
def run(cmd):
    return subprocess.check_output([ff,'-v','error','-nostdin','-xerror',*map(str,cmd)])
def payload(path,stream,codec):
    return run(['-i',path,'-map',stream,'-c',codec,'-f','hash','-hash','sha256','pipe:1']).decode('ascii').strip().split('=')[-1].upper()
def build():
    inputs=[OUT/n for n in BRANCHES]
    meta=CHECK/'chapters.ffmeta'
    args=['-y','-i',inputs[0],'-i',inputs[1],'-i',MUSIC,'-f','ffmetadata','-i',meta,
          '-map','0:v:0','-map','1:v:0','-map','2:a:0','-map_metadata','3','-map_chapters','3','-c','copy',
          '-metadata:s:v:0','title=01  积木飞字','-metadata:s:v:1','title=02  无字画面','-metadata:s:a:0','title=Coldplay  |  Viva La Vida  ·  FLAC',
          '-metadata:s:v:0','language=eng','-metadata:s:v:1','language=und','-metadata:s:a:0','language=eng',
          '-disposition:v:0','default','-disposition:v:1','0','-disposition:a:0','default',MKV]
    run(args)
    print('Remux complete',MKV.name,MKV.stat().st_size,flush=True)
    info=json.loads(subprocess.check_output([probe,'-v','error','-count_packets','-show_entries','stream=index,codec_name,codec_type,nb_read_packets,width,height,r_frame_rate,sample_rate,channels,bits_per_raw_sample,start_time:stream_disposition=default:stream_tags=title:chapter=start_time,end_time:chapter_tags=title:format=duration,size','-of','json',str(MKV)]))
    assert len(info['chapters'])==19 and len(info['streams'])==3
    assert [s['codec_name'] for s in info['streams']]==['h264','h264','flac']
    assert [int(s['nb_read_packets']) for s in info['streams'][:2]]==[END,END]
    assert [s['disposition']['default'] for s in info['streams']]==[1,0,1]
    assert abs(float(info['format']['duration'])-END/24)<.003
    print('Chapters, stream count and total frames verified',flush=True)
    pcm0=payload(MUSIC,'0:a:0','pcm_s16le')
    pcm1=payload(MKV,'0:a:0','pcm_s16le')
    assert pcm0==pcm1,(pcm0,pcm1)
    print('PCM IDENTICAL',pcm1,flush=True)
    vhash=[]
    for idx,movie in enumerate(inputs):
        raw=payload(movie,'0:v:0','copy')
        alt=payload(MKV,f'0:v:{idx}','copy')
        assert raw==alt,(idx,raw,alt)
        vhash.append(raw)
    print('Both H.264 payloads match',flush=True)
    run(['-i',MKV,'-map','0:v:0','-map','0:v:1','-map','0:a:0','-f','null','NUL'])
    meta={'file':MKV.name,'sha256':hash256(MKV),'source_pcm_s16le_sha256':pcm0,'mkv_pcm_s16le_sha256':pcm1,'matching_h264_payloads_sha256':vhash,'decoded_both_streams':True,'probe':info}
    (CHECK/'双画轨与无损原音.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
    print('Archive decode OK',meta['sha256'],flush=True)
if __name__=='__main__':build()

