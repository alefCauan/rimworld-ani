"""trilha sintetizada: coração, bombas, vácuo, garra, fumaça e o despertar"""
import numpy as np; from scipy.signal import butter,sosfilt,fftconvolve; from scipy.io import wavfile
from linha import *
SR=48000; n=int(DUR*SR); L=np.zeros((n,2)); rg=np.random.default_rng(4)
def fil(x,a,b=None,o=2):
    s=butter(o,a if b is None else [a,b],'low' if b is None else 'band',fs=SR,output='sos'); return sosfilt(s,x)
def alto(x,a): return sosfilt(butter(2,a,'high',fs=SR,output='sos'),x)
def poe(x,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,n-i)]; L[i:i+len(x),0]+=x*g*(1-max(0,pan)); L[i:i+len(x),1]+=x*g*(1+min(0,pan))
def T(d): return np.arange(int(d*SR))/SR
def tum(f0=62,f1=36,d=.38):
    t=T(d); f=f1+(f0-f1)*np.exp(-t*22); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*11)*(1-np.exp(-t*400))+.25*fil(rg.normal(size=len(t)),180)*np.exp(-t*30)
def eco(x,d=2.6,br=2600,mol=.35):
    t=T(d); ir=fil(rg.normal(size=len(t)),br)*np.exp(-t*2.6/d*2.2); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(len(ir)-1)]); return y+mol*fftconvolve(x,ir) 
# coração + sangue passando nos tubos
t=np.arange(0,A_STOP/24,1/SR); fa=fase(t); 
for k in range(1,int(fa[-1])+1):
    for of,g in ((.08,1),(.32,.6)):
        q=np.searchsorted(fa,k-1+of); 
        if q<len(t): poe(eco(tum(),1.4,900,.25),t[q],.62*g); poe(fil(rg.normal(size=int(.42*SR)),260,900)*np.hanning(int(.42*SR)),t[q]+.06,.10*g,.3*(-1)**k)
# zumbido da cripta: nota grave com batimento, cresce até parar
d=A_STOP/24+.05; t=T(d); env=np.minimum(1,t/2.5)*(.6+.4*t/d); z=(np.sin(2*np.pi*41.2*t)+.6*np.sin(2*np.pi*41.9*t)+.25*np.sin(2*np.pi*82.6*t+np.sin(t*.7)))*env; z[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); poe(z,0,.13)
rui=fil(rg.normal(size=len(t)),70,380)*env; rui[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); poe(rui,0,.10)
# as máquinas morrem
t=T(1.1); f=150*np.exp(-t*2.4)+28; poe(eco(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2),2.2,1200,.4),A_STOP/24-.02,.30)
# goteira no silêncio
for tt,g in ((TB-1.15,.10),(TB-.42,.07)): t=T(.09); poe(eco(np.sin(2*np.pi*(1250+900*t/.09)*t)*np.exp(-t*60),2.4,5000,.8),tt,g,.4)
# plano B: pano, garras na pedra, estalo
b0=TB; t=T(.7); poe(fil(rg.normal(size=len(t)),500,2600)*np.hanning(len(t)),b0+.12,.10,-.2)
g0=b0+24/24
t=T(.5); poe(eco(tum(85,40,.45),2.4,1600,.55),g0,.85)
for k in range(4): t=T(.05); poe(eco(alto(rg.normal(size=len(t)),1800)*np.exp(-t*110),1.6,6000,.5),b0+(20.5+1.5*k)/24,.20,.15*k)
for k in range(16): t=T(.03); poe(alto(rg.normal(size=len(t)),900)*np.exp(-t*rg.uniform(120,320)),g0+rg.uniform(.02,.55)**1.3,.16*rg.uniform(.3,1),rg.uniform(-.5,.5))
t=T(.9); r=fil(rg.normal(size=len(t)),900,3400)*(np.sin(2*np.pi*31*t)>.35)*np.hanning(len(t)); poe(eco(r,1.5,4000,.3),b0+30/24,.055)
# plano C: vento, subida e acorde dissonante
d=DUR-TC; t=T(d); v=fil(rg.normal(size=len(t)),180,900); v*=(.35+.65*np.clip((t-.2)/3,0,1))*(.8+.2*np.sin(t*1.7)); poe(v,TC,.085,-.15); poe(np.roll(v,9000),TC,.075,.25)
OL=TC+86/24; SO=TC+112/24
t=T(OL-TC); f=34+30*(t/t[-1])**2.2; s=(np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*2.02)/SR)+.18*np.sin(2*np.pi*np.cumsum(f*6.1)/SR)*(t/t[-1])**2)*(t/t[-1])**1.6; s[-300:]*=np.linspace(1,0,300); poe(s,TC,.30)
# respiração antes dos olhos
t=T(1.0); poe(eco(fil(rg.normal(size=len(t)),450,1700)*np.sin(np.pi*t/t[-1])**1.6,1.4,3000,.4),OL-1.12,.12)
def acorde(fs,d,at=.02,dec=1.2): 
    t=T(d); x=0
    for q,f in enumerate(fs):
        for dt in (-.35,0,.4): x=x+np.tanh(2.2*np.sin(2*np.pi*(f+dt)*t+q))/(1+q*.5)
    return fil(x*(1-np.exp(-t/at))*np.exp(-t/dec),1500)
poe(eco(tum(95,30,.9),3,1500,.6),OL,1.0); poe(eco(acorde((55,58.27,82.4,116.5),3.0,.015,1.5),2.6,2400,.4),OL,.085)
poe(eco(acorde((36.7,55,77.8,155.6),3.4,.5,2.2),2.6,2600,.4),SO-.1,.075)
for k,tt in enumerate((SO+.15,SO+1.05)): poe(eco(tum(),1.4,900,.3),tt,.75); poe(eco(tum(),1.4,900,.3),tt+.24,.45)
# corte seco no fim
fim=int((TC+C_N/24)*SR); L[fim:]*=np.exp(-np.arange(n-fim)/SR*3.2)[:,None]; L[:]=np.tanh(L*1.35); L*=.89/np.abs(L).max(); wavfile.write('/tmp/som.wav',SR,(L*32767).astype(np.int16)); print('dur',DUR,'rms',np.sqrt((L**2).mean()))
