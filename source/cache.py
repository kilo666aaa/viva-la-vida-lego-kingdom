"""Render-only consolidation. The artist's .blend is saved before calling this."""
from collections import defaultdict
import bpy,time
from mathutils import Matrix
def batch(sc):
    bpy.context.view_layer.update()
    t=time.time();ls=defaultdict(list)
    obs=list(sc.objects);anchors=set()
    for ob in obs:
        if ob.animation_data or ob.type not in ('EMPTY','MESH') or ob.constraints:
            p=ob
            while p is not None:anchors.add(p);p=p.parent
    for ob in obs:
        if ob.type!='MESH' or ob in anchors or ob.hide_render:continue
        p=ob.parent
        while p and not p.animation_data and not p.constraints:p=p.parent
        ls[(p,ob.visible_shadow,ob.visible_diffuse,ob.visible_glossy)].append(ob)
    for (p,shadow,diff,gloss),members in ls.items():
        if len(members)<4:continue
        root=bpy.data.objects.new('Bake',bpy.data.meshes.new('Merge'))
        sc.collection.objects.link(root);root.parent=p
        root.visible_shadow=shadow;root.visible_diffuse=diff;root.visible_glossy=gloss
        if p is not None:root.matrix_world=p.matrix_world
        with bpy.context.temp_override(active_object=root,object=root,selected_objects=members+[root],selected_editable_objects=members+[root]):
            bpy.ops.object.join()
    print('@@ Batched',len(sc.objects),'from',len(obs),round(time.time()-t,2),flush=True)

