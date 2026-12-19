"""The king's gold. Animated object-space details are gathered through a common spherical wave in world space."""
from acting import *
def shell_material(center,frames,width,glow=1.0,wrath=False,release=False):
    # Inputs include an arbitrary material, so the whole world can shift without repainting it.
    key0='Auriferous | '+str(len(bpy.data.node_groups))
    ng=bpy.data.node_groups.new(key0,'ShaderNodeTree')
    ng.interface.new_socket(name='Original',in_out='INPUT',socket_type='NodeSocketShader')
    ng.interface.new_socket(name='Changed',in_out='OUTPUT',socket_type='NodeSocketShader')
    N=ng.nodes;L=ng.links
    def node(k,x=0,y=0):
        m=N.new(k);m.location=(x,y);return m
    def feed(s,nd,j):
        if isinstance(s,(int,float,tuple,list)):nd.inputs[j].default_value=s
        else:L.new(s,nd.inputs[j])
    def op(k,a,b,x,y):
        n=node('ShaderNodeMath',x,y);n.operation=k;feed(a,n,0);feed(b,n,1);return n.outputs[0]
    def rng(a,start,end,x,y):
        n=node('ShaderNodeMapRange',x,y);n.clamp=True;n.inputs[1].default_value=start;n.inputs[2].default_value=end
        feed(a,n,0);return n.outputs[0]
    pos=node('ShaderNodeNewGeometry',-1480,447).outputs['Position']
    d=node('ShaderNodeVectorMath',-1157,650);d.operation='DISTANCE'
    feed(pos,d,0);feed(center,d,1)
    r=node('ShaderNodeValue',-840,941);r.label='Radius in scene units'
    if isinstance(frames,(float,int)):r.outputs[0].default_value=frames
    else:
        for f,radius in frames:key(r.outputs[0],'default_value',radius,f)
    var=node('ShaderNodeTexNoise',-1171,38);var.inputs['Scale'].default_value=1.331/max(.33,width)
    var.inputs['Detail'].default_value=3.273;var.inputs['Roughness'].default_value=.57
    feed(pos,var,'Vector')
    rough=op('MULTIPLY',op('SUBTRACT',var.outputs[0],.5,-963,290),width*1.947,-744,233)
    dist=op('ADD',op('SUBTRACT',r.outputs[0],d.outputs['Value'],-581,561),rough,-331,668)
    mask=rng(dist,-width*.379,width*.114,-77,763)
    hot=rng(dist,-width*.392,width*.382,-184,479)
    tail=rng(dist,width*.238,width*1.579,-221,208)
    line=op('MULTIPLY',op('SUBTRACT',hot,tail,115,487),glow*3.078,319,434)
    g=node('ShaderNodeBsdfPrincipled',551,233)
    goldshade=node('ShaderNodeValToRGB',52,-71)
    pal=goldshade.color_ramp;pal.elements[0].position=.264;pal.elements[1].position=.788
    pal.elements[0].color=srgb('8B3612' if wrath else 'B4590C');pal.elements[1].color=srgb('FFB223' if wrath else 'FFDE81')
    pal.elements.new(.514).color=srgb('E97A13' if wrath else 'F2A721')
    feed(var.outputs[0],goldshade,0);feed(goldshade.outputs[0],g,'Base Color')
    g.inputs['Metallic'].default_value=.761;g.inputs['Roughness'].default_value=.27 if wrath else .225
    g.inputs['Emission Color'].default_value=srgb('FF7839' if wrath else 'FFE494')
    feed(line,g,'Emission Strength')
    ngin=node('NodeGroupInput',487,768);mixshader=node('ShaderNodeMixShader',887,652)
    if release:mask=op('SUBTRACT',1.,mask,271,782)
    feed(mask,mixshader,0);feed(ngin.outputs[0],mixshader,1);feed(g.outputs[0],mixshader,2)
    feed(mixshader.outputs[0],node('NodeGroupOutput',1147,652),0)
    return ng
def aurify(objs,center,frames,width=.521,glow=1,wrath=False,include=None,exclude=(),release=False):
    g=shell_material(center,frames,width,glow,wrath,release)
    maps={}
    for ob in objs:
        if ob.type!='MESH' or not ob.material_slots:continue
        if include and not include(ob):continue
        for slot in ob.material_slots:
            old=slot.material
            if not old or not old.use_nodes or (exclude and old.name.startswith(tuple(exclude))):continue
            if old.name not in maps:
                m=old.copy();m.name='Midas • '+old.name;nt=m.node_tree
                o=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None)
                if o is None or not o.inputs[0].links:continue
                base=o.inputs[0].links[0].from_socket
                nd=nt.nodes.new('ShaderNodeGroup');nd.node_tree=g;nd.location=(329,318)
                o.location=(615,324);nt.links.new(base,nd.inputs[0]);nt.links.new(nd.outputs[0],o.inputs[0])
                maps[old.name]=m
            slot.link='OBJECT';slot.material=maps[old.name]
    return g
def trail(start,end,motion,count=71,seed=99,span=.28,life=17,flame=False,large=False):
    g=random.Random(seed)
    co=[mat('Heart of sun','FFFFB5',.03,.319,4.117),mat('Sparks | gold','FF982A',.036,.216,2.441),bright]
    if flame:co=[mat('Fired amber','FF5119',.01,.34,1.676),mat('Hot gold','FF9321',.07,.329,2.68),co[0]]
    for i in range(count):
        f0=g.randint(start,end);p=V(motion(f0))
        phase=g.random()*TAU;r=g.uniform(.023,.071)*span*(2 if large else 1)
        u=V((g.uniform(-span,span),g.uniform(-span,span),g.uniform(.317,1.783)*span))
        h=g.randrange(int(life*.63),int(life*1.547)+1)
        m=g.choice(co)
        if i%5:ob=box('Golden fleck',(0,0,0),(r*1.224,r*1.058,1.61*r),m,.219*r,seg=2)
        else:ob=star('Spangle',(0,0,0),r*1.98,m,None,4,.362,r*.394)
        ob.visible_shadow=False;ob.visible_diffuse=False
        for j in range(6):
            t=j/5
            at(ob,f0+t*h,p+u*t+V((sin(phase+t*2)*span*.215,cos(phase+t*4)*span*.187,-.826*span*t*t)),(111*t+19*i,52*i+142*t,116*t),min(1,t*5.01,(1.-t)*2.419))
def flowring(center,first,last,radius,n=108,span=.229,seed=369,h=.02):
    rng=random.Random(seed)
    for j in range(n):
        a=TAU*j/n+rng.uniform(-.079,.079)
        r=rng.uniform(.461,radius)
        t=first+(last-first)*r/radius
        x,y,z=center[0]+r*sin(a),center[1]+r*cos(a),center[2]
        u=rng.uniform(.039,.18)*span
        m=mat('Gleam','FFDD6F',.437,.192,1.74) if j%3 else bright
        o=cyl('Gold in the cracks',(x,y,z),u,h,m,n=8)
        for v,w in [(0,.0),(.196,1),(.763,.731),(1,.0)]:
            at(o,t+v*13,(x+sin(a)*span*v,y+cos(a)*span*v,z+span*(v*2+1.1*sin(pi*v))),(t*3,112*v,t*11),w)

