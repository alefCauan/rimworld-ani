"""som das cenas 3 e 4; junta com as cenas 1 e 2 em /tmp/ep.wav"""
import numpy as np,som; from som import *
S1=som.L.copy(); D2=846/24+1.6; som.n=int(D2*SR); som.L=np.zeros((som.n,2)); rg=np.random.default_rng(9); no=lambda d:rg.normal(size=int(d*SR))
tD,tE,tF,tH,tI,tJ,tK,tL,tM=[x/24 for x in (0,96,180,372,480,576,636,696,762)]; FIM=846/24
def env(x,a,b): e=np.ones(len(x)); p,q=int(a*SR),int(b*SR); e[:p]*=np.linspace(0,1,p); e[-q:]*=np.linspace(1,0,q); return x*e
def zumb(t0,d,f,g,a=.8,b=.4): t=T(d); poe(env((np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.012*t)+.3*np.sin(2*np.pi*f*2.01*t+np.sin(t))),a,b),t0,g)
zumb(0,tH+.5,43.6,.075,1.5,.45); poe(env(fil(no(tH+.5),120,520),1.5,.5),0,.045)
# passos e pano
ps=[k*10/24 for k in range(0,9)]+[tE+k*10/24 for k in range(0,9)]+[tF+k*10/24 for k in range(0,8)]
for j,tt in enumerate(ps):
    g=(.34 if tt<tE else .24+.05*(tt-tE)*3 if tt<tF else .36); poe(eco(tum(80,46,.20)+.10*fil(no(.20),300,1500)*np.exp(-T(.2)*38),1.8,1700,.5),tt+.02,g,.12*(-1)**j); poe(fil(no(.34),700,3000)*np.hanning(int(.34*SR)),tt+.08,.03*(1+(tt>=tE)))
# tocha
d=tF; poe(env(fil(no(d),90,420),.4,.1)*(.7+.3*np.sin(T(d)*9)),0,.05,.5)
for _ in range(60): x=T(.02); poe(alto(rg.normal(size=len(x)),1500)*np.exp(-x*rg.uniform(200,500)),rg.uniform(0,tF-.1),.09*rg.uniform(.2,1),.5)
x=no(1.3); poe(fil(x,160,900)*np.hanning(len(x))**1.5,tE+2.35,.34,.4)
# o olho acende
ab=tF+92/24
for q in range(66,92):
    if (q*7)%5==0: x=T(.07); poe(np.sign(np.sin(2*np.pi*100*x))*np.exp(-x*40)*.3+alto(rg.normal(size=len(x)),2500)*np.exp(-x*90)*.3,tF+q/24,.10)
poe(eco(tum(70,24,1.4),3.2,1200,.6),ab,1.0); poe(eco(acorde((49,73.4,98,146.8),4.0,.25,2.4),3,2200,.45),ab,.085); zumb(ab,tH-ab+.4,98,.03,.6,.4)
for q in range(9): x=T(.12); poe(eco(np.sin(2*np.pi*(180+40*q)*x)*np.exp(-x*30),1.2,2500,.5),ab+.35+q*.21,.08,.7*(-1)**q)
# vácuo: o ar é puxado, sobra só o sub
x=no(1.5); t=T(1.5); poe(fil(x,200,2600)*(t/1.5)**3,tH+.02,.26); t=T(1.5); f=60+420*(t/1.5)**3; poe(np.sin(2*np.pi*np.cumsum(f)/SR)*(t/1.5)**3,tH+.02,.10)
fe=tH+94/24; d=fe-tH-1.5; t=T(d); poe(env(np.sin(2*np.pi*31*t)*(.7+.3*np.sin(2*np.pi*3.1*t)),.05,.03),tH+1.5,.30); poe(env(np.sin(2*np.pi*2900*t+3*np.sin(t*7)),.6,.05),tH+1.5,.006)
poe(eco(alto(no(.05),900)*np.exp(-T(.05)*90),2.4,6000,.7),fe+.08,.55); poe(eco(tum(120,26,1.1),3.4,1500,.7),fe+.10,1.1); x=no(1.6); poe(fil(x,140,1500)*np.exp(-T(1.6)*2.6),fe+.12,.28)
# descida, pedras e pouso
zumb(tI,tJ-tI,55,.07,.8,.3); poe(eco(acorde((55,82.4,110,164.8,220),3.6,.7,2.6),2.8,2600,.4),tI+.1,.05); x=no(2.4); poe(fil(x,250,1100)*np.hanning(len(x)),tI+.3,.07)
for _ in range(46): x=T(.06); poe(eco(fil(rg.normal(size=len(x)),500,rg.uniform(1500,4200))*np.exp(-x*rg.uniform(60,140)),1.0,3500,.35),tI+.75+rg.beta(2,3)*2.0,.16*rg.uniform(.2,1),rg.uniform(-.7,.7))
poe(eco(tum(75,34,.5),2.4,1500,.5),tI+62/24,.7)
# íris: engrenagem fina
for q,dr in ((10,.36),(26,.28),(38,.30)):
    x=T(dr); f=900+700*np.sin(np.pi*x/dr); poe(np.sin(2*np.pi*np.cumsum(f)/SR)*np.hanning(len(x))*.5,tJ+q/24,.05)
    for z in range(6): y=T(.012); poe(eco(alto(rg.normal(size=len(y)),3000)*np.exp(-y*420),.5,7000,.3),tJ+q/24+z*dr/6,.13)
zumb(tJ,tK-tJ,55,.05,.2,.2)
# visão do Stellarch
zumb(tK,tL-tK,110,.035,.05,.05)
for z in range(3): x=T(.06); poe(eco(np.sin(2*np.pi*1320*x)*np.hanning(len(x)),.8,6000,.4),tK+.25+z*.22,.08)
x=T(1.25); poe(env(np.sin(2*np.pi*880*x),.02,.03),tK+1.2,.035)
# sorriso
x=T(.9); poe(eco(fil(no(.9),300,1400)*(np.sin(2*np.pi*(14+10*x)*x)>.6)*np.hanning(len(x)),1.4,2500,.5),tL+.35,.12); poe(eco(tum(95,30,.9),3,1500,.6),tL+32/24,.9); poe(eco(acorde((55,58.27,82.4,116.5),3.0,.02,1.5),2.6,2400,.4),tL+32/24,.08)
zumb(tM,FIM-tM,36.7,.11,.3,.02); poe(eco(acorde((36.7,55,77.8,103.8),4,1.4,4),1,2200,.3),tM,.06)
for z in (.35,1.35,2.35,3.05): poe(eco(tum(),1.2,900,.3),tM+z,.7); poe(eco(tum(),1.2,900,.3),tM+z+.24,.4)
Lb=som.L; c=int(FIM*SR); Lb[c:]*=np.exp(-np.arange(som.n-c)/SR*3.5)[:,None]; Lb[:]=np.tanh(Lb*1.35); Lb*=.89/np.abs(Lb).max()
if __name__=='__main__': X=np.vstack([S1[:int(round(DUR*24)/24*SR)],Lb]); wavfile.write('/tmp/ep.wav',SR,(X*32767).astype(np.int16)); print('total',len(X)/SR)
