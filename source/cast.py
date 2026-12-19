"""Original articulated cast: hand-built studs, printed torsos, turned heads & replaceable acting parts."""
from studio import *
def jewel(p,loc=(0,0,0),s=1,ornate=True):
    q=root('01 | Sunstone • serial 01',loc,p);q.scale=(s,)*3
    box('01 | Sunstone • heart',(0,0,0),(.98,.50,.4),gold,.044,q,seg=5)
    for a in (-1,1):
        cyl('Sintered peg',(a*.244,0,.236),.148,.105,bright,q,n=36,b=.016)
        cyl('Pin seal',(a*.244,0,.29),.073,.009,gold,q,n=32,b=.004)
        box('Inlaid line',(a*.323,-.251,0),(.231,.024,.047),bright,.01,q)
        stud('Face pin',(a*.374,-.265,0),.035,.025,bronze,q,(90,0,0))
        box('Cross molding',(a*.448,-.257,.0),(.019,.011,.30),bright,.004,q)
    star('Compass | bezel',(0,-.259,0),.193,bronze,q,4,.73,.033)
    star('Compass | bevel',(0,-.28,0),.163,bright,q,4,.73,.038)
    lathe('Ruby • cut glass',(0,-.307,0),[(.118,-.029),(.123,.006),(.074,.055)],gem,q,4,(90,0,0),False)
    star('Reverse seal',(0,.252,0),.158,bronze,q,8,.64,.024)
    if ornate:
        for a in (-1,1):
            for z in (-.125,.125):
                box('Scroll',(a*.291,-.252,z),(.274,.013,.015),bronze,.003,q)
        # hand-drawn diagonal witness mark, the same piece in every scene
        for i in range(3):
            box('Artisan scratch',(.25+.039*i,-.258,-.075),(.008,.005,.046+i*.012),bronze,.001,q,(0,23,0))
    return q
def crown(p,atloc=(0,0,.902),tile=True):
    q=root('Regalia | Eight points',atloc,p)
    # Leave an actual opening in the circlet for the tracked gold tile.
    flags=[]
    for i in range(8):
        a=i*TAU/8
        e=root('Tiara segment %02d'%i,(1.048*sin(a),-1.048*cos(a),0),q,(0,0,i*45));flags.append(e)
        box('Gold | foot',(0,.0,.035),(.865,.234,.128),bright,.028,e)
        if i:
            box('Gold | band',(0,0,.295),(.871,.20,.398),gold,.021,e)
            box('Enamel stripe',(0,-.106,.28),(.79,.027,.083),bronze,.01,e)
            star('Diadem',(0,-.14,.295),.15,bright,e,4,.78,.053)
            cyl('Stud | jewels',(0,-.172,.295),.075,.052,teal if i%2 else gem,e,(90,0,0),12)
        box('Gilt collar',(0,.0,.523),(.875,.219,.077),bright,.015,e)
        h=.435 if i%2 else .64
        prism('Ray',(0,0,.55),[(-.423,0),(-.385,.073),(-.239,.111),(-.115,h-.075),(0,h),(.115,h-.075),(.239,.111),(.385,.073),(.423,0)],.186,gold,e,.027,seg=4)
        prism('Ray | chasing',(0,-.096,.649),[(-.11,0),(0,h-.205),(.11,0)],.018,bright,e,.005)
        cyl('Socket',(0,0,h+.52),.096,.135,bright,e)
        orb('Pearl',(0,0,h+.637),.114,bright,e,n=20)
    # dark crimson inner cap
    lathe('Cap',(0,0,.375),[(1,-.25),(1,.148),(.88,.292),(.65,.40),(.3,.43)],wine,q)
    seal=jewel(q,(0,-1.015,.295),.956) if tile else None
    return q,seal,flags
def band(p,name,loc,r,bot,top,m,amin=-152,amax=152,offset=.05,n=40):
    # curved wall around a cylindrical head
    arc=[R(amin+(amax-amin)*i/n) for i in range(n+1)]
    pts=[]
    for a in arc:
        for d,z in [(r-offset,bot),(r,bot),(r,top),(r-offset,top)]:pts.append((sin(a)*d,-cos(a)*d,z))
    f=[(3,2,1,0),tuple(range(n*4,n*4+4))]
    for i in range(n):
        for k in range(4):f.append((i*4+k,i*4+(k+1)%4,i*4+(k+1)%4+4,i*4+k+4))
    me=meshdata(('Band',r,bot,top,amin,amax,offset,n),pts,f,.006,2,True)
    return obj(name,me,loc,m,p)
def claw(p,s,colour):
    q=root('Wrist • snap grip',(0,-.139,-.748),p)
    pts=[]
    for i in range(22):
        a=R(38+284*i/21)
        pts.append((sin(a)*.245,-cos(a)*.245))
    for i in range(22):
        a=R(38+284*i/21)
        pts.append((sin(a)*.137,-cos(a)*.137))
    prism('Snap hand',(0,0,0),pts[::-1][:22]+pts[:22],.256,colour,q,.021,(0,0,90),4)
    return q
def feather(p,loc,m,rot=(0,0,0)):
    q=root('Plume',loc,p,rot)
    prism('Plume | curl',(0,0,0),[(-.102,0),(-.209,.345),(-.118,.64),(.21,.917),(.566,.926),(.831,.791),(.47,.779),(.27,.52),(.214,.322),(.1,.18),(.085,0)],.185,m,q,.045,seg=4)
    line('Spine',(0,-.095,.013),(.102,-.099,.524),.018,bright,q)
    return q
def hairdo(c):
    p=c.head;h=c.hair;d=c.hl;k=c.role
    if k in ('guard','watch'):
        lathe('Helm',(0,0,.47),[(1.003,-.093),(1.087,-.06),(1.081,.036),(1.024,.11),(.957,.348),(.749,.53),(.193,.647)],navy if k=='guard' else iron,p,48)
        cyl('Salet | gilt',(0,0,.448),1.108,.083,gold,p,n=48)
        cyl('Pinion',(0,0,1.18),.148,.2,bright,p)
        feather(p,(0,0,1.2),red if k=='guard' else teal,(0,0,56))
        for s in (-1,1):
            box('Ear guards',(.943*s,.096,.0),(.258,.935,.878),navy,.097,p)
            stud('Boss',(1.074*s,-.081,.016),.136,.075,gold,p,(0,90,0))
        star('Orders',(0,-1.077,.611),.205,bright,p)
        return
    if k in ('builder','baker','porter','sailor','musician','gardener','vendor','florist'):
        band(p,'Hair',(0,0,0),.979,-.385,.69,h,66,294,.125)
        for a in (-62,62):band(p,'Locks',(0,0,0),.96,-.12,.58,h,a-9,a+9,.12,n=6)
        hat={'builder':mat('Ochre','EB7D19'),'baker':cream,'gardener':leaf,'sailor':cream,'musician':berry,'florist':coral,'vendor':teal,'porter':azure}[k]
        lathe('Felt cap',(0,0,.669),[(.93,-.24),(1.037,-.174),(1.055,.025),(.958,.228),(.709,.318),(.19,.36)],hat,p,48)
        cyl('Hatband',(0,0,.511),1.064,.148,leather if k in ('builder','gardener') else c.trim,p,n=48)
        if k in ('baker','florist'):
            for i in range(7):
                a=TAU*i/7;orb('Puff',(.637*sin(a),.637*cos(a),.994),.464,hat,p)
        elif k in ('builder','sailor','porter'):
            cyl('Cap visor',(0,-.398,.478),.877,.125,hat,p,n=48,b=.054)
            box('Buckled badge',(0,-1.051,.645),(.454,.068,.221),gold,.04,p)
            for i in (-1,1):stud('Rivet',(.151*i,-1.09,.638),.035,.023,bronze,p,(90,0,0))
        else:
            cyl('Wide brim',(0,0,.493),1.256,.094,hat,p,n=48,b=.032)
            feather(p,(.607,-.678,.605),cream,(0,27,20))
        stud('Cap button',(0,0,1.063),.157,.105,hat,p)
        return
    rear=k in ('queen','weaver','mother','girl','lady','elf')
    band(p,'Hair | nape',(0,0,0),1.012,-.664 if not rear else -.948,.625,h,63,297,.267)
    lathe('Hair • molded',(0,0,.647),[(.925,-.191),(1.012,-.08),(1.014,.103),(.869,.291),(.679,.389),(.456,.411)],h,p,48)
    for side in (-1,1):
        for i in range(4):
            a=side*(63+26*i)
            b=-.13-i*.128 if not rear else -.77-i*.067
            q=root('Side curl',(sin(R(a))*.939,-cos(R(a))*.939,b),p,(0,side*(-7+i),a))
            box('Curl', (0,0,(.67-b)/2),(.401,.256,.67-b),d if i==0 else h,.114,q,seg=5)
            if rear and i==0:
                orb('Drop pearl',(0,-.076,-.065),.108,bright,q);orb('Drop',(0,-.06,-.226),.099,cream,q)
    if k in ('child','girl','runner','boy','youth','queen','weaver','lady','mother','elf'):
        for i in range(5):
            a=[-47,-25,-5,19,44][i]
            q=root('Tress',(.905*sin(R(a)),-.905*cos(R(a)),.638),p,(0,0,a))
            pts=[(-.31,-.077),(-.298,.219),(.107,.377),(.363,.316),(.342,.126),(.119,-.015),(-.21,-(.335 if i==1 else .231))]
            prism('Quiff',(0,0,0),pts,.335,h if i!=1 else d,q,.069,(0,(-8 if i<3 else 15),0),5)
            if i in (0,1,3): box('Molded ridge',(-.09,-.173,.053),(.039,.014,.249),d,.006,q,(0,39,0))
        if rear:
            orb('Chignon',(0,.835,.56),.682,h,p)
            cyl('Band',(0,.835,.72),.678,.083,gold,p)
        if k=='queen':
            cyl('Tiara | band',(0,0,.994),.90,.11,bright,p,n=48)
            for i in range(-3,4):
                z=1.018+(.215-.054*abs(i));a=R(20*i)
                e=root('Tiara',(.88*sin(a),-.88*cos(a),z),p,(0,0,20*i))
                star('Tiara leaf',(0,0,0),.214,bright,e,4,.68,.117)
                orb('Jewel',(0,-.06,0),.08,gem if i==0 else teal,e)
        elif k in ('child','runner','boy','youth'):
            box('Cowlick',(-.191,-.219,1.015),(.673,.582,.277),h,.126,p,(9,-19,5),seg=5)
            box('Cowlick tip',(.197,-.236,1.058),(.429,.528,.203),d,.084,p,(3,25,0),seg=5)
    elif k in ('king','old','prince','advisor','merchant','wizard'):
        for i in range(-2,3):
            a=28*i;z=.625+.037*abs(i)
            q=root('Fringe',(.94*sin(R(a)),-.94*cos(R(a)),z),p,(0,0,a))
            box('Curl',(0,0,.052),(.49,.184,.282),h if i%2 else d,.079,q,(0,12*i,0),seg=4)
        if k=='old':
            for i in range(3):
                box('Flyaway',(-.42+i*.245,-.574,.937),(.255,.558,.289),d if i%2 else h,.09,p,(22,18,0),seg=4)
        if k=='advisor':
            cyl('Velvet trim',(0,0,.782),1.189,.202,ink,p,n=48,b=.048)
            lathe('Chancellor',(0,0,1.02),[(.89,-.3),(.996,-.06),(.865,.235),(.25,.366)],wine,p,16,smooth_faces=False)
            cyl('Braid',(0,0,.94),1.004,.127,gold,p,n=48)
            feather(p,(.59,-.465,1.1),cream,(0,17,0))
            star('Sun',(0,-.88,1.06),.156,bright,p,6)
def beard(c):
    p=c.head;h=c.hair;d=c.hl;k=c.role
    if k in ('old','king','builder','merchant','wizard'):
        band(p,'Lower beard',(0,0,0),.961,-.79,-.601,h,-71,71,.18)
        for i in range(-3,4):
            a=i*17;z=-.602+.047*abs(i)
            length=(.48 if k=='old' else .345 if k=='king' else .289)-.037*abs(i)
            r=.932
            q=root('Carved lock',(r*sin(R(a)),-r*cos(R(a)),z),p,(0,0,a))
            box('Beard', (0,-.031,-length/2),(.343,.273,length+.083),h if i%2 else d,.081,q,(0,i*4,0),4)
            if i%2==0:box('Ridge',(-.067,-.165,-length*.62),(.033,.011,length*.42),h,.004,q,(0,i*4,0))
        for s in (-1,1):
            for i in range(2):
                a=s*(44+i*12)
                q=root('Cheek',(sin(R(a))*.948,-cos(R(a))*.948,-.315),p,(0,0,a))
                box('Beard', (0,0,0),(.253,.14,.437+i*.21),h,.066,q,(0,-s*27,0),4)
    if k in ('old','king','builder','advisor','merchant','watch','musician','wizard'):
        for s in (-1,1):
            q=root('Moustache',(s*.018,-.935,-.247),p,(0,0,s*16))
            pts=[(s*u,v) for u,v in [(0,0),(.057,.078),(.232,.056),(.382,-.008),(.529,.022),(.419,-.109),(.225,-.145),(.088,-.118),(0,-.061)]]
            prism('Moustache | sweep',(0,-.047,0),pts,.123,d,q,.025,(0,s*(-4 if k=='king' else 3),0),seg=4)
def garment(c):
    q=c.torso;k=c.role;m=c.coat;ed=c.trim
    kit=k in ('king','prince','queen','advisor','guard','watch')
    wedge('Jacket | taper',(0,0,.743),(1.57,1.026,1.321,.952,1.469),m,q,.077)
    box('Hip',(0,0,.009),(1.513,.936,.228),c.pants,.052,q)
    box('Belt',(0,-.012,.174),(1.589,1.048,.201),leather if k not in ('queen','king') else wine,.046,q)
    box('Buckle',(0,-.546,.177),(.354,.076,.204),ed,.023,q)
    box('Buckle inset',(0,-.589,.18),(.194,.024,.088),leather,.01,q)
    for s in (-1,1):
        for j in (1,2,3):
            cyl('Tack',(s*.197*j,-.541,.176),.024,.017,gold,q,(90,0,0),12)
        box('Turned hem',(s*.655,-.509,.386),(.054,.043,.21),ed,.012,q)
    if k in ('king','queen','prince','elf'):
        # The sun is the family crest. It survives the loss of the crown.
        for s in (-1,1):
            line('Chain',(s*.61,-.485,1.359),(s*.06,-.511,.991),.049,bright,q)
            for j in range(4):
                a=(j+.32)/4
                orb('Opal',(s*(.603-.528*a),-.53,1.362-.368*a),.071,pearl,q,n=16)
            for j in range(3):
                box('Doublet trim',(s*.507,-.501,.429+.118*j),(.317,.024,.032),gold,.009,q,(0,-s*16,0))
                cyl('Brass stud',(s*.580,-.537,.453+.118*j),.039,.026,bright,q,(90,0,0),16)
        star('Sunburst',(0,-.54,.774),.342,bright,q,8,.56,.064)
        cyl('Seal rim',(0,-.582,.776),.166,.056,bronze,q,(90,0,0))
        cyl('Seal',(0,-.619,.776),.124,.056,gem if k!='queen' else teal,q,(90,0,0))
        for s in (-1,1):
            cyl('Fur',(s*.705,-.013,1.399),.412,.197,cream,q,n=32,b=.077)
            for j in range(4):
                orb('Ermine',(s*(.46+.157*j),-.328,1.408),.109,cream,q,n=16)
            orb('Mantle clasp',(s*.654,-.412,1.397),.099,bright,q)
        # cloak flares away from the legs so it can swing on the spine
        c.cape=root('Mantle',(0,.43,1.457),q)
        for i in range(-4,5):
            z=2.32-.039*abs(i);x=i*.208
            wedge('Mantle panel',(x,.349+.088*cos(i*3.14)-.024*i*i,-z/2),(.374,.175,.246,.16,z),(leaf if i%2 else teal) if k=='elf' else (red if i%2==0 else wine) if k!='queen' else teal,c.cape,.051,(-0,-i*3,0))
            box('Hem',(i*.261,.357+.088*cos(i*3.14)-.024*i*i,-z+.066),(.296,.192,.134),gold,.026,c.cape)
    elif k in ('builder','baker','gardener','florist','vendor','porter'):
        box('Apron',(0,-.511,.718),(1.132,.079,.877),leather if k!='baker' else cream,.035,q)
        for s in (-1,1):
            box('Brace',(s*.453,-.507,1.26),(.113,.065,.411),leather,.015,q,(0,s*16,0))
            stud('Apron rivet',(s*.438,-.565,1.073),.052,.035,bright,q,(90,0,0))
        box('Tools | pouch',(0,-.566,.529),(.78,.051,.318),oak,.018,q)
        for a in range(6):box('Stitch',(-.31+.122*a,-.593,.64),(.062,.016,.022),gold,.005,q)
        for j in range(3):
            box('Pocket tool',(-.22+j*.177,-.559,.822+.05*(j%2)),(.077,.075,.267),[iron,bright,coral][j],.022,q,(0,j*7,0))
    elif k in ('child','runner','girl','boy','youth','old','sailor'):
        scarf=red if k in ('child','girl','boy') else c.trim
        cyl('Wool scarf',(0,0,1.461),.799,.215,scarf,q,n=36,b=.076)
        orb('Knot',(-.438,-.603,1.341),.181,scarf,q)
        box('Scarf end',(-.383,-.571,1.077),(.289,.095,.548),scarf,.038,q,(0,-13,0))
        box('Woven stripe',(-.34,-.624,.871),(.285,.016,.06),pearl,.006,q,(0,-13,0))
        box('Lapel',(0,-.501,.736),(.067,.044,.906),ed,.014,q)
        for j in range(3):stud('Toggle',(.094,-.539,.442+.226*j),.047,.034,bright,q,(90,0,0),16)
        if k=='old':
            star('Frayed crest',(.394,-.532,1.013),.194,gold,q,8,.58,.027)
            box('Mend',(.51,-.529,.586),(.269,.039,.222),c.pants,.012,q,(0,17,0))
        else:
            box('Breast pocket',(.431,-.518,.79),(.367,.057,.322),c.pants,.021,q)
            star('Badge',(.421,-.558,.813),.115,bright,q,5)
    else:
        for i in range(4):
            box('Braid',(0,-.519,.487+.227*i),(1.02,.046,.048),ed,.016,q)
            for s in (-1,1):
                stud('Frog',(s*.46,-.555,.487+.227*i),.057,.035,gold,q,(90,0,0),16)
        line('Sash',(-.58,-.563,1.39),(.643,-.576,.306),.083,cream if k!='advisor' else red,q)
    cyl('Collar',(0,0,1.47),.542,.196,ed,q)
    if k in ('queen','lady','weaver','mother','florist','wizard'):
        wedge('Skirt',(0,0,-.515),(1.906,1.37,1.566,1.055,1.08),m,q,.078)
        wedge('Brocade hem',(0,0,-.941),(1.929,1.383,1.90,1.37,.132),ed,q,.032)

class Actor:
    def __init__(self,k,loc=(0,0,0),angle=0,scale=1,regal=True,hero=True):
        self.role=k
        chestnut=mat('Mahogany','502115',0,.34);cherry=mat('Cinnamon','9B3D17',0,.36)
        ginger=mat('Persimmon','CF571C',0,.36);pepper=mat('Pepper','AF9D8F',.01,.37)
        plum=mat('Mulberry','673364');sand=mat('Flax','DBB965')
        palette={
        'king':(navy,gold,ink,chestnut,mat('Claret','692717')),
        'prince':(azure,gold,navy,chestnut,leather),
        'old':(mat('Faded lapis','466079'),sand,slate,mat('Ash','C4BBAD'),cream),
        'child':(teal,sun,navy,cherry,ginger),
        'girl':(berry,pearl,plum,chestnut,leather),
        'runner':(coral,gold,navy,chestnut,leather),
        'boy':(azure,teal,ink,coal,chestnut),
        'youth':(sky,navy,slate,leather,oak),
        'builder':(mat('Ochre jacket','DB7420'),sand,slate,chestnut,leather),
        'queen':(cream,teal,teal,coal,mat('Sable','382429')),
        'advisor':(plum,bright,ink,pepper,cream),
        'guard':(azure,gold,ink,coal,coal),
        'watch':(red,pearl,navy,chestnut,leather),
        'sailor':(navy,pearl,leather,cherry,ginger),
        'musician':(wine,sand,ink,chestnut,leather),
        'vendor':(teal,sand,leather,coal,chestnut),
        'weaver':(plum,mint,berry,leather,oak),
        'lady':(berry,pearl,plum,ginger,cherry),
        'florist':(mint,cream,teal,cherry,ginger),
        'gardener':(leaf,pearl,leather,oak,leather),
        'merchant':(wine,gold,ink,cherry,ginger),
        'baker':(cream,coral,leather,leather,chestnut),
        'mother':(green,cream,teal,leather,chestnut),
        'porter':(azure,sand,navy,chestnut,leather),
        'elf':(mat('Evergreen','075943'),bright,leaf,sand,pearl),
        'wizard':(white,mat('Old gold','CE994C',.38),cream,cream,white)}
        self.coat,self.trim,self.pants,self.hair,self.hl=palette[k]
        self.skin=skin if k in ('king','old','builder','gardener','merchant','sailor','prince','watch','vendor') else sun
        child=k in ('child','runner','girl','boy')
        self.scale=scale*(.735 if child else 1.)
        self.pos=loc;self.angle=angle
        self.base=root(k.upper()+' | Actor',loc,None,(0,0,angle));self.base.scale=(self.scale,)*3
        self.torso=root('Spine',(0,0,1.139),self.base)
        self.head=root('Head | swivel',(0,0,2.386),self.torso)
        self.cape=None;self.hat=None;self.seal=None;self.parts=None
        self.legs={};self.arms={};self.fore={};self.hands={};self.brows={};self.eyes={}
        garment(self)
        for s in (-1,1):
            ll='L' if s<0 else 'R'
            leg=self.legs[s]=root(ll+' | Hip',(.392*s,0,1.06),self.base)
            box('Leg',(0,0,-.403),(.715,.842,.844),self.pants,.064,leg)
            box('Boot',(0,-.088,-.867),(.744,1.066,.383),ink if k not in ('child','old','builder') else leather,.065,leg)
            box('Boot welt',(0,-.103,-1.012),(.734,1.068,.094),coal,.028,leg)
            box('Gaiter',(0,0,-.606),(.743,.87,.157),self.trim if k in ('king','guard','watch','prince') else self.pants,.042,leg)
            cyl('Thigh joint',(0,0,-.236),.344,.725,self.pants,leg,(0,90,0))
            arm=self.arms[s]=root(ll+' | Shoulder',(s*.889,0,1.188),self.torso)
            orb('Socket',(s*.052,0,0),.352,self.coat,arm,(.892,1,1))
            cyl('Sleeve',(s*.076,0,-.275),.303,.586,self.coat,arm,n=28,b=.038)
            if k in ('king','guard','prince','watch','advisor'):
                cyl('Epaulette',(.083*s,0,.163),.38,.156,gold,arm,n=32,b=.052)
                for j in range(5):
                    a=R(18+36*j);cyl('Fringe',(.075*s+s*.308*sin(a),.321*cos(a),.022),.053,.234,bright,arm,n=12)
            elbow=self.fore[s]=root(ll+' | Elbow',(s*.076,0,-.556),arm)
            orb('Joint',(0,0,0),.302,self.coat,elbow,n=20)
            cyl('Cuff',(0,-.056,-.229),.3,.456,self.coat,elbow,(-14,0,0),28,.036)
            cyl('Piping',(0,-.096,-.38),.318,.106,self.trim,elbow,(-14,0,0),28,.022)
            cyl('Grip',(0,-.124,-.528),.15,.238,cream if k in ('guard','watch','queen') else self.skin,elbow,(-14,0,0))
            self.hands[s]=claw(elbow,s,cream if k in ('guard','watch','queen') else self.skin)
        p=self.head
        lathe('Face | polished barrel',(0,0,0),[(.609,-.871),(.764,-.808),(.849,-.752),(.906,-.675),(.926,-.574),(.926,.574),(.905,.682),(.867,.744),(.792,.803),(.659,.848)],self.skin,p,n=64)
        cyl('Anchor peg',(0,0,.907),.408,.26,self.skin,p)
        for s in (-1,1):
            a=s*21;u=R(a)
            e=root('Graphic | expression',(.926*sin(u),-.926*cos(u),.013),p,(0,0,a))
            q=self.eyes[s]=root('Blink',(0,-.003,0),e)
            cyl('Eye | print',(0,-.007,0),.112 if child else .1,.021,black,q,(90,0,0),32,b=.007).scale.y=1.295
            cyl('Pin light',(-.034,-.021,.049),.037,.012,white,q,(90,0,0),20,b=.003)
            if child:stud('Pin light',(.019,-.019,-.045),.015,.01,cream,q,(90,0,0))
            m=self.hair if k not in ('old','advisor','child') else leather if k=='child' else stone
            self.brows[s]=box('Brow',(.011*s,-.014,.232),(.296,.043,.068 if not child else .048),m,.021,e,(0,-s*11,0))
            if k in ('queen','lady','girl','mother','weaver','florist'):
                line('Lash',(.032*s,-.018,.093),(.158*s,-.003,.137),.015,black,e)
            if child or k in ('queen','builder','weaver','lady'):
                cheek=root('Blush',(.926*sin(1.66*u),-.926*cos(1.66*u),-.181),p,(0,0,a*1.66))
                cyl('Cheek tint',(0,0,0),.118,.015,mat('Apricot','FF932F',0,.45),cheek,(90,0,0)).scale.y=.62
                if child:
                    for x,z in [(-.064,.05),(.061,.029),(-.017,-.028)]:stud('Freckles',(x,-.014,z),.018,.01,leather,cheek,(90,0,0),12)
            if k in ('king','old','prince') and s==1:
                cyl('Beauty mark',(.164,-.005,-.146),.031,.016,leather,e,(90,0,0),20)
            if k=='old':
                for j in range(2):box('Weathered',(.156*s,.004,-.082-.07*j),(.123,.024,.021),oak,.008,e,(0,-14*s,0))
        self.mouths={}
        for mood in ('smile','disquiet','gasp','line'):
            z=-.456 if k in ('king','old','builder','merchant','watch','musician','advisor','wizard') else -.287
            r=root(mood,(0,-.93,z),p)
            if mood=='gasp':
                cyl('Mouth',(0,0,0),.092,.017,black,r,(90,0,0),24,b=.006).scale.y=1.23
            else:
                wide=.194 if mood!='line' else .151
                pts=[]
                for i in range(11):
                    x=-1+i*.2;z0=(x*x-.43)*(.103 if mood=='smile' else -.072 if mood=='disquiet' else 0)
                    pts.append((wide*x,z0))
                prism('Printed lip',(0,0,0),pts+[(x,z-.041) for x,z in reversed(pts)],.022,black,r,.005)
            self.mouths[mood]=r;r.scale=(1,)*3 if mood=='line' else (.0001,)*3
        hairdo(self);beard(self)
        if k=='king' and regal:self.hat,self.seal,self.parts=crown(p)
        if k=='advisor':
            star('Lion seal',(0,-.612,.83),.186,bright,self.torso,6)
        if k in ('elf','wizard'):mythic(self)
        self.pose()
    def pose(self,f=None,pos=None,yaw=None,torso=(0,0,0),head=(0,0,0),l=(-6,7,0),r=(-6,-7,0),el=(-9,-9),legs=(0,0),tilt=0,brow=0,blink=1,swing=7,grip=(0,0),lean=0):
        def act(o,rot,loc=None,size=None):
            if f is not None:at(o,f,loc,rot,size)
            else:
                if loc is not None:o.location=loc
                if rot is not None:o.rotation_euler=tuple(map(R,rot))
                if size is not None:o.scale=size
        act(self.base,(tilt,lean,self.angle if yaw is None else yaw),pos if pos is not None else self.pos)
        act(self.torso,torso)
        act(self.head,head)
        if self.cape:act(self.cape,(swing,0,0))
        for i,s in enumerate((-1,1)):
            act(self.arms[s],l if i==0 else r)
            act(self.fore[s],el[i] if isinstance(el[i],(tuple,list)) else (el[i],0,0))
            act(self.hands[s],(0,grip[i],0))
            act(self.legs[s],(legs[i],0,0))
            act(self.brows[s],(0,s*brow,0),(.011*s,-.014,.233+.07*max(0,brow/20)))
            act(self.eyes[s],None,size=(1,1,max(.054,blink)))
        return self
    def face(self,mood,f=None):
        for key0,q in self.mouths.items():
            scale=(1,)*3 if key0==mood else (.0001,)*3
            if f is None:q.scale=scale
            else:
                at(q,f-1,size=tuple(q.scale));at(q,f,size=scale)
        return self
    def blink(self,f,d=4):
        for e in self.eyes.values():
            for t,v in [(0,1),(d*.33,.055),(d*.58,.055),(d,1)]:at(e,f+t,size=(1,1,v))
        return self
    def wave(self,f0,f1,phase=0,amp=1,side=1):
        for f in range(f0,f1+4,4):
            a=(f-f0)*TAU/29+phase
            r=(-120+24*sin(a)*amp,-28+14*cos(a)*amp,4*cos(a))
            l=(-11+12*sin(a),12,0)
            self.pose(f,torso=(2*sin(a),4*cos(a),6*sin(a*.68)),head=(-3-6*cos(a),4*sin(a),7*cos(a*.7)),l=l if side==1 else (r[0],-r[1],0),r=r if side==1 else (l[0],-l[1],0),el=(-13,-16-13*cos(a)) if side==1 else (-20,-13),brow=5)
        return self
    def walk(self,f0,f1,to,rate=22,stride=27,head=(0,0,0),carry=None):
        count=max(4,round((f1-f0)/(rate/8)))
        for j in range(count+1):
            f=round(f0+(f1-f0)*j/count)
            u=j/count;t=(f-f0)*TAU/rate
            z=.067*(1-cos(2*t))*.5*self.scale
            x,y,h=lerp(self.pos,to,u)
            arm=stride*.83*sin(t)
            self.pose(f,pos=(x,y,h+z),torso=(-4,2*cos(t),6*sin(t)),head=(head[0]+2*cos(2*t),head[1],head[2]-5*sin(t)),legs=(stride*sin(t),-stride*sin(t)),l=(-4-arm,8,0) if carry is None else carry[0],r=(-4+arm,-8,0) if carry is None else carry[1],swing=12+7*cos(t*2))
        return self

def mythic(c):
    q=c.head
    if c.role=='elf':
        # Amber crescent circlet with budding oak leaves and tapered ears.
        fine=mat('Olive gold','B28432',.51,.248);jade=mat('Tourmaline','19D399',.39,.179,.55)
        for s in (-1,1):
            t=root('Elven point',(s*.879,-.131,-.009),q,(0,0,12*s))
            pts=[(s*x,z) for x,z in [(0,-.155),(.289,-.136),(.72,.586),(.113,.301),(0,.189)]]
            prism('Ear', (0,0,0),pts,.128,c.skin,t,.04,seg=4)
            prism('Inner ear',(0,-.067,0),[(s*.192,.011),(s*.496,.381),(s*.133,.194)],.031,mat('Saffron','F4A04D'),t,.009)
            for j in range(5):
                o=box('Braid',(s*(.864+.047*(j%2)),-.402,-.443-j*.218),(.237,.271,.365),pearl if j%2 else c.hair,.082,q,(0,22*s*(-1)**j,0),4)
            cyl('Clasp',(s*.884,-.398,-1.35),.144,.129,gold,q)
            star('Emerald drop',(s*.882,-.453,-1.502),.134,jade,q)
            for j in range(4):
                x=s*(.165+.217*j);z=.731+.139*j;y=-1.079+.094*j
                v=root('Crown | greenward',(x,y,z),q,(0,18*s,s*j*10))
                prism('Leaf blade',(0,0,.059),[(-.089,0),(-.154,.278),(.0,.526),(.142,.235),(.06,0)],.09,bright,v,.02)
                prism('Inlay',(0,-.056,.123),[(-.059,0),(-.083,.119),(.007,.369),(.089,.117),(.052,0)],.017,leaf,v,.005)
                stud('Dew',(0,-.066,.479),.053,.061,bright,v,(90,0,0))
            for j in range(3):
                line('Gold branch',(s*(.81+.13*j),-.66,1.207+.211*j),(s*(1.024+.194*j),-.661,1.361+.274*j),.035,gold,q)
                orb('Bud',(s*(1.024+.194*j),-.661,1.361+.274*j),.071,jade,q,n=14)
        band(q,'Laurel band',(0,0,0),1.109,.658,.847,gold,-85,85,.108)
        star('Leaf star',(0,-1.143,.793),.326,bright,q,4,.48,.061)
        lathe('Heart of the forest',(0,-1.219,.806),[(.17,-.061),(.187,.011),(.109,.083)],jade,q,6,(90,0,0),False)
        for j in range(3):
            box('Gilded hem',(0,-.535,.33+.076*j),(.572,.025,.018),bright,.006,c.torso)
        for s in (-1,1):
            for j in range(3):
                prism('Leaf pauldron',(s*(.817+j*.137),-.351,1.383-j*.091),[(s*x,z) for x,z in [(-.188,-.015),(-.07,.211),(.366,.272),(.111,-.041)]],.202,leaf if j%2 else gold,c.torso,.023)
    else:
        satin=mat('White silk','F7F0DD',.03,.316);cool=mat('Icy enamel','86D6E4',.16,.285)
        # A layered taper, gently swept, with an astronomical instrument.
        lathe('Felt brim',(0,0,.618),[(.973,-.105),(1.265,-.12),(1.353,-.069),(1.355,.031),(1.226,.115),(.983,.169)],satin,q,48)
        for j in range(5):
            r=1.036-.182*j
            z=.713+j*.334
            lathe('Ivory crown',(j*j*.0218,.057*j,z),[(r,.0),(r,.056),(r-.161,.359)],white if j%2 else satin,q,24,(0,j*4.8,0))
        cyl('Hat band',(0,0,.844),1.017,.137,gold,q,n=48)
        star('North star',(0,-1.044,.896),.27,bright,q,8,.46,.055)
        stud('Sapphire',(0,-1.081,.891),.091,.082,teal,q,(90,0,0))
        for j in range(3):
            star('Constellation',(-.3+.262*j,-.759+.116*j,1.213+j*.176),.068,bright,q,5,.5,.022)
        orb('Star tip',(.55,.29,2.699),.116,bright,q)
        for j in range(-3,4):
            x=.139*j;L=.917-.159*abs(j)
            wedge('Beard | taper',(x,-.968+.023*j*j,-.74-L/2),(.084,.092,.239,.253,L),cream if j%2 else white,q,.032,(4,-j*5,0))
        p=c.torso
        for s in (-1,1):
            for j in range(4):
                box('Embroidered runes',(s*.59,-.683,-.758+j*.216),(.12,.031,.111),gold if j%2 else cool,.011,p,(0,45,0))
        c.cape=root('Ivory cloak',(0,.418,1.463),p)
        for i in range(-3,4):
            wedge('Mantle',(i*.264,.273+.069*(i%2),-1.113),(.39,.25,.28,.21,2.255),satin if i%2 else white,c.cape,.06,(-1,-i*3,0))
def beacon(c,hand=1,power=1):
    # mounted to grip center. Key local angles separately when his arm lifts
    p=root('The tide lantern',(0,0,0),c.hands[hand])
    cyl('Ash staff',(0,0,.507),.075,4.372,cream,p,n=20)
    for z in (-1.613,-.493,.489,2.174,2.48,2.672):cyl('Ferrule',(0,0,z),.106,.144,gold,p,n=20)
    for s in (-1,1):
        for i in range(6):
            a=pi*i/6;b=pi*(i+1)/6
            line('Astrolabe',(s*.47*sin(a),0,3.065-.477*cos(a)),(s*.47*sin(b),0,3.065-.477*cos(b)),.051,bright,p)
        orb('Planet',(s*.43,0,3.062),.092,teal,p,n=16)
    prism('Star lamp',(0,0,3.065),[(0,-.372),(.152,0),(0,.372),(-.152,0)],.195,mat('Starlight','91FFFF',.22,.19,4.75*power),p,.031)
    return p

