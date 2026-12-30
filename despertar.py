"""Cena 1-2: deathrest e despertar. Sombra dura, rosto no breu."""
import sys; from chars import *; from ficha import _npy; import corpo, time, os
import numpy as np
def setup(w,h,samp):
    s=C.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=samp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=2; c.diffuse_bounces=1; c.glossy_bounces=1; c.transparent_max_bounces=14; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.view_settings.view_transform='Raw'; s.render.fps=24
    s.world=D.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(0,0,0,1); b.inputs[1].default_value=0
def lerp(a,b,t): return a+(b-a)*t
def ss(a,b,t): t=max(0,min(1,(t-a)/(b-a))); return t*t*(3-2*t)
def hexa(s):
    P=[(-.50,2.62),(.50,2.62),(.98,1.72),(.56,-.42),(-.56,-.42),(-.98,1.72)]; c=1.1; return [(x*s,(y-c)*(1+(s-1)*.7)+c) for x,y in P]
def caixao(quebrado=False):
    met=mat('c_metal',(.20,.19,.22),.4,.8); esc=mat('c_escuro',(.025,.022,.03),.5,.5); vel=mat('c_forro',(.16,.006,.014),.95); ouro=mat('v_metal',(.45,.27,.10),.4,.7)
    G=empty('caixao')
    def anel(s0,s1,z0,z1,m,line=.05):
        A=hexa(s0);B=hexa(s1);v=[(x,y,z1) for x,y in A]+[(x,y,z1) for x,y in B]+[(x,y,z0) for x,y in A]+[(x,y,z0) for x,y in B];f=[]
        for i in range(6): j=(i+1)%6; f+=[(i,j,6+j,6+i),(12+i,18+i,18+j,12+j),(i,12+i,12+j,j),(6+i,6+j,18+j,18+i)]
        me=mesh(v,f); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return add('anel',me,m,G,line=line,smooth=False,bevel=.02)
    anel(1.0,1.20,0,.62,met); anel(1.20,1.30,0,.34,esc); add('forro',mesh([(x,y,.12) for x,y in hexa(1.02)],[tuple(range(6))]),vel,G,line=0)
    for x,y in hexa(1.10): add('cravo',ball(.06,.06,.05),ouro,G,(x,y,.64),line=.02)
    return G
def pulso_mat(nome):
    """sangue que corre pelo tubo: a luz é animada por keyframe"""
    m=glow(nome,(1,.03,.015),1,.05); e=[n for n in m.node_tree.nodes if n.type=='EMISSION'][0]; return m,e.inputs[1]
def lajes(n=(-9,10,-7,9),seed=11):
    r=random.Random(seed); st=mat('c_pedra',(.085,.070,.082),.8,noise_amt=.4); st2=mat('c_pedra2',(.055,.045,.058),.8,noise_amt=.4)
    add('sub',sheet(lambda u,v:((u-.5)*60,(v-.5)*50,-.12),2,2),mat('junta',(.004,.003,.005)),line=0)
    for i in range(n[0],n[1]):
        for j in range(n[2],n[3]):
            x=i*1.5+(j%2)*.75; y=j*.78; add('laje',prism([(-.735,-.37),(.735,-.37),(.735,.37),(-.735,.37)],.14),st if r.random()<.6 else st2,None,(x,y,-.07+r.uniform(-.012,.012)),(math.pi/2,0,0),line=0,smooth=False,bevel=.015)
def maquinas():
    met=mat('c_metal',(.20,.19,.22),.4,.8); esc=mat('c_escuro',(.025,.022,.03),.5,.5); tub=mat('c_tubo',(.20,.008,.012),.3); ouro=mat('v_metal',(.45,.27,.10),.4,.7)
    luz,ls=pulso_mat('p_maq'); ondas=[pulso_mat(f'p_{k}') for k in range(6)]; lamps=[]
    def tubo(p,q,al=.28,rr=.075):
        m=(p[0]*.5+q[0]*.5,p[1]*.5+q[1]*.5,al); add('tubo',tube([p,(p[0]*.8+q[0]*.2,p[1]*.8+q[1]*.2,al),m,(p[0]*.2+q[0]*.8,p[1]*.2+q[1]*.8,al),q],[rr]*5,12),tub,line=.035); dd=Vector((q[0]-p[0],q[1]-p[1],0)).normalized()
        for i in range(6):
            t=(i+.5)/6; x=lerp(p[0],q[0],t); y=lerp(p[1],q[1],t); add('abraca',torus(rr*1.25,.022,16,6),esc,None,(x,y,al),dd.to_track_quat('Y','Z').to_euler(),line=.012)
            c=Vector((x,y,al+rr*.95))+dd*.17; add('janela',tube([c-dd*.12,c,c+dd*.12],[.012,.034,.012],8),ondas[i][0],line=0)
            if i%2: l=light('POINT',tuple(c+Vector((0,0,.22))),(1,.05,.03),0,.06); lamps.append((l,i))
    def bomba(x,y):
        g=empty('bomba',(x,y,0)); add('b',ball(.95,.50,.30,.35,32,16),met,g,(0,0,.28),line=.05); add('v',ball(.42,.30,.34,.6,28,16),mat('c_vidro',(.10,.004,.008),.12),g,(0,0,.42),line=.03)
        for k in (-1,1): add('t',lathe([(0,.27,.27),(.40,.27,.27),(.46,.20,.20)],24),esc,g,(k*.66,0,.30),line=.035); add('luz',ball(.07,.07,.04),luz,g,(k*.66,0,.77),line=0)
        for k in range(5): add('gr',tube([(-.30+k*.15,-.26,.60),(-.30+k*.15,0,.77),(-.30+k*.15,.26,.60)],[.016]*3,6),met,g,line=.012)
    def tanques(x,y):
        g=empty('tan',(x,y,0)); add('base',ball(1.0,.42,.12,.35,28,10),esc,g,(0,0,.12),line=.045)
        for k in (-1,1): add('dom',ball(.42,.42,.46),met,g,(k*.55,0,.36),line=.045); add('cr',torus(.30,.03,30,6),ouro,g,(k*.55,0,.70),(math.pi/2,0,0),line=.015); add('jan',ball(.10,.10,.06),luz,g,(k*.55,0,.81),line=0)
        add('lig',tube([(-.3,0,.5),(0,0,.56),(.3,0,.5)],[.08]*3,10),tub,g,line=.03)
    for (x,y),fn in [((-4.3,2.55),bomba),((4.3,2.55),tanques),((-4.2,-.55),tanques),((4.2,-.55),bomba),((0,5.0),tanques)]:
        fn(x,y); d=Vector((-x,1.1-y,0)).normalized(); p=(x+d.x*.75,y+d.y*.45,.26); tubo(p,(math.copysign(1.05,x) if x else 0,1.55 if y>1.5 and x else (.35 if x else 2.85),.30)); l=light('POINT',(x,y,1.25),(1,.05,.03),0,.15); lamps.append((l,0))
    return ls,[o[1] for o in ondas],lamps
def sombrear():
    """rosto, cabelo e camisa viram breu; só mãos, tecido e detalhes pegam luz"""
    pt=(.0012,.0010,.0016); mat('v_pele_rosto',pt,1); mat('v_cabelo',pt,1); mat('v_camisa',(.003,.0025,.004),1); mat('v_olheira',pt,1); mat('v_olheira2',(.004,.0025,.004),1); mat('v_veia_',pt)
    mat('v_pele',(.42,.52,.66),.85); mat('v_casaco',(.035,.004,.007),noise_amt=.3); mat('v_forro',(.20,.008,.014)); glow('v_presa',(.62,.72,.80),.62,0); mat('v_metal',(.16,.09,.03),.45,.7)
def batida(t,bpm):
    """tum-tum: 0..1"""
    p=(t*bpm/60)%1; return math.exp(-((p-.06)/.045)**2)+.65*math.exp(-((p-.27)/.05)**2)
def fumaca(y=7.5,forca=.62):
    """fundo de fumaça em nanquim: ruído com contraste duro, animável em W"""
    m=D.materials.new('fumaca'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear()
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.34,1,.42); n1=N.new('ShaderNodeTexNoise'); n1.noise_dimensions='4D'; n1.inputs['Scale'].default_value=1.5; n1.inputs['Detail'].default_value=7; n1.inputs['Roughness'].default_value=.62; n1.inputs['Distortion'].default_value=1.1
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.40; e[0].color=(0,0,0,1); e[1].position=.66; e[1].color=(.80,.82,.88,1); x=e.new(.47); x.color=(.10,.103,.12,1); x=e.new(.55); x.color=(.33,.34,.38,1)
    sx=N.new('ShaderNodeSeparateXYZ'); g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=9.5; g.inputs[2].default_value=1.5; em=N.new('ShaderNodeEmission'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=forca; o=N.new('ShaderNodeOutputMaterial')
    L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n1.inputs['Vector']); L.new(n1.outputs[0],r.inputs[0]); L.new(r.outputs[0],em.inputs[0]); L.new(tc.outputs['Object'],sx.inputs[0]); L.new(sx.outputs[2],g.inputs[0]); L.new(g.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],em.inputs[1]); L.new(em.outputs[0],o.inputs[0])
    me=mesh([(-16,y,-1),(16,y,-1),(16,y,12),(-16,y,12)],[(0,1,2,3)]); ob=D.objects.new('fumaca',me); C.scene.collection.objects.link(ob); me.materials.append(m); return n1.inputs['W'],mp.inputs['Location'],mu.inputs[1]
