"""The same small wooden bird in the market, on the bridge and on the tide."""
from acting import *
from ch_10_guild import kite
def messenger(first,last,perch=False,settled=None):
    group('47 | The little bird')
    toy=kite(None)
    body=toy.children[0]
    a=next(o for o in body.children if o.name.startswith('Hinge'))
    jaws=next(o for o in a.children if o.name.startswith('Whistle'))
    wings=[o for o in body.children if o.name.startswith('Parchment')]
    eyes=[o for o in a.children if o.name.startswith('Black opal')]
    for o in toy.children_recursive:
        if o.animation_data:o.animation_data_clear()
    for o in eyes:
        look=next(p for p in o.children if p.name.startswith('Look ahead'))
        s=1 if o.location.y>0 else -1
        for f,x,z in [(5196,.004,.005),(5215,.008,.0),(5225,.006,-.004),(5237,.006,.003),(5248,.008,.007),(5261,.007,.006),(5276,-.002,.008),(5290,.001,.008),(5315,.009,.001),(5347,.006,.003),(5358,.004,-.002),(5381,.007,-.004),(5401,.003,.007),(5441,.005,.005)]:
            at(look,f,(x,.022*s,z))
        for t in (5231,5276,5340,5376,5419):
            for n,z in [(0,1.),(1.88,.085),(2.467,.113),(4.211,1.035),(5.1,1.)]:at(o,t+n,size=(1.,.962+.038*z,z))
    for f,x in [(5218,1),(5228,2),(5235,0),(5240,16),(5245,0),(5248,9),(5253,0),(5279,2),(5286,14),(5291,0),(5331,4),(5344,0),(5356,1),(5362,11),(5367,1),(5398,0),(5405,14),(5410,2)]:
        at(jaws,f,rot=(0,x,0))
    for f,r in [(5188,(2,3,-2)),(5210,(-8,3,2)),(5222,(-5,9,-6)),(5228,(6,11,-9)),(5235,(5,-5,-5)),(5242,(-6,-12,4)),(5248,(-8,-6,7)),(5256,(1,4,9)),(5267,(3,-12,0)),(5276,(-2,-5,-8)),(5284,(-7,-3,-14)),(5296,(4,-7,8)),(5311,(4,-9,5)),(5334,(-3,1,-7)),(5346,(1,-3,-11)),(5363,(0,2,-8)),(5377,(0,7,-3)),(5393,(-7,-5,-9)),(5411,(6,-8,11)),(5425,(1,3,0))]:at(a,f,rot=r)
    for wing in wings:
        s=1 if wing.location.y>0 else -1
        for f in range(first-2,last+3):
            rest=ease(f,5224,5237)*(1-ease(f,5274,5287)) if perch else 0
            if settled is not None:rest=ease(f,settled-3,settled+12)
            stretch=ease(f,5324,5334)*(1-ease(f,5358,5368))
            u=(f-5224)*TAU/12.917
            arc=19+51.4*sin(u)+4.91*sin(u*2)
            arc=mix(arc,9.16+6.219*sin(u*.33),stretch)
            arc=mix(arc,39+3.11*sin(u*.316),rest)
            at(wing,f,rot=(s*arc,6.237*cos(u)*(1-.78*rest),-s*(10+42*rest+4.52*sin(u))))
    return toy

