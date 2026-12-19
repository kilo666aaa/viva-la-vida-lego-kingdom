"""Coppersmith Street after the water returns. Every prop and foot position is shared across both cameras."""
from ransom import *
from ch_04_sweeper import sweeper,aftermath,plant
from crossing import daisy
from honour import knight
STEPS=(4.36,-3.818,.032)
REACH=(3.568,-3.433,.017)
KEEPER=(6.022,-1.211,.037)
BESIDE=(.207,-2.46,.013)
ASK=dict(pos=BESIDE,yaw=27.31,head=(9.29,-3.7,26.418),torso=(4,1.1,8.114),l=(-13,11,-3),r=(-26,-6,1),legs=(-5,4),el=(-11,-21),brow=14)
GIVE=dict(pos=REACH,yaw=-53.62,torso=(3,-2,-7),l=(-57,-4,0),r=(-18,-12,4),head=(-14,4,-19),el=(-25,-14),brow=9,legs=(0,0))
WAIT=dict(pos=KEEPER,yaw=-31.3,torso=(2,3,-4),l=(-14,12,0),r=(-16,-8,2),head=(13,3,-9),el=(-17,-11),brow=8)
ROOT=(1.247,-3.476,.022)
def streets():
    vista('storm',8,89,.74,(-.813,.41,.422),1.511,8.693)
    aftermath(True)
    group('40 | Alder • the die thrown once')
    a=sweeper(4012,4090);a.pin=badge(a)
    a.pos=(.112,-2.432,.013);a.angle=-5.5
    perform(a,[
         (4092,dict(pos=a.pos,yaw=-5.5,head=(12.32,-8.2,26.1),torso=(7.6,-2.6,2.714),l=(-12,6.28,0),r=(-34,-8,-2),el=(-22,-21),legs=(-1,1),brow=18)),
         (4103,dict(head=(5.41,2,43.74),torso=(1.5,-3,11.65),l=(-18,8,2),r=(-41,-11,0),brow=13)),
         (4112,dict(head=(1.7,1.4,51.045),torso=(-3,-1.7,15.46),yaw=2.11,l=(-13,9,0),r=(-31,-12,-4),el=(-11,-16),brow=20)),
         (4128,dict(head=(6,-3,42.43),torso=(2,4,8.29),pos=(.131,-2.46,.041),yaw=9.3,r=(-27,-4,0),l=(-12,14,-3),legs=(6,-7),brow=11)),
         (4139,dict(head=(14,1,46.149),torso=(8,4,11.03),r=(-24,-1,0),l=(-16,15,1),el=(-17,-17),brow=18)),
         (4152,dict(head=(12,-3,31.515),pos=(.211,-2.48,.082),yaw=24,torso=(4,-2,11.81),r=(-23,-3,1),legs=(-9,7),el=(-11,-27),brow=15)),
         (4164,dict(head=(6,-4,25.31),torso=(2,-3,9),r=(-22,-5,-2),legs=(-3,2),brow=12)),
         (4178,ASK)],[(4097,'line'),(4109,'gasp'),(4134,'disquiet'),(4166,'line')],[4116,4144],.587,1.351,stride=2)
    for f in range(4092,4179,2):
        sc.frame_set(f)
        foot=interp(f,[(4092,(1.536,-3.7,.037)),(4121,(1.681,-3.585,.033)),(4137,(1.485,-3.45,.026)),(4161,ROOT),(4178,ROOT)])
        plant(a.broom,a.hands[1].matrix_world.translation,f,foot)
    group('42 | Someone stops to help')
    c=Actor('child',(5.249,-1.187,.019),-31);c.face('disquiet')
    walking(c,4013,4056,STEPS,reach=.831,look=(13,-3,1),turn=-47.61,carry=((-32,4,2),(-17,-9,1)),blinks=[4038],face_at_end=(18,1,-6))
    c.pos=STEPS;c.angle=-47.61
    perform(c,[
        (4057,dict(pos=STEPS,yaw=-47.61,head=(19,2,-6),torso=(2,1,0),l=(-32,4,2),r=(-17,-9,1),el=(-11,-12),brow=13)),
        (4068,dict(head=(21,3,-1),torso=(8,-3,1),l=(-36,5,1),r=(-22,-10,2),el=(-17,-16),brow=15)),
        (4080,dict(head=(14,-4,-7),torso=(4,-3,-5),l=(-43,6,4),brow=9)),
        (4090,dict(head=(-12,-5,-22),torso=(-1,-2,-4),l=(-39,4,1),r=(-11,-11,1),brow=18)),
        (4100,dict(head=(-16,1,-21),torso=(-2,-3,1),l=(-26,5,1),r=(-15,-9,0),brow=11)),
        (4109,dict(head=(-17,3,64.17),torso=(-3,2,25.364),yaw=-9.62,l=(-28,4,1),r=(-25,-7,1),brow=8)),
        (4117,dict(head=(-14,-2,66.11),torso=(-1,2,26),yaw=-8,r=(-29,-9,3),brow=14)),
        (4132,dict(head=(-8,3,-24),torso=(1,-1,-9),yaw=-39.3,l=(-35,7,0),r=(-17,-9,1),brow=9)),
        (4136,dict(head=(-9,-3,-15),torso=(1,-2,-2),yaw=-47.61,l=(-43,7,2),r=(-14,-11,1),el=(-16,-13),brow=6))],
        [(4071,'line'),(4092,'gasp'),(4102,'line'),(4125,'smile')],[4082,4102,4124],.391,.933,stride=2)
    walking(c,4137,4163,REACH,reach=.633,look=(-11,-3,6),turn=-53.62,carry=((-42,4,1),(-14,-10,4)),face_at_end=(-14,4,-19))
    # The small step is a reach, keep the toes on the viewer's side of the axis.
    for f in range(4137,4165,2):
        sc.frame_set(f)
        at(c.base,f,rot=(0,0,-47.61-6.01*ease(f,4137,4163)-8.8*sin(pi*sat((f-4137)/26))))
    c.pos=REACH;c.angle=-53.62
    perform(c,[(4164,dict(pos=REACH,yaw=-53.62,head=(-14,4,-19),torso=(1,0,0),l=(-42,4,1),r=(-14,-10,4),brow=6,el=(-11,-12))),(4171,dict(head=(-11,2,-22),l=(-52,-2,1),el=(-19,-16),brow=7)),(4178,GIVE)],[],[4166],.335,1.273)
    flower=daisy(s=.927)
    # The souvenir is a little damaged. The missing petal will return at the spring equinox.
    q=next(o for o in flower.children if o.name.startswith('Daisy'))
    chip=[o for o in q.children if o.name.startswith('Petal')][3]
    chip.hide_render=True;chip.hide_viewport=True
    for f in range(4012,4179,2):
        p=point_at(c.hands[-1],f)
        rot=interp(f,[(4012,(4,-11,11)),(4056,(2,-17,-8)),(4088,(-2,-11,-21)),(4117,(10,-2,-3)),(4131,(2,-18,-16)),(4152,(4,-21,-12)),(4178,(6,-14,-7))])
        at(flower,f,V(p)+V((-.026,-.068,-.121)),(rot[0]+1.739*sin(.22*f),rot[1]+3.149*sin(.184*f),rot[2]))
    group('43 | The knight recognises him')
    k=knight(Actor('guard',(4.879,2.18,.029),-8),1)
    k.face('line')
    walking(k,4012,4081,KEEPER,look=(5,2,-28),turn=-31.3,blinks=[4036,4061],face_at_end=(9,1,-16))
    k.pos=KEEPER;k.angle=-31.3
    perform(k,[
        (4082,dict(head=(9,1,-16),torso=(1,-1,0),r=(-11,-9,1),l=(-13,9,-2),brow=4,el=(-11,-13))),
        (4095,dict(head=(16,-3,7),l=(-18,13,-1),brow=7)),
        (4109,dict(head=(8,1,4),torso=(-1,-1,2),l=(-31,14,0),el=(-31,-17),brow=8)),
        (4117,dict(head=(19,2,3),torso=(4,1,3),l=(-37,14,1),r=(-18,-11,1),el=(-33,-12),brow=11)),
        (4124,dict(head=(7,2,3),torso=(1,1,2),l=(-32,11,0),brow=4)),
        (4141,dict(head=(10,3,-19),torso=(1,-3,-6),l=(-18,9,0),r=(-11,-11,2),el=(-13,-11),brow=13)),
        (4178,WAIT)],[],[4105,4133,4168],.532,2.796)
    for f,r in [(4079,0),(4098,0),(4112,9),(4128,12),(4152,7),(4178,7)]:at(k.visor,f,rot=(-r,0,0))
    group('80 | A cloud goes by')
    light('Late rain',(-1.45,-8.139,8.99),(1.38,-3.154,2.537),423,'BCD9FF',6.432)
    q=light('Break in clouds',(5.17,.345,7.711),(.474,-2.256,2.472),1597,'FFD080',3.163)
    light_track(q,[(4012,1197),(4062,1619),(4137,1391),(4189,1627),(4248,2084),(4331,2457)])
    light('First spot',(-4.631,-6.432,3.128),(.07,-2.417,2.141),177,'FFF2CC',3.661)
    q=light('The child and the man',(2.251,-7.61,4.746),(2.118,-2.856,1.989),74,'FFDCB8',3.441)
    light_track(q,[(4012,166),(4024,161),(4059,91),(4091,218),(4167,187),(4202,218),(4264,274),(4345,418)])
    q=light('A soft blue horizon',(7.131,-2.318,6.421),(3.623,-2.46,2.732),318,'7ECFFF',3.173)
    light_track(q,[(4012,288),(4111,427),(4253,294),(4346,168)])
    return a,c,k,flower
def light_frame(z,f,s=1):
    return point_at(z.head,f,(0,-.759,.017))


def boot_roll(a,first,last,ground=.023):
    """Anchor the lowest point on each rigid boot during the transition to kneeling."""
    for f in range(first,last+1):
        sc.frame_set(f)
        z=-15
        for s in [-1,1]:
            ax=a.legs[s].rotation_euler.x
            z=max(z,1.059*cos(ax)+(.61 if ax>=0 else -.431)*sin(ax)-1.06)
        p=a.base.location.copy();p.z=a.scale*(z+.011)+ground
        at(a.base,f,p)
def set_down(a):
    for f in range(4179,4207):
        sc.frame_set(f)
        foot=interp(f,[(4179,ROOT),(4187,(1.333,-3.531,.026)),(4198,(1.514,-3.271,.041)),(4206,(1.561,-3.221,.032))])
        plant(a.broom,a.hands[1].matrix_world.translation,f,foot)
    b=a.broom
    sc.frame_set(4206)
    pivot=V(foot)+V((0,0,.416))
    r=b.rotation_euler.copy();d=r.to_matrix()@V((0,0,1))
    landing=V((-.783,-.612,-.137)).normalized()
    for f in range(4207,4235):
        u=sat((f-4206)/16)
        v=d.slerp(landing,(u**1.836)*.867+u*.133)
        v.z+=interp(f,[(4222,0),(4225,.111),(4228,0),(4230,.029),(4233,0)])
        v.normalize()
        r=V((0,0,1)).rotation_difference(v).to_euler('XYZ',r)
        at(b,f,pivot-v*.433,tuple(map(math.degrees,r)))

