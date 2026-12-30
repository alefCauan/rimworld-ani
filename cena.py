import sys; from chars import *; from ficha import setup,render
def ruinas(seed=3):
    r=random.Random(seed)
    st=mat('pedra',(.075,.075,.10),.7,noise_amt=.4); st2=mat('pedra2',(.045,.045,.065),.6,noise_amt=.4); seam=mat('junta',(.008,.008,.014))
    pale=glow('g_nucleo',(1,.80,.52),4.2,.30); red=glow('g_verm',(1,.05,.03),5,.35); blu=glow('g_azul',(.05,.35,1),5,.35)
    add('fundo_chao',sheet(lambda u,v:((u-.5)*90,-8+v*70,-.16),2,2),seam,line=0)
    add('ceu',sheet(lambda u,v:((u-.5)*160,62,-1+v*70),2,2),mat('ceu',(.02,.02,.03)),line=0)
    # piso de placas grandes, quebrado perto do choque
    for i in range(-11,12):
        for j in range(-3,17):
            x=i*1.7+(j%2)*.85; y=j*1.45; d=math.hypot(x*.8,(y-.2)); crack=max(0,1-d/3.2)
            if abs(x)>9+y*.9: continue
            z=-.09+r.uniform(-.018,.018)+crack*r.uniform(-.10,.05); rot=(crack*r.uniform(-.16,.16)+r.uniform(-.008,.008),crack*r.uniform(-.16,.16),0)
            p=[(-.82,-.69),(.82,-.69),(.82,.69),(-.82,.69)]
            if r.random()<.35+crack*.4: k=r.randrange(4); q=p[k]; p[k]=(q[0]*r.uniform(.55,.9),q[1]*r.uniform(.4,.9))
            add('placa',prism(p,.16),st if r.random()<.6 else st2,None,(x,y,z),(math.pi/2+rot[0],rot[1],0),line=.022 if y<9 else 0,smooth=False)
    # monólitos inclinados com veios de luz
    for x,y,h,w,tilt in [(-6.4,6.2,6.8,1.5,.10),(-9.6,10,10,2.0,-.06),(-4.4,12,8,1.5,-.12),(6.6,6.0,7.4,1.6,-.12),(9.8,10.5,11,2.2,.07),(4.7,12.5,7,1.4,.14),(-13,17,14,2.6,.05),(13,18,15,2.8,-.05),(-7.5,21,11,2,.1),(8,22,12,2,-.08)]:
        m=empty('mono',(x,y,-.3),(0,tilt,r.uniform(-.3,.3)))
        poly=[(-w/2,0),(w/2,0),(w*.46,h*.86),(w*.12,h),(-w*.2,h*.93),(-w*.44,h*.97)]
        add('mono',prism(poly,w*.7),st if r.random()<.5 else st2,m,line=.05,smooth=False,bevel=.05)
        g=red if x<0 else blu
        for s in (-.24,.10):
            z=h*.12
            while z<h*.8:
                l=r.uniform(.3,1.3); 
                if r.random()<.72: add('veio',prism([(-.028,0),(.028,0),(.028,l),(-.028,l)],.03),g,m,(s*w,-w*.355,z),line=0,smooth=False)
                if r.random()<.45: add('veio',prism([(0,0),(w*.2,0),(w*.2,.05),(0,.05)],.03),g,m,(s*w,-w*.355,z+l),line=0,smooth=False)
                z+=l+r.uniform(.12,.4)
    # anel archotech partido com um "olho" no centro
    A=empty('anel',(0,20,9.6),(0,.18,0))
    for a0,a1,R in [(.15,1.1,5.6),(1.22,2.35,5.6),(2.55,3.0,5.75),(3.25,4.1,5.6),(4.9,5.9,5.65)]:
        n=10; pts=[(R*math.cos(a0+(a1-a0)*i/n),R*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]+[((R+.95)*math.cos(a1-(a1-a0)*i/n),(R+.95)*math.sin(a1-(a1-a0)*i/n)) for i in range(n+1)]
        add('seg',prism(pts,.9),st2,A,line=.07,smooth=False); add('segluz',torus(R+.47,.05,24,6,a0+.08,a1-.08),pale,A,(0,-.5,0),line=0)
    add('olho',ball(1.35,.3,1.35,1,40,20),pale,A,line=0); add('fenda',prism([(0,1.1),(.22,0),(0,-1.1),(-.22,0)],.2),st2,A,(0,-.35,0),line=0,smooth=False)
    for R,w in ((2.1,.05),(2.6,.03)): add('orb',torus(R,w,48,6,r.uniform(0,2),r.uniform(5,6.6)),pale,A,line=0)
    # destroços suspensos pela energia
    for i in range(70):
        s=r.choice([.05,.08,.12,.2,.32]); a=r.uniform(0,6.28); d=r.uniform(1.1,6); x=d*math.cos(a); y=d*math.sin(a)*.8+1.0
        if y<-1.6 or (abs(x)<3 and y<.9 and s>.1): continue
        fl=r.random()<.55; z=r.uniform(.2,3.4) if fl else s*.4
        P=[(s*r.uniform(.6,1)*math.cos(t),s*r.uniform(.6,1)*math.sin(t)) for t in [k*1.047 for k in range(6)]]
        add('pedra',prism(P,s*r.uniform(.7,1.3)),st,None,(x,y,z),(r.uniform(0,6),r.uniform(0,6),0),line=.018,smooth=False)
def look(cam,tgt): return
def confronto():
    ruinas()
    a=empty('A',(-2.12,-.22,.42),(0,0,.86)); b=empty('B',(2.02,.05,.30),(0,0,-.72))
    varan(a,lean=.42,headrot=(-.40,0,-.30),wind=(-.4,1.0),hands=[((-.72,.02,.78),(.9,-.2,-.3)),((.10,-1.66,1.16),(.25,.1,-.35))])
    stellarch(b,lean=-.05,headrot=(.08,0,.30),wind=(.5,.9),arm=0,hands=[((-.55,-1.22,1.28),(0,0,0)),((.78,-.12,.72),(.5,.5,0))])
    # ponto de choque: escudo psíquico em ondas
    c=Vector((.02,-1.02,1.66)); q=empty('choque',c,(0,0,1.15)); r=random.Random(5)
    cy=glow('e_anel',(.12,.55,1),7,.1); cyf=glow('e_disco',(.05,.30,1),.9,0,.22); wh=glow('e_bco',(1,.9,.85),14,0); rd=glow('e_verm',(1,.06,.03),14,0)
    for R,w in ((.34,.022),(.62,.016),(.95,.012),(1.30,.007)):
        for k in range(3): a0=k*2.094+R*3; add('onda',torus(R,w,40,6,a0,a0+1.75),cy,q,(0,-R*.10,0),line=0)
    add('disco',ball(1.2,.02,1.2),cyf,q,line=0)
    add('flash',ball(.085,.07,.085),wh,q,line=0)
    for i in range(46):
        d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); s=r.uniform(.2,.5); l=r.uniform(.12,.5)*(1.4 if i%5==0 else .8); p=c+d*s
        add('faisca',tube([p,p+d*l*.5,p+d*l],lambda t:.016*(1-t)+.002,5),cy if d.x>-.1 else rd,None,line=0)
    # luzes: vermelho de um lado, azul do outro, recorte por trás
    light('AREA',(-5.2,-3.6,3.6),(1,.34,.24),230,1.8,(-1.9,0,1.4)); light('AREA',(-3.8,3.2,3.6),(1,.07,.03),1500,1.6,(-1.9,0,1.5))
    light('AREA',(5.2,-3.8,4.2),(.45,.66,1),230,1.8,(1.9,0,1.4)); light('AREA',(4.0,3.0,3.8),(.12,.42,1),1500,1.6,(1.9,0,1.5))
    light('POINT',tuple(c+Vector((0,-.25,0))),(.65,.80,1),90,.25); light('AREA',(0,-7,3.2),(.85,.78,.95),75,4,(0,0,1.3)); light('AREA',(0,14,9),(1,.8,.6),900,5,(0,3,0))
def retrato(qual):
    ruinas(8)
    a=empty('A',(0,0,.12),(0,0,.30 if qual=='v' else -.30))
    if qual=='v': varan(a,lean=.10,headrot=(-.06,0,-.12),wind=(-.7,.5),hands=[((-.70,-.42,.95),(.1,0,-.2)),((.72,-.42,1.15),(0,0,.2))]); k,f,s=((1,.62,.52),(1,.06,.03),-1)
    else: stellarch(a,headrot=(.03,0,.12),wind=(.5,.5),arm=0,hands=[((-.98,-.45,1.35),(0,0,0)),((.72,-.35,.85),(.1,.1,.1))]); k,f,s=((.70,.82,1),(.10,.42,1),1)
    light('AREA',(s*2.6,-4,3.6),k,190,1.0,(0,0,1.7)); light('AREA',(-s*3,2.6,3.4),f,1100,1.4,(0,0,1.4)); light('AREA',(s*3,2.6,3.0),f,700,1.4,(0,0,1.4)); light('AREA',(0,-6,1),(.8,.75,.9),40,4,(0,0,1.2))
    camera((0,-6.4,1.35),(0,0,1.52),58)
if __name__=='__main__':
    q=sys.argv[1]
    if len(sys.argv)>2:
        reset(); setup(480,600,14) if q=='r' else setup(960,1200,24); retrato(sys.argv[2]); render(f'/tmp/ret_{sys.argv[2]}.exr'); sys.exit()
    reset(); w,h,s=(960,540,14) if q=='r' else (1920,1080,24); setup(w,h,s); confronto()
    camera((-.15,-7.2,.95),(.02,0,1.72),37,.05); render('/tmp/conf.exr')
