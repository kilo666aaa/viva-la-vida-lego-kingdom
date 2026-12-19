"""One-shot export: wait for the camera pass only while the specified active renderer exists."""
from greeting import *
import psutil
def shoot(pid):
    p=psutil.Process(pid)
    assert 'blender' in p.name().lower()
    end=83+LEAD
    while not png_ok(W/'pace'/f'f{end:04d}.png'):
        assert p.is_running(),'Blender exited during the entrance'
        time.sleep(5)
    assert all(png_ok(W/'pace'/f'f{i:04d}.png') for i in range(1,end+1))
    subprocess.run([sys.executable,'-u',str(ROOT/'source'/'greeting.py'),'first','short'],check=True)
if __name__=='__main__':shoot(int(sys.argv[1]))

