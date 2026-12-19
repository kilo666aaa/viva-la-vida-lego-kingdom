"""Vesper • one continuous navigable set. Origin is the king's balcony, south is -Y."""
from palace import *
from flight import *
import studio as st
def prototype(key0,build):
    from studio import obj
    c=st.coll
    temp=group('Instance studio | '+key0)
    build()
    bpy.context.view_layer.update()
    meshes=[o for o in temp.objects if o.type=='MESH']
    o=bpy.data.objects.new(key0,bpy.data.meshes.new(key0))
    temp.objects.link(o)
    sel=meshes+[o]
    with bpy.context.temp_override(active_object=o,object=o,selected_objects=sel,selected_editable_objects=sel):
        bpy.ops.object.join()
    me=o.data
    # Retain nested source components in the Python kit, and a per-type joined prototype in Blender.
    bpy.data.batch_remove(ids=[q for q in temp.objects if q.type in ('MESH','EMPTY')])
    bpy.data.collections.remove(temp)
    st.coll=c
    def instance(loc,scale=1,ang=0,p=None):
        item=obj(key0,me,loc,None,p,(0,0,ang))
        item.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
        return item
    return instance
def vessel(p,loc,s=1,ang=0,trims=wine,moving=True,phase=0):
    v=root('Carrack',loc,p,(0,0,ang));v.scale=(s,)*3
    wedge('Hull',(0,0,.473),(4.1,1.536,5.923,2.046,1.127),leather,v,.115)
    wedge('Strake',(0,0,.929),(5.831,2.021,6.228,2.222,.311),oak,v,.064)
    box('Gilt trim',(0,0,1.157),(6.228,2.258,.155),bright,.052,v)
    box('Top deck',(0,0,1.246),(5.99,2.156,.184),oak,.064,v)
    box('Poop deck',(-2.005,0,1.55),(1.868,2.192,.631),leather,.062,v)
    prism('Prow',(2.96,0,1.06),[(-.391,-.245),(.097,.36),(1.117,.693),(.226,-.066)],.878,oak,v,.047)
    for j in range(8):stud('Porthole',(-2.457+j*.687,-1.056,.739),.131,.096,bright,v,(90,0,0),12)
    for x,h in [(-1.772,4.327),(.729,6.219)]:
        cyl('Mast',(x,0,h/2+1.2),.094,h,bronze,v,n=12)
        box('Yardarm',(x,0,h+1.009),(h*.547,.134,.149),leather,.035,v)
        for j in range(5):
            w=h*(.521-.014*abs(j-2))
            a=R((j-2)*16)
            box('Canvas',(x,-.14-.31*cos(a*1.9),h+.644-h*.139*j),(w,.132,h*.151),cream if j%4 else trims,.05,v,(math.degrees(a)*.63,0,0))
        star('The compass',(x,-.55,h+.665-h*.278),h*.139,trims,v,8,.494,.064)
        prism('Vane',(x,0,h+1.223),[(0,.503),(0,.017),(-1.377,.221)],.082,red,v)
        line('Stay',(x,0,h+.911),(x+1.561,0,1.381),.039,leather,v,8)
    if moving:
        for j in range(16):
            t=j/15;f=sc.frame_start+duration*t
            at(v,f,(loc[0]+(t-.5)*duration*.022,loc[1]+.679*sin(phase+4*t),loc[2]+.104*cos(phase+15*t)),(4*sin(t*16+phase),-2.251*cos(t*12+phase),ang+4*sin(t*3+phase)))
    return v
def mill(p,loc,scale=1,angle=0):
    q=root('Windmill',loc,p,(0,0,angle));q.scale=(scale,)*3
    lathe('Storehouse',(0,0,0),[(1.776,0),(1.766,.701),(1.338,4.201),(1.224,6.487)],cream,q,12,smooth_faces=False)
    shingled(q,6.427,1.79,2.267,wine,4)
    arch(q,(0,-1.689,.932),1.12,1.873,.167,leather)
    a=root('Sails',(0,-1.683,5.436),q)
    for i in range(4):
        b=root('Lattice',(0,0,0),a,(0,90*i,0))
        box('Spar',(0,0,1.972),(.148,.149,4.132),leather,.03,b)
        box('Linen',(.453,.06,2.613),(.844,.087,2.664),pearl,.043,b)
        for j in range(6):
            box('Crossbeam',(.463,-.015,1.341+j*.522),(.977,.098,.057),oak,.014,b)
        box('Trailing',(.901,0,2.611),(.077,.102,2.704),leather,.021,b)
    stud('Axle',(0,-.144,0),.419,.355,bronze,a,(90,0,0))
    at(a,sc.frame_start,rot=(0,17,0));at(a,sc.frame_end,rot=(0,17+duration*.683,0))
    return q
def causeway(p,loc,length,width=4.76,z=0,along=False):
    q=root('Crossing',loc,p,(0,0,90 if along else 0))
    box('Deck',(0,0,0),(length,width,.509),stone,.073,q)
    for s in (-1,1):
        box('Sandstone',(0,s*width/2,.351),(length,.437,.441),pearl,.048,q)
        box('Roman stripe',(0,s*width/2,.611),(length,.466,.146),gold,.045,q)
        for j in range(round(length/3.2)):
            x=j*3.2-length/2+1.61
            box('Pier',(x,s*width/2,-1.332),(.779,.885,4.56),pearl,.069,q)
            stud('End',(x,s*width/2,1.067),.265,.265,stone,q,n=12)
    return q
def shore(q,loc,w,d,h,m,wall=stone):
    x,y,z=loc
    box('Escarpment',(x,y,z-h/2),(w-.41,d-.42,h),wall,.216,q)
    box('Water line',(x,y,z-h+.34),(w+.31,d+.29,.582),slate,.073,q)
    box('Cornice',(x,y,z-.416),(w+.11,d+.135,.681),m,.103,q)
    box('Pavement',(x,y,z-.09),(w,d,.197),m,.06,q)
def town(ruin=0,extensive=True,work=False):
    group('15 | West and east boroughs')
    rng=random.Random(9921)
    q=root('Crownlands • 160-stud sound')
    houses=[prototype('Tenement %d'%j,lambda j=j:house((0,0,0),j,1,0,False)) for j in range(8)]
    trees=[prototype('Cypress %d'%j,lambda j=j:tree(None,(0,0,0),1,j)) for j in range(2)]
    spire=prototype('Watchtower',lambda:turret(None,(0,0,0),1.429,6.413,True,False,9))
    wallpart=prototype('Quayside',lambda:walls(None,-4.6,4.6,0,3.229))
    seafoam=mat('Shrubbery','548F69',.014,.451)
    sunstone=mat('Limestone','C69B70')
    def addhouse(x,y,z,k,angle):
        dep=rng.uniform(0,2.86) if ruin and rng.random()<=ruin else 0
        ob=rng.choice(houses)((x,y,z-dep),k,angle+rng.uniform(-3.,3.),q)
        if dep:ob.rotation_euler.y=R(rng.uniform(-22,22))
        return ob
    # Plaza and processional stairs out of the palace island.
    shore(q,(0,-12.874,-2.229),55.34,13.516,4.35,sunstone)
    for j in range(7):
        box('Grand stair',(0,-4.351-j*.632,-.307-j*.319),(9.89+j*.34,.669,.564),pearl,.037,q)
        box('Crimson weave',(0,-4.351-j*.632,-.017-j*.319),(3.379,.669,.026),red,.009,q)
    box('Square • inlay',(0,-14.316,-2.199),(12.72,9.984,.085),pearl,.02,q)
    cyl('Compass',(0,-14.14,-2.114),4.268,.116,navy,q,n=32)
    star('The north star',(0,-14.14,-2.041),3.873,bright,q,8,.416,.082,(-90,0,0))
    for j in range(16):
        a=j*pi/8;stud('Hour',(sin(a)*3.927,-14.14+cos(a)*3.927,-2.006),.159,.138,bright,q,n=12)
    for s in (-1,1):
        for j in range(4):
            addhouse(s*(10.67+j*4.55),-10.401,-2.159,1.107+(.049*j),-5*s)
            if j!=0:addhouse(s*(10.527+j*4.55),-16.095,-2.149,1.113,3*s)
        for j in range(3):
            rng.choice(trees)((s*7.547,-9.368-j*3.47,-2.177),1.184,0,q)
        # The bridge from the close-ups spans the canal between the two islands.
        shore(q,(s*17.478,-31.128,-2.479),21.42,18.081,4.011,stone)
        causeway(q,(s*14.2,-20.529,-2.544),5.297,4.56,along=True)
        for j in range(4):
            for k in range(3):
                x=s*(9.388+j*4.68);y=-24.688-k*6.338
                if k==1 and j<3:continue
                d=1.044+(j%2)*.143
                addhouse(x,y,-2.448,d,-11*s if s==1 else -6*s)
        spire((s*24.842,-38.272,-2.43),1.221,0,q)
        for j in range(4):
            wallpart((s*28.022,-35.552+9*j,-3.189),.993,90,q)
        for j in range(4):
            rng.choice(trees)((s*(9.683+j*5.132),-33.526,-2.432),1.196,0,q)
        for j in range(3):
            x=s*(11.813+j*4.869)
            for k in range(4):box('Market linen',(x-.958+k*.638,-28.449,.294),(.647,2.127,.199),cream if k%2 else (wine if j!=1 else teal),.03,q,(14,0,0))
            for h in (-1,1):cyl('Support',(x+1.079*h,-28.482,-1.019),.094,2.916,oak,q,n=12)
        if extensive:
            shore(q,(s*46.11,5.187,-2.58),23.81,41.339,4.689,seafoam)
            causeway(q,(s*30.814,-11.417,-2.795),13.19,3.75)
            for j in range(5):
                spire((s*(55.383 if j%2 else 36.238),-13+8.863*j,-2.547),1.46,.0,q)
                wallpart((s*56.889,-11.329+j*9.071,-2.456),1,90,q)
                for k in range(4):
                    x=s*(37.82+k*4.618);y=-10.811+j*6.943
                    if j in (1,3) and k in (1,2):
                        trees[0]((x,y,-2.478),1.734,0,q)
                    else:addhouse(x,y,-2.534,1.169,3*s-12)
            for j in range(15):
                rng.choice(trees)((s*rng.uniform(31.822,52.114),rng.uniform(20.621,24.011),-2.399),rng.uniform(1.002,2.342),rng.uniform(-21,21),q)
            mill(q,(s*42.982,-5.264,-2.521),1.586,-19*s)
            shore(q,(s*44.491,-36.124,-3.157),19.292,19.63,3.078,seafoam)
            for j in range(4):
                for k in range(2):addhouse(s*(37.48+j*4.62),-29.725-6.361*k,-3.125,1.139,-5*s)
                rng.choice(trees)((s*(37.42+j*4.683),-39.982,-3.161),1.454,0,q)
            mill(q,(s*46.976,-42.606,-3.081),1.376,-8*s)
            causeway(q,(s*31.35,-31.628,-2.98),9.16,3.57)
            for j in range(6):
                k=j%3
                spire((s*(9.35+10.76*j),30.023,-2.791),1.174+k*.162,0,q)
                wallpart((s*(4.765+10.765*j),30.023,-2.677),1.175,0,q)
            for j in range(9):
                x=(8.692+7.018*j)*s
                h=rng.uniform(2.116,7.348)
                wedge('Uplands',(x,44.33,h/2-5.956),(19,26,16.92,24.76,h),seafoam,q,.314)
                for k in range(4):
                    rng.choice(trees)((x+rng.uniform(-3.3,3.3),rng.uniform(33.734,49.699),h-5.962),rng.uniform(.96,2.62),0,q)
            for j,(x,y,d) in enumerate([(59.373,-27.2,1.25),(29.956,-42.91,1.328),(31.188,3.437,.956),(10.74,-49,1.49)]):
                vessel(q,(s*x,y,-5.742),d,-19*s+j*14,[red,teal,azure,wine][j],True,j)
        for j in (0,1,2):
            u=-41.722-j*1.143
            box('Pier',(s*(15.55+j*2.437),u,-3.421),(1.774,6.724,.695),oak,.069,q)
            for h in (-1,1):cyl('Tether',(s*(15.55+j*2.437)+h*.752,u-3.011,-4.45),.171,3.604,leather,q,n=12)
    if not ruin:causeway(q,(0,-31.114,-2.658),14.09,5.12)
    else:
        for s in (-1,1):causeway(q,(5.35*s,-31.114,-2.658),4.776,5.12)
    if extensive:
        vessel(q,(-13.948,-57.617,-5.563),2.056,9,teal,True,4)
        vessel(q,(25.672,-58.816,-5.62),1.841,-33,red,True,1)
    return q

def citizens(seed=57,number=42,yea=True,positions=None):
    group('16 | Citizens • the assembly')
    rng=random.Random(seed)
    roles=['gardener','merchant','weaver','baker','mother','sailor','child','runner','watch','vendor']
    models=[]
    for i,k in enumerate(roles):
        def form(k=k,i=i):
            a=Actor(k);a.face('smile' if yea else 'gasp')
            a.pose(head=((-16 if yea else -6),3,8*(i%2)),l=((-115 if i%3==1 else -21),17,0),r=(-125 if i%3==0 else -32,-18,1),brow=7)
        models.append(prototype('Citizen • '+k,form))
    p=root('City folk')
    for j in range(number):
        if positions:
            x,y,z,a=positions[j]
        else:
            x=(1 if j%2 else -1)*(2.081+(j//2%3)*1.531)+rng.uniform(-.347,.347)
            y=-9.941-1.324*(j//6)+rng.uniform(-.293,.293)
            z=-2.085
            a=180+(17 if x>0 else -17)
        o=rng.choice(models)((x,y,z),rng.uniform(.395,.528),a,p)
        phase=rng.uniform(0,TAU)
        for f in range(sc.frame_start,sc.frame_end+8,7):
            t=phase+.17*f
            at(o,f,(x,y,z+(.093-.09*cos(t*1.1))*(j%3==0)),(3.4*cos(t),4.7*sin(t*.75),a+9*sin(t*.8)))
    return p

