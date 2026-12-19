"""The Mandarin cut. Every sung line has one reading centre. No text over the instrumental scenes."""
from amber_book import *
from enamel import *
import csv
ZH=DEST/'05-Viva-La-Vida-最后一块金砖-原生4K-中文积木字幕版.mp4'
PREMIERE=DEST/'00-最后一块金砖-原生4K-中文首映版.mp4'
LANDING={
#             X     Y  size  bend flight bearing    motion arc   direction
    'crown':(.50,.839,153, -1.4, 39,  1),
    'dice': (.50,.852,145,  0.8, 22,  1),
    'cheer':(.50,.847,143,  0.0, 32, -1),
    'chime':(.50,.832,134, -0.2, 24,  1),
    'wind': (.233,.184,123, 2.1, 19, -1),
    'loss': (.50,.852,145,  0.0, 11, 1),
    'name': (.766,.282,116, -1.6, 14, 1),
    'bridge':(.50,.19,134,   .7, 30, 1),
    'home': (.50,.834,146,   .1, 28, 1),
}
def affected(a,b):return any(u.a<=b and u.b>=a for u in SCORE)
def base_size(s):return 97 if len(s.words)<13 else 93
def blue(u):return u.motion in ('home','wind') or u.num in (22,23,24,38,39,40,41,42,43)
def hero(img,u,f):
    x,y,size,tilt,curve,sign=LANDING[u.motion]
    x*=3840;y*=2160
    word=u.words;accent=u.accent
    addstars=u.motion not in ('name','wind')
    if addstars:word='✦'+word+'✦'
    st=size*.105
    total=measure(word,size,st)
    k=word.find(accent)
    location=layout(word,size,st)
    t=f-u.a;duration=u.length;left=u.b-f
    for j,ch,dx in location:
        q=(j/(len(word)-1));alpha0=q if sign==1 else 1-q
        order=abs(q*2.-1.) if u.motion in ('crown','chime','bridge') else alpha0
        flip=-1 if dx<0 else 1
        a=(t-4.2*order+.64)/8.8
        b=(left-3.8*(1.-order)+.62)/8.9
        entry=ease(a);e=1-entry;exit=1-ease(b)
        opacity=ease(a*1.4)*ease(b*1.18)
        if opacity<=.001:continue
        delay=t-4.2*order-8.6
        ring=0 if delay<0 else sin(delay*.735)*exp(-.205*delay)
        wait=clamp(t/duration)
        theta=tilt+.42*sin(t*.063)
        # The silhouette and its baseline remain legible for the sustained part of each phrase.
        z=curve*((2*dx/total)**2-.30)
        xv=x+dx+2.7*sin(t*.06+q*3.74)
        yv=y-z+dx*math.tan(rad(theta))+2.5*sin(t*.102-q*4.54)-size*.077*ring
        if u.motion=='wind':
            xv+=size*(3.2*e-3.4*exit)+20.*(1.-wait)
            yv+=size*(e*1.68-exit*.92)
        elif u.motion=='dice':
            xv+=dx*(-.42*e+.117*exit)
            yv+=size*(e*.853+exit*1.57)-size*.067*max(0.,1-abs(t-50.-q*7.)*.135)**2
        elif u.motion=='loss':
            xv+=(dx*.27)*e
            yv+=size*(-.67*e+1.06*exit)
        elif u.motion=='name':
            xv+=size*.12*(e-exit)
            yv+=size*(.53*e-.58*exit)
        else:
            xv+=flip*size*(.728*e+.62*exit)
            yv+=size*((1.02+.43*sin(j*3.22))*e+(-.94-.32*cos(j*5.55))*exit)*(1 if u.motion!='bridge' else -1)
        degree=theta+(.32*sin(t*.082+j*2.15))+flip*(21*e-17*exit)+ring*.59
        yaw=flip*(34*e-38*exit)+2.05*sin(t*.048-q*3)+flip*.94
        chshade=('cream_blue' if blue(u) else 'cream')
        if k<=j<k+len(accent) or ch=='✦':chshade='aqua' if blue(u) else 'warm' if u.motion=='name' else 'amber'
        art=glyph(ch,size,chshade,'hero')
        a0=1.-.233*e-.16*exit+.013*ring
        flare=.47*max(0.,1.-abs(t-18.-q*17.)*.184)
        composite(img,art,xv,yv,opacity,degree,a0,yaw,3.3+22*e-23*exit,flare)
def burn(img,f):
    u=BYFRAME.get(f)
    if not u:return img
    if u.motion:hero(img,u,f)
    else:
        l=ease((f-u.a+1.)/3.0);r=ease((u.b-f+1.)/3.1)
        y=1936+round(11*(1-l)-6*(1-r))
        # At the final nod the ruby actually crosses the ordinary subtitle baseline.
        # Use the same quiet corner through the three lines of this exchange.
        x={41:851,42:851,43:851}.get(u.num,1920)
        printline(img,u.words,x,y,base_size(u),u.accent,'quiet',l*r,blue=blue(u))
    return img
def export():
    srtout(INFO/'Viva-La-Vida-中文意译-正片.srt',[(u.a,u.b,u.text) for u in SCORE])
    with (INFO/'中文演唱与飞字.csv').open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.writer(out)
        w.writerow(['句','首帧','尾帧（含）','开始','结束（不含）','歌词意译','点金','运动','平均每秒字数'])
        for q in SCORE:
            w.writerow([q.num,q.a,q.b,srtclock(q.a-1),srtclock(q.b),q.text,q.accent,q.motion or '定行',round(len(q.words.replace('　',''))*24/q.length,2)])
    print('Mandarin',len(SCORE),'sung lines',len(FLIGHTS),'special flights',len(BYFRAME),'frames in song',max(len(q.words)*24/q.length for q in SCORE))
if __name__=='__main__':export()

