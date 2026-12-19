from flight import *
def build():
    skybox((-18,71,12),ring=False)
    mountains()
    group('Test | Apparition')
    Actor('elf',(-1.657,0,0),12).pose(head=(-6,4,16),l=(-23,9,0),r=(-58,-28,-17),brow=-13)
    a=Actor('wizard',(1.664,.43,0),-11).pose(head=(-2,3,-7),r=(-33,-6,0),brow=14)
    b=beacon(a);b.rotation_euler.x=R(46)
    dust(58,5,3,7,.018)
    dragon([(1,(0,36,11),(15,-9,14)),(89,(11,32,12),(-33,1,5))],1.95)
    storm([(16,(-7.5,45,21)),(39,(16,47,20))])
    cam('Portrait',[(1,(0,-15.45,2.09),(0,0,3.415),45,0,(0,-.52,3.5),.582)])
    cam('In the clouds',[(11,(0,-14,7.532),(0,35,11),58,0,(0,36,11),2.9)])

