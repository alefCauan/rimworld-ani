import sys; from chars import *
import time
who=sys.argv[-1]
def setup(w,h,samples=40):
    s=C.scene; s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=4; s.cycles.transparent_max_bounces=24; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03; s.cycles.caustics_reflective=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='OPEN_EXR'; s.view_settings.view_transform='Raw' if 'Raw' in [i.identifier for i in s.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'
    s.world=D.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.05,.05,.09,1); b.inputs[1].default_value=.6
def render(p): C.scene.render.filepath=p; t=time.time(); bpy.ops.render.render(write_still=True); print('render',p,round(time.time()-t,1)); _npy(p)
def _npy(p):
    import numpy as np
    i=D.images.load(p); w,h=i.size; a=np.empty(w*h*4,np.float32); i.colorspace_settings.name='Non-Color' if 'Non-Color' in [e.identifier for e in i.colorspace_settings.bl_rna.properties['name'].enum_items] else i.colorspace_settings.name
    i.pixels.foreach_get(a); np.save(p.replace('.exr','.npy'),a.reshape(h,w,4)[::-1,:,:3]); D.images.remove(i)
if __name__=='__main__':
    reset(); setup(960,540,16)
    a=empty('a',(-1.35,0,0),(0,0,.35)); b=empty('b',(1.35,0,0),(0,0,-.35)); varan(a); stellarch(b,arm=0,hands=[((-.85,-.55,1.25),(0,0,0)),((.66,-.25,.8),(0,0,0))])
    light('AREA',(-4,-5,5),(1,.75,.7),420,3,(0,0,1)); light('AREA',(4,-5,5),(.75,.85,1),420,3,(0,0,1)); light('AREA',(0,5,4),(1,1,1),300,3,(0,0,1))
    camera((0,-7.2,1.7),(0,0,1.15),42); render('/tmp/ficha.exr')
