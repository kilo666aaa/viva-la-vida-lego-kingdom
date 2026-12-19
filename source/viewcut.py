"""Frame checks for the graded cut, at original frame coordinates."""
from cut import *
from PIL import Image,ImageFont,ImageDraw
def sheet(pos,cols=4,width=342,use_tone=True,output='review/inspect.jpg'):
    ims=frames("verse" in sys.argv)
    height=round(width*.5625)
    sheet=Image.new('RGB',(cols*(width+2),((len(pos)+cols-1)//cols)*(height+2)),(17,18,23))
    for j,f in enumerate(pos):
        a=cv2.imdecode(np.fromfile(str(ims[f]),np.uint8),cv2.IMREAD_COLOR)
        if use_tone:
            try:a=tone(a,f)
            except TypeError:a=tone(a)
        img=Image.fromarray(cv2.cvtColor(cv2.resize(a,(width,height),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB))
        d=ImageDraw.Draw(img);d.rectangle((0,height-16,38,height),fill=(11,11,16));d.text((3,height-16),str(f),'white')
        sheet.paste(img,(j%cols*(width+2),j//cols*(height+2)))
    sheet.save(output,quality=92)
if __name__=='__main__':
    sheet(list(map(int,sys.argv[1].split(','))),int(sys.argv[2]),int(sys.argv[3]))

