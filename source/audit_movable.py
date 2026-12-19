"""Compare the pixels and audio recovered by the Blender edit with and without linked source folders."""
from audit_vse import *
def run():
    d=readjson(folder/'moved.json')
    assert d['content_sha256']==hash256(EDITOR).lower()
    assert len(d['scenes'])==2
    for s in d['scenes']:
        idx=s['index']
        s['matching_pixels']=[]
        for left,right in s['stills']:
            a=rawfile(folder/left)[0]
            b=rawfile(folder/right)[0]
            assert np.array_equal(a,b),left
            s['matching_pixels'].append(left)
        a,b=(stereo16(folder/n) for n in [f'moved{idx}.flac',f's{idx}_mix.flac'])
        assert np.array_equal(a,b)
        s['matching_mix_samples']=len(a);s['pcm_sha256']=hashlib.sha256(a).hexdigest()
    trial=(folder/d.pop('staging')).resolve()
    assert trial.is_relative_to((folder/'portability').resolve()) and trial.name=='剪辑'
    for asset in [*MASTERS,TRACK,EDITOR,FILM]:
        temp=trial/asset.name
        if temp.exists():
            assert temp.samefile(asset) and temp.stat().st_nlink>=2
            temp.unlink()
    d['temporary_links_released']=True
    writejson(QC/'五文件独立剪辑复验.json',d)
    report('ISOLATED MOVIES, SWITCHES AND EMBEDDED AUDIO OK')
if __name__=='__main__':run()

