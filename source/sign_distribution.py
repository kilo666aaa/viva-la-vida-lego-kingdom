"""Scattered sparks, arranged as offset clumps with independent directions in the wand's stage plane."""
import random,math
# Locations in the same physical space as the lettering. These are points of high
# interest, NOT radial emission sources. Most of the field is left free of sparks.
KEYS=[
    (-3.128,.846,.093),(-2.923,1.32,.058),(-1.284,.172,.089),
    (-.843,2.162,.057),(.319,1.886,.041),
    (-2.425,-1.628,.068),(-1.429,-.898,.052),(-3.649,-.64,.039),
    (.412,-1.522,.057),(1.593,.482,.056),(1.427,-.456,.111),
    (2.064,-.194,.067),(2.787,-1.803,.038),(3.303,-1.072,.074),
    (2.533,1.978,.045),(3.621,.611,.046)]
# mean, principal-axis std dev, tilt, count, wind, colour shift
CLOUDS=[
  (-3.002, .926,.616,.22, 64,23,.73,0),
  (-1.582,  .239,.489,.18,-16,13,.764,1),
  (-.643,  2.028,.973,.276,  8,11,.421,2),
  (-2.697,-1.512,.964,.351, 12,12,.48,0),
  (-3.49,-.467,.37,.553, 40, 4,.79,2),
  (-1.317,-.966,.28,.37, 67, 7,.69,1),
  ( .221,-1.566,.633,.295,-16, 5,.32,2),
  (1.847, -.282,.736,.368, 17,31, .811,0),
  (3.049,-1.218,.416,.677,-38,16, .61,1),
  (2.663, 1.881,.673,.268, 23, 4,.46,2),
  (3.515,  .638,.218,.552, 29, 3,.71,1)]
def layout(seed=631293):
    rnd=random.Random(seed)
    pts=[]
    for x,z,r in KEYS:
        near=min(range(len(CLOUDS)),key=lambda k:(CLOUDS[k][0]-x)**2+(CLOUDS[k][1]-z)**2)
        pts.append((x,z,r,'star',near))
    def sample(cn):
        knd=rnd.choices(['pin','streak','accent'],weights=[.788,.107,.105])[0]
        r={'pin':.0079+.0187*rnd.random()**1.33,'streak':rnd.uniform(.0078,.0136),'accent':rnd.uniform(.022,.048)}[knd]
        for trial in range(2500):
            if cn is None:
                x=rnd.uniform(-4.284,4.204);z=rnd.uniform(-2.329,2.581)
            else:
                cx,cz,bx,bz,angle,*_=CLOUDS[cn];a=math.radians(angle)
                dx=rnd.gauss(0,bx);dz=rnd.gauss(0,bz)
                x=cx+math.cos(a)*dx-math.sin(a)*dz
                z=cz+math.sin(a)*dx+math.cos(a)*dz
            if abs(x)>4.34 or not -2.486<z<2.736:continue
            if abs(x)<2.775 and abs(z-1.262)<.43+r:continue
            if math.hypot(x,z+.335)<1.146+r:continue
            if any(math.hypot(x-u,z-v)<.047+1.055*(r+rv) for u,v,rv,*_ in pts):continue
            pts.append((x,z,r,knd,cn));return
        raise ValueError(('dense cloud',cn))
    for n,line in enumerate(CLOUDS):
        for _ in range(line[5]):sample(n)
    while len(pts)<182:sample(None)
    assert len(pts)==182
    return pts
def sample_style(j,cn,big,rng):
    if cn is not None:
        v,h=CLOUDS[cn][-2:]
    else:v=rng.uniform(.3,1.22);h=rng.randrange(3)
    palettes=[
        ['FFE394','FFF5D0','FFE8A8','FFCE72','FFE4A2','C1F7FF'],
        ['CBF9FF','AEEFFF','78DAEA','FFEEBA','B9F4FC','FFDA87'],
        ['FFF6CC','FFF8D7','FFE2A2','B0F3FF','84DAED','FFF5D9']]
    col=([ 'FFE29B','FFF7D6','AFF0FF','FFECA2','FFFADE',
        'FFE39A','9CEBFB','FFE8A7','BFF6FF','FFF5BE','FFF2B9',
        'FFE8AB','FFE394','A7F2FF','FFEFBD','FFF9C8'][j] if big else rng.choice(palettes[h]))
    return col,v
