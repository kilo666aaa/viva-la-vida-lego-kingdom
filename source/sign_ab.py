"""A/B of actual H.264 pressings at identical time. The top is before, the bottom is after."""
from sign_clock import *
from uhd_encode import ff,probe,packet_check,outputinfo,hash256,writejson,subprocess,report
import json
old=ROOT/'work'/'before_drift'/SIGN_PRINT.name
shelf=SIGN_PRINT.parent/'旧版对比';shelf.mkdir(exist_ok=True,parents=True)
both=shelf/'星屑分布-上旧下新-同步对比.mp4'
def shas(p):
    args=[probe,'-v','error','-select_streams','a:0','-show_packets','-show_entries','packet=data_hash','-show_data_hash','sha256','-of','json',str(p)]
    return [r['data_hash']for r in json.loads(subprocess.check_output(args))['packets']]
def mix():
    assert old.is_file() and hash256(old)!=hash256(SIGN_PRINT) and shas(old)==shas(SIGN_PRINT)
    txt='[0:v]scale=w=1152:h=648:flags=lanczos[old];[1:v]scale=w=1152:h=648:flags=lanczos[new];[old][new]vstack=inputs=2[v]'
    tmp=both.with_suffix('.stage.mp4')
    subprocess.run([ff,'-nostdin','-xerror','-v','error','-y','-threads','2','-i',str(old),'-threads','2','-i',str(SIGN_PRINT),'-filter_complex_threads','2','-filter_complex',txt,'-map','[v]','-map','1:a:0','-c:a','copy','-c:v','libx264','-threads','4','-crf','12','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movie_timescale','24000','-video_track_timescale','24000','-movflags','+faststart','-metadata','title=星屑分布 · 上旧 下新',str(tmp)],check=True)
    assert packet_check(tmp,N_SIGN)['packets']==N_SIGN
    assert shas(tmp)==shas(SIGN_PRINT)
    subprocess.run([ff,'-v','error','-xerror','-threads','3','-i',str(tmp),'-f','null','-'],check=True)
    tmp.replace(both)
    writejson(QC/'星屑分布调整.json',dict(old=hash256(old),new=hash256(SIGN_PRINT),same_audio_packets=len(shas(SIGN_PRINT)),compare=hash256(both),top='previous V-shaped cluster',bottom='offset clusters with independent wind and drag',frames=N_SIGN))
    report('DISTRIBUTION TEST COMPLETE',both)
if __name__=='__main__':mix()
