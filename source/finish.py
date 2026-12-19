"""Polymer finish for macro shots. Everything is evaluated in object space, so it travels with the toy."""
import bpy
from math import sin,pi
def lived_in():
    changed=0
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get('Vesper finish'):continue
        nt=m.node_tree;n=nt.nodes;l=nt.links
        bs=n.get('Principled BSDF')
        if not bs or bs.inputs['Normal'].is_linked or bs.inputs['Roughness'].is_linked:continue
        r=bs.inputs['Roughness'].default_value;metal=bs.inputs['Metallic'].default_value
        if bs.inputs['Emission Strength'].default_value>.1 or r>.532:continue
        if m.name.startswith(('Forest','Pine','Canopy','Grass','Ice ','Laurel','Water','Wake','Mountain','Rock ','Daystar','Fire','Nacre','Moss')):continue
        m['Vesper finish']=1;changed+=1
        tex=n.new('ShaderNodeTexCoord');tex.location=(-1240,-120)
        pos=tex.outputs['Object']
        # Fingerprint-scale changes in gloss are deliberately fainter than mould seams.
        noise=n.new('ShaderNodeTexNoise');noise.location=(-977,-122)
        noise.inputs['Scale'].default_value=4.173
        noise.inputs['Detail'].default_value=2.151
        noise.inputs['Roughness'].default_value=.554
        l.new(pos,noise.inputs['Vector'])
        v=n.new('ShaderNodeMapRange');v.location=(-394,-36)
        v.inputs['From Min'].default_value=.184
        v.inputs['From Max'].default_value=.851
        v.inputs['To Min'].default_value=r*.88
        v.inputs['To Max'].default_value=r*1.147
        l.new(noise.outputs[0],v.inputs[0]);l.new(v.outputs[0],bs.inputs['Roughness'])
        scale=n.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.location=(-1006,-555)
        scale.inputs[1].default_value=(.972,3.241,12.817)
        l.new(pos,scale.inputs[0])
        n0=n.new('ShaderNodeTexNoise');n0.location=(-763,-534)
        n0.inputs['Scale'].default_value=3.7 if metal>.31 else 5.1
        n0.inputs['Detail'].default_value=2.28;n0.inputs['Roughness'].default_value=.471
        l.new(scale.outputs[0],n0.inputs[0])
        scratch=n.new('ShaderNodeMapRange');scratch.location=(-548,-576)
        scratch.inputs['From Min'].default_value=.61
        scratch.inputs['From Max'].default_value=.776
        l.new(n0.outputs[0],scratch.inputs[0])
        bump=n.new('ShaderNodeBump');bump.location=(-247,-444)
        bump.inputs['Distance'].default_value=.00221 if metal>.33 else .00181
        bump.inputs['Strength'].default_value=.246 if metal>.33 else .131
        l.new(scratch.outputs[0],bump.inputs['Height'])
        l.new(bump.outputs[0],bs.inputs['Normal'])
    print('@@ Polymer finishes',changed,flush=True)

