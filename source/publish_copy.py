"""Copy only H.264 picture, keeping timings intact. Never submits to a service."""
from uhd_encode import ff,probe,ROOT,outputinfo,hash256,report,writejson
import subprocess,json,os,sys
from pathlib import Path
home=ROOT/'deliver'
ready=home/'发布准备'
receipts=ready/'画面核验'
receipts.mkdir(exist_ok=True)
targets={
 'backstage':(home/'06-最后一块金砖-从模型到成片.mp4',ready/'03-从模型到成片-完整花絮-无音轨-1080p.mp4',1117),
 'clean1080':(home/'02-Viva-La-Vida-最后一块金砖-无字版.mp4',ready/'04-最后一块金砖-无歌词无音轨-1080p.mp4',5795)
}
def packets(p):
    args=[probe,'-v','error','-select_streams','v:0','-show_packets','-show_data_hash','sha256','-show_entries','packet=pts_time,dts_time,duration_time,flags,data_hash','-of','json',str(p)]
    return json.loads(subprocess.check_output(args))['packets']
def copy(mode):
    src,dest,n=targets[mode]
    orig=outputinfo(src);track=orig['streams'][0]
    assert track['codec_name']=='h264' and int(track['nb_frames'])==n and track['r_frame_rate']=='24/1'
    tmp=dest.with_suffix('.stage.mp4');clock=track['time_base'].split('/')[1]
    cmd=[ff,'-v','error','-nostdin','-y','-xerror','-i',str(src),'-map','0:v:0','-an','-sn','-dn','-map_chapters','-1','-map_metadata','-1','-c:v','copy','-video_track_timescale',clock,'-movie_timescale',clock,'-metadata','title='+dest.stem,'-movflags','+faststart',str(tmp)]
    subprocess.run(cmd,check=True)
    new=outputinfo(tmp);v,=new['streams']
    assert v['codec_type']=='video' and int(v['nb_frames'])==n and v['r_frame_rate']==track['r_frame_rate']
    assert (v['width'],v['height'])==(track['width'],track['height'])
    a=packets(src);b=packets(tmp);assert len(a)==len(b)==n
    assert all(x['data_hash']==y['data_hash'] for x,y in zip(a,b))
    assert all(abs(float(x['pts_time'])-float(y['pts_time']))<.00001 for x,y in zip(a,b))
    tmp.replace(dest)
    report('IDENTICAL VIDEO PACKETS AND TIMESTAMPS',dest.name,n,len(new['streams']),new['format'])
    writejson(receipts/(dest.stem+'.json'),dict(source=src.name,output=dest.name,sha256=hash256(dest),frames=n,video_packets_match=True,pts_match=True,has_audio=False,metadata=new))
if __name__=='__main__':
    for mode in sys.argv[1:]:copy(mode)

