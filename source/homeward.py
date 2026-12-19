"""A single dolly-and-crane move, from a seven-millimetre iris to the mountain passes."""
from aurora import *
from contextlib import contextmanager
import sys
import shipwright
from realm import region
from campanile import grand_staircase
FIRST=5347
LAST=5795
@contextmanager
def unified():
    # A common timebase for both halves. Flags, water, moving ships and secondary actions cannot reset on the edit.
    times=(sc.frame_start,sc.frame_end)
    targets=[x for x in list(sys.modules.values()) if getattr(x,'__dict__',{}).get('sc') is sc and 'duration' in x.__dict__]
    prev=[x.duration for x in targets]
    try:
        sc.frame_start=FIRST;sc.frame_end=LAST
        for mod in targets:mod.duration=LAST-FIRST+1
        yield
    finally:
        sc.frame_start,sc.frame_end=times
        for mod,d in zip(targets,prev):mod.duration=d
def morning():
    vista('gold',271,1214,.581,(.313,1.097,.184),4.72,3.311,sunwheel=.0181)
    # Native, temporally sampled mist keeps small rigging and the background clean during focus pulls.
    scene_air=sc.compositing_node_group;layers=sc.view_layers[0];layers.use_pass_mist=True
    world=sc.world.mist_settings;world.start=255;world.depth=975;world.falloff='LINEAR'
    nt=scene_air.nodes;links=scene_air.links
    inp=next(n for n in nt if n.bl_idname=='CompositorNodeRLayers')
    mix0=next(n for n in nt if n.bl_idname=='ShaderNodeMix')
    def fade(a,b,v,w):
        m=nt.new('ShaderNodeMapRange');m.clamp=True
        for i,val in enumerate((a,b,v,w),1):m.inputs[i].default_value=val
        links.new(inp.outputs['Mist'],m.inputs[0]);return m
    fa=fade(0.,1.,0.,.535);fa.location=(-474,240)
    fb=fade(.905,1.,1.,.0);fb.location=(-472,17)
    product=nt.new('ShaderNodeMath');product.operation='MULTIPLY';product.location=(-157,145)
    links.new(fa.outputs[0],product.inputs[0]);links.new(fb.outputs[0],product.inputs[1])
    links.new(product.outputs[0],mix0.inputs[0]);mix0.inputs[7].default_value=srgb('B4B6C2')
    sunlight('Slanting sunlight',(-.912,-.554,.883),4.086,'FFE0B1',6.761)
    sunlight('The clear horizon',(.773,-.537,.386),.483,'CBE5FF',11.391)

def crane(q):
    group('90 | Last movement • one shot')
    keys=[
        (5347,(.934,-5.261,5.495),(.793,-4.064,5.318),33.8,0,(.95,-4.08,5.363),1.18),
        (5350,(1.068,-5.396,5.494),(1.039,-4.034,5.301),34.153,-.35,(1.336,-4.219,5.346),1.154),
        (5355,(1.479,-5.779,5.449),(1.751,-4.223,5.276),35.847,-.571,(1.971,-4.295,5.327),1.244),
        (5362,(2.331,-6.275,5.33),(2.912,-4.131,5.346),38.437,-.962,(2.936,-4.247,5.396),1.287),
        (5369,(3.031,-6.443,5.284),(3.926,-3.798,5.401),42.358,-.222,(3.754,-3.913,5.472),1.329),
        (5378,(3.639,-6.141,5.29),(4.443,-3.371,5.271),46.27,.603,(4.227,-3.591,5.361),1.327),
        (5386,(3.937,-5.962,5.366),(4.591,-3.272,5.16),48.377,.792,(4.422,-3.432,5.18),1.485),
        (5398,(4.245,-5.668,5.386),(4.603,-3.314,5.119),50.839,.421,(4.524,-3.373,5.167),1.447),
        (5412,(4.553,-5.648,5.318),(4.617,-3.328,5.117),51.073,-.341,(4.593,-3.367,5.178),1.401),
        (5423,(4.897,-5.953,5.253),(4.409,-3.337,5.161),48.483,-.628,(4.726,-3.324,5.213),1.439),
        (5436,(5.141,-6.794,5.223),(3.919,-3.269,5.133),44.583,-.111,(3.012,-3.234,5.424),1.642),
        (5450,(5.54,-7.646,5.187),(3.787,-3.294,5.124),42.324,.52,(3.357,-3.279,5.264),1.756),
        (5462,(6.081,-8.846,5.199),(3.791,-3.221,5.004),40.521,.866,(3.314,-3.223,5.341),1.913),
        (5478,(7.854,-12.729,5.466),(3.661,-3.144,4.898),38.878,.936,(3.923,-3.463,4.873),2.117),
        (5498,(10.821,-20.598,5.374),(3.337,-2.591,5.647),36.977,.41,(3.639,-3.697,4.896),2.638),
        (5518,(13.992,-32.422,6.244),(1.736,-.246,7.75),34.131,-.452,(2.143,-3.731,6.916),2.92),
        (5538,(16.633,-45.326,9.812),(.761,-.227,11.915),32.471,-.731,(.54,-3.118,9.473),3.527),
        (5556,(16.014,-59.324,15.675),(-.581,-.487,13.318),30.181,-.438,(-.173,-1.714,14.443),3.889)]
    rows=[]
    for f,eye,look,mm,roll,foc,stop in keys:
        sc.frame_set(f)
        w=q.matrix_world
        A=lambda p:tuple(w@V(p))
        rows.append((f,A(eye),A(look),mm,roll,A(foc),stop))
    rows.extend([
        (5585,(-64.31,-266.92,33.85),(-90.721,-132.63,23.771),29.728,.173,(-95,-149,16),4.059),
        (5611,(-77.54,-304.11,51.47),(-74,-113,29),29.247,.526,(-77,-126,17),4.249),
        (5643,(-72.218,-343.203,69.852),(-43,-73,34.861),29.058,.613,(-58,-83,23),4.646),
        (5675,(-48.312,-379.211,86.771),(-20,-31,42.038),29.092,.147,(-24,-31,26),5.177),
        (5707,(-15.187,-412.143,100.79),(-5.713,3.217,51.768),29.143,-.341,(-8,5,31),5.647),
        (5742,(6.165,-431.776,110.763),(-.67,43.712,63.371),29.069,-.179,(0,33,32),5.847),
        (5796,(29.776,-442.013,116.842),(3.341,63.342,68.718),29.112,.074,(0,52,43),5.914)])
    driftcam('19 • The kingdom goes on',rows)
    sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.126
    distant_clip()
def skyjourney():
    from daylight import ships_of_the_sky
    ships_of_the_sky()
def crossing():
    reduced='hulltest' in read_args()
    with unified():
        morning()
        ships=[]
        if reduced:
            box('Sea',(0,0,-.98),(2309,2309,1.94),shipwright.sea0,.013)
            ships.append(shipwright.coursing_ship((-99,-154,.035),14,1.366,0,717,6.72*2.393,True,True))
        else:
            region(captain=ships.append)
            grand_staircase()
            skyjourney()
        q=ships[0]
        furnish(q)
        crane(q)
    sc.frame_set(sc.frame_start)

