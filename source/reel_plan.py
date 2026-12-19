"""The making-of uses exactly the last 1,117 frames of the music. Picture edits retain absolute frame numbers."""
# name, inclusive frame range, picture master (0 is the fly type variant), normalized wipe keys.
# Each key sets the two sides of a moving strip of unpainted geometry.
REEL=[
 ('03_court',339,422,1,[(339,-.12,-.11),(345,-.12,-.11),(358,-.12,.52),(366,-.12,1.12),(373,-.12,1.12),(387,.27,1.12),(400,.78,1.12),(410,1.11,1.12),(422,1.11,1.12)]),
 ('03_flight',460,626,1,[(460,-.12,-.11),(470,-.12,-.11),(490,-.12,.349),(506,-.12,.482),(535,-.12,.499),(551,-.12,.519),(567,-.12,.42),(586,-.12,-.11),(626,-.12,-.11)]),
 ('10_guild',2593,2675,1,[(2593,-.12,1.12),(2601,-.12,1.12),(2609,.159,1.12),(2620,.677,1.12),(2636,1.11,1.12),(2675,1.11,1.12)]),
 ('11_gale',2676,2759,1,[(2676,1.11,1.12),(2680,1.11,1.12),(2693,.56,1.12),(2709,-.12,1.12),(2717,-.12,1.12),(2730,-.12,.751),(2746,-.12,-.11),(2759,-.12,-.11)]),
 ('17_bridge',4731,4813,1,[(4731,-.12,1.12),(4741,-.12,1.12),(4758,.279,1.12),(4774,.64,1.12),(4791,1.11,1.12),(4813,1.11,1.12)]),
 ('18_heal',5180,5346,0,[(5180,-.12,-.11),(5251,-.12,-.11),(5266,-.12,.451),(5286,-.12,.527),(5296,-.12,.56),(5322,-.12,-.11),(5346,-.12,-.11)]),
 ('19_return',5347,5795,0,[(5347,1.11,1.12),(5415,1.11,1.12),(5446,.619,1.12),(5471,.423,1.12),(5498,.302,1.12),(5522,-.12,1.12),(5536,-.12,1.12),(5569,-.12,.568),(5588,-.12,.449),(5610,-.12,.39),(5649,-.12,-.11),(5795,-.12,-.11)])]
SOUND_IN=4679
TOTAL=sum(b-a+1 for name,a,b,v,k in REEL)
assert TOTAL==5795-SOUND_IN+1==1117
def boundaries(keys,f):
    # Shape-preserving cubic Hermite. A change of direction reaches a true, gentle stop.
    def channel(col):
        if f<=keys[0][0]:return keys[0][col]
        if f>=keys[-1][0]:return keys[-1][col]
        def grad(i):
            if not 0<i<len(keys)-1:return 0.
            h=(keys[i][col]-keys[i-1][col])/(keys[i][0]-keys[i-1][0])
            k=(keys[i+1][col]-keys[i][col])/(keys[i+1][0]-keys[i][0])
            return 0. if h*k<=0 else 2*h*k/(h+k)
        for i,(r,q) in enumerate(zip(keys,keys[1:])):
            if r[0]<=f<=q[0]:
                d=q[0]-r[0];t=(f-r[0])/d;u=1-t
                return (1+2*t)*u*u*r[col]+t*u*u*d*grad(i)+t*t*(3-2*t)*q[col]-t*t*u*d*grad(i+1)
    return channel(1),channel(2)
def visible(keys,f):
    x,y=boundaries(keys,f)
    return y>-.075 and x<1.075
def ranges():
    for name,a,b,v,keys in REEL:
        active=[f for f in range(a,b+1) if visible(keys,f)]
        if name=='18_heal':name='+'+name
        yield name,min(active),max(active)
if __name__=='__main__':print(TOTAL,list(ranges()),sum(b-a+1 for n,a,b in ranges()))

