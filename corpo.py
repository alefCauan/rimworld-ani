"""olhos mecânicos e braços humanos com detalhes cyberpunk"""
from chars import *
import chars
def strip(head,cx,cz,r0,r1,a0,a1,push,m,name,cut=None,n=None,thick=.006):
    n=n or max(3,int(abs(a1-a0)/.09)); v=[];f=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r in (r0,(r0+r1)/2,r1):
            x=cx+r*math.cos(a); z=cz+r*math.sin(a)
            if cut: z=min(z,cut(x-cx)+cz)
            v.append(surf(x,z,push))
    for i in range(n):
        for k in range(2): a=i*3+k; f.append((a,a+1,a+4,a+3))
    return add(name,mesh(v,f),m,head,line=0,thick=thick)
MODELO='D'  # opção C da folha, aprovada
def olho_mec(H,s,aceso=False,foco=0,giro=0,fechado=False):
    return {'A':olho_ref,'B':olho_fenda,'C':olho_lente,'D':olho_corte}[MODELO](H,s,aceso,foco,giro)
def olho_ref(H,s,aceso=False,foco=.0,giro=0,fechado=False):
    cx,cz=s*.215,-.005; R=.145
    scl=mat('o_esclera',(.62,.63,.66),.35); base=mat('o_base',(.006,.030,.075),.25); blk=mat('o_preto',(.002,.003,.006),.15); met=mat('o_metal',(.16,.19,.25),.3,.9)
    a1=glow('o_ciano_on' if aceso else 'o_ciano',(.05,.55,1) if aceso else (.035,.40,.62),12 if aceso else .85,.05); a2=glow('o_azul_on' if aceso else 'o_azul',(.02,.25,1) if aceso else (.015,.13,.36),6 if aceso else .8,.05); gl=glow('o_brilho',(1,1,1),1.6,.05)
    lid=lambda x:.052+(x*s)*.17-(x*4.2)**2*.10
    patch(ell(cx,cz,R+.022,R*.86+.022,0,36,lambda x:lid(x)+.02),.004,H,met,'moldura',line=.012,thick=.02)
    patch(ell(cx,cz,R,R*.86,0,36,lid),.016,H,scl,'esclera')
    ix=cx-s*.018; ir=.104; cut=lambda x:lid(x-s*.018)-.004; lo=lambda x:cut(x)
    patch(ell(ix,cz-.004,ir,ir,0,40,cut),.024,H,base,'iris')
    c=cz-.004
    strip(H,ix,c,ir*.93,ir*1.0,0,2*math.pi,.030,met,'aro',cut)
    for i in range(16):   # anel externo de segmentos
        a=giro+i*2*math.pi/16; 
        if i%8==5: continue
        strip(H,ix,c,ir*.77,ir*.89,a,a+.27,.031,a2 if i%3 else a1,'seg',cut)
    for a,b in ((.2,1.7),(2.0,3.1),(3.5,5.7)): strip(H,ix,c,ir*.66,ir*.71,a-giro*1.6,b-giro*1.6,.032,a1,'arco',cut)
    for i in range(24): a=i*2*math.pi/24+giro*.5; strip(H,ix,c,ir*.52,ir*.62,a,a+.12,.032,a2,'tique',cut,2)
    pr=ir*(.42-foco*.18); strip(H,ix,c,pr,pr*1.13,0,2*math.pi,.035,a1,'borda_pupila',cut)
    patch(ell(ix,c,pr,pr,0,28,cut),.034,H,blk,'pupila')
    patch(ell(ix+.040,c+.043,.017,.013),.040,H,gl,'reflexo',thick=.004)
    # trilhas de circuito gravadas na pele, com terminais
    tr=mat('o_trilha',(.05,.075,.11),.3,.8); no=a1
    P=[[(.385,-.010),(.425,-.010),(.462,-.055)],[(.365,-.075),(.400,-.110),(.455,-.110)],[(.325,-.115),(.365,-.165),(.425,-.165),(.440,-.185)],[(.225,-.155),(.225,-.215),(.262,-.255)]]
    for p in P:
        q=[surf(s*x,z,.003) for x,z in p]
        for a,b in zip(q,q[1:]): add('trilha',tube([a,[(a[i]+b[i])/2 for i in range(3)],b],[.0062]*3,6,1,2),tr,H,line=0)
        x,z=p[-1]; strip(H,s*x,z,.008,.016,0,2*math.pi,.006,tr,'terminal',thick=.008); patch(ell(s*x,z,.008,.008,0,12),.010,H,no,'ponto',thick=.004)
def quadro(d,ref):
    d=Vector(d).normalized(); y=(Vector(ref)-d*Vector(ref).dot(d)).normalized(); x=y.cross(d).normalized(); return Matrix((x,y,d)).transposed()
class Osso:
    """segmento de braço: ponto(t,ang,push). ang 0 = direção de ref"""
    def __init__(s,a,b,ref,raio): s.a=Vector(a); s.b=Vector(b); s.M=quadro(s.b-s.a,ref); s.r=raio
    def p(s,t,g,push=0): r=s.r(t)+push; return s.a+(s.b-s.a)*t+s.M@Vector((math.sin(g)*r,math.cos(g)*r,0))
    def malha(s,n=28,k=22): return sheet(lambda u,v:s.p(v,2*math.pi*u),n,k)
    def linha(s,pts,w=.0085,push=0,sub=6):
        q=[]
        for (t0,g0),(t1,g1) in zip(pts,pts[1:]):
            for i in range(sub): u=i/sub; q.append(s.p(t0+(t1-t0)*u,g0+(g1-g0)*u,push))
        q.append(s.p(*pts[-1],push)); return tube(q,lambda t:w,6,1,1)
    def placa(s,t0,t1,g0,g1,ch=.0,push=.012):
        """painel com cantos chanfrados"""
        def fn(u,v):
            e=min(u,1-u)*2; k=max(0,1-e/.35)*ch; t=t0+k+(t1-t0-2*k)*v; return s.p(t,g0+(g1-g0)*u,push)
        return sheet(fn,12,14)
def cot(a,b,l1,l2,pole):
    a,b=Vector(a),Vector(b); d=b-a; L=min(d.length,(l1+l2)*.999); n=d.normalized(); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); p=Vector(pole)-n*Vector(pole).dot(n); return a+n*x+p.normalized()*h
def mao(parent,pos,M,side,skin,seam,met,curl=(0,0,0,0),polegar=.2,tech=True,esc=1.0,ponta=None):
    """mão humana: dedos em +Z, palma em -Y, polegar em side*X"""
    h=empty('mao',pos,(0,0,0),parent); h.rotation_euler=M.to_euler(); h.scale=(esc,)*3
    def palma(x,y,z): w=1+.16*max(0,z)/.115-.10*max(0,-z)/.115; return (x*w,y,z+.115)
    add('palma',ball(.098,.048,.122,.72,28,18,palma),skin,h,line=.026)
    add('tenar',ball(.045,.035,.07,.9,16,12),skin,h,(side*.062,-.022,.085),(0,side*.35,0),line=0)
    for k in range(4):
        x=side*(.073-.049*k); L=[.118,.134,.126,.098][k]; r=[.0265,.0275,.0265,.023][k]; c=curl[k]; p=Vector((x,0,.215-abs(k-1.2)*.008)); ang=0; sp=side*(.10-.07*k)
        add('no',ball(r*1.08,r*1.1,r*1.08,1,14,10),skin,h,p,line=0)
        for j,(l,cc) in enumerate(((L*.52,c*1.35),(L*.36,c*1.55),(L*.30,c*1.0))):
            ang+=cc; d=Vector((sp*math.cos(ang),-math.sin(ang),math.cos(ang))).normalized(); q=p+d*l; rr=r*(1-.09*j)
            if ponta and j==2:
                dg=(d+Vector((0,-.25*math.cos(ang),-.25*math.sin(ang)))).normalized(); add('falange',tube([p,p+d*l*.45],[rr,rr*.92],12,1,3),skin,h,line=.018); add('garra',tube([p+d*l*.35,p+d*l*.95,p+d*l*.95+dg*l*.95],lambda q:rr*.98*(1-q)**.62,10,1,5),ponta,h,line=.013); p=q; continue
            add('falange',tube([p,p+d*l*.5,q],[rr,rr*.96,rr*.93],12,1,4),skin,h,line=.020)
            add('junta',ball(rr*.95,rr*.95,rr*.95,1,12,8),(met if tech and j<2 else ponta if (ponta and j==2) else skin),h,q,line=.014 if j==2 else 0)
            if tech and j<2:
                qd=quadro(d,(0,1,0)); add('anel',tube([p+d*l*.80+qd@Vector((math.sin(a)*rr*1.03,math.cos(a)*rr*1.03,0)) for a in [2*math.pi*i/12 for i in range(13)]],[.0045]*13,5,1,1),seam,h,line=0)
            p=q
    p=Vector((side*.082,-.012,.075)); d0=Vector((side*.85,-.30-polegar*.5,.62-polegar*.3)).normalized(); d1=Vector((side*(.45-polegar*.5),-.35-polegar*.6,.85)).normalized()
    add('pol1',tube([p,p+d0*.05,p+d0*.085],[.036,.032,.028],12,1,4),skin,h,line=.02); q=p+d0*.085; add('polj',ball(.028,.028,.028,1,12,8),met if tech else skin,h,q,line=0); add('pol2',tube([q,q+d1*.045,q+d1*.078],[.028,.027,.018],12,1,4),skin,h,line=.02); add('pont',ball(.0185,.0185,.0185,1,10,8),skin,h,q+d1*.078,line=0)
    if tech: # linhas nas costas da mão
        def b(x,z): return (x,.0485*math.sqrt(max(.05,1-(x/.125)**4))+.0015,z)
        for pts in ([(-.072,.175),(-.050,.115),(0,.095),(.050,.115),(.072,.175)],[(-.05,.115),(-.062,.05)],[(.05,.115),(.062,.05)],[(0,.095),(0,.045)]):
            for u,v in zip(pts,pts[1:]): add('linha',tube([b(*u),b((u[0]+v[0])/2,(u[1]+v[1])/2),b(*v)],[.0055]*3,6,1,2),seam,h,line=0)
        for x in (-.03,.03): add('slot',ball(.006,.006,.016,1,8,6),seam,h,b(x,.145),line=0)
    return h
def braco(parent,ombro,punho,pole,side,skin,maoM=None,curl=(.15,.12,.15,.2),polegar=.2,tech=True,manga=None,l1=.40,l2=.40,aberto=0,ref=(0,-1,0),ponta=None,esc=1.0):
    seam=mat('b_junta',(.020,.018,.022),.35,.6); met=mat('b_metal',(.17,.18,.21),.28,.95); met2=mat('b_metal2',(.42,.44,.48),.3,.95); inn=glow('b_fio',(.05,.55,1),3.0,.1); edge=mat('b_borda',(.36,.20,.125))
    A,W=Vector(ombro),Vector(punho); E=cot(A,W,l1,l2,pole); W=E+(W-E).normalized()*min((W-E).length,l2)
    r1=lambda t:.088+.022*math.sin(math.pi*min(1,.15+t*.85))-.012*t; r2=lambda t:.073+.030*math.sin(math.pi*min(1,.22+t*.55))**1.5*(1-t*.35)-.018*t
    U=Osso(A,E,ref,r1); F=Osso(E,W,ref,r2)
    if manga:
        add('manga1',sheet(lambda u,v:U.p(v*1.02,2*math.pi*u,.030+.012*math.sin(v*9)),28,10),manga,parent,thick=.02); add('mcot',ball(.128,.128,.128,1,20,14),manga,parent,E,line=.03)
        add('manga2',sheet(lambda u,v:F.p(v*(.90+.10*math.sin(u*2*math.pi*5)*v),2*math.pi*u,.034+.045*v*v),40,14),manga,parent,thick=.02)
    t0=.30 if tech else 0
    add('umero',sheet(lambda u,v:U.p(t0+(1-t0)*v,2*math.pi*u),28,16),skin,parent,line=0 if manga else .034); add('cotovelo',ball(.083,.083,.083,1,20,14),skin,parent,E,line=0 if manga else .034); add('antebraco',F.malha(),skin,parent,line=.034)
    if tech:
        # ombro mecânico exposto: cilindro com aletas e uma chapa de pele por cima
        add('ombro',ball(.115,.115,.115,.9,20,14),met,parent,A,line=.034); add('nucleo',sheet(lambda u,v:U.p(v*.30,2*math.pi*u,-.012),20,4),seam,parent,line=.034)
        for i in range(10): g=i*2*math.pi/10; add('aleta',U.placa(.04,.27,g+.07,g+.50,0,.0),met2 if i%2 else met,parent,line=0,thick=.012)
        add('chapa',U.placa(.05,.24,-.55,.55,.03,.018),skin,parent,line=.012,thick=.014)
        for i in range(16):  # borda dentada entre a peça e a pele
            pass
        add('l',U.linha([(.30,-3.14),(.30,-.9),(.345,-.65),(.345,.65),(.30,.9),(.30,3.14)],.013,0),seam,parent,line=0); add('l',U.linha([(.325,-3.14),(.325,-.95),(.37,-.7),(.37,.7),(.325,.95),(.325,3.14)],.006,0),edge,parent,line=0)
        for g in (-.8,.8): add('s',U.linha([(.52,g),(.60,g)],.008),seam,parent,line=0)
        # cotovelo: moldura em V
        add('l',U.linha([(.97,-1.7),(.90,-.75),(.90,.75),(.97,1.7)],.010),seam,parent,line=0)
        add('l',F.linha([(.05,-3.14),(.05,-1.1),(.13,-.62),(.13,.62),(.05,1.1),(.05,3.14)],.0115),seam,parent,line=0); add('l',F.linha([(.075,-3.14),(.075,-1.15),(.155,-.66),(.155,.66),(.075,1.15),(.075,3.14)],.005),edge,parent,line=0)
        # painel do antebraço
        for g0,g1 in ((-.62,-.045),(.045,.62)):
            if aberto:
                for t0_,t1_ in ((.20,.48),(.52,.80)): add('interno',F.placa(t0_,t1_,g0,g1,0,-.020),met,parent,line=0,thick=.01)
                sg=.52*aberto*(1 if g0>0 else -1); add('painel',F.placa(.20,.80,g0+sg,g1+sg,.03,.012+.050*aberto),skin,parent,line=.012,thick=.014)
            else: add('painel',F.placa(.20,.80,g0,g1,.03,.006),skin,parent,line=0,thick=.010)
        if aberto:
            add('fio',F.linha([(.2,0),(.8,0)],.015,-.002),inn,parent,line=0)
            for t in (.28,.36,.44,.58,.66,.74): add('p',F.linha([(t,-.5),(t,.5)],.010,-.010),met2,parent,line=0)
        for pts in ([(.18,-.68),(.79,-.68),(.835,-.35),(.835,.35),(.79,.68),(.18,.68),(.18,-.68)],[(.18,0),(.835,0)],[(.50,-.68),(.50,.68)]): add('l',F.linha(pts,.0095),seam,parent,line=0)
        for t,g in ((.28,1.25),(.36,1.25),(.60,-1.3),(.66,-1.3)): add('s',F.linha([(t,g),(t+.04,g)],.0075),seam,parent,line=0)
        # punho duplo
        for t,w in ((.90,.012),(.975,.015)): add('l',F.linha([(t,-3.14),(t,-1.0),(t+.022,-.7),(t+.022,.7),(t,1.0),(t,3.14)],w),seam,parent,line=0)
        add('visor',F.placa(.925,.965,-.22,.22,0,.008),met2,parent,line=0,thick=.012)
    add('pulso_',ball(.060*esc,.056*esc,.060*esc,1,16,12),skin,parent,W,line=.02)
    d=(W-E).normalized(); M=maoM or quadro(d,(0,1,0))
    return mao(parent,W+d*.005,M,side,skin,seam,met,curl,polegar,tech,esc,ponta),E,F

def _cores(aceso):
    on='_on' if aceso else ''
    return (mat('q_preto',(.004,.006,.012),.18),mat('q_aco',(.10,.115,.145),.32,.9),mat('q_linha',(.022,.022,.028),.4,.6),
      glow('q_c1'+on,(.05,.55,1) if aceso else (.06,.36,.52),13 if aceso else .75,.05),glow('q_c2'+on,(.02,.25,1) if aceso else (.018,.11,.24),6 if aceso else .8,.05))
def forma(cx,cz,w,h,s,incl,topo=.35,base=1.0,n=40):
    """olho estreito: topo quase reto e inclinado para o nariz, base curva"""
    P=[]
    for i in range(n):
        a=2*math.pi*i/n; x=math.cos(a); z=math.sin(a); z=z*(topo if z>0 else base); P.append((cx+x*w,cz+z*h+incl*(x*s)*w))
    return P
def recorte(cx,cz,w,h,s,incl,topo=.35,base=1.0):
    def lim(x):  # x absoluto -> (zmin,zmax)
        u=max(-1,min(1,(x-cx)/w)); k=math.sqrt(1-u*u); m=cz+incl*(u*s)*w; return m-base*h*k,m+topo*h*k
    return lim
def tira(H,cx,cz,r0,r1,a0,a1,push,m,lim,name='tira',folga=.004):
    n=max(3,int(abs(a1-a0)/.07)); v=[];f=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r in (r0,(r0+r1)/2,r1):
            x=cx+r*math.cos(a); lo,hi=lim(x); v.append(surf(x,min(max(cz+r*math.sin(a),lo+folga),hi-folga),push))
    for i in range(n):
        for k in range(2):
            q=(i*3+k,i*3+k+1,i*3+k+4,i*3+k+3); zs=[v[j][2] for j in q]
            if max(zs)-min(zs)>.0015: f.append(q)
    if f: add(name,mesh(v,f),m,H,line=0,thick=.004)
def sombra_palpebra(H,s,cx,cz,w,h,incl,m):
    P=[(cx-w*1.12,cz-incl*s*w*1.1+h*.02),(cx,cz+h*.52),(cx+w*1.12,cz+incl*s*w*1.1+h*.02),(cx+w*1.05,cz+incl*s*w+h*.34),(cx,cz+h*.80),(cx-w*1.05,cz-incl*s*w+h*.34)]
    patch(P,.030,H,m,'palpebra',thick=.022)
def olho_fenda(H,s,aceso,foco,giro):
    """B: olho negro estreito com íris em anéis finos, quase todo coberto pela pálpebra"""
    blk,aco,lin,c1,c2=_cores(aceso); cx,cz=s*.205,-.015; w,h=.120,.082; inc=.24; lim=recorte(cx,cz,w,h,s,inc)
    patch(forma(cx,cz,w+.013,h+.013,s,inc),.004,H,lin,'cont',thick=.012); patch(forma(cx,cz,w,h,s,inc),.014,H,blk,'globo')
    ix=cx-s*.012; iz=cz-.014
    tira(H,ix,iz,.052,.058,0,2*math.pi,.022,c1,lim)
    for i in range(10): a=giro+i*2*math.pi/10; tira(H,ix,iz,.036,.045,a,a+.40,.022,c1 if i%5==0 else c2,lim)
    tira(H,ix,iz,.0,.014-.005*foco,0,2*math.pi,.022,c1,lim); sombra_palpebra(H,s,cx,cz,w,h,inc,mat('q_palp',(.30,.165,.10)))
def olho_lente(H,s,aceso,foco,giro):
    """C: lente de câmera embutida, com lâminas de diafragma em metal e um único ponto de luz"""
    blk,aco,lin,c1,c2=_cores(aceso); cx,cz=s*.205,-.015; w,h=.108,.092; inc=.22; lim=recorte(cx,cz,w,h,s,inc,.42)
    patch(forma(cx,cz,w+.018,h+.018,s,inc,.42),.004,H,aco,'aro',thick=.018); patch(forma(cx,cz,w,h,s,inc,.42),.018,H,lin,'fundo')
    ix=cx; iz=cz-.010
    for i in range(7):
        a=giro+i*2*math.pi/7; r=.030-.012*foco; p=lambda R,b:(ix+R*math.cos(b),iz+R*math.sin(b)); Q=[p(r,a),p(.100,a+.10),p(.100,a+.80),p(r,a+.90)]
        v=[]
        for x,z in Q: lo,hi=lim(x); v.append(surf(x,min(max(z,lo+.004),hi-.004),.024+.004*(i%2)))
        add('lamina',mesh(v,[(0,1,2,3)]),aco,H,line=.006,thick=.004,smooth=False)
    tira(H,ix,iz,0,.029-.012*foco,0,2*math.pi,.027,blk,lim); tira(H,ix,iz,.0,.009,0,2*math.pi,.032,c1,lim); tira(H,ix,iz,.029-.012*foco,.033-.012*foco,0,2*math.pi,.031,c1,lim)
    sombra_palpebra(H,s,cx,cz,w,h*1.1,inc,mat('q_palp',(.30,.165,.10)))
def olho_corte(H,s,aceso,foco,giro):
    """D: fenda bem fina, olhar de desprezo; só a íris segmentada aparece"""
    blk,aco,lin,c1,c2=_cores(aceso); cx,cz=s*.205,-.030; w,h=.128,.050; inc=.20; lim=recorte(cx,cz,w,h,s,inc,.30)
    patch(forma(cx,cz,w+.010,h+.012,s,inc,.30),.004,H,lin,'cont',thick=.012); patch(forma(cx,cz,w,h,s,inc,.30),.014,H,blk,'globo')
    ix=cx-s*.010; iz=cz-.004
    tira(H,ix,iz,.047,.054,0,2*math.pi,.022,c1,lim)
    for i in range(12): a=giro+i*2*math.pi/12; tira(H,ix,iz,.026,.040,a,a+.34,.022,c1 if i%4==0 else c2,lim)
    sombra_palpebra(H,s,cx,cz,w,h*1.25,inc,mat('q_palp',(.30,.165,.10)))
    # emenda metálica descendo do canto do olho, discreta
    q=[surf(s*x,z,.003) for x,z in ((.235,-.088),(.235,-.150),(.262,-.185),(.262,-.275))]
    for a,b in zip(q,q[1:]): add('emenda',tube([a,[(a[i]+b[i])/2 for i in range(3)],b],[.0055]*3,6,1,2),lin,H,line=0)

# ---- poses anatômicas (s=+1 é o braço esquerdo do personagem, que fica em +X)
def pose_cruz(s):
    """braços cruzados no peito: cada mão perto do ombro oposto, palma no peito, polegar para a cabeça"""
    return dict(p=(-s*.15,-.40-.06*(s>0),.74+.10*(s>0)),d=(-s*.74,-.02,.66),r=(0,-1,0),pole=(s*1,.05,-.55),c=(.30,.28,.30,.36),pol=.1,e=1.2)
def pose_lado(s):
    """braços soltos ao lado do corpo, palmas para dentro"""
    return dict(p=(s*.60,-.16,.36),d=(s*.10,-.12,-1),r=(s*1,.15,0),pole=(s*.6,1,0),c=(.34,.30,.34,.42),pol=.2,e=1.25)
def pose_oferta(s):
    """braços abertos à frente, palmas para a câmera, polegares para fora"""
    return dict(p=(s*.86,-.62,.66),d=(s*.42,-.42,-.80),r=(s*.10,1,-.50),pole=(s*.7,.8,.1),c=(.16,.03,.07,.18),pol=-.35,e=1.5)
def mistura(a,b,t):
    v=lambda x,y:tuple(p+(q-p)*t for p,q in zip(x,y)); return {k:(v(a[k],b[k]) if isinstance(a[k],tuple) else a[k]+(b[k]-a[k])*t) for k in a}
def para_braco(P): return dict(punho=P['p'],pole=P['pole'],maoM=quadro(P['d'],P['r']),curl=P['c'],polegar=P['pol'],esc=P['e'],l1=.45,l2=.48)
