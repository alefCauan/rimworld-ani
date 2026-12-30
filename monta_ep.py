"""monta as cenas 1 a 4. uso: monta_ep.py saida [altura]"""
import sys,os,glob,subprocess,numpy as np,cv2; from linha import *; from ui import f; from PIL import Image,ImageDraw
out=sys.argv[1]; H=int(sys.argv[2]) if len(sys.argv)>2 else 1080; W=H*16//9; S=H/720
def le(p,i):
    q=f't/{p}{i:04d}.jpg'
    if not os.path.exists(q):
        c=sorted(glob.glob(f't/{p}*.jpg'),key=lambda z:abs(int(z[-8:-4])-i)); 
        if os.environ.get('TESTE') is None: raise SystemExit('falta '+q)
        if not c: return np.zeros((H,W,3),np.float32)
        q=c[0]
    x=cv2.imread(q)[:,:,::-1].astype(np.float32)/255; return x if x.shape[0]==H else cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
def texto(fr,g,al):
    if al<=0: return fr
    o=Image.new('RGBA',(W,H)); g(ImageDraw.Draw(o)); o=np.asarray(o,np.float32)/255; a=o[:,:,3:]*al; return fr*(1-a)+o[:,:,:3]*a
def cen(D,y,t,fo,**k): D.text(((W-D.textlength(t,font=fo))/2,y),t,font=fo,**k)
def barra(p):
    def d(D):
        cen(D,600*S,'Varan-Dur',f(19*S,'SemiBold'),fill=(245,240,240,255),stroke_width=int(2*S),stroke_fill=(8,4,8,255)); x=(W-300*S)/2; D.rectangle((x,630*S,x+300*S,660*S),fill=(17,20,27,235),outline=(70,76,90,255),width=max(1,int(S))); D.rectangle((x+3*S,633*S,x+3*S+294*S*p/100,657*S),fill=(120,18,26,255)); cen(D,636*S,f'Deathrest {int(p)}%',f(15*S,'SemiBold'),fill=(245,240,240,255))
    return d
def msg(t): return lambda D:D.text((26*S,24*S),t,font=f(24*S),fill=(242,242,242,255),stroke_width=int(2*S),stroke_fill=(6,4,6,255))
def titulo(D):
    fo=f(62*S,'Bold'); sp=16*S; t='DEATHREST'; x=(W-sum(D.textlength(c,font=fo)+sp for c in t)+sp)/2
    for c in t: D.text((x,H/2-48*S),c,font=fo,fill=(205,24,28,255)); x+=D.textlength(c,font=fo)+sp
clip=lambda a,b,x:max(0,min(1,(x-a)/(b-a)))
yy=np.arange(H)[:,None,None]
def visor(fr,i):
    l=fr.max(2,keepdims=True); hot=np.clip(fr[...,:1]-fr[...,1:2]*1.2,0,1); fr=l*np.array([.16,.62,1.0],np.float32)*1.15+hot*np.array([.1,.25,.35],np.float32); fr=fr*(1-.16*((yy//int(2*S))%2))+.035*np.array([.1,.6,1],np.float32); z=clip(16,24,i)
    def g(D):
        c=(120,225,255,255); w=max(1,int(2*S)); r=(150+110*z)*S; cx,cy=W/2,(300-40*z)*S; b=34*S
        for sx in (-1,1):
            for sy in (-1,1): X,Y=cx+sx*r*1.15,cy+sy*r*.8; D.line((X,Y,X-sx*b,Y),fill=c,width=w); D.line((X,Y,X,Y-sy*b),fill=c,width=w)
        for k in range(48): a=k*np.pi/24+i*.03; R0,R1=330*S,(338 if k%4 else 350)*S; D.line((W/2+R0*np.cos(a),H/2+R0*np.sin(a),W/2+R1*np.cos(a),H/2+R1*np.sin(a)),fill=(90,190,235,150),width=w)
        L=[('Varan-Dur',4),('Body heat: none',14),('Heartbeat: none',26)]
        for k,(t,a) in enumerate(L):
            n=int(max(0,i-a)*1.6); 
            if n>0: D.text((60*S,(470+k*42)*S),t[:n],font=f((30 if k==0 else 24)*S,'SemiBold'),fill=(255,96,88,255) if k==2 else c)
    return texto(fr,g,1)
P2=[('D',96),('E',84),('F',192),('H',108),('I',96),('J',60),('K',60),('L',66),('M',84)]
def quadros():
    N1=int(round(DUR*24)); fB=int(round(TB*24)); fC=int(round(TC*24)); Z=np.zeros((H,W,3),np.float32)
    for i in range(N1):
        fr=Z; c=i-fC
        if i<A_N: fr=le('A',i)*clip(0,22,i)
        elif fB<=i<fB+B_N: fr=le('B',i-fB)
        elif 0<=c<C_N: fr=le('C',c)
        if i<A_STOP+20: fr=texto(fr,barra(97+3*clip(10,A_STOP-16,i)),clip(14,34,i)*(1-clip(A_STOP+8,A_STOP+20,i)))
        if 0<=c<C_N: fr=texto(fr,msg('Varan-Dur has awakened.'),clip(116,122,c))
        if c>=C_N: fr=texto(fr,titulo,clip(8,22,c-C_N)*(1-clip(44,56,c-C_N)))
        yield fr
    for p,n in P2:
        for i in range(n):
            fr=le(p,i)
            if p=='D': fr=fr*clip(0,18,i)
            if p=='E': fr=fr*(1-clip(74,84,i))
            if p=='F': fr=fr*clip(0,12,i)
            if p=='I': fr=fr+.75*np.exp(-i/2.2); fr=texto(fr,msg('The Stellarch has arrived.'),clip(66,72,i))
            if p=='H': fr=fr+.9*clip(99,107,i)**2*np.array([.75,.9,1],np.float32)
            if p=='K': fr=visor(fr,i)
            yield fr
    for i in range(38): yield Z
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','/tmp/ep.wav','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE); rg=np.random.default_rng(1); n=0
for fr in quadros():
    if fr.max()>.02: fr=fr+rg.normal(0,.004,(H,W,1)).astype(np.float32)
    p.stdin.write((np.clip(fr,0,1)[:,:,::-1]*255+.5).astype(np.uint8).tobytes()); n+=1
p.stdin.close(); assert p.wait()==0; print('ok',n/24)
