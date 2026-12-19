"""No one walks out of the moving walls unchanged. The carmine stud remains real.
All three scenes in the room share the same lock, the same stones, and the same landing transforms."""
from schism import *
from horology import ward_key,gear
from regency import loop
REST=(2.16,-2.276,.119)
CROWNROT=(-1.381,2.225,351.212)
SIT=(-1.41,1.076,-.433)
SEATED=dict(pos=SIT,yaw=16,torso=(-12.4,-6.7,-4.7),head=(12.45,2,24),legs=(-80,-84),l=(-6,17,0),r=(-33,-9,1),el=(-4,-25),brow=13)
def court_at_midnight(after=False):
    chair=chamber('night')
    sc.view_settings.exposure=-.274
    group('41 | The hour • wreckage of the vault')
    reliquary()
    for i in (-1,1):
        gate=next(o for o in sc.objects if o.name=='Iris | '+str(i))
        t0=3174+(1 if i>0 else 0)
        for n,x,y,z,roll in [(-15,.025,-2.274,0,0),(-9,.273,-2.271,0,.06),(-2,1.38,-2.41,.026,.362),(8,1.817,-2.47,.011,.48),(19,2.51,-2.56,.21,.714),(32,2.93,-2.772,-.142,1.763),(49,3.441,-2.832,.047,2.556),(57,3.381,-2.769,-.057,2.991),(63,3.661,-2.84,.22,4.87),(71,5.26,-2.979,.428,12.473),(79,8.377,-3.03,-.732,23.176),(96,10.973,-3.117,-2.871,40.819),(112,11.751,-3.061,-2.081,34.372),(126,11.761,-3.03,-2.411,38.12)]:
            at(gate,t0+n,(i*x,y,z),(roll*.042,roll*i,-i*roll*.311))
        for k,o in enumerate(z for z in gate.children if z.name.startswith('Governor')):
            orig=math.degrees(o.rotation_euler.y)
            sg=i*(-1 if k in (1,2) else 1)
            for f,a in [(3176,0),(3194,14),(3222,19),(3231,-11),(3248,116),(3264,319),(3293,448),(3314,452)]:
                at(o,f,rot=(0,orig+sg*a*(1 if k==0 else 1.52),0))
        k=light('Light through the breach',(i*3.473,-7.913,6.112),(i*3.717,-3.258,3.264),739,'FFBD68' if i<0 else 'A9D8FF',3.626)
        light_track(k,[(3176,967),(3201,1133),(3245,1344),(3266,331),(3296,156)])
    # The sun-emblem from the throne slips away from the upright axis.
    for f,v in [(3175,0),(3207,.0),(3224,.63),(3231,-.46),(3244,2.891),(3262,19.738),(3274,16.163),(3292,17.513)]:
        at(chair,f,(-v*.027,9.196+.009*v,1.38-.023*v),(v*.216,-v,v*.472))
    key0=ward_key(None,.868)
    at(key0,3176,(1.727,-1.763,.153),(-8,89,31))
    at(key0,3228,(1.727,-1.763,.153),(-8,89,31))
    toss(key0,3228,3241,(1.727,-1.763,.153),(3.277,-.161,.149),.922,(-8,89,31),(-93,176,132),.314)
    # The floor keeps the pieces where they land for the later return.
    for i in (-1,1):
        scatter((i*5.313,6.113,10.132),3211+(i+1)*7,71,551+i,.292,(i*.276,-.317,0),False,.723,57,.035,.542)
        scatter((i*5.813,2.672,12.117),3229+(i+1)*5,39,852+i,.267,(i*.352,-.111,0),False,.861,45,.028,.48)
        scatter((i*7.271,-2.951,8.266),3244,25,973+i,.336,(i*.361,.01,0),False,.7,35,.023,.389)
    for j,(x,y,r,t) in enumerate([(-5.842,2.177,1.836,3233),(4.319,3.616,1.193,3238),(2.572,6.913,1.399,3249),(-3.167,7.381,.966,3256),(-5.131,-2.146,.941,3260)]):
        p=root('Broken carriage')
        gear(p,(0,0,0),r,26,t,t+44,1 if j%2 else -1,j,.631)
        for f,dx,z,rot in [(t,1.13,11.62,(.417,1,22)),(t+11,.167,7.661,(23,96,6)),(t+18,0,r+.073,(0,174,0)),(t+23,-.104,1.227*r,(34,219,15)),(t+31,-.318,.582*r,(71,281,2)),(t+40,-.417,.332,(88,295,11)),(t+48,-.517,.206,(90,298,9))]:
            at(p,f,(x+dx,y,z),rot)
    group('43 | A pall of marble dust')
    g=random.Random(4521)
    cloud=Batch('A fall of plaster')
    for i in range(233):
        x=g.uniform(-8,8);z=g.uniform(0,13);y=g.uniform(.283,7.53);r=g.uniform(.012,.069)
        cloud.b((x,y,z),(r,r*1.137,r*.727),g.choice([marble,ashlar,edge,brass]),g.randrange(178))
    t=cloud.finish()
    for f,z in [(3175,7.72),(3224,6.93),(3261,1.421),(3296,-.063),(3344,-2.612),(3678,-3.164),(3801,-5.812),(4012,-8.864)]:
        at(t,f,(-.26*z,0,z),(0,z*.431,z*1.241))
    return chair
def age(a,old):
    nodes=list(a.base.children_recursive)
    for o in nodes:
        if o.type!='MESH':continue
        for slot in o.material_slots:
            m=slot.material
            if m and m.name.split('.')[0] in ('Mahogany','Claret','Cinnamon'):
                n=m.copy();n.name='Ash in the hair'
                v=n.node_tree.nodes.get('Principled BSDF').inputs['Base Color']
                key(v,'default_value',tuple(m.diffuse_color),3224)
                key(v,'default_value',srgb('8F573F'),3235)
                key(v,'default_value',srgb('C3B6A9'),3247)
                slot.link='OBJECT';slot.material=n
    for who,inv in ((a,False),(old,True)):
        for o in who.base.children_recursive:
            if o.type=='MESH':
                key(o,'hide_render',inv,3247)
                key(o,'hide_render',not inv,3248)
                key(o,'hide_viewport',inv,3247)
                key(o,'hide_viewport',not inv,3248)
def downcast():
    group('22 | A lifetime in the space of a toll')
    a=Actor('king',(.029,.531,.033),0,1,False);gildedhand(a)
    old=Actor('old',(.029,.531,.033),0)
    # The two rigs share the same eye line, fingertips and contact with the floor.
    beats=[
        (3177,dict(pos=(.029,.531,.033),yaw=0,torso=(0,0,0),head=(0,0,0),r=(-72,-7,3),l=(-58,4,0),brow=13,swing=12,legs=(0,0),el=(-16,-23))),
        (3189,dict(head=(-2,1,-3),torso=(1,0,-1),brow=11)),
        (3196,dict(head=(6,-3,-3),torso=(2,1,-1),r=(-52,-9,-2),l=(-61,7,0),brow=12)),
        (3204,dict(head=(-6,-4,31),torso=(-1,4,7),brow=16,r=(-58,-12,1),l=(-44,11,5))),
        (3214,dict(head=(-16,4,-24),torso=(-5,-3,-9),brow=17,l=(-77,6,0),r=(-67,-18,1),el=(-14,-12))),
        (3221,dict(head=(-23,6,-12),torso=(-6,-1,-6),brow=14,r=(-97,15,6),l=(-93,-8,-1),swing=24)),
        (3226,dict(head=(7,-8,-15),torso=(17,4,-7),pos=(-.064,.393,.068),l=(-115,3,1),r=(-124,7,-6),el=(-12,-38),legs=(-7,11),brow=20)),
        (3232,dict(head=(15,4,6),torso=(21,6,3),pos=(-.15,.267,.037),l=(-112,13,-3),r=(-126,14,0),legs=(-12,8),el=(-18,-47))),
        (3238,dict(head=(-13,-3,9),torso=(-7,-7,7),pos=(-.196,.527,.296),l=(-93,-18,-2),r=(-113,29,5),legs=(6,-19),el=(-23,-22),swing=31,brow=16)),
        (3246,dict(head=(-26,3,21),torso=(-14,-4,6),pos=(-.511,.873,.511),l=(-104,-22,1),r=(-131,24,1),legs=(-27,12),el=(-13,-16),brow=19,swing=42)),
        (3255,dict(head=(-17,-3,27),torso=(-24,-7,8),pos=(-.923,1.241,.172),yaw=7,l=(-48,32,-6),r=(-101,15,7),legs=(-59,-28),el=(-11,-8))),
        (3263,dict(head=(14,6,11),torso=(-30,-6,7),pos=(-1.368,1.214,-.459),yaw=11,legs=(-81,-84),l=(7,23,0),r=(-34,-31,0),swing=6,brow=3)),
        (3271,dict(head=(4,6,23),torso=(-15,-7,7),pos=(-1.412,1.106,-.387),yaw=16,legs=(-77,-83),l=(11,18,-1),r=(-19,-19,0),el=(-8,-19),brow=6)),
        (3284,dict(head=(-13,-2,27),torso=(-21,-5,-3),pos=SIT,legs=(-80,-84),l=(13,15,2),r=(-72,-5,1),el=(-8,-26),brow=16)),
        (3299,dict(head=(1,3,21),torso=(-14.4,-5.6,-1),r=(-61,-7,-3),l=(7,11,-2),brow=9)),
        (3314,dict(head=(8,-4,31),torso=(-10,1,1),r=(-44,-13,3),l=(-1,19,0),el=(-7,-16),brow=12)),
        (3330,dict(head=(13,-3,31),torso=(-13,-5,-3),r=(-26,-14,1),l=(-4,16,0),brow=11)),
        (3343,SEATED)]
    for actor in (a,old):
        perform(actor,beats,[(3177,'disquiet'),(3203,'gasp'),(3226,'line'),(3236,'gasp'),(3261,'line'),(3282,'gasp'),(3303,'disquiet')],[3196,3226,3231,3246,3262,3266,3272,3293,3330],.392,0,stride=2)
    age(a,old)
    return a,old
def off_with_the_crown(a):
    group('23 | Loss of the crown')
    cap,seal,parts=crown(None)
    for f in range(3176,3238):
        sc.frame_set(f);m=a.head.matrix_world
        p=m@V((0,0,.904))
        at(cap,f,p,tuple(math.degrees(v) for v in m.to_euler()))
    for f,pos,angle in [
        (3240,(.286,.435,5.664),(-11,9,8)),
        (3245,(.692,.279,6.602),(-29,17,26)),
        (3255,(1.779,-.265,7.583),(-56,24,78)),
        (3265,(2.679,-1.051,7.863),(-81,11,131)),
        (3275,(3.393,-1.612,7.065),(-64,-8,193)),
        (3288,(3.337,-2.193,4.719),(-33,-16,267)),
        (3297,(2.811,-2.459,1.918),(-13,-12,318)),
        (3301,(2.689,-2.47,.421),(-11,-13,334)),
        (3305,(2.522,-2.407,.747),(-12,-6,341)),
        (3310,(2.354,-2.334,.271),(7,8,347)),
        (3314,(2.247,-2.292,.393),(3,3,349)),
        (3318,(2.189,-2.278,.134),(-1,3,352)),
        (3321,(2.164,-2.275,.173),(-2,1,352)),
        (3325,REST,CROWNROT)]:
        at(cap,f,pos,angle)
    # A single loose pearl is lost. Its missing stud is visible again when he comes back.
    p=next(o for o in parts[2].children if o.name.startswith('Pearl'))
    hide_aft(p,3302)
    sc.frame_set(3302)
    a0=tuple(parts[2].matrix_world@V((0,0,1.277)))
    t=orb('Wayward pearl',a0,.114,bright)
    hide_bef(t,3302)
    toss(t,3302,3318,a0,(4.277,-3.257,.141),.476,(0,0,0),(0,184,317),.581)
    at(t,3327,(4.751,-3.712,.142))
    at(t,3344,(5.472,-4.367,.152))
    sc.frame_set(3177)
    return cap,seal

