"""Vesper v2 | The guilds. Batched, manifold architectural details in metres.
Every rigid building is a separate mesh with named materials, not a projected backdrop.
"""
from studio import *
import numpy as np
import studio as st
from mathutils import Quaternion
@lru_cache(None)
def surf(title,h,kind='plaster',rough=.5,metal=.04,glow=0):
    m=mat(title,h,metal,rough,glow)
    nt=m.node_tree;n=nt.nodes;l=nt.links;bs=n.get('Principled BSDF')
    xyz=n.new('ShaderNodeTexCoord');xyz.location=(-990,-130)
    coord=n.new('ShaderNodeVectorMath');coord.operation='MULTIPLY';coord.location=(-770,-100)
    coord.inputs[1].default_value={'wood':(1.6,1.6,12),'post':(13,13,1.36),'slate':(4,4,7),'rock':(3.3,3.3,3),'canvas':(3,3,2),'water':(.59,4.7,1),'plaster':(1.9,1.9,1.9),'iron':(5,5,5)}[kind]
    l.new(xyz.outputs['Object'],coord.inputs[0])
    noise=n.new('ShaderNodeTexNoise');noise.location=(-550,-110)
    noise.inputs['Scale'].default_value=1.231
    noise.inputs['Detail'].default_value=3.2
    noise.inputs['Roughness'].default_value=.624
    l.new(coord.outputs[0],noise.inputs[0])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-331,119)
    a=srgb(h);ramp.color_ramp.elements[0].color=tuple(c*(.58 if kind in ('wood','post','water') else .728) for c in a[:3])+(1,)
    ramp.color_ramp.elements[0].position=.226
    ramp.color_ramp.elements[1].color=tuple(min(1,c*1.162) for c in a[:3])+(1,)
    ramp.color_ramp.elements[1].position=.766
    l.new(noise.outputs[0],ramp.inputs[0]);l.new(ramp.outputs[0],bs.inputs['Base Color'])
    bump=n.new('ShaderNodeBump');bump.location=(-177,-167);bump.inputs['Strength'].default_value=.295 if kind!='water' else .37
    bump.inputs['Distance'].default_value={'wood':.055,'post':.042,'slate':.036,'rock':.071,'canvas':.019,'water':.197,'plaster':.062,'iron':.024}[kind]
    l.new(noise.outputs[0],bump.inputs['Height']);l.new(bump.outputs[0],bs.inputs['Normal'])
    return m
timber=surf('Oak • short grain','65321F','wood')
strut=surf('Oak • rain darkened','35222A','post')
planks=[surf('Carvel %d'%i,h,'wood') for i,h in enumerate(['985130','7A3C23','AC6540','824022','93532B'])]
cobble=[surf('Grout %d'%i,h,'rock') for i,h in enumerate(['88817C','A79A85','B2A893','918D88','AB9586','7C7773'])]
granite=[surf('Masonry %d'%i,h,'rock') for i,h in enumerate(['756F69','8E8679','998A7C','AA9B83','847A73','85766A'])]
ashlar=surf('Old stone','615757','rock');limestone=surf('Travertine','DACAB5','rock')
warmstone=surf('Golden stone','BC986E','rock')
lead=surf('Weathered iron','2B3540','iron',.337,.61)
copper=surf('Verdigris','2B766E','iron',.393,.362)
brass=surf('Antique brass','D29440','iron',.346,.53)
windowglass=mat('Diamond pane','284051',.299,.197,.062)
amber=mat('Candles in windows','FFAC42',.054,.241,2.8)
linen=surf('Hemp sails','F9E1B4','canvas')
tobacco=surf('Flaxen rope','A46B40','post')
silk=surf('Silk | Claret','A81225','canvas',.361)
silkblue=surf('Silk | royal','11447C','canvas',.372)
ivory=surf('Whitewash','FFE7BA','plaster')
roofsets=[]
for j,pal in enumerate([['994025','A74129','B8502A','BC5634','83321F'],['893523','813524','99472E','BD6443','A45331'],['27425A','2E5774','3A5E7D','28546F','345775'],['386B71','317478','336468','326D69','407E7C'],['5D3031','673230','884033','A34935','763C35']]):
    roofsets.append([surf('Tile %d-%d'%(j,i),h,'slate',.39) for i,h in enumerate(pal)])
limelist=[surf('Guild plaster %d'%i,h) for i,h in enumerate(['FFCB7D','E0AB78','F3DBAF','FFE4BE','E48B58','EED29B','C97054','E7CEB3','DCB19B','BD6C4A','EFE2BE','DBBB82','A2C7B5'])]
petals=[coral,pearl,sun,berry,mat('Aster','9164AB'),white]
herbs=[mat('Laurel','365C2D'),mat('Bay','69823C'),mat('Pine','185744'),mat('Moss','558435'),mat('Box','3B7334')]
def basis(a):
    if a is None:return None
    if isinstance(a,(int,float)):return Matrix.Rotation(R(a),3,'Z')
    if isinstance(a,Matrix):return a
    return Euler(tuple(map(R,a))).to_matrix()
C=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
class Batch:
    def __init__(self,name='Stonework',loc=(0,0,0),angle=0,rng=0):
        self.n=name;self.loc=loc;self.angle=angle
        self.v=[];self.f=[];self.mi=[];self.ms={};self.rng=random.Random(rng)
    def add(self,v,f,m):
        i=len(self.v)
        self.v.extend(v);self.f.extend(tuple(k+i for k in face) for face in f)
        self.mi.extend([self.ms.setdefault(m,len(self.ms))]*len(f))
    def face(self,pts,m):self.add(pts,[list(range(len(pts)))],m)
    def b(self,p,d,m,a=None,cap=None):
        x,y,z=p;u,v,w=d[0]*.5,d[1]*.5,d[2]*.5
        U,W=(u,v) if cap is None else (cap[0]*.5,cap[1]*.5)
        if a is None:
            pts=[(x-u,y-v,z-w),(x+u,y-v,z-w),(x-u,y+v,z-w),(x+u,y+v,z-w),(x-U,y-W,z+w),(x+U,y-W,z+w),(x-U,y+W,z+w),(x+U,y+W,z+w)]
        else:
            tr=basis(a);off=V(p)
            pts=[tuple(off+tr@V(q)) for q in [(-u,-v,-w),(u,-v,-w),(-u,v,-w),(u,v,-w),(-U,-W,w),(U,-W,w),(-U,W,w),(U,W,w)]]
        self.add(pts,C,m)
    def rod(self,p1,p2,r,m,n=8,r2=None):
        a=V(p1);b=V(p2);dr=b-a
        if dr.length<.00001:return
        if r2 is None:r2=r
        if abs(dr.x)+abs(dr.y)<.00001 and dr.z>0:
            uv=[V((x,y,0)) for x,y in circle(n)]
        else:
            tr=dr.to_track_quat('Z','Y').to_matrix();uv=[tr@V((x,y,0)) for x,y in circle(n)]
        pts=[tuple(a+u*r) for u in uv]+[tuple(b+u*r2) for u in uv]
        self.add(pts,ringfaces(n),m)
    def stud(self,p,r,h,m,n=8):
        x,y,z=p;self.rod((x,y,z),(x,y,z+h),r,m,n)
    def beam(self,p1,p2,w,m,h=None):
        a=V(p1);b=V(p2);d=b-a
        if d.length>.00001:self.b((a+b)*.5,(w,h or w,d.length+.024),m,d.to_track_quat('Z','Y').to_matrix())
    def poly(self,xy,y,d,m):
        n=len(xy)
        if sum(x*xy[(i+1)%n][1]-z*xy[(i+1)%n][0] for i,(x,z) in enumerate(xy))<0:xy=list(reversed(xy))
        v=[(x,y+d*.5,z) for x,z in xy]+[(x,y-d*.5,z) for x,z in xy]
        self.add(v,ringfaces(n),m)
    def star(self,p,r,m,n=8,k=.531):
        self.poly([(p[0]+sin(j*pi/n)*r*(k if j%2 else 1),p[2]+cos(j*pi/n)*r*(k if j%2 else 1)) for j in range(2*n)],p[1],.046,m)
    def rope(self,a,b,drop,r=.024,m=tobacco,n=9):
        v=a
        for i in range(1,n+1):
            u=i/n;x,y,z=lerp(a,b,u);p=(x,y,z-drop*4*u*(1-u))
            self.rod(v,p,r,m,6);v=p
    def finish(self,parent=None):
        if not self.v:return None
        me=bpy.data.meshes.new(self.n)
        # Bulk transfer prevents Python overhead on the distant stepped terrain.
        nv=len(self.v);nf=len(self.f)
        me.vertices.add(nv)
        me.vertices.foreach_set('co',np.asarray(self.v,dtype=np.float32).ravel())
        sizes=np.fromiter((len(f) for f in self.f),np.int32,nf)
        inds=np.fromiter((k for f in self.f for k in f),np.int32,int(sizes.sum()))
        me.loops.add(len(inds));me.loops.foreach_set('vertex_index',inds)
        me.polygons.add(nf)
        me.polygons.foreach_set('loop_start',np.cumsum(sizes,dtype=np.int32)-sizes)
        for m in self.ms:me.materials.append(m)
        me.polygons.foreach_set('material_index',np.asarray(self.mi,dtype=np.int32))
        me.update(calc_edges=True)
        o=obj(self.n,me,self.loc,None,parent,(0,0,self.angle))
        self.v.clear();self.f.clear();self.mi.clear()
        return o
@lru_cache(None)
def circle(n):return [(cos(TAU*j/n),sin(TAU*j/n)) for j in range(n)]
@lru_cache(None)
def ringfaces(n):return [tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]
def bunch(b,x,y,z,size=1,flowers=True):
    rng=b.rng
    for i in range(8):
        u=x+size*rng.uniform(-.234,.235);v=y+size*rng.uniform(-.18,.18);w=z+size*rng.uniform(-.112,.101)
        c=rng.choice(herbs)
        b.b((u,v,w),(.223*size,.224*size,.184*size),c,rng.randrange(90))
        if flowers and i%2==0:
            b.stud((u,v,w+.095*size),.087*size,.08*size,rng.choice(petals))
def dormer(b,x,y,z,w,h,lit,rich=True,shutters=True):
    b.b((x,y,z),(w+.208,.206,h+.24),strut)
    b.b((x,y-.112,z),(w,.079,h),amber if lit else windowglass)
    for X in (x-w*.456,x,x+w*.456):b.b((X,y-.184,z),(.071,.072,h),timber)
    for Z in (z-.448*h,z+.449*h,z+h*.089):b.b((x,y-.184,Z),(w,.078,.082),timber)
    b.b((x,y-.168,z-h*.5-.109),(w+.41,.49,.133),limestone)
    if rich:
        if shutters:
            for s in (-1,1):
                ox=x+s*(w*.762+.109)
                b.b((ox,y-.103,z),(w*.432,.112,h*.96),b.rng.choice(planks))
                for t in (-1,1):b.b((ox,y-.195,z+t*h*.345),(w*.459,.118,.07),lead)
                b.beam((ox-.195*w,y-.186,z-h*.345),(ox+.195*w,y-.186,z+h*.345),.059,timber)
        else:
            for j in range(3):b.b((x+(j-1)*w*.239,y-.164,z),(.021,.035,h),brass)
        if b.rng.random()<.34:
            b.b((x,y-.386,z-h*.5+.038),(w+.24,.396,.263),timber)
            for j in range(3):bunch(b,x+(j-1)*.366*w,y-.456,z-h*.5+.238,.823)
def facade(seed,loc=(0,0,0),angle=0,levels=4,w=7.8,d=8.75,rich=1,parent=None,store=True):
    b=Batch('Guild %03d | half timber'%seed,loc,angle,seed)
    g=b.rng;pick=g.choice;pl=pick(limelist);tiles=pick(roofsets)
    ht=3.123;H=levels*ht;dark=style in ('night','storm','interior')
    bx=g.choice([2,3]) if w>7 else 2
    y=0;J=.24
    for j in range(levels):
        y=-min(j,2)*J
        z=j*ht
        b.b((0,(d+y)/2,z+ht*.5),(w,d-y,ht-.02),pl if j else warmstone)
        if not j and rich:
            for i in range(8):
                span=w/7
                for m in range(7):
                    u=(m-3)*span+(-.135 if i%2 else .095)
                    b.b((u,-.016,z+.194+.393*i),(span-.027,.138,.361),pick(granite))
        b.b((0,(d+y)/2,z+.085),(w+.161,d-y+.297,.242),strut)
        b.b((0,(d+y)/2,z+ht-.139),(w+.189,d-y+.361,.197),timber)
        for i in range(bx+1):
            x=(w-.218)*(i/bx-.5)
            b.b((x,y-.128,z+ht/2),(.204,.197,ht),timber if not rich else strut)
            if j:
                b.beam((x,y-.123,z-.977),(x,y-.425,z+.02),.229,timber)
                if rich:b.rod((x,y-.25,z+.21),(x,y-.278,z+.21),.065,brass,8)
        for s in (-1,1):
            for a in (-1,1):
                b.b((s*w*.5,d/2+a*(d*.5-.14),z+ht*.5),(.204,.201,ht),strut)
            if j:
                b.beam((s*(w/2-.17),y-.123,z+.104),(s*(w*.5-.753),y-.131,z+.925),.145,timber)
                b.beam((s*(w/2-.17),y-.123,z+ht-.128),(s*(w*.5-.723),y-.13,z+ht-.83),.141,timber)
            for k in range(2):
                b.b((s*(w/2+.05),d*(k+.5)/2,z+1.592),(.146,1.068,1.531),windowglass if g.random()>.176 else amber)
                b.b((s*(w/2+.162),d*(k+.5)/2,z+1.592),(.101,.092,1.54),timber)
                b.b((s*(w/2+.172),d*(k+.5)/2,z+1.601),(.108,1.149,.105),timber)
        for k in range(bx):
            x=w*((k+.5)/bx-.5)
            if not j and not k:
                w0=1.5;h0=2.05
                b.b((x,-.189,1.263),(1.804,.31,2.544),strut)
                for r in range(6):b.b((x+(r-2.5)*.235,-.381,1.206),(.227,.144,2.4),planks[seed%5])
                for z1 in (.391,1.99):b.b((x,-.488,z1),(1.479,.081,.117),lead)
                b.rod((x+.421,-.491,1.237),(x+.421,-.63,1.237),.097,brass)
                b.b((x,-.515,.12),(2.091,1.065,.244),limestone)
            else:dormer(b,x,y-.153,z+1.528,w/bx*.474,1.614,g.random()<(.63 if dark else .235),rich>0,k%2==j%2)
        if rich and j and j%2==(seed%2):
            # flowerbox balcony
            w0=w*(.724 if seed%3 else .944)
            b.b((0,y-.607,z+.089),(w0,1.244,.159),timber)
            for m in range(3):
                b.b((0,y-1.166,z+.265+.397*m),(w0,.106,.101),timber)
            for i in range(13):
                u=(i/12-.5)*w0
                b.b((u,y-1.158,z+.644),(.084,.102,.899),strut)
                if i%3==0:b.beam((u,y-.015,z-.658),(u,y-1.12,z+.035),.12,timber)
            if seed%4==1:bunch(b,w0*.251,y-.879,z+.899,1.185)
    # individual tile courses on pitched roofs, exposed rafters and ridge flashing
    peak=g.uniform(.503,.853)*w
    b.poly([(-w/2,H),(0,H+peak),(w/2,H)],(d+y)*.5,d-y,pl)
    for k in range(-3,4):
        hh=peak*(1-abs(k)/4)
        b.b((k*w/8,y-.101,H+hh*.5),(.155,.196,hh),strut)
    b.b((0,y-.135,H+peak*.337),(w*.685,.157,.146),timber)
    dormer(b,0,y-.19,H+peak*.353,1.059,1.516,dark or seed%3==0,False)
    e=w*.5+.543;rise=peak+.49;sl=sqrt(e*e+rise*rise);A=math.degrees(atan2(rise,e));S=d-y+1.335
    for s in (-1,1):
        b.b((s*e*.5,(d+y)/2,H+peak-rise*.5),(sl+.119,S,.184),tiles[0],(0,A*s,0))
        rows=round(sl/(.396 if rich else .596));cols=round(S/.529) if rich else 1
        for j in range(rows):
            t=(j+.5)/rows
            for k in range(cols):
                u=(k+.5)/cols-.5
                b.b((s*(t*e+.012),(d+y)/2+u*S,H+peak+.119-t*rise),(sl/rows+.063,S/cols-.011,.141),pick(tiles),(0,(A-7)*s,0))
        b.beam((0,y-.729,H+peak+.111),(s*e,y-.729,H-.482),.269,timber)
        b.b((e*s,(d+y)/2,H-.51),(.194,S+.142,.319),timber)
        if rich:
            for k in range(round(S/.679)):
                b.stud((s*e,y-.628+.679*k,H-.337),.109,.096,tiles[0])
    for j in range(round(S)):
        u=(j+.5)/round(S)-.5
        b.rod((0,(d+y)/2+u*S-.497,H+peak+.167),(0,(d+y)/2+u*S+.5,H+peak+.167),.188,tiles[1],10)
    for j in range(1+seed%2):
        a=w*(.241 if j==0 else -.315);v=d*(.467 if not j else .77);h=H+peak+(1.477 if not j else .137)
        b.b((a,v,h-2.326),(.742,.817,4.739),ashlar)
        for z in (.01,-.277,-1.006):b.b((a,v,h+z),(.935,1.032,.148),granite[seed%5])
        for s in (-1,1):b.stud((a+s*.198,v,h+.059),.143,.334,planks[0])
    if rich and store:
        color=[silk,silkblue,teal,leaf,wine][seed%5]
        for i in range(11):
            x=w*.162+w*.647*((i+.5)/11-.5);m=color if i%2==0 else linen
            b.b((x,-1.19,2.795),(w*.647/11,2.21,.092),m,(16.6,0,0))
            b.b((x,-2.234,2.339),(w*.647/11,.125,.366),m)
        for s in (-1,1):b.b((w*.162+s*w*.303,-2.118,1.237),(.113,.123,2.48),timber)
        b.b((w*.162,-1.641,.488),(w*.609,1.133,.983),planks[1])
        for k in range(5):
            x=w*.162+(k-2)*w*.119
            b.b((x,-1.647,1.011),(w*.114,1.121,.138),planks[2])
            for j in range(3):
                bunch(b,x,-2.052+j*.392,1.171,.714,True)
    return b.finish(parent)

