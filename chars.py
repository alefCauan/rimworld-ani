from kit import *
from kit import _cache
HX,HY,HZ=.56,.50,.53
def surf(x,z,push=0):
    """ponto na frente do rosto (local da cabeça)"""
    e=.92; t=1-.10*max(0,-z)/HZ; sp=min(1,(abs(z)/HZ))**(1/e); cp=math.sqrt(max(1e-6,1-sp*sp)); c=min(1,(abs(x)/(t*HX*cp**e))**(1/e)); return (x,-HY*cp**e*math.sqrt(max(0,1-c*c))**e-push,z)
def headmesh(): 
    return ball(HX,HY,HZ,.92,48,28,lambda x,y,z:(x*(1-.10*max(0,-z)/HZ),y,z))
def patch(poly,push,head,m,name,line=0,thick=.012):
    """forma plana colada na curva do rosto; poly em XZ"""
    # triangula em leque com subdivisão radial
    cx=sum(p[0] for p in poly)/len(poly); cz=sum(p[1] for p in poly)/len(poly); R=5; v=[surf(cx,cz,push)];f=[];n=len(poly)
    for r in range(1,R+1):
        for x,z in poly: v.append(surf(cx+(x-cx)*r/R,cz+(z-cz)*r/R,push))
    for i in range(n): f.append((0,1+i,1+(i+1)%n))
    for r in range(R-1):
        for i in range(n): a=1+r*n+i;b=1+r*n+(i+1)%n; f.append((a,a+n,b+n,b))
    return add(name,mesh(v,f),m,head,line=line,thick=thick)
def ell(cx,cz,rx,rz,rot=0,n=28,cut=None):
    P=[]
    for i in range(n):
        a=2*math.pi*i/n; x=rx*math.cos(a); z=rz*math.sin(a)
        if cut is not None: z=min(z,cut(x))
        P.append((cx+x*math.cos(rot)-z*math.sin(rot),cz+x*math.sin(rot)+z*math.cos(rot)))
    return P
def claw_hand(parent,loc,rot,skin,nail,side=1,spread=1.0,name='mao'):
    h=empty(name,loc,rot,parent)
    add('palma',ball(.17,.15,.16,.95,24,14),skin,h)
    for k in range(4):
        a=(-.55+k*.37)*spread
        b=Vector((math.sin(a)*.12,-.10,math.cos(a)*.10)); d=Vector((math.sin(a)*1.0,-.75,math.cos(a)*.9)).normalized()
        m=b+d*.15; t=m+(d+Vector((0,-.9,-.55))).normalized()*.17
        add('dedo',tube([b,b+d*.08,m],[.055,.055,.045],10),skin,h,line=.022)
        add('garra',tube([m-d*.03,m+(t-m)*.5+d*.03,t],lambda q:.047*(1-q)**.8,9),nail,h,line=.02)
    a=side*1.35; b=Vector((math.sin(a)*.13,-.06,-.02)); d=Vector((math.sin(a),-.5,.25)).normalized()
    add('polegar',tube([b,b+d*.07,b+d*.12],[.05,.05,.04],10),skin,h,line=.022)
    add('garra',tube([b+d*.09,b+d*.17+Vector((0,-.03,0)),b+d*.2+Vector((0,-.12,-.04))],lambda q:.042*(1-q)**.8,9),nail,h,line=.02)
    return h
def varan(root,lean=0,headrot=(0,0,0),hands=None,wind=(.9,.9),mouth='rosnar',arms=None,olhos=1,capa=True,veias=True):
    """Varan-Dur: explorador transformado. Pálido, cabelo negro, casaco rasgado, espinhos nas costas."""
    skin=mat('v_pele',(.62,.55,.56)); coat=mat('v_casaco',(.17,.018,.026),noise_amt=.35); coat2=mat('v_forro',(.42,.02,.03)); hair=mat('v_cabelo',(.022,.016,.026),.55)
    shirt=mat('v_camisa',(.10,.085,.09)); bone=mat('v_osso',(.70,.60,.50),.6); gold=mat('v_metal',(.45,.27,.10),.4,.7); nail=mat('v_garra',(.13,.115,.14),.3); eye=glow('v_olho',(1,.045,.02),16,.15); dark=mat('v_boca',(.03,.004,.008)); fang=mat('v_presa',(.95,.9,.85))
    vein=glow('v_veia',(1,.03,.02),2.2,.2)
    R=empty('Varan',parent=root); T=empty('tronco',(0,0,0),(lean,0,0),R)
    add('corpo',lathe([(0,.02,.02),(.02,.16,.14),(.12,.23,.20),(.45,.30,.25),(.85,.36,.29),(1.08,.33,.27),(1.24,.18,.17),(1.34,.14,.14)],36),shirt,T)
    rnd=random.Random(4); jag=[rnd.uniform(-.16,.20) for _ in range(60)]
    def hem(a):
        k=a*5.2; i=int(k)%60; s=k-int(k); tri=abs(s*2-1); return -.10*tri+jag[i]*.8
    A0=-math.pi/2+.42; A1=A0+2*math.pi-.84
    add('casaco',lathe([(.16,.50,.46),(.35,.46,.41),(.62,.43,.36),(.9,.43,.35),(1.08,.41,.33),(1.2,.27,.24)],64,A0,A1,hem),coat,T,thick=.045)
    for s in (-1,1): # lapelas e gola alta
        add('lapela',sheet(lambda u,v,s=s:(s*(.13+.15*u*(1-.5*v)),-(.30+.05*math.sin(u*3)-.03*v)-.015,1.18-.58*v-.10*u),6,8),coat2,T,thick=.03)
    add('gola',lathe([(1.14,.27,.23),(1.26,.33,.29),(1.42,.42,.36),(1.50,.47,.40)],40,-math.pi/2+.75,-math.pi/2+2*math.pi-.75),coat2,T,thick=.04)
    add('cinto',torus(.40,.035,48,8),gold,T,(0,0,.60),(math.pi/2,0,0),(1,.84,1),line=.02)
    add('medalhao',ball(.09,.035,.09),gold,T,(0,-.36,.98),line=.02); add('gema',ball(.042,.025,.042),glow('v_gema',(1,.04,.02),7,.2),T,(0,-.392,.98),line=0)
    add('corrente',tube([(-.14,-.27,1.2),(-.06,-.335,1.06),(0,-.35,1.02),(.06,-.335,1.06),(.14,-.27,1.2)],[.013]*5,6),gold,T,line=.012)
    # capa rasgada ao vento
    wx,wy=wind
    def cape(u,v):
        x=(u-.5)*(.72+.75*v); w=math.sin(u*9+v*5)*.10*v+math.sin(u*17+1)*.05*v
        tear=0
        if v>.6: tear=(.5+.5*math.sin(u*31))*(v-.6)*.9
        L=1.45*(v-tear*.6)
        return (x+wx*.22*L*L, .30+wy*L*.62+w+ (abs(u-.5)*-.25), 1.24-L*.62+.12*math.sin(v*4+u*4)*v)
    if capa: add('capa',sheet(cape,64,28),coat,T,thick=.03)
    # espinhos dorsais
    for k,(z,l) in enumerate([(1.16,.42),(.98,.55),(.80,.46)]):
        for s in (-1,1):
            add('espinho',tube([(s*.16,.27,z),(s*.30,.45+l*.2,z+l*.35),(s*(.36+l*.15),.50+l*.35,z+l*1.0)],lambda q:.062*(1-q)**.75,9),bone,T,line=.022)
    # cabeça
    H=empty('cabeca',(0,-.02,1.72),headrot,T); add('rosto',headmesh(),_cache.get('v_pele_rosto',skin),H)
    for s in (-1,1):
        add('orelha',tube([(s*.50,.02,-.02),(s*.63,.05,.07),(s*.72,.09,.25)],lambda q:.10*(1-q)**.7,10,.55),_cache.get('v_pele_rosto',skin),H,line=.025)
        # olheira, olho afiado e brilho
        patch(ell(s*.215,-.005,.155,.115 if olhos else .085,s*.18),.004,H,mat('v_olheira',(.17,.03,.055)) if olhos else mat('v_olheira2',(.14,.09,.12)),'olheira')
        brow=lambda x,s=s:.012+(x*s)*.42
        if olhos:
            patch(ell(s*.215,-.012,.112,.075,0,28,brow),.014,H,eye,'olho'); patch(ell(s*.20,-.022,.018,.045),.030,H,dark,'pupila',thick=.006)
        else: patch([(s*.10,-.03),(s*.21,-.055),(s*.32,-.03),(s*.32,-.046),(s*.21,-.075),(s*.10,-.046)],.014,H,dark,'palpebra')
        patch([(s*.07,.055),(s*.12,.085),(s*.26,.150),(s*.39,.185),(s*.36,.125),(s*.22,.075),(s*.09,.018)],.03,H,hair,'sobrancelha',thick=.03)
        # veias
        if olhos and veias:
          for q in ([(s*.30,-.10),(s*.33,-.18),(s*.30,-.25)],[(s*.38,-.06),(s*.43,-.13),(s*.41,-.2)]):
              add('veia',tube([surf(x,z,.004) for x,z in q],lambda t:.009*(1-t*.8),6),vein,H,line=0)
    if mouth=='rosnar':
        patch([(-.17,-.20),(-.09,-.185),(0,-.20),(.09,-.185),(.17,-.20),(.13,-.30),(.05,-.345),(-.05,-.345),(-.13,-.30)],.008,H,dark,'boca',line=0)
        for x,l in ((-.105,.095),(.105,.095),(-.05,.04),(0,.035),(.05,.04)):
            w=.026 if l>.05 else .022; patch([(x-w,-.196),(x+w,-.196),(x,-.196-l)],.022,H,fang,'presa',thick=.014)
        for x,l in ((-.075,.06),(.075,.06)): patch([(x-.018,-.322),(x+.018,-.322),(x,-.322+l)],.022,H,fang,'presa',thick=.012)
    if mouth=='sorriso':
        T_=[]; n=11
        arco=lambda x:-.285+1.15*x*x
        for i in range(n):
            x=(i-(n-1)/2)*.041; w=.0175; f_=abs(i-(n-1)/2) in (2,); u=arco(x)
            patch([(x-w,u+.026),(x+w,u+.026),(x+w*.85,u+.002),(x,u-(.050 if f_ else .012)),(x-w*.85,u+.002)],.014,H,fang,'dente_c',thick=.012)
            patch([(x-w,u-.034),(x+w,u-.034),(x+w*.55,u-.018),(x,u-.008 if not f_ else u-.026),(x-w*.55,u-.018)],.012,H,fang,'dente_b',thick=.010)
    if mouth=='sereno': patch([(-.10,-.262),(-.05,-.244),(.05,-.244),(.10,-.262),(.092,-.275),(.05,-.259),(-.05,-.259),(-.092,-.275)],.010,H,dark,'boca')
    # cabelo: touca com bico de viúva + mechas para trás
    def cap(x,y,z): 
        return (x*1.075,y*1.075+.012,z*1.075)
    v=[];f=[];nu=64;nv=16
    for j in range(nv+1):
        for i in range(nu):
            th=2*math.pi*i/nu; fr=max(0,-math.sin(th)); c=math.cos(th)
            low=-.30*(1-fr**.7)+ (.30+.10*(1-abs(math.exp(-(c/.16)**2)))*1.0)*fr**.7 - .16*math.exp(-(c/.13)**2)*fr
            z0=low; z=z0+(HZ*1.07-z0)*(j/nv); k=math.sqrt(max(0,1-(z/(HZ*1.075))**2)); v.append((HX*1.075*k*c,HY*1.085*k*math.sin(th)+.012,z))
    for j in range(nv):
        for i in range(nu): a=j*nu+i;b=j*nu+(i+1)%nu; f.append((a,b,b+nu,a+nu))
    add('touca',mesh(v,f),hair,H,thick=.03)
    rr=random.Random(9)
    for i in range(26):
        t=i/25; a=-.35+math.pi*1.0*t+.35*0; a=math.pi*(-.04+1.08*t); lay=i%3
        z=[.33,.12,-.10][lay]; k=math.sqrt(1-(z/.58)**2); b=Vector((HX*k*math.cos(a),HY*k*abs(math.sin(a))*(1 if math.sin(a)>0 else -.3),z))
        out=Vector((b.x*.5+wx*.35,.55+wy*.25,.12-.12*lay)); L=rr.uniform(.55,.95)
        p1=b*1.0; p2=b+out*L*.45+Vector((0,0,.10)); p3=b+out*L*1.0+Vector((rr.uniform(-.1,.1),0,-.06-lay*.07+rr.uniform(-.05,.1)))
        add('mecha',tube([p1*.86,p2,p3],lambda q:.115*(1-q)**.7+.0,9,.7),hair,H,line=.022)
    for s,l in ((-1,.34),(1,.22)): # mechas da testa
        add('franja',tube([(s*.05,-.44,.40),(s*.22,-.60,.36),(s*(.36+l*.3),-.53,.16),(s*(.42+l*.3),-.50,.0)],lambda q:.075*(1-q)**.7,9,.6),hair,H,line=.022)
    import corpo
    A=arms or [dict(punho=(-.60,-.35,.62),pole=(-1,.4,0)),dict(punho=(.60,-.35,.62),pole=(1,.4,0))]
    for s,k in zip((-1,1),A): corpo.braco(R,(s*.38,.02,1.05),side=(k.pop('side',0),-s)[1],skin=skin,tech=False,manga=coat,ponta=nail,**{'esc':1.12,**k})
    return R,T,H
def archo_hand(parent,loc,rot,name='mao',open_=True,side=1):
    met=mat('s_archo',(.12,.14,.19),.22,.95); cy=glow('s_ciano',(.06,.55,1),13,.15); gold=mat('s_ouro',(.80,.50,.16),.32,.85)
    h=empty(name,loc,rot,parent); add('palma',ball(.17,.13,.17,.8,24,14),met,h)
    add('moldura',prism([(0,.125),(.05,0),(0,-.125),(-.05,0)],.04),gold,h,(0,-.115,-.01),smooth=False,line=.012); add('fenda',prism([(0,.095),(.028,0),(0,-.095),(-.028,0)],.05),cy,h,(0,-.122,-.01),smooth=False,line=0)
    for s_ in (-1,1): add('sulco',tube([(s_*.06,-.125,-.05),(s_*.11,-.105,.0),(s_*.10,-.10,.08)],[.009]*3,6),cy,h,line=0)
    for k in range(4):
        a=-.5+k*.33; b=Vector((math.sin(a)*.14,-.02,math.cos(a)*.15)); d=Vector((math.sin(a)*.8,-.12 if open_ else -.9,math.cos(a))).normalized()
        add('falange',tube([b,b+d*.10],[.047,.043],8),met,h,line=.02); add('junta',ball(.032,.032,.032,1,12,8),cy,h,b+d*.115,line=0)
        d2=(d+Vector((0,-.45,0))).normalized(); add('ponta',tube([b+d*.125,b+d*.125+d2*.09],[.042,.02],8),met,h,line=.02)
    a=side*1.35; b=Vector((math.sin(a)*.15,-.03,0)); d=Vector((math.sin(a),-.3,.5)).normalized(); add('polegar',tube([b,b+d*.13],[.046,.028],8),met,h,line=.02)
    return h
def stellarch(root,lean=0,headrot=(0,0,0),arms=None,wind=(-.5,.8),aceso=False,foco=0,giro=0):
    """Stellarch: manto imperial azul-noite, marfim e ouro; coroa estelar; olhos, mãos e braço archotech."""
    skin=mat('s_pele',(.47,.27,.165)); robe=mat('s_manto',(.022,.042,.16),noise_amt=.25); ivory=mat('s_marfim',(.66,.62,.54)); gold=mat('s_ouro',(.80,.50,.16),.32,.85); hair=mat('s_cabelo',(.03,.028,.045),.5)
    cy=glow('s_ciano',(.06,.55,1),13,.15); met=mat('s_archo',(.12,.14,.19),.22,.95); dark=mat('s_escuro',(.02,.02,.035))
    R=empty('Stellarch',parent=root); T=empty('tronco',(0,0,0),(lean,0,0),R)
    add('tunica',lathe([(-.02,.40,.36),(.10,.385,.345),(.45,.34,.28),(.85,.355,.28),(1.08,.33,.26),(1.24,.19,.17),(1.34,.15,.15)],40),robe,T)
    add('barra',lathe([(-.03,.415,.375),(.06,.405,.365)],48),gold,T,thick=.03,line=.02)
    A0=-math.pi/2+.50; A1=A0+2*math.pi-1.0
    flare=lambda a:-.03*math.sin(a*9)
    add('manto',lathe([(-.10,.64,.60),(.10,.58,.53),(.45,.49,.42),(.85,.45,.37),(1.08,.42,.34),(1.22,.27,.24)],72,A0,A1,flare),ivory,T,thick=.045)
    for a in (A0,A1): # galões dourados na abertura
        c,s=math.cos(a),math.sin(a)
        add('galao',tube([(x*c,y*s-.015,z) for z,x,y in [(-.10,.65,.61),(.10,.59,.54),(.45,.50,.43),(.85,.46,.38),(1.08,.43,.35),(1.2,.29,.26)]],[.032]*6,8),gold,T,line=.016)
    add('faixa',torus(.375,.05,48,8),ivory,T,(0,0,.62),(math.pi/2,0,0),(1,.80,1.0),line=.02)
    add('broche',prism([(0,.15),(.045,.045),(.13,0),(.045,-.045),(0,-.15),(-.045,-.045),(-.13,0),(-.045,.045)],.05),gold,T,(0,-.36,.62),smooth=False,line=.02); add('gema',ball(.04,.03,.04),cy,T,(0,-.40,.62),line=0)
    # estola com glifos
    for s in (-1,1):
        add('estola',sheet(lambda u,v,s=s:(s*(.10+.11*u),-(.245+.10*(1-abs(v-.35))*.6)-.035,1.20-.50*v),4,8),gold,T,thick=.025,line=.018)
    # ombreiras em camadas
    for s in (-1,1):
        for k in range(3):
            add('ombreira',ball(.22-.030*k,.27-.03*k,.085,.8,28,12),[ivory,gold,robe][k],T,(s*(.36-.05*k),.0,1.15+.065*k),(0,s*(.36-.05*k),0),line=.025)
    add('gola',lathe([(1.18,.25,.22),(1.28,.40,.36),(1.44,.62,.56),(1.56,.72,.66)],44,-math.pi/2+1.35,-math.pi/2+2*math.pi-1.35),ivory,T,thick=.04)
    add('gola_ouro',tube([(.725*math.cos(a),.665*math.sin(a),1.565) for a in [-math.pi/2+1.35+(2*math.pi-2.7)*i/14 for i in range(15)]],[.025]*15,7,1,3),gold,T,line=.014)
    wx,wy=wind
    def cape(u,v):
        L=1.75*v; return ((u-.5)*(.8+.75*v)+wx*.16*L*L,.33+wy*.42*L+math.sin(u*12+v*4)*.07*v-abs(u-.5)*.25,1.18-L*.68+.10*math.sin(v*3+u*3)*v)
    add('capa',sheet(cape,56,26),mat('s_capa',(.05,.03,.20),noise_amt=.2),T,thick=.03)
    # cabeça
    H=empty('cabeca',(0,-.02,1.74),headrot,T); add('rosto',headmesh(),skin,H)
    import corpo
    for s in (-1,1):
        corpo.olho_mec(H,s,aceso,foco,giro)
        patch([(s*.050,.028),(s*.19,.098),(s*.375,.135),(s*.385,.095),(s*.20,.046),(s*.062,-.022)],.040,H,hair,'sobrancelha',thick=.034)
    patch([(-.105,-.252),(-.05,-.232),(.05,-.232),(.105,-.252),(.098,-.266),(.05,-.248),(-.05,-.248),(-.098,-.266)],.012,H,dark,'boca')
    v=[];f=[];nu=64;nv=16 # cabelo prateado curto
    for j in range(nv+1):
        for i in range(nu):
            th=2*math.pi*i/nu; fr=max(0,-math.sin(th)); z0=-.22+(.50)*fr**.55; z=z0+(HZ*1.07-z0)*(j/nv); k=math.sqrt(max(0,1-(z/(HZ*1.075))**2)); v.append((HX*1.07*k*math.cos(th),HY*1.08*k*math.sin(th)+.012,z))
    for j in range(nv):
        for i in range(nu): a=j*nu+i;b=j*nu+(i+1)%nu; f.append((a,b,b+nu,a+nu))
    add('cabelo',mesh(v,f),hair,H,thick=.03)
    # diadema fino + estilhaços archotech flutuando
    K=empty('diadema',(0,.01,.24),(-.10,0,0),H)
    add('aro',lathe([(-.028,.555,.515),(.028,.558,.518)],56),gold,K,thick=.035,line=.02)
    add('testa',prism([(0,.20),(.075,.03),(0,-.10),(-.075,.03)],.05),gold,K,(0,-.555,.03),(-.12,0,0),smooth=False,line=.02); add('gema_c',prism([(0,.11),(.032,.025),(0,-.05),(-.032,.025)],.05),cy,K,(0,-.585,.03),(-.12,0,0),line=0)
    for i in range(7):
        a=(i-3)*.40; l=[.16,.22,.30,.44,.30,.22,.16][i]; r=.80+(.06 if i==3 else 0)
        g=empty('estilhaco',(r*math.sin(a),.06,r*math.cos(a)-.22),(0,a,0),K); w=l*.24
        add('estilhaco',prism([(0,l*.62),(w,l*.12),(w*.45,-l*.38),(-w*.45,-l*.38),(-w,l*.12)],.07),met if i%2 else gold,g,smooth=False,line=.022)
        add('fio',prism([(0,l*.40),(w*.22,l*.08),(0,-l*.26),(-w*.22,l*.08)],.085),cy,g,smooth=False,line=0)
    A=arms or [dict(punho=(-.62,-.30,.50),pole=(-1,.3,0)),dict(punho=(.62,-.30,.50),pole=(1,.3,0))]
    for s,k in zip((-1,1),A): corpo.braco(R,(s*.47,0,1.06),side=(k.pop('side',0),-s)[1],skin=skin,**k)
    return R,T,H
