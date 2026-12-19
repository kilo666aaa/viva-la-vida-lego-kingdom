from uhd_encode import *
from amber_subs import burn
def still(path,img):
    cv2.imencode('.png',img,[cv2.IMWRITE_PNG_COMPRESSION,4])[1].tofile(str(path))
    assert png_ok(path)
def grab(path,f):
    im=load_frame(f,False)[0]
    burn(im,f)
    still(path,im)
    print(f,path.name,path.stat().st_size,flush=True)
def main():
    out=INFO/'中文画面';out.mkdir(parents=True,exist_ok=True)
    for f,t in [(324,'加冕'),(429,'众人'),(2675,'小鸟的眼睛'),(2705,'风起'),(3284,'谁还愿意为王'),(3796,'王冠'),(5021,'等待'),(5310,'回到桥上')]:
        if png_ok(FILES[False][f]):grab(out/f'{f:04d}-{t}.png',f)
if __name__=='__main__':main()
