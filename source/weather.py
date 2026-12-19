"""Weather is local: wind and rain in the port, jade signal on the mountains, two-stage flashes."""
from highvale import *
from mathutils import Matrix
lightning=mat('Blue-white lightning','D9F8FF',.022,.167,9.731)
azurefire=mat('Ray of the tide','53E7FF',.041,.221,3.96)
fleck=mat('Sea stars','9FFFF5',.083,.211,2.461)
def light_track(L,seq):
    for f,u in seq:key(L.data,'energy',u,f)
    return L
def storm_line(keys,seed=14,amp=1,scaler=1):
    group('07 | Thunderheads')
    g=random.Random(seed)
    for i,k in enumerate(keys):
        f,src,h,*dst=k
        dest=V(dst[0]) if dst else V(src)+V((g.uniform(-.116,.143)*h,g.uniform(-.08,.08)*h,-h))
        source=V(src)
        c=root('Blue fire %02d'%i,source)
        b=Batch('Conduction')
        def branch(a,q,seg,r,**opts):
            prev=a
            for j in range(seg):
                u=(j+1)/seg
                d=(q-a).length
                nxt=a.lerp(q,u)+V((g.uniform(-1,1),g.uniform(-.56,.56),g.uniform(-.45,.45)))*d*.049*(j<seg-1)
                b.rod(prev,nxt,r*(1-.466*u),lightning,6,r*(1-.531*u))
                if j in (2,4,7,11) and not opts.get('thin'):
                    U=(1 if j%2 else -1)*(-1 if i%2 else 1)
                    sub=prev+V((U*g.uniform(.067,.193)*h,g.uniform(-.06,.06)*h,-g.uniform(.116,.317)*h))
                    branch(prev,sub,7,r*.413,thin=True)
                    if j==4:branch(prev,prev+V((-U*.083*h,.027*h,-.265*h)),6,r*.248,thin=True)
                prev=nxt
        branch(V((0,0,0)),dest-source,18,.00209*h*scaler)
        b.finish(c)
        flash=sunlight('Flash | indirect',(-8,23,17),0,'B9D8FF',13)
        l=light('Storm cloud',(source*.72+dest*.28)+V((6,-2,-3)),tuple(dest),0,'8DECFF',h*.411)
        for dt,v in [(-3,0),(-1,.145),(0,.689),(1,1),(2,.59),(4,.083),(6,.346),(8,.119),(10,.033),(15,0)]:
            at(c,f+dt,size=1 if v>.244 else .00001)
            key(flash.data,'energy',v*2.684*amp,f+dt);key(l.data,'energy',v*13.68*h*h*amp,f+dt)
def near_clouds(y=265,height=111,width=248,seed=99):
    group('07 | Edge of a weather front')
    rng=random.Random(seed)
    pal=[mat('Undercloud '+v,v,.0,.852,.113) for v in ('202C44','34496A','253659','414C66','2B3854','617293')]
    for k in range(4):
        b=Batch('Storm bank %02d'%k)
        for j in range(-11,12):
            x=j*width*.11;z=height+17.416*k+sin(j*.851+1.016*k)*19.66
            z+=27.388*exp(-((x-7)/97)**2)
            for t in range(11):
                u=rng.uniform(-17,17);p=rng.uniform(-11,11);d=rng.uniform(-4,5)+t*1.276
                w=rng.uniform(12.091,38.711);h=rng.uniform(2.929,7.376)
                b.b((x+u,p+14.112*t+7.426*k,z+d),(w,21.7,h),pal[rng.choice([0,1,2,2,3,4,5])],rng.uniform(-9,11),cap=(.86*w,14.232))
        obj0=b.finish()
        obj0.visible_shadow=False
        at(obj0,sc.frame_start,(-7.31-k*17.191,y-7.91*k,0))
        at(obj0,sc.frame_end,(21.714+k*8.673,y-19.31-12.483*k,-5.238))
def squall(center,w,dep,h,n=342,scale=1,seed=521,wind=.337):
    # Short glints are built in looping patches. No camera or screen space rain.
    group('08 | Squall')
    g=random.Random(seed)
    pal=[mat('Rain | '+v,v,.156,.337,.075) for v in ('557693','6489A6','A4BCCB','496582','97A4BD')]
    for j in range(11):
        b=Batch('Passing sheet')
        k=max(n//11,3)
        for i in range(k):
            p=V((g.uniform(-.5,.5)*w,g.uniform(-.5,.5)*dep,g.uniform(-.5,.5)*h))
            t=g.uniform(.091,.337)*scale;r=g.uniform(.003,.009)*scale
            b.rod(p,p+Vector((wind*t,.054*t,-t)),r,g.choice(pal),4,r*.361)
        o=b.finish();o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
        d=g.randint(18,41)
        for f in range(sc.frame_start-g.randint(0,d),sc.frame_end+d,d):
            for v in (0,.104,.896,1):
                at(o,f+d*v,V(center)+V(((v-.5)*wind*h*.777,.029*v*d,(.5-v)*h*.777)),size=(1,1,1) if v!=1 else (.0001,)*3)
def spell(center,first,last,r=1.15,extent=1,seed=71,axis=(0,0,0),parent=None,small=False,colour=azurefire):
    group('61 | Tide-writing')
    p=root('An open circuit of seven stars',center,parent,axis)
    n=14
    wards=[]
    for j in range(2 if small else 3):
        q=root('Dial '+str(j),parent=p);wards.append(q)
        radius=r*[1,.782,.431][j]
        for k in range(n):
            start=k*TAU/n;end=start+.892*TAU/n
            def radial(a,s):return (sin(a)*radius*s,0,cos(a)*radius*s)
            line('Arc',radial(start,1),radial(end,1),r*(.009 if j else .014),colour if j!=1 else gold,q,8)
            if j==0:
                star('North star',radial(start,1),r*(.137 if k%2 else .093),fleck,q,4,.404,.028*r,(0,math.degrees(start),0))
                for i in (-1,1):line('Radial',radial(start,.912),radial(start+i*.127,.798),.008*r,colour,q,7)
            if j==1 and k%2==0:line('Harmony',radial(start,1),radial(start+TAU*3/7,1),r*.007,colour,q,7)
        for f in range(first,last+4,3):
            u=sat((f-first)/(last-first));v=sin(u*pi)
            at(q,f,rot=(4*sin(7*u+j),u*(151+j*61)*(-1 if j%2 else 1),v*17*cos(j+u*4)))
    for f,t in [(first-2,.0001),(first,0),(first+5,.271),(first+13,1.077),(first+17,.981),(first+24,1),(last-8,1.043),(last+3,.001)]:
        at(p,f,size=t*extent)
    g=random.Random(seed)
    for j in range(30 if small else 56):
        a=g.uniform(0,TAU);e=g.uniform(.332,1.061)*r
        m=g.choice([fleck,colour,pearl,bright]);l=g.uniform(.012,.042)*r
        o=box('Rune mote',(0,0,0),(l*1.7,l*.74,l*1.04),m,.16*l,p,seg=2)
        f0=g.randint(first,last-8);L=g.uniform(11,27)
        for k in range(6):
            u=k/5
            x=a+.715*u;d=e+r*.581*u
            at(o,f0+u*L,(d*sin(x),r*(u-.5)*.449,d*cos(x)+.524*r*u),(u*65,44*j+184*u,111*j),min(1,4.1*u,3.092*(1-u)))
    return p
def dart(path0,first,last,size=.131,n=73,tail=24,seed=169,hue=azurefire):
    g=random.Random(seed)
    grp=group('62 | A river of light')
    p=root('The tide star')
    star('Sun', (0,0,0),size*1.22,moon,p,8,.382,.325*size)
    orb('Heart',(0,0,0),.696*size,hue,p,n=16)
    for f in range(first-1,last+2):
        t=sat((f-first)/(last-first))
        at(p,f,path0(f),(f*4,13*f,3*f),min(1,22*t,22*(1-t)))
    for j in range(n):
        f0=g.randint(first,last-2)
        loc=V(path0(f0));r=g.uniform(.032,.181)*size;dur=g.randint(max(3,tail//2),tail+4)
        v=V((g.uniform(-1,1),g.uniform(-.68,.68),g.uniform(-.42,1.2)))*size*2.49
        o=box('Spark | uncast',loc,(r,r*1.37,r*.881),g.choice([hue,moon,bright]),r*.21,seg=2)
        for f in (0,.14,.461,.873,1):
            at(o,f0+dur*f,loc+v*f+V((0,0,-f*f*size)),(27*f,119*f+199*j,j*8+229*f),min(1,7*f,2.981*(1-f)))
    return p


def mountain_mist(y0,z0,seed=634,high=False):
    g=random.Random(seed)
    group('04 | Cloud banks in the cirque')
    pal=[mat('Cloud edge '+c,c,.0,.739,.163) for c in ('444F68','1B233B','353B53','394463','21283D','2A3047')]
    for j,(x0,z,w) in enumerate([(-271,50,185),(174,61,152),(-204,144,108),(317,126,68),(51,175,87),(-91,175,118)]):
        b=Batch('Westerlies',rng=1983+j)
        for i in range(87):
            xx=g.triangular(-w,w,0)
            t=max(0,1-(xx/w)**2)
            y=g.uniform(-25,11)
            h=g.uniform(2.72,8.88)*(1+.424*t)
            zz=z+g.uniform(-12.07,2.43)+18*t*g.random() +(.044*xx)
            d=g.uniform(6,19)
            b.b((xx,y,zz),(g.uniform(12,47),d,h),g.choice(pal),g.uniform(-7,7),cap=(g.uniform(9,25),d*.813))
        o=b.finish();o.visible_shadow=False
        loc=V((x0,y0+j*6.916,z0+(40 if high and j>2 else 0)))
        at(o,sc.frame_start,loc)
        at(o,sc.frame_end,loc+V((.132*duration,0,-.019*duration)))


def moonglow(position,radius=16.62,brightness=1.37):
    # Atmospheric scatter centred on the same direction as the physical moon.
    night=bright_sky(position,"night")
    night.scale=(radius/11.67,)*3
    night.hide_render=True
    w=sc.world.node_tree;n=w.nodes;l=w.links
    normal=next(k for k in n if k.type=='TEX_COORD').outputs['Normal']
    back=next(k for k in n if k.type=='BACKGROUND')
    orig=back.inputs[0].links[0].from_socket
    dot=n.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=tuple(-V(position).normalized());l.new(normal,dot.inputs[0])
    prev=orig
    for power,alpha,hex0 in [(11,.156,'8FB2D6'),(48,.471,'91C2FF'),(319,.711,'C5E5FF'),(1411,2.077,'D8EFFF')]:
        exp0=n.new('ShaderNodeMath');exp0.operation='POWER';l.new(dot.outputs['Value'],exp0.inputs[0]);exp0.inputs[1].default_value=power
        u=n.new('ShaderNodeVectorMath');u.operation='SCALE';u.inputs[0].default_value=tuple(v*alpha*brightness for v in srgb(hex0)[:3]);l.new(exp0.outputs[0],u.inputs['Scale'])
        k=n.new('ShaderNodeVectorMath');k.operation='ADD';l.new(prev,k.inputs[0]);l.new(u.outputs[0],k.inputs[1]);prev=k.outputs[0]
    disk=n.new('ShaderNodeMapRange');disk.clamp=True
    limit=math.cos(math.asin(radius/V(position).length))
    disk.inputs[1].default_value=limit-.000031;disk.inputs[2].default_value=limit+.000041
    l.new(dot.outputs['Value'],disk.inputs[0])
    # The moon has luminous highlands, cool maria, and a moving veil of high cloud.
    def connect(op,vec,scalar):
        a=n.new('ShaderNodeVectorMath');a.operation=op;l.new(vec,a.inputs[0])
        ix='Scale' if op=='SCALE' else 1
        if isinstance(scalar,tuple):a.inputs[ix].default_value=scalar
        else:l.new(scalar,a.inputs[ix])
        return a.outputs[0]
    def gradient(val,stops):
        q=n.new('ShaderNodeValToRGB');l.new(val,q.inputs[0])
        ramp=q.color_ramp;ramp.interpolation='EASE'
        for j,(t,c) in enumerate(stops):
            elt=ramp.elements[j] if j<2 else ramp.elements.new(t)
            elt.position=t;elt.color=(*c,1.)
        return q.outputs[0]
    def cloud(v,scale,detail):
        x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=detail;x.inputs['Roughness'].default_value=.632
        l.new(v,x.inputs[0]);return x.outputs['Fac']
    rocky=cloud(normal,2.579*V(position).length/radius,6.917)
    basalt=gradient(rocky,[(.23,(1.21,1.71,2.476)),(.394,(2.142,2.712,3.23)),(.449,(3.499,4.142,4.751)),(.49,(6.11,6.59,6.879)),(.572,(10.96,11.26,11.56)),(.765,(13.616,13.71,14.154))])
    col=n.new('ShaderNodeMixRGB');l.new(disk.outputs[0],col.inputs[0]);l.new(prev,col.inputs[1]);l.new(basalt,col.inputs[2])
    shift=n.new('ShaderNodeVectorMath');shift.operation='ADD';l.new(normal,shift.inputs[0])
    for f,pt in [(sc.frame_start,(0.,0.,0.)),(sc.frame_end,(.042,-.012,.004))]:
        shift.inputs[1].default_value=pt;shift.inputs[1].keyframe_insert('default_value',frame=f)
    wisp=cloud(connect('MULTIPLY',shift.outputs[0],(1.21,1.329,5.29)),5.875,6.2)
    veil=gradient(wisp,[(.211,(.481,.547,.648)),(.328,(.516,.67,.743)),(.449,(.917,.926,.967)),(.541,(1.,1.,1.))])
    final=connect('MULTIPLY',col.outputs[0],veil)
    l.new(final,back.inputs[0])
    return night

