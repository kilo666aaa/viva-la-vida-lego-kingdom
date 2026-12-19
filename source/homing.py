"""One eight-point guide and its wake, locked between the two cameras at f3511."""
from weather import *
def guide():
    path0=[(3477,(1.45,-46.131,.647)),(3488,(-2.717,-50.362,1.547)),(3497,(-4.762,-47.258,1.481)),(3505,(-3.168,-43.881,1.239)),(3511,(-2.241,-40.391,1.451)),(3522,(-.438,-34.659,1.821)),(3536,(2.387,-28.411,1.136)),(3547,(3.14,-25.833,2.339)),(3557,(2.523,-23.451,2.63)),(3565,(1.972,-22.673,1.674)),(3571,(1.45,-22.316,.339))]
    tr=dart(lambda f:interp(f,path0),3477,3574,.349,213,16,554)
    for o in tr.children:o.hide_render=True
    p=root('Stella • a guide on the river')
    mag=mat('Stella • cast turquoise','40C6D4',.28,.222,.541)
    edge=mat('Stella • warm inlay','FFD779',.166,.255,1.064)
    star('Sun',(.0,0,0),.513,mag,p,8,.373,.128)
    star('Points',(.0,-.072,0),.444,edge,p,8,.342,.071)
    star('Wind rose',(.0,-.123,0),.293,teal,p,4,.359,.073)
    star('Pin',(.0,-.174,0),.142,moon,p,4,.681,.077)
    for f in range(3477,3576):
        at(p,f,interp(f,path0),(-12+7*cos(.16*f),-5.817*(f-3477),12+12*sin(.121*f)),min(ease(f,3477,3483),1-ease(f,3568,3574)))
    c=luminary('The answer',(1.45,-22.316,.69),'46E2FF',157,1.141)
    for f in range(3477,3573,2):
        at(c,f,V(interp(f,path0))+V((0,0,-.384)))
    light_track(c,[(3344,0),(3477,0),(3484,24),(3511,24),(3527,47),(3545,69),(3561,111),(3569,311),(3572,2411),(3579,973),(3589,169),(3607,39),(3644,0)])

