"""Flying words. A narrow hand-built alphabet of slopes, beams, studs and deep-blue enamel.
No bitmap fonts, decals, or screen inserts. The tracking rig is keyed in world space.
All marks are editable in the scenes under Lyric Atelier.
"""
from acting import *
from refrain import gets
from mathutils import Matrix
from math import atan2,hypot
import studio
# XZ coordinates of mitred beams. Slanted legs and polygonal counters share the same stud pitch.
SHAPES={
 'A':(4.45,[[(0,0),(0,4.79),(1.12,6),(3.33,6),(4.45,4.79),(4.45,0)],[(.18,2.39),(4.29,2.39)]]),
 'B':(4.32,[[(0,0),(0,6),(3.25,6),(4.239,5.041),(4.239,3.972),(3.153,3),(0,3)],[(3.153,3),(4.388,2.031),(4.388,.944),(3.32,0),(0,0)]]),
 'C':(4.18,[[(4.12,5.248),(3.324,6),(.971,6),(0,5.119),(0,1.011),(.974,0),(3.268,0),(4.16,.792)]]),
 'D':(4.34,[[(0,0),(0,6),(3.08,6),(4.34,4.682),(4.34,1.294),(3.08,0),(0,0)]]),
 'E':(3.99,[[(3.975,6),(0,6),(0,0),(3.975,0)],[(.001,3),(3.171,3)]]),
 'F':(3.93,[[(0,0),(0,6),(3.93,6)],[(.103,3.04),(3.13,3.04)]]),
 'G':(4.418,[[(4.103,5.352),(3.33,6),(1.109,6),(0,4.961),(0,1.07),(1.111,0),(3.383,0),(4.418,.988),(4.418,2.627),(2.67,2.627)]]),
 'H':(4.32,[[(0,0),(0,6)],[(0,3),(4.32,3)],[(4.32,0),(4.32,6)]]),
 'I':(1.692,[[(0,0),(1.692,0)],[(.846,0),(.846,6)],[(0,6),(1.692,6)]]),
 'J':(3.843,[[(0,1.22),(.988,0),(2.821,0),(3.843,1.029),(3.843,6),(1.893,6)]]),
 'K':(4.116,[[(0,0),(0,6)],[(.087,2.414),(4.116,6)],[(1.621,3.66),(4.116,0)]]),
 'L':(3.758,[[(0,6),(0,0),(3.758,0)]]),
 'M':(5.713,[[(0,0),(0,6),(2.868,2.826),(5.713,6),(5.713,0)]]),
 'N':(4.746,[[(0,0),(0,6),(4.746,0),(4.746,6)]]),
 'O':(4.444,[[(1.036,0),(0,1.015),(0,4.981),(1.051,6),(3.394,6),(4.444,4.981),(4.444,1.019),(3.401,0),(1.036,0)]]),
 'P':(4.277,[[(0,0),(0,6),(3.236,6),(4.277,5.019),(4.277,3.739),(3.236,2.706),(.171,2.706)]]),
 'Q':(4.527,[[(1,0),(0,1),(0,5),(1,6),(3.316,6),(4.331,5),(4.331,1.239),(3,0),(1,0)],[(2.683,1.634),(4.527,-.38)]]),
 'R':(4.321,[[(0,0),(0,6),(3.166,6),(4.209,5.081),(4.209,3.92),(3.166,2.93),(.146,2.93)],[(2.148,2.921),(4.321,0)]]),
 'S':(4.143,[[(4.014,5.43),(3.21,6),(1.011,6),(0,5.109),(0,4.024),(.918,3.202),(3.197,2.793),(4.146,1.979),(4.146,.945),(3.116,0),(.922,0),(.019,.688)]]),
 'T':(4.399,[[(0,6),(4.399,6)],[(2.199,5.81),(2.199,0)]]),
 'U':(4.334,[[(0,6),(0,1.127),(1.117,0),(3.217,0),(4.334,1.127),(4.334,6)]]),
 'V':(4.717,[[(0,6),(.162,4.311),(2.07,0),(2.661,0),(4.555,4.311),(4.717,6)]]),
 'W':(6.013,[[(0,6),(0,1.791),(.937,0),(1.379,0),(3.009,2.673),(4.63,0),(5.081,0),(6.013,1.791),(6.013,6)]]),
 'X':(4.496,[[(0,6),(4.496,0)],[(0,0),(4.496,6)]]),
 'Y':(4.521,[[(0,6),(0,5.164),(2.26,2.931),(4.521,5.164),(4.521,6)],[(2.26,2.931),(2.26,0)]]),
 'Z':(4.317,[[(0,6),(4.317,6),(0,0),(4.317,0)]])
}
def palette0(rule):
    def enamel(name,h,metal,rough,power):
        return mat('Lyric • '+name,h,metal,rough,power)
    ink=enamel('Abyss','061025',.037,.409,.074)
    base=enamel('Side panels','0E1937',.089,.363,.147)
    gold=enamel('Honeycomb','C36A13',.278,.292,.279)
    if rule in ('wind','tide'):
        gold=enamel('Tidewall','169FAD',.319,.251,.47)
        base=enamel('Peacock','095367',.221,.275,.16)
    top=enamel('Moon ivory','FFF4D7',.061,.282,.571)
    emphasis=enamel('Toffee','FFAF12',.147,.254,.615)
    if rule=='wind':emphasis=enamel('Moon white','88F7FF',.068,.216,1.141)
    if rule=='ember':emphasis=enamel('Amber','FFB966',.108,.207,.857)
    return ink,base,gold,top,emphasis
def engrave(lett,parent,mats,accent,seed,rule):
    ink,base,border,face,lit=mats
    m=lit if accent else face
    dimple=mat('Lyric • stud undercut '+str(int(accent)),'A35B10' if accent else 'BCA385',.18,.367,.228)
    studface=mat('Lyric • glazing '+str(int(accent and rule!='wind')),'FFCD4A' if accent and rule!='wind' else 'FFFAEC',.08,.241,.814)
    rng=random.Random(seed)
    W,curves=SHAPES[lett];studs=[];n=0
    g=root('Tile '+lett,parent=parent)
    strokes=[]
    for i,pts in enumerate(curves):
        for u0,v0 in zip(pts,pts[1:]):
            x,z=u0[0]-W/2,u0[1]-3
            dx,dz=v0[0]-u0[0],v0[1]-u0[1]
            length=hypot(dx,dz)
            if length<.02:continue
            a=math.degrees(atan2(dz,dx))
            mid=(x+dx*.5,0,z+dz*.5)
            s=root('Segment %02d'%n,mid,g,(0,-a,0));strokes.append((s,mid,-a,n));n+=1
            for name,d,y,w,r,material in [('Shadow',1.465,.75,2.924,.251,ink),('Side',.992,-.289,2.497,.188,base),('Lip',.361,-.831,1.909,.104,border),('Plate',.422,-1.091,1.564,.115,m)]:
                o=box(name,(0,y+.0019*n,-.211*cos(R(a)) if name=='Shadow' else 0),(length+.67*w,d,w),material,r,s,seg=3)
                o.visible_shadow=False
            holes=max(1,round(length/1.529))
            for k in range(holes+1):
                h=k/holes
                px=x+dx*h;pz=z+dz*h
                if any((px-u)**2+(pz-v)**2<1.033 for u,v in studs):continue
                studs.append((px,pz))
                pos=(h-.5)*length
                o=cyl('Recess',(pos,-1.319,0),.484,.109,dimple,s,(90,0,0),16,.032)
                o.visible_shadow=False
                o=cyl('One stud',(pos,-1.489,.0),.39,.34,studface,s,(90,0,0),16,.073)
                o.visible_shadow=False
    return g,strokes
def layout(text):
    result=[];cursor=0;idx=0
    for c in text:
        if c==' ':
            cursor+=3.346;idx+=1;continue
        w=SHAPES[c][0]
        result.append((c,cursor+w/2,idx))
        cursor+=w+3.08
    return [(c,x-(cursor-3.08)/2,k) for c,x,k in result],cursor-.565
def guidepos(f,rows):
    return interp(f,[(row[0],row[1:]) for row in rows])
def place(p,start,end,keys,rule):
    # In frame coordinates only the centre and angular size are specified.
    # The actual solid strokes pass through world space, intersect the scenery, and are lit by the same lights.
    previous=None
    markers={fr for fr,_ in studio.camera_tracks}
    for f in range(start-1,end+2):
        sc.frame_set(f);cam=studio.camera_at(max(sc.frame_start,f));model=cam.matrix_world.copy()
        cx,cy,hs,depth,roll,rise=guidepos(f,keys)
        dst=cam.data.dof.focus_distance*depth
        if rule=='chime' and start==1687:
            # First take shelter behind the nearer piers. The strike brings the letters through the opening.
            dst+=max(0,1-ease(f,1691,1708))*1.036
        w=dst*cam.data.sensor_width/cam.data.lens;h=w*9/16
        rate=hs*h/8.27
        tr=model@Matrix.Translation(((cx-.5)*w,(.5-cy)*h,-dst))
        tr=tr@Matrix.Rotation(R(-90),4,'X')@Matrix.Rotation(R(roll),4,'Y')
        tr=tr@Matrix.Rotation(R(4.191*sin((f-start)*.074)),4,'Z')@Matrix.Rotation(R(-6.762),4,'X')
        vec=tr.to_translation()
        rot=tr.to_euler('XYZ',previous) if previous is not None else tr.to_euler()
        previous=rot.copy()
        samples=[f]+([f-.373] if f in markers else [])+([f+.373] if f+1 in markers else [])
        for t in samples:
            at(p,t,vec,tuple(map(math.degrees,rot)),rate)
def title(name):
    cue=gets(name)
    word=cue['phrase'];start=cue['start'];end=cue['end'];rule=cue['movement'];keys=cue['placement']
    group('85 | Lyric Atelier • '+word)
    m=palette0(rule);letters,W=layout(word);N=len(letters);g=random.Random(start*137)
    track=root('The arc | '+word)
    place(track,start,end,keys,rule)
    frames=end-start
    settle=round(min(21.1,frames*.265))
    exit0=end-round(min(19.3,frames*.26))
    entry=settle*.416
    for j,(c,x,k) in enumerate(letters):
        u=j/max(1,N-1);sgn=(-1 if x<0 else 1)
        order=(abs(2*u-1) if rule=='chime' else (1-u if rule=='wind' else u))
        inset=start+round(order*entry)
        lock=inset+round(settle-entry)
        out=exit0+round((1-order if rule=='chime' else order)*7.2)
        tail=min(end,out+round(frames*.174))
        cap,parts=engrave(c,track,m,k==cue['accent'],start+j,rule)
        seed=g.uniform(0,TAU)
        def location(t):
            rib=guidepos(t,keys)[5]
            z0=rib*((x/(.5*W))**2-.304)
            z0+=.228*sin(.136*(t-lock)-u*3.167)+.104*cos(.19*t+seed)
            y0=.74*cos(.137*t+seed)+.179*sin(.063*t+u)
            return V((x,y0,z0))
        # stagger, lift, coast, then separate into physical tiles
        for f in sorted(set([inset-1,inset,lock,lock+2,lock+5,out,tail,tail+1]+list(range(inset,tail+1,2)))):
            a=ease(f,inset,lock);e=ease(f,out,tail)
            dt=f-lock;ring=(sin(dt*.727)*exp(-.218*dt) if dt>=0 else 0)
            k0=1-a
            z=location(f)
            if rule=='pennant':
                src=V((sgn*(.79*W-abs(x)),11.69,13.77+6*sin(seed)))
                dst=V((sgn*(W*.719-abs(x)),-19.38,25.83+14*sin(seed)))
            elif rule=='dice':
                src=V((-x*.841,12.32,13.47+7*cos(seed)))
                dst=V((sgn*(.13*W+9.321),-19.319,-24.614+8*cos(seed)))
                z.z+=max(0,1-abs(f-1037-u*4)*.137)**2*1.82
            elif rule=='wind':
                src=V((58.71+.494*x,26.479,-14.72+9*cos(seed)))
                dst=V((-63.498,-13.611,26.731+14*sin(seed)))
            elif rule=='ember':
                src=V((-x*.58-25,17.846,-26.18+8*sin(seed)))
                dst=V((-x*.394+6*cos(seed),14,31.79+10*sin(seed)))
            elif rule=='tide':
                src=V((-x*.137,9.31,-22.641+3.63*sin(seed)))
                dst=V((-x*.74,13.131,27.471+16*sin(seed)))
            else:
                src=V((-x*.832,21.751,12.489+4.34*cos(seed)))
                dst=V((sgn*(W*.697-abs(x)),14.87,27.11+6.372*sin(seed)))
            z+=src*k0+dst*e
            z.z+=sin(pi*a)*(3.24+1.721*sin(seed))+1.152*ring
            angle=(2.726*sin(.19*f+seed)+sgn*(k0*69.4-e*81),(.987*sin(f*.166+u*8)+2*ring+sgn*(k0*37.676+e*68.396)),2.927*cos(f*.131+seed)+sgn*(k0*146.173+e*139.67))
            size=max(.0001,min(1.,a*2.921,(1-e)*2.541)*(1+.098*ring))
            at(cap,f,z,angle,size)
        for s,p,r,n in parts:
            dir0=V((4.713*sin(n*39+seed),5.701*cos(n*2.77+seed),5.637*sin(n*3.69-seed)))
            for f,k0 in [(inset,.768),(lock-3,.074),(lock,0),(out+2,0),(tail,1.67)]:
                at(s,f,V(p)+dir0*k0,(34.09*k0*sin(n),r+71.37*k0*cos(n*1.74),63*k0*sin(n*8)))
    for j in range(2):
        sig=root('Compass rose',parent=track)
        s=1 if j else -1
        star('Cut brass',(0,.037,0),2.67,m[0],sig,4,.42,.911)
        star('Pearl',(0,-.549,0),2.113,m[4],sig,4,.434,.419)
        stud('Inlay',(0,-.847,0),.523,.161,m[3],sig,(90,0,0))
        for f in range(start,end+3,2):
            u=ease(f,start+settle-7,start+settle+3)*(1-ease(f,exit0,exit0+7))
            at(sig,f,(s*(W*.5+3.714+1.339*cos(f*.095)),.083,guidepos(f,keys)[-1]*.726+.441*sin(.117*f)),(0,7*f,0),max(.0001,u*(1+.134*sin(.127*f))))
    if rule=='dice':
        # As the shot drops close to the towers of the model city the iris follows the falling die.
        for f in range(1012,1049):
            sc.frame_set(f)
            dof=studio.camera_at(f).data.dof
            key(dof,'aperture_fstop',dof.aperture_fstop+1.426*ease(f,1021,1029)*(1-ease(f,1031,1039)),f)
    sc.frame_set(sc.frame_start)
    return start,end

