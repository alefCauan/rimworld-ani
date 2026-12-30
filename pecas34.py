"""peças de cenário e poses das cenas 3 e 4"""
from despertar import *
from cena import ruinas
import kit,random
P=corpo.para_braco; L,O=corpo.pose_lado,corpo.pose_oferta
def tocha(x,y,z,lado=1,forca=260):
    fe=mat('t_ferro',(.05,.045,.05),.5,.6); add('haste',tube([(x,y,z-.55),(x-.10*lado,y,z-.1),(x-.14*lado,y,z)],[.035,.045,.06],8),fe,line=.02); add('copa',lathe([(-.08,.05,.05),(.06,.13,.13),(.10,.14,.14)],12),fe,None,(x-.14*lado,y,z+.02),line=.02)
    r=random.Random(7)
    fs=[]
    for k in range(9): fs.append(add('fogo',tube([(x-.14*lado+r.uniform(-.07,.07),y+r.uniform(-.07,.07),z+.05),(x-.14*lado+r.uniform(-.11,.11),y+r.uniform(-.06,.06),z+.25),(x-.14*lado+r.uniform(-.05,.05),y,z+.42+r.uniform(0,.28))],lambda t:.085*(1-t)**.8,8),glow(['f1','f2','f3'][k%3],[(1,.20,.02),(1,.45,.06),(1,.80,.28)][k%3],[4,6,9][k%3],.05),line=0))
    return fs,light('POINT',(x-.45*lado,y,z+.35),(1,.42,.12),forca,.06)
def corredor():
    st=mat('c_pedra',(.085,.070,.082),.8,noise_amt=.4); st2=mat('c_pedra2',(.055,.045,.058),.8,noise_amt=.4); r=random.Random(5)
    add('sub',sheet(lambda u,v:((u-.5)*8,-9+v*40,-.12),2,2),mat('junta',(.004,.003,.005)),line=0)
    for j in range(-9,30):
        for i in range(-2,3): add('l',prism([(-.735,-.47),(.735,-.47),(.735,.47),(-.735,.47)],.14),st if r.random()<.6 else st2,None,(i*1.5+(j%2)*.75,j*.98,-.07+r.uniform(-.012,.012)),(math.pi/2,0,0),line=0,smooth=False,bevel=.015)
    for s in (-1,1):
        for j in range(-6,16):
            for k in range(6): add('b',prism([(-.86,-.32),(.86,-.32),(.86,.32),(-.86,.32)],.3),st if r.random()<.55 else st2,None,(s*(2.35+r.uniform(-.03,.03)),j*1.76+(k%2)*.88,.33+k*.66),(0,0,math.pi/2),line=0,smooth=False,bevel=.02)
        for j in range(0,6):
            y=-2+j*4.6; add('arco',prism([(-.35,0),(.35,0),(.35,3.4),(-.2,3.4)],.6),st2,None,(s*2.05,y,0),(0,0,0),line=.05,smooth=False,bevel=.03)
    for j in range(0,6): add('verga',prism([(-2.4,3.2),(-1.7,3.2),(-1.0,3.65),(1.0,3.65),(1.7,3.2),(2.4,3.2),(2.4,4.3),(-2.4,4.3)],.6),st2,None,(0,-2+j*4.6,0),line=.05,smooth=False)
def marca():
    m=glow('marca',(.8,.05,.03),.30,.1); b=mat('queimado',(.008,.006,.008),1)
    add('q',ball(1.75,1.75,.02,1,48,6),b,None,(0,1.2,.03),line=0)
    for R,w in ((1.65,.025),(1.2,.018)): add('m',torus(R,w,60,6),m,None,(0,1.2,.06),(math.pi/2,0,0),line=0)
    add('f',prism([(0,1.05),(.17,0),(0,-1.05),(-.17,0)],.03),m,None,(0,1.2,.07),(math.pi/2,0,0),line=0,smooth=False)
def pedras(c,n,rmin,rmax,seed=2):
    r=random.Random(seed); st=mat('pedra',(.075,.075,.10),.7,noise_amt=.4); out=[]
    for i in range(n):
        d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8))).normalized()*r.uniform(rmin,rmax); p=Vector(c)+d
        if p.z<.1: p.z=.1+r.random()*.3
        s=r.choice([.04,.06,.09,.14,.22]); out.append((add('p',prism([(s*r.uniform(.6,1)*math.cos(k*1.047),s*r.uniform(.6,1)*math.sin(k*1.047)) for k in range(6)],s),st,None,p,(r.uniform(0,6),r.uniform(0,6),0),line=.016,smooth=False),p,s,r.uniform(-1.4,1.4),r.uniform(0,1)))
    return out
def esfera(c,R):
    raiz=empty('esfera',c); c=(0,0,0)
    m=D.materials.new('lente'); m.use_nodes=True; N=m.node_tree.nodes; Lk=m.node_tree.links; N.clear(); g=N.new('ShaderNodeBsdfRefraction'); g.inputs['IOR'].default_value=1.55; g.inputs['Roughness'].default_value=0; o=N.new('ShaderNodeOutputMaterial'); Lk.new(g.outputs[0],o.inputs[0])
    me=ball(R*1.45,R*1.45,R*1.45,1,64,40); ob=D.objects.new('lente',me); C.scene.collection.objects.link(ob); ob.parent=raiz; me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]
    add('vazio',ball(R*.80,R*.80,R*.80,1,56,36),glow('nada',(0,0,0),0,0),raiz,c,line=0)
    e=empty('hal',(0,0,0),(0,0,0),raiz); cam=C.scene.camera
    if cam: e.rotation_euler=(cam.location-raiz.location).to_track_quat('-Y','Z').to_euler()
    az=glow('h1',(.10,.45,1),9,0); 
    for Rr,w,a0,a1 in ((1.50,.014,.2,2.7),(1.50,.010,3.1,5.9),(1.72,.007,1.0,2.2),(1.72,.007,4.0,5.3),(1.98,.005,2.6,3.6)): add('h',torus(R*Rr,w,60,6,a0,a1),az,e,line=0)
    return raiz,e
def anda(s): p=L(s); k=1 if s>0 else -1; p=dict(p); p['p']=(s*.56,-.16-.22*k,.40+.05*k); return p
