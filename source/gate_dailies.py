"""Isolate factory-started Blender builds so a material from one file never crosses into another."""
import os,sys,subprocess,time
from pathlib import Path
from gate_timing import SHOTS
from uhd_book import ROOT
import psutil
BL=os.environ.get('BLENDER') or r'E:\steam\steamapps\common\Blender\blender.exe'
def run(script,*args):
    print('START',script,*args,flush=True)
    t=time.monotonic()
    cmd=[BL,'-b','--factory-startup','--threads','5','--python-exit-code','1','--python','source/'+script+'.py','--',*args]
    subprocess.run(cmd,cwd=ROOT,env=dict(os.environ),check=True,creationflags=subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    print('FINISHED',script,round(time.monotonic()-t),flush=True)
if __name__=='__main__':
    for name in sys.argv[1:]:
        if name in SHOTS:run('gate_show',name,'make')
    run('gate_walkcheck','incantation','gallop')
    print('CAMERA PACK READY',flush=True)
    for name in [*SHOTS.keys(),'kingdom_pov']:run('gate_rush',name)

