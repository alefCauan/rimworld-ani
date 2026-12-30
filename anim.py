"""prévia: deathrest -> despertar. uso: anim.py PLANO ini fim passo LxA amostras"""
from despertar import *
import time, os, sys
def limpar(root):
    obs=[]; st=[root]
    while st: o=st.pop(); obs.append(o); st+=list(o.children)
    mes={o.data for o in obs if o.type=='MESH'}; D.batch_remove(obs); D.batch_remove(list(mes))
def eo(t): t=max(0,min(1,t)); return 1-(1-t)**3
def eio(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def cam_set(cam,loc,tgt,lens,roll=0):
    q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y'); cam.location=loc; cam.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cam.data.lens=lens
# ---------- plano A: visto de cima, o sangue corre no ritmo do coração
A_N=150; A_STOP=128
def fase(t):  # batidas acumuladas: 38 -> 96 bpm
    return (38*t+(96-38)*t*t/(2*5.4))/60
def plano_A():
    glow('v_gema',(1,.04,.02),.22,0); k3=light('SPOT',(1.6,-.6,3.6),(1,.10,.10),210,.05,(0,1.05,.7)); k3.data.spot_size=.30
    lajes(); caixao(); ls,on,lamps=maquinas()
    a=empty('V',(0,-.05,.40),(-math.pi/2,0,0)); B=lambda s:corpo.para_braco(corpo.pose_cruz(s))
    varan(a,mouth='sereno',olhos=0,capa=False,wind=(.3,-.45),arms=[B(-1),B(1)])
    k=light('SPOT',(-2.8,4.8,5.2),(.62,.74,1),1100,.05,(0,1.05,.4)); k.data.spot_size=.46; k2=light('AREA',(5,6,6),(.30,.36,.62),150,.4,(0,.6,0)); cam=camera((0,-1.1,8.6),(0,1.12,0),33)
    def bat(p): p%=1; return math.exp(-((p-.08)/.05)**2)+.6*math.exp(-((p-.32)/.06)**2)
    def f(i):
        t=i/24; off=1-ss(A_STOP-3,A_STOP+4,i); u=eio(i/A_N)
        cam_set(cam,(lerp(.0,0,u),lerp(-1.25,-.35,u),lerp(10.6,5.6,u)),(0,lerp(1.05,1.30,u),lerp(0,.35,u)),33,lerp(.30,-.02,u))
        b=bat(fase(t)); ls.default_value=(.10+2.4*b)*off
        for j,o in enumerate(on): o.default_value=(.06+4.2*bat(fase(t)-.075*j))*off
        for l,j in lamps: l.data.energy=(17*bat(fase(t)-.075*j) if j else 9*b)*off+.0001
        k.data.energy=1100*(.55+.45*ss(0,40,i))*(1-.97*ss(A_STOP+4,A_STOP+16,i)); k3.data.energy=210*(1-ss(A_STOP,A_STOP+10,i))+.0001; k2.data.energy=150*(1-ss(A_STOP,A_STOP+12,i))+.0001
    return f
# ---------- plano B: a mão agarra a borda
B_N=62
def plano_B():
    lajes((-6,7,-4,9)); caixao(); w,loc,fz=fumaca(9.5,.50); sk=mat('v_pele',(.42,.52,.66)); nail=mat('v_garra',(.13,.115,.14),.3); coat=mat('v_casaco',(.035,.004,.007),noise_amt=.3)
    light('SPOT',(3.4,-2.2,2.6),(.60,.78,1),520,.04,(.95,1.0,.7)).data.spot_size=.34; light('AREA',(-3,4.5,2.6),(.9,.10,.12),300,.3,(.6,1.2,.6)); cam=camera((3,-1,1),(1,1,.7),50); st=[None]; r=random.Random(3)
    ped=[(add('lasca',prism([(-.03,-.02),(.03,-.025),(.02,.03),(-.02,.02)],.03),mat('c_pedra',(.085,.070,.082)),None,(0,0,-5),line=.006,smooth=False),r.uniform(-.25,.25),r.uniform(.3,1.1),r.uniform(.2,1.2),r.uniform(-9,9)) for _ in range(16)]
    def f(i):
        if st[0]: limpar(st[0])
        R=empty('M'); st[0]=R
        sobe=eo((i-4)/15); bate=eio((i-19)/5); ap=eo((i-30)/6)      # sobe, espera, desce na borda, aperta
        p=Vector((lerp(.42,.86,sobe)+.10*bate,lerp(1.02,1.05,sobe),lerp(-.05,1.10,sobe)-.255*bate-.01*ap))
        d=Vector((lerp(.15,.55,sobe)+.42*bate,0,lerp(1,.75,sobe)-1.02*bate)); q=corpo.quadro(d,(lerp(.0,.2,bate),-.05*(1-bate),1) if bate>.02 else (-.9,0,.3)) if False else corpo.quadro(d,(-1+1.0*bate,-.0,.35+.9*bate))
        c=[lerp(.62,.10,eo((i-6-2*k)/12))+lerp(0,.26,eo((i-22-1.6*k)/4))+.09*ap for k in range(4)]
        trem=.004*math.sin(i*2.3)*(1 if 24<i<44 else 0); p.x+=trem
        corpo.braco(R,(.18,1.0,.12),p,(-.6,0,1) if False else (0,-.2,1),-1,sk,maoM=q,curl=c,polegar=.2+.5*bate,tech=False,manga=coat,ponta=nail,esc=1.45,l1=.42,l2=.46)
        w.default_value=i*.012; loc.default_value=(i*.004,0,-i*.003)
        im=max(0,i-24)/24
        for o,dx,vz,vx,g in ped:
            if i<24: o.location=(0,0,-5)
            else: o.location=(1.12+vx*.35*im+.05,1.05+dx,max(.05,.62+vz*im-4.9*im*im)); o.rotation_euler=(g*im,g*.7*im,0)
        sh=.035*math.exp(-max(0,i-24)/4)*(i>=24)
        cam_set(cam,(3.1-.25*i/B_N+sh*math.sin(i*5),-1.55+.25*i/B_N,1.02+sh*math.cos(i*7)),(.72,1.05,.72),62)
    return f
# ---------- plano C: ele se ergue inteiro, sem dobrar
C_N=150
def plano_C():
    glow('v_gema',(1,.04,.02),.5,0); lajes((-6,7,-4,9)); caixao(); w,loc,fz=fumaca()
    sp=[light('SPOT',(s_*.55,-3.9,.9),(.60,.78,1),300,.04,(s_*.95,.15,1.0)) for s_ in (-1,1)]
    for l in sp: l.data.spot_size=.32
    light('AREA',(-3.4,3.2,3.4),(.9,.10,.12),330,.3,(0,1,1.4)); light('AREA',(3.4,3.2,3.0),(.9,.10,.12),240,.3,(0,1,1.4)); fr=light('SPOT',(0,-3.5,3.2),(.75,.22,.25),110,.05,(0,1,1.35)); fr.data.spot_size=.13
    cam=camera((0,-4.3,.8),(0,1,1.66),34); st=[None]
    def f(i):
        if st[0]: limpar(st[0])
        up=eio((i-6)/58); over=.05*math.sin(max(0,i-60)*.35)*math.exp(-max(0,i-60)/9); ang=-math.pi/2*(1-up)+over*(up>.98)
        ab=eio((i-98)/26); y=lerp(-.05,1.0,up); z=lerp(.40,.55,up); R=empty('V',(0,y,z),(ang,0,0)); st[0]=R; b=math.sin(i*.11)
        H=lambda s:corpo.para_braco(corpo.mistura(corpo.mistura(corpo.pose_cruz(s),corpo.pose_lado(s),ss(58,94,i)),corpo.pose_oferta(s),ab))
        ol=i>=84; vento=1.1+.25*b
        varan(R,lean=.10*up+.03*ab,headrot=(lerp(.30,.10,ss(76,88,i)),0,.12*ss(70,90,i)),wind=(vento*up,.35+.1*math.sin(i*.17)),mouth='sorriso' if i>=112 else 'nada',olhos=1 if ol else 0,veias=False,capa=up>.55,arms=[H(-1),H(1)])
        ab_o=eo((i-84)/7)
        if ol and ab_o<.999:   # pálpebras abrindo: achata os olhos na vertical
            for o in list(D.objects):
                if o.name.startswith(('olho','pupila')): o.scale=(1,1,max(.05,ab_o)); o.location.z=-.012*(1-ab_o)
        e=[n for n in glow('v_olho',(1,.045,.02),16,.15).node_tree.nodes if n.type=='EMISSION'][0].inputs[1]; e.default_value=16*(ab_o+.9*math.exp(-max(0,i-90)/6)*(i>=90))+.001
        for l in sp: l.data.energy=300*lerp(.0,1,ss(92,118,i))+.0001
        fr.data.energy=110*ss(50,90,i)+.0001; w.default_value=i*.011; loc.default_value=(i*.004,0,-i*.0035); fz.default_value=.62*lerp(.45,1,ss(10,90,i))
        u=eio(i/C_N); cam_set(cam,(0,lerp(-4.9,-4.0,u),lerp(.72,.86,u)),(0,1.0,lerp(1.30,1.66,eio(i/90))),34)
    return f
N=dict(A=A_N,B=B_N,C=C_N)
if __name__=='__main__':
    P,a,b,st,res,sm=sys.argv[1:7]; kk,nn=map(int,(sys.argv[7] if len(sys.argv)>7 else '0/1').split('/')); W,H=map(int,res.split('x')); reset(); setup(W,H,int(sm)); sombrear(); f=dict(A=plano_A,B=plano_B,C=plano_C)[P](); os.makedirs('q',exist_ok=True)
    for i in list(range(int(a),min(int(b),N[P]),int(st)))[kk::nn]:
        p=f'q/{P}{i:04d}.exr'
        if os.path.exists(p): continue
        t=time.time(); f(i); t1=time.time(); C.scene.render.filepath='q/tmp_'+P+'.exr'; bpy.ops.render.render(write_still=True); os.replace('q/tmp_'+P+'.exr',p); print('F',P,i,round(t1-t,2),round(time.time()-t1,2),flush=True)
