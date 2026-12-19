"""Physical sun directions and depth-dependent air, modulated in scene-linear colour."""
from studio import *
def vista(mode='day',start=22,end=293,haze=.718,sun=(-.48,.893,.717),power=5.5,softness=3.6,sunwheel=0.):
    stormy=mode in ('storm','night')
    warm=mode in ('dawn','gold','sunset')
    for o in sc.objects:
        if o.type!='LIGHT':continue
        if o.name.startswith(('Honey','Cloud','Portrait')):o.data.energy=0
    group('00 | Skylight')
    suncol=('FFDA9D' if warm else 'FFE4B6') if not stormy else 'C2CBFF'
    sunlight('Late afternoon',sun,power,suncol,softness)
    sunlight('Aureole',(-sun[0],-.52,.88),.402 if not stormy else .203,'A4D6FF',24)
    w=sc.world;nt=w.node_tree;nodes=nt.nodes;links=nt.links;nodes.clear()
    out=nodes.new('ShaderNodeOutputWorld')
    def new(k):return nodes.new(k)
    def tie(a,n,j):links.new(a,n.inputs[j])
    def calc(op,a,b):
        n=new('ShaderNodeMath');n.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(float,int)):n.inputs[i].default_value=float(v)
            else:tie(v,n,i)
        return n.outputs[0]
    def vmath(op,v,b):
        n=new('ShaderNodeVectorMath');n.operation=op;tie(v,n,0)
        if op=='SCALE':
            if isinstance(b,(float,int)):n.inputs['Scale'].default_value=b
            else:tie(b,n,'Scale')
        elif isinstance(b,(tuple,list)):n.inputs[1].default_value=b
        else:tie(b,n,1)
        return n.outputs['Value'] if op=='DOT_PRODUCT' else n.outputs[0]
    def spectrum(v,entries):
        nd=new('ShaderNodeValToRGB');tie(v,nd,0)
        cr=nd.color_ramp;cr.interpolation='EASE'
        for i,(pos,col) in enumerate(entries):
            e=cr.elements[i] if i<2 else cr.elements.new(pos);e.position=pos;e.color=srgb(col)
        return nd.outputs[0]
    def blend(a,b,w):
        n=new('ShaderNodeMixRGB')
        for i,v in enumerate((w,a,b)):
            if isinstance(v,str):n.inputs[i].default_value=srgb(v)
            elif isinstance(v,(float,int)):n.inputs[i].default_value=v
            else:tie(v,n,i)
        return n.outputs[0]
    view=vmath('SCALE',new('ShaderNodeTexCoord').outputs['Normal'],-1.)
    alt=vmath('DOT_PRODUCT',view,(0,0,1));alt0=calc('MAXIMUM',alt,.022)
    hu=('FDE3B2','DA9684','536FAE','133079') if warm else ('8199BC','435682','1E315B','0A1138') if stormy else ('DBF0FA','79BFF5','418CD1','164B8B')
    if sunwheel:hu=('FFE3A5','FC9E6D','455C9F','143C79')
    blue=spectrum(alt,[(.0,hu[0]),(.33,hu[2]),(.181,hu[1]),(.914,hu[3])])
    npt=vmath('SCALE',view,calc('DIVIDE',1.07,calc('ADD',alt0,.014)))
    noise=new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=.914 if not stormy else .749
    noise.inputs['Detail'].default_value=6.5;noise.inputs['Distortion'].default_value=.163;noise.inputs['Roughness'].default_value=.585
    tie(npt,noise,0)
    cover=calc('MULTIPLY',calc('SUBTRACT',noise.outputs[0],.507 if not stormy else .373),8.7)
    cover=calc('MULTIPLY',cover,calc('MINIMUM',calc('MULTIPLY',alt0,10),1.))
    puff=spectrum(noise.outputs[0],[(.38,'616B94' if stormy else 'EBBC97' if warm else '97B0D7'),(.646,'272944' if stormy else 'FFEDC4' if warm else 'FFFBF2')])
    cloud=blend(blue,puff,cover)
    align=vmath('DOT_PRODUCT',view,tuple(V(sun).normalized()))
    halo=calc('POWER',calc('MAXIMUM',align,0),16)
    rim=calc('POWER',calc('MAXIMUM',align,0),135)
    skycol=vmath('ADD',cloud,vmath('SCALE',spectrum(align,[(0,'FFD29C'),(1,'FFF1C3')]),calc('ADD',calc('MULTIPLY',halo,.281 if not stormy else .045),calc('MULTIPLY',rim,2.129 if not stormy else .083))))
    if sunwheel:
        # The rim is camera-visible in the world and in the bay's reflections. Direct lighting is provided above.
        sunspot=calc('POWER',calc('MAXIMUM',align,0.),1486.)
        body=calc('MINIMUM',calc('MAXIMUM',calc('MULTIPLY',calc('SUBTRACT',align,cos(sunwheel)),55342.),0.),1.)
        disc=calc('ADD',calc('MULTIPLY',sunspot,1.487),calc('MULTIPLY',body,11.451))
        skycol=vmath('ADD',skycol,vmath('SCALE',spectrum(align,[(0,'F98846'),(1,'FFDB92')]),disc))
    lighting=blend('94BBEA' if not stormy else '7788DA',skycol,.23)
    shader=new('ShaderNodeBackground')
    path=new('ShaderNodeLightPath')
    visibility=calc('MAXIMUM',path.outputs['Is Camera Ray'],path.outputs['Is Glossy Ray'])
    ambient=.70 if not stormy else .414
    vis=1.584 if not stormy else .603
    res=blend(vmath('SCALE',lighting,ambient),vmath('SCALE',skycol,vis),visibility)
    tie(res,shader,0);shader.inputs[1].default_value=1;tie(shader.outputs[0],out,0)
    # Clear air near the lens, fading to blue at the mountain passes.
    if haze:
        sc.view_layers[0].use_pass_z=True
        t=bpy.data.node_groups.new('Vesper | aerial perspective','CompositorNodeTree')
        sc.compositing_node_group=t
        sc.render.compositor_device='GPU'
        t.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
        n=t.nodes;l=t.links
        a=n.new('CompositorNodeRLayers');a.location=(-720,170)
        rng=n.new('ShaderNodeMapRange');rng.location=(-492,-33);rng.clamp=True
        for j,v in enumerate((start,end,.0,haze),1):rng.inputs[j].default_value=v
        l.new(a.outputs['Depth'],rng.inputs[0])
        skyfilter=n.new('ShaderNodeMath');skyfilter.operation='LESS_THAN';skyfilter.inputs[1].default_value=5000;skyfilter.location=(-443,-421);l.new(a.outputs['Depth'],skyfilter.inputs[0])
        prod=n.new('ShaderNodeMath');prod.operation='MULTIPLY';prod.location=(-164,-93);l.new(skyfilter.outputs[0],prod.inputs[1]);l.new(rng.outputs[0],prod.inputs[0])
        b=n.new('ShaderNodeMix');b.data_type='RGBA';b.location=(55,110)
        l.new(a.outputs['Image'],b.inputs[6]);l.new(prod.outputs[0],b.inputs[0])
        b.inputs[7].default_value=srgb('D5BAAF' if warm else '536490' if stormy else 'ABCEE7')
        go=n.new('NodeGroupOutput');go.location=(343,109);l.new(b.outputs[2],go.inputs[0])
def distant_clip():
    for data in bpy.data.cameras:data.clip_end=2950

