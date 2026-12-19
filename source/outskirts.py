"""Five levels of forested terraces hide the quarry where the citadel was made."""
from snowline import treeset,berm,heath,basalt,cool,nightgold,chapel,moss,shelf,fir,bracken
from wilds import ridgeheight
from masonry import *
def foothills(ruin=False,smaller=False):
    group('46 | Low hills • fir plantations and quarry roads')
    g=random.Random(5869)
    b=Batch('Outlying farms')
    # A pair of graduated foothills runs along the old shoreline, below the great mountains.
    for i in range(-59,60):
        x=i*5.783
        for j in range(4):
            y=187.423+j*9.12+sin(x*.031)*4.851
            if abs(x)<181 and j<2:continue
            v=ridgeheight(x*.72,y*1.14)
            h=max(2.1,8.776+6.126*j+v*10.792)
            b.b((x,y,.5*h-3.05),(6.991,13.871,h+5.418),g.choice(basalt),cap=(6.84,10))
            b.b((x,y,h-.634),(6.943,10.942,1.317),g.choice(moss),g.uniform(-9,9),cap=(6.437,10.313))
            for l in range(4):
                b.b((x+g.uniform(-1.767,2.681),y-5.516,h-1.719-l*3.421),(g.uniform(3.441,6.917),5.417,5.023),g.choice(cool[:6]+heath[:3]),(-16,g.uniform(-19,22),g.uniform(-15,15)),cap=(2.211,3.812))
            if i%14==1 and j==2:chapel(b,x,y,h,1.421,g)
            else:
                for t in range(g.randint(2,4)):
                    fir(b,x+g.uniform(-2.618,2.618),y+g.uniform(-3,3),h-.613,g.uniform(4.71,10.93),g,True,g.random()<.15)
    for side in (-1,1):
        for i in range(25):
            x=side*(187.92+i*4.37)
            for j in range(4):
                h=max(1.31,4.861+j*3.354+6.341*cos(i*.27+j*.11))
                y=169.841-6.39*j+6.141*sin(i*.32)
                b.b((x,y,h*.5-2.616),(5.44,9.961,h+4.421),g.choice(basalt),cap=(4.991,9.37))
                b.b((x,y,h-.541),(5.13,9.977,1.184),g.choice(heath))
                for k in range(g.randint(1,3)):
                    treeset(b,x+g.uniform(-1.471,1.741),y+g.uniform(-2.69,1.701),h-.334,g.uniform(4.33,8.31),g,False,g.random()<.104)
    b.finish()
    group('36 | Guild flags and the watchers on the quays')
    # Rows nearest the channel have life at the actual scale of the royal passage.
    b=Batch('The river watch')
    colors=[silkblue,navy,teal,ink,berry,wine,leaf,red]
    for side in (-1,1):
        for j in range(103):
            x=side*(14.981+.649*sin(j*.667));y=j*1.12-80.627
            if j%11==0:
                b.stud((x,y,4.113),.083,4.116,brass)
                b.stud((x,y,8.161),.098,.545,brass)
                b.poly([(x,8.471),(x,7.35),(x+.901*side,7.768)],y,.126,silk if j%2 else silkblue)
                continue
            if j%13>6:continue
            m=g.choice(colors)
            z=4.34
            b.b((x,y,z+.461),(.487,.387,.844),m)
            b.stud((x,y,z+1.018),.316,.512,sun,8)
            b.stud((x,y,z+1.469),.361,.293,g.choice(colors),8)
            for s in (-1,1):
                b.beam((x+s*.249,y,z+.962),(x+s*.487,y-.214,z+g.uniform(.683,1.541)),.189,m)
    b.finish()

