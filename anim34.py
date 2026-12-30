"""cenas 3 e 4. uso: anim34.py PLANO ini fim passo LxA amostras [i0/n para fatiar]"""
from pecas34 import *; from anim import limpar,eo,eio,cam_set; import kit,sys,os,time
N=dict(D=96,E=84,F=192,H=108,I=96,J=60,K=60,L=66,M=84)
def emi(n): return [x for x in kit._cache[n].node_tree.nodes if x.type=='EMISSION'][0].inputs[1]
def nevoa(k):
    z=[x for x in kit._fog.nodes if x.type=='MAP_RANGE' and abs(x.inputs[2].default_value-17)<.1][0]; z.inputs[3].default_value=1.25*k; z.inputs[4].default_value=.10*k
def passo(i,v=20):   # caminhada: sobe e desce, balança e joga os braços
    f=2*math.pi*i/v; return .055*abs(math.sin(f)),.05*math.sin(f),math.sin(f)
def anda(s,b):
    p=dict(L(s)); p['p']=(s*.56,-.16-.26*b*s,.40+.05*abs(b)); p['d']=(s*.10,-.12-.45*b*s,-1); return p
def vd(R,i,**k):
    b=k.pop('b',0); return varan(R,veias=False,arms=[P(anda(s,b)) for s in (-1,1)] if 'arms' not in k else k.pop('arms'),wind=k.pop('wind',(.5+.2*math.sin(i*.13),.65+.12*math.sin(i*.19))),**k)
def olho_sala(k,verm=None):
    emi('g_nucleo').default_value=4.2*k+.001; emi('g_verm').default_value=5*(k if verm is None else max(.05,verm))+.001; emi('g_azul').default_value=5*(k if verm is None else max(.05,verm))+.001; nevoa(.34+.66*k)
class Troca:
    r=None
    def __call__(s,*a,**k):
        if s.r: limpar(s.r)
        s.r=empty(*a,**k); return s.r
def plano_D():  # corredor, por trás
    corredor(); fs,l=tocha(1.98,6.2,2.05,1,300); light('AREA',(0,19,2.2),(1,.10,.07),1500,1.2,(0,6,.8)); light('POINT',(-.6,9.5,.6),(1,.10,.06),90,.3); cam=camera((.55,-1.9,.45),(.1,3.6,1.45),30); T=Troca()
    def f(i):
        u=i/24; y=2.6+u*.95; z,r,b=passo(i); vd(T('V',(.05,y,.05+z),(0,r,math.pi+.04)),i,b=b,lean=.07,headrot=(.10,0,0),mouth='nada',wind=(.25*math.sin(i*.12),.85))
        l.data.energy=300*(1+.16*math.sin(i*1.9)+.10*math.sin(i*3.1))
        for k,o in enumerate(fs): o.scale=(1,1,1); o.rotation_euler=(.0,.05*math.sin(i*.9+k),0)
        cam_set(cam,(.55-.1*u,-1.9+u*.55,.42),(.10,y+.6,1.42+.02*b),30,-.05)
    return f
def plano_E():  # passa pela tocha sem olhar
    corredor(); fs,l=tocha(1.98,.9,1.85,1,190); light('AREA',(-2.0,4.6,2.4),(.9,.08,.08),120,.3,(-.4,1.6,1.4)); light('AREA',(0,12,2.0),(.9,.10,.08),500,1,(0,2,1)); cam=camera((-.25,-2.9,1.45),(.22,1,1.62),36); T=Troca(); base=[o.data.vertices[0].co.copy() for o in fs]
    from mathutils import Matrix as MX
    piv=Vector((1.84,.9,1.88)); L0=[[v.co.copy() for v in o.data.vertices] for o in fs]
    def f(i):
        u=i/24; y=4.3-u*1.28; z,r,b=passo(i); vd(T('V',(-.25,y,.05+z),(0,r,.05)),i,b=b,lean=.07,headrot=(.02,0,.02),mouth='nada',wind=(.35*math.sin(i*.12),.95))
        v=math.exp(-((y-.55)/.55)**2)   # vento da capa curva a chama
        for k,o in enumerate(fs):
            t=.10*math.sin(i*.8+k*1.3); 
            for q,co in zip(o.data.vertices,L0[k]): h=max(0,co.z-piv.z); q.co=(co.x-h*(.75*v+t*.5),co.y-h*h*.9*v,co.z-h*.34*v)
            o.data.update()
        l.data.energy=190*(1-.55*v)*(1+.14*math.sin(i*1.9)+.09*math.sin(i*3.3))
        cam_set(cam,(-.15+.10*u,-2.7,1.12),(lerp(.05,.25,u/3.5),2.0,1.55),34,.04)
    return f
def varre(ok):
    for o in [o for o in D.objects if o.name.startswith('pedra') and o.type=='MESH' and not ok(o.location)]: D.objects.remove(o)
def sala(seed=8): ruinas(seed); marca()
ABRE=92
def plano_F():  # entra no salão e o olho acende
    sala(); s=light('SPOT',(0,18.5,9.4),(1,.82,.55),0,.3,(0,1,.3)); s.data.spot_size=.42; light('AREA',(-5,3,4),(.9,.08,.06),70,.6,(0,1,1)); light('AREA',(4,-3,5),(.35,.45,.9),70,1,(0,1,.5)); cam=camera((0,-5.6,.62),(0,3.2,2.95),25); T=Troca(); mk=emi('marca')
    def f(i):
        u=i/24; k=ss(ABRE,ABRE+30,i)+.25*math.exp(-((i-ABRE-30)/6)**2); fl=.10*(i>ABRE-26 and (i*7)%5==0 and i<ABRE); olho_sala(k+fl,ss(ABRE+8,ABRE+58,i)); s.data.energy=9000*k+.001
        t=min(1,i/76); y=-1.75+3.1*(t if t<.8 else .8+.2*(1-(1-(t-.8)/.2)**2)); mv=1-ss(64,78,i); z,r,b=passo(i); vd(T('V',(0,y,.05+z*mv),(0,r*mv,math.pi)),i,b=b*mv,lean=.06*mv+.02,headrot=(lerp(.10,-.34,ss(ABRE+4,ABRE+34,i))+.16*ss(72,86,i)*(1-ss(ABRE+4,ABRE+30,i)),0,0),mouth='nada',wind=(.35+.2*math.sin(i*.12),.55+.25*mv)); mk.default_value=.10+.5*ss(74,90,i)+.25*k
        e=eio(i/N['F']); cam_set(cam,(.0,lerp(-6.6,-5.6,e),lerp(.75,.55,e)),(0,3.2,lerp(1.75,3.15,ss(60,130,i))),25)
    return f
CE=(0,5.2,4.55); FECHA=94
def plano_H():  # a esfera negra eclipsa o olho
    sala(); s=light('SPOT',(0,18.5,9.4),(1,.82,.55),9000,.3,(0,1,.3)); s.data.spot_size=.42; light('AREA',(-5,3,4),(.9,.08,.06),70,.6,(0,1,1)); a=light('POINT',(0,3.6,4.2),(.22,.52,1),0,.2); cam=camera((0,-5.6,.55),(0,3.2,3.15),25); R,h=esfera(CE,1.25); T=Troca(); pd=pedras((0,3.4,.5),90,.8,5,6); emi('marca').default_value=.85; az=emi('h1')
    def f(i):
        olho_sala(1); g=eo((i-30)/16)*(1+.03*math.sin(i*.7)); c=ss(FECHA-3,FECHA+5,i); g=max(.002,g*(1-c)); R.scale=(g,)*3; h.rotation_euler[1]=i*.035; pu=ss(4,40,i); a.data.energy=620*g+900*math.exp(-((i-FECHA-4)/2.5)**2); az.default_value=9*(1+2.2*math.exp(-((i-FECHA)/4)**2)); s.data.energy=9000*(1-.8*g)
        for o,p,sz,w,q in pd:
            d=Vector(CE)-p; k=max(0,pu*1.15-q*.5)**2*.62; o.location=p+d*k+Vector((.12*math.sin(i*.05+q*9),0,.06*math.sin(i*.09+q*5)))*pu; o.rotation_euler=(w*i*.05*pu+q*6,w*i*.04*pu,0)
        vd(T('V',(0,1.35,.05),(0,0,math.pi)),i,lean=.02-.05*pu,headrot=(-.34,0,0),mouth='nada',wind=(.4,.55-1.0*pu*(1-c)+.10*math.sin(i*.5)*pu))
        tr=.018*g*(i>30); cam_set(cam,(tr*math.sin(i*4.1),-5.6+.35*i/N['H'],.55+tr*math.cos(i*5.3)),(0,3.2,lerp(3.15,3.0,pu)),25+2*pu)
    return f
def lados(e=0): return [dict(punho=(s*lerp(.60,.74,e),-.20,lerp(.46,.56,e)),pole=(s*.6,1,0),maoM=corpo.quadro((s*lerp(.10,.40,e),-.12,-1),(s*1,.15,0)),curl=(.3-.2*e,.26-.2*e,.3-.2*e,.4-.2*e),polegar=.2-.2*e) for s in (-1,1)]
def luz_st():
    a=light('SPOT',(-4.4,.2,3.6),(.62,.76,1),1250,.05,(0,5.1,1.4)); a.data.spot_size=.42; b=light('AREA',(3.4,8.2,3.0),(.10,.40,1),520,.4,(0,5.2,1.5)); c=light('AREA',(-3.6,8.6,3),(1,.75,.45),300,.4,(0,5.2,1.7)); return a,b,c
def plano_I():  # ele desce, as pedras caem
    sala(); lz=luz_st(); cam=camera((.2,.2,.72),(0,5.2,1.7),30); T=Troca(); pd=pedras((0,6.6,3.0),80,1.2,4.2,4); fl=light('POINT',(0,4.2,3.4),(.35,.62,1),0,.2)
    def f(i):
        olho_sala(1); d=eio(i/62); z=lerp(2.0,.06,d); ve=1-ss(46,86,i); pou=.05*math.exp(-max(0,i-62)/4)*(i>=62); stellarch(T('S',(0,5.2,z-pou),(0,0,-.05)),lean=-.05*ve,headrot=(.06+.05*ve,0,.03),wind=(.9*ve+.15*math.sin(i*.21)*ve,.35-.55*ve*(i<62)),arms=lados(ve)); fl.data.energy=130*math.exp(-i/3)
        for o,p,sz,w,q in pd:
            t=max(0,(i-6-q*14)/24); y=p.z+.5*t-4.9*t*t; pos=p+(p-Vector((0,6.6,3))).normalized()*.8*(1-math.exp(-t*2)); pos.z=max(sz*.5,y); mo=1 if y>sz*.5 else 0
            if mo: o['r']=w*i*.10
            o.location=pos; o.rotation_euler=(o.get('r',0)+q*6,o.get('r',0)*.7,0)
        sh=.04*math.exp(-max(0,i-62)/5)*(i>=62); cam_set(cam,(.25-.2*i/96+sh*math.sin(i*5),.35,.62+sh*math.cos(i*6)),(0,5.2,lerp(3.3,1.62,eio((i-4)/60))),30)
    return f
def plano_J():  # íris
    sala(); varre(lambda p:p.y>6.2); luz_st(); cam=camera((-.62,2.2,1.86),(-.13,4.7,1.83),88); T=Troca()
    def f(i):
        olho_sala(1); g=.9*eio((i-10)/9)-.5*eio((i-26)/7)+.25*eio((i-38)/5); fo=.2+.5*eio((i-10)/9)-.4*eio((i-26)/6)+.6*eio((i-38)/8); stellarch(T('S',(0,5.2,.06),(0,0,-.10)),headrot=(.05,0,.05),wind=(.1,.3),arms=lados(),foco=fo,giro=g); u=eio(i/60); cam_set(cam,(lerp(-.70,-.52,u),2.2,1.86),(lerp(-.16,-.13,u),4.7,1.83),lerp(84,96,u))
    return f
def frente():
    ruinas(8); varre(lambda p:p.z<.25 and p.y<.5); marca(); emi('marca').default_value=.8
    st=mat('pedra2',(.045,.045,.065)); r=random.Random(3)
    for x,y,h,w,t in ((-4.6,-6,7,1.5,.08),(4.4,-6.5,7.5,1.5,-.1),(-8.5,-10,10,2,-.05),(8.6,-10,11,2.1,.06),(-2.2,-13,9,1.4,.05),(2.6,-14,9,1.5,-.07)):
        m=empty('mono',(x,y,-.3),(0,t,0)); add('mono',prism([(-w/2,0),(w/2,0),(w*.46,h*.86),(w*.12,h),(-w*.2,h*.93),(-w*.44,h*.97)],w*.7),st,m,line=.05,smooth=False,bevel=.05)
        for s in (-.24,.10):
            z=h*.12
            while z<h*.8: l=r.uniform(.3,1.3); add('veio',prism([(-.028,0),(.028,0),(.028,l),(-.028,l)],.03),kit._cache['g_verm'],m,(s*w,w*.355,z),line=0,smooth=False); z+=l+r.uniform(.2,.6)
def plano_K():  # visão do Stellarch
    frente(); light('AREA',(0,8,6),(1,.9,.8),900,1,(0,1.35,1)); light('AREA',(-5,0,3),(1,1,1),420,.6,(0,1.35,1)); light('AREA',(5,0,3),(1,1,1),420,.6,(0,1.35,1)); cam=camera((0,5.4,1.8),(0,1.35,1.4),30); T=Troca()
    def f(i): olho_sala(1); vd(T('V',(0,1.35,.05),(0,0,math.pi)),i,headrot=(-.06,0,0),mouth='nada',wind=(.35,.5)); z=eo((i-16)/7); cam_set(cam,(.02*math.sin(i*.2),5.4,1.8),(0,1.35,lerp(1.35,1.55,z)),lerp(30,52,z))
    return f
def plano_L():  # inclina a cabeça e sorri
    frente(); s=light('SPOT',(0,18.5,9.4),(1,.82,.55),5200,.3,(0,1.3,.9)); s.data.spot_size=.3; light('AREA',(-3.4,-1.6,3.2),(.9,.08,.08),330,.3,(0,1.3,1.4)); light('AREA',(3.4,-1.6,3.0),(.9,.08,.08),240,.3,(0,1.3,1.4)); cam=camera((.5,4.6,1.1),(0,1.35,1.55),40); T=Troca()
    def f(i): olho_sala(1); t=eio((i-10)/16); vd(T('V',(0,1.35,.05),(0,0,math.pi-.05)),i,headrot=(.04,-.24*t,.05*t),mouth='sorriso' if i>=32 else 'nada',wind=(.4+.15*math.sin(i*.12),.5)); u=eio(i/66); cam_set(cam,(.5,lerp(4.9,4.2,u),1.05),(0,1.35,1.60),42)
    return f
def plano_M():  # os dois frente a frente
    sala(); varre(lambda p:p.x>.6 or p.z<.2); luz_st(); light('AREA',(2.6,-1.6,3.0),(.9,.08,.08),380,.4,(0,.75,1.3)); light('AREA',(-2.6,-1.8,2.6),(.9,.08,.08),150,.3,(0,.75,1.3)); cam=camera((-5.6,3.0,.8),(0,3.0,1.6),24); T=Troca(); U=Troca()
    def f(i): olho_sala(1); vd(T('V',(0,.75,.05),(0,0,math.pi+.45)),i,headrot=(-.04,0,.25),mouth='sorriso',wind=(.3+.12*math.sin(i*.12),.6)); stellarch(U('S',(0,5.3,.06),(0,0,-.45)),headrot=(.04,0,-.25),wind=(.25+.1*math.sin(i*.12),.4),arms=lados()); u=eio(i/84); cam_set(cam,(lerp(-5.9,-5.2,u),3.0,lerp(.70,.85,u)),(0,3.0,1.62),25)
    return f
PL=dict(D=plano_D,E=plano_E,F=plano_F,H=plano_H,I=plano_I,J=plano_J,K=plano_K,L=plano_L,M=plano_M)
if __name__=='__main__':
    p,a,b,st,res,sm=sys.argv[1:7]; W,H=map(int,res.split('x')); reset(); setup(W,H,int(sm)); C.scene.cycles.max_bounces=6; C.scene.cycles.transmission_bounces=6; sombrear(); glow('v_gema',(1,.04,.02),.4,0); f=PL[p](); os.makedirs('q',exist_ok=True); k,n=map(int,(sys.argv[7] if len(sys.argv)>7 else '0/1').split('/'))
    for i in list(range(int(a),min(int(b),N[p]),int(st)))[k::n]:
        o=f'q/{p}{i:04d}.exr'
        if os.path.exists(o): continue
        t=time.time(); f(i); C.scene.render.filepath=f'q/tmp_{p}{k}.exr'; bpy.ops.render.render(write_still=True); os.replace(f'q/tmp_{p}{k}.exr',o); print('F',p,i,round(time.time()-t,1),flush=True)
