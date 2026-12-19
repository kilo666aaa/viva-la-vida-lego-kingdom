"""The crossing • one set shared by all three stages of the final repair."""
from assent import *
from covenant import boot_roll
from crossing import daisy
from scenery import flag,lightpost,festoon,banner
from masonry import bunch
from arcane import phial,luminous
from highvale import staff_pose
from flight import flock
from weather import dart,spell
from flood import fracture_set,splash,quay_water,deep,foam
from regency import sunlit
SIGNET=(0,-2.705,-.778)
MISSING=(0,-1.543,1.302)
EAST=(5.887,-.027,.025)
WEST=(-5.778,-.006,.022)
CHILD_END=dict(head=(-7,-5,15),torso=(-2,1,4),l=(-31,11,2),r=(-47,-16,3),el=(-17,-21),brow=9)
FATHER_END=dict(head=(11,4,-11),torso=(5,3,-5),l=(-27,13,0),r=(-40,-8,2),el=(-21,-31),brow=14)
def outside():
    group('14 | Canal life')
    # A ferry comes back round the bend. Keep the entrance to the arch clear.
    boat((2.411,13.211,-3.087),1.042,89,oak,1.17)
    g=random.Random(12241)
    for side in (-1,1):
        x=side*6.111
        flag(None,(side*8.464,10.28,9.223),1.921,silk if side>0 else teal,side*.37)
        b=Batch('Window boxes | thyme and wild marigolds',rng=93+side)
        for t in range(5):
            y=5.191+t*2.91
            b.b((x,y,.421),(.968,2.711,.848),timber)
            for k in range(5):
                b.b((x-side*.489,y+(k-2)*.528,.434),(.063,.492,.677),planks[k%4])
                b.rod((x-side*.541,y+(k-2)*.528,.622),(x-side*.502,y+(k-2)*.528,.622),.032,brass,6)
            for z in (.113,.787):b.b((x,y,z),(1.066,2.812,.147),brass if t%2 else bronze)
            for k in range(7):
                bunch(b,x+.18*cos(2.2*k),y+(k-3)*.353,.913,.83+.13*sin(k+t),True)
        for j in range(6):
            y=5+j*2.68;z=-2.714+g.uniform(0,.341)
            b.b((side*4.708,y,z),(.441,2.48,.261),planks[j%4])
            b.stud((side*4.541,y,z-.412),.118,.633,tobacco,12)
        b.finish()
        # Mooring lines, drying cloth and warm oil lamps give depth to the ravine.
        festoon(None,(side*7.61,3.211,7.636),(side*7.291,16.06,8.714),15,1.216,True)
        for j in range(3):
            y=3.37+4.811*j;x=side*(8.073-.277*j)
            q=banner(None,(x,y,7.05+.611*j),teal if j%2 else silk,2.644,1.259)
            q.rotation_euler.z=R(-34.61*side)
        for j in range(7):
            q=root('Leaves against the stone',(side*5.142,g.uniform(3.7,17.65),-.377))
            for k in range(5):
                orb('Ivy',(-side*(.153+.21*cos(k*2.43)),.28*sin(k*2),-.263*k),.211,green if k%2 else leaf,q,(1,.44,1.24),12)
    festoon(None,(-10.347,25.142,12.273),(10.32,25.573,13.77),19,2.93,True)
    # Returning residents at sidestreets, with the central dancing area left clear.
    group('20 | The river audience')
    people=[('weaver',-8.278,4.217,37),('lady',8.292,4.427,-26),('boy',-7.036,3.441,31),('watch',7.378,10.551,-31),('gardener',-7.527,11.121,24),('sailor',-8.445,15.71,24),('mother',8.114,13.624,-23)]
    for j,(r,x,y,ang) in enumerate(people):
        a=Actor(r,(x,y,.016),ang,.918);a.face('smile')
        if j in {1,4,6}:a.wave(sc.frame_start,sc.frame_end,j*.82,.572,-1 if x>0 else 1)
        else:
            listen(a,sc.frame_start,sc.frame_end,(5,2,9),(-9,-5,-11),sc.frame_start+33+j*11,j*1.2,-13)
        a.blink(sc.frame_start+67+j*5)

def light_river(mode):
    first=mode=='rise'
    clear=mode=='repaired'
    vista('day' if clear else 'dawn',11,180,.582,(-.844,.512,.567),5.476 if clear else 4.892,4.364)
    alight=light('Early sun over the arch',(-2.628,3.361,8.148),(-.73,.022,2.161),986 if not clear else 1492,'FFBD6A',3.373)
    light('A river of blue',(-2.967,-5.076,6.118),(-1.646,-1.533,1.799),499,'C7E8FF',5.651)
    light('A reflection from the ward',(4.773,-6.018,5.948),(1.764,-.738,2.67),537,'FFE3AD',5.094)
    shad=light('Wake through the stone',(.063,-4.352,-1.111),(0,-1.517,.237),204 if clear else 117,'6ED4FF',3.878)
    if mode=='heal':
        light_track(alight,[(5149,986),(5178,1431),(5202,1553),(5236,1468)])
        light_track(shad,[(5149,117),(5173,365),(5194,291),(5211,204)])
    for i in (-1,1):
        light('Gleam from the roofs',(i*7.18,-3.044,6.161),(i*5.178,.247,1.612),387,'FFE5BA',4.321)

def crossing_stage(mode='rise'):
    light_river(mode)
    q,parts,x=fracture_set(mode,drop=4719,rest=5150)
    if mode not in ('heal','repaired'):
        aurify(list(q.children_recursive),(0,-1.54,1.046),16.812,.691,.748,exclude=('Candle','Firefly','Lantern'))
    if mode in ('rise','held','heal'):
        # The far end is built out first. Ensure each block travels behind, never through, a waiting actor.
        for i,(ob,p,r) in enumerate(parts):
            if mode!='rise' or 'Arch' in ob.name or 'Buttress' in ob.name:continue
            if p.y<-1.06:continue
            if not ob.animation_data:continue
            for fc in ob.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
                if fc.data_path!='location' or fc.array_index!=2:continue
                k=fc.keyframe_points
                for j,pt in enumerate(k):
                    if j<=16:pt.co[1]+=2.352*(1-ease(j,4,15))
    quay_water(-3.135,False)
    promenade(False,True,True,True)
    abutments(mode)
    outside()
    dust(87,12,6,8,.018,(0,2.49,0),True)
    if mode!='rise':tribute(SIGNET)
    return q,parts

def wilt(s=1):
    p=daisy(s=.927*s)
    q=next(o for o in p.children if o.name.startswith('Daisy'))
    chip=[o for o in q.children if o.name.startswith('Petal')][3]
    chip.hide_render=True;chip.hide_viewport=True
    return p
def hold_flower(a,da,first,last):
    for f in range(first,last+2,2):
        h=V(point_at(a.hands[1],f)) + V((.042,-.084,-.122))
        at(da,f,h,(6+4.231*cos(.118*f),10+4.139*sin(f*.217),-8+8.136*sin(f*.182)))
def banks(ahead=False):
    group('23 | Where everyone waited')
    # The white wizard and Tomas stay on opposite banks to frame the meeting.
    for i,(r,x,y,ang) in enumerate([
        ('knight',-8.217,.398,41),('builder',8.361,.382,-39),('queen',6.115,2.762,-27),('elf',-6.212,2.914,28),
        ('chemist',-10.64,.897,41),('wizard',10.494,1.937,-37),('baker',9.078,2.923,-26),('girl',-9.473,2.101,29)]):
        if r=='knight':a=knight(Actor('guard',(x,y,.022),ang),1)
        elif r=='chemist':a=apothecary((x,y,.021),ang)
        else:a=Actor(r,(x,y,.021),ang,.973 if r in ('baker','queen') else 1.)
        if r=='queen':
            for o in a.head.children:
                if not o.name.startswith('Tiara'):continue
                o.scale=(.00001,)*3
        side=-1 if x>0 else 1
        a.face('line' if sc.frame_start<4830 else 'smile')
        def arms(off,mode=0):
            v=20*sin(i*1.83+off)
            reach=(-54+v-(47 if mode else 0),-side*(13+7*cos(i)),-side*4)
            loose=(-17+.24*v,side*11,0)
            return dict(l=loose if side>0 else reach,r=reach if side>0 else loose)
        perform(a,[
             (4679,dict(head=(-12,3,11*side),torso=(1,side,7*side),brow=12,el=(-17,-13),**arms(0))),
             (4704+i,dict(head=(2,5,16*side),torso=(5,2,6*side),brow=8,**arms(1))),
             (4726+2*i,dict(head=(19,-3,12*side),torso=(8,3,7*side),brow=13,**arms(3))),
             (4748+2*i,dict(head=(8,1,15*side),torso=(3,-1,7*side),brow=7,**arms(5))),
             (4772+i,dict(head=(-6,4,6*side),torso=(-4,4,3*side),brow=16,**arms(7,1))),
             (4791+i,dict(head=(-13,3,7*side),torso=(-5,0,1),brow=10,**arms(9,1))),
             (4818+i,dict(head=(5,-4,13*side),torso=(4,-1,7*side),brow=6,**arms(11))),
             (4843+i,dict(head=(9,2,8*side),torso=(1,-2,9*side),brow=12,**arms(12))),
             (4882+i,dict(head=(1,4,17*side),torso=(-2,1,4*side),brow=7,**arms(15))),
             (4953+i,dict(head=(7,-3,14*side),torso=(1,-2,3*side),brow=13,**arms(17))),
             (5014+i,dict(head=(9,3,16*side),torso=(6,2,5*side),brow=8,**arms(19))),
             (5101+i,dict(head=(12,-2,13*side),torso=(4,2,6*side),brow=9,**arms(20))),
             (5144+i,dict(head=(12,0,7*side),torso=(4,1,1),brow=5,**arms(22))),
             (5177+i,dict(head=(-4,3,10*side),torso=(-2,4,2),brow=15,**arms(23,1))),
             (5221+i,dict(head=(-13,-6,12*side),torso=(-4,2,8*side),brow=13,**arms(25,1)))],
             [(4726+i,'gasp'),(4792+i,'smile'),(4869+i,'line'),(5159+i,'gasp'),(5191+i,'smile')],[4696+2*i,4720+i,4771+i,4824+i,4876+i,4918+i,5022+i,5086+i,5131+i,5165+i],.627,.736*i,sc.frame_start,min(5228,sc.frame_end+1),stride=5)
        if sc.frame_end>5228:
            if ahead and r in {'knight','builder','elf','queen'}:
                # The four witnesses meet from opposite directions. Stagger the crossings around the principals.
                tgt={'knight':(-3.877,.664,.022),'builder':(4.333,.787,.022),'elf':(-1.988,2.317,.022),'queen':(1.147,2.342,.022)}[r]
                start=5231+i*4;end=5296+i*7
                walking(a,start,end,tgt,reach=.783,look=(0,2,-8*side),turn=23*side,blinks=(start+24,),face_at_end=(-9,2,14*side))
                a.pos=tgt;a.angle=23*side
                perform(a,[(end+1,dict(head=(-9,2,14*side),torso=(1,0,0),l=(-13,9,-2),r=(-11,-9,1),brow=8,el=(-11,-12))),
                    (end+11,dict(head=(-15,1,19*side),torso=(-4,1,8*side),l=(-61,21,2),r=(-75,-19,2),brow=12,el=(-19,-24))),
                    (end+23,dict(head=(-11,-3,22*side),torso=(-3,4,6*side),l=(-43,19,0),r=(-121,-25,-4),brow=14,el=(-21,-24))),
                    (end+37,dict(head=(-9,3,29),torso=(-1,-3,7),l=(-22,14,-2),r=(-104,-36,1),brow=9,el=(-18,-23))),
                    (end+49,dict(head=(-7,1,39),torso=(1,1,9),l=(-29,8,1),r=(-123,-16,3),brow=7,el=(-12,-29)))],[(end+1,'smile')],[end+16],.51,i)
            else:a.wave(5229,sc.frame_end+2,i*2.073,.921,1 if i%3 else -1)
        if r=='wizard':
            lamp=beacon(a,power=.57)
            staff_pose(a,lamp,sc.frame_start,sc.frame_end,[(4679,(3,12,-9)),(4777,(2,14,-7)),(5126,(4,13,-8)),(5231,(6,13,-7)),(5346,(3,16,3))])


def abutments(mode='rise'):
    """Mooring piers, cross-ties, waterline stones and enamel seals. Close the reveal behind each springer."""
    group('12 | Abutments • the new tie stones')
    for side in (-1,1):
        p=root('Gilded water gates',(0,0,0))
        for j in range(4):
            x=4.643*side
            box('Joining course',(x,-1.599,-2.926+.653*j),(1.078,1.036,.678),golden if mode not in ('heal','repaired') else granite[j%len(granite)],.027,p)
        for n,x in enumerate([5.137,7.881,10.679]):
            x*=side
            q=root('Pier | new foot',(x,-2.257,-3.277),p)
            for z,u,v,h,col in [(.313,1.19,.536,.587,slate),(.66,1.076,.516,.143,plated),(.835,.89,.427,.226,porcelain),(1.736,.775,.36,1.622,warmstone),(2.57,.846,.467,.178,plated),(2.83,1.022,.573,.316,porcelain),(3.026,1.166,.579,.107,edge)]:
                box('Milled masonry',(0,0,z),(u,v,h),col,.023,q)
            for i in (-1,1):box('Quoin',(i*.307,-.198,1.759),(.082,.087,1.511),bronze,.013,q)
            box('Enamel',(0,-.192,1.77),(.451,.048,1.371),bluegold,.024,q)
            for j in (-1,1):
                stud('Coach bolt',(0,-.227,1.77+j*.517),.068,.052,edge,q,(90,0,0),20)
            cyl('Seal',(0,-.233,1.77),.393,.137,bronze,q,(90,0,0),24)
            cyl('Seal | enamel',(0,-.317,1.77),.323,.078,teal if n!=1 else silk,q,(90,0,0),24)
            star('Lily of the river',(0,-.378,1.77),.277,creamgold,q,8,.474,.041)
            stud('Coach bolt',(0,-.406,1.77),.078,.054,sea,q,(90,0,0),20)
            if mode=='rise':
                t=4747+n*9
                for dt,z in [(-17,-7.633),(-8,-4.862),(-2,-3.478),(0,-3.221),(4,-3.277)]:at(q,t+dt,(x,-2.257,z))
                splash((x,-2.344,-3.057),t-12,.611,19,718+n+side)
        for j in range(5):
            x=(5.83+j*1.354)*side
            box('Waterline',(x,-2.208,-2.781),(1.348,.29,.317),slate,.022,p)
            box('Waterline | trim',(x,-2.311,-2.573),(1.348,.132,.112),bronze,.019,p)

