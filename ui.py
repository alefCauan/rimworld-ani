from PIL import Image,ImageDraw,ImageFont
import glob
def f(s,w='Medium'):
    c=glob.glob(f'/usr/share/fonts/**/Inter-{w}.*',recursive=True) or glob.glob('/usr/share/fonts/**/Inter*.tt*',recursive=True) or glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True); return ImageFont.truetype(c[0],int(s))
def painel(im,x,y,nome,sub,cor,barra,val,tags,cx=True):
    S=im.size[0]/1920; o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o); w=int(330*S); h=int(98*S); x=int(x-w/2)
    d.rectangle((x,y,x+w,y+h),fill=(17,20,27,215),outline=(70,76,90,255),width=max(1,int(2*S)))
    d.text((x+14*S,y+9*S),nome,font=f(int(25*S),'SemiBold'),fill=(240,240,240)); d.text((x+14*S,y+41*S),sub,font=f(int(16*S)),fill=(165,170,182))
    by=y+72*S; d.text((x+14*S,by-4*S),barra,font=f(int(14*S)),fill=(200,204,212)); bx=x+112*S; bw=w-126*S
    d.rectangle((bx,by-1*S,bx+bw,by+12*S),fill=(38,42,52,255)); d.rectangle((bx,by-1*S,bx+bw*val,by+12*S),fill=cor)
    tx=x
    for t in tags:
        tw=d.textlength(t,font=f(int(17*S)))+20*S; d.rectangle((tx,y+h+8*S,tx+tw,y+h+38*S),fill=(30,34,43,225),outline=(78,84,98,255),width=max(1,int(1.5*S))); d.text((tx+10*S,y+h+12*S),t,font=f(int(17*S)),fill=(232,232,232)); tx+=tw+8*S
    return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
def conf(p,q):
    im=Image.open(p); im=painel(im,250,900,'Varan-Dur','O primeiro sanguófago',(196,32,36,255),'Hemogen',.82,['Deathless','Ageless'])
    im=painel(im,1670,900,'Stellarch','Psylink nível 6',(52,150,235,255),'Psyfocus',.64,['Archotech eyes','Archotech arms']); im.save(q)
def ficha(a,b,q):
    A,B=Image.open(a),Image.open(b); im=Image.new('RGB',(1920,1200)); im.paste(A,(0,0)); im.paste(B,(960,0)); d=ImageDraw.Draw(im); d.rectangle((957,0,963,1200),fill=(6,6,10))
    im=painel(im,480,1035,'Varan-Dur','O primeiro sanguófago',(196,32,36,255),'Hemogen',1,['Deathless','Ageless']); im=painel(im,1440,1035,'Stellarch','Psylink nível 6',(52,150,235,255),'Psyfocus',1,['Archotech eyes','Archotech arms']); im.save(q)

def cripta(p,q):
    im=Image.open(p).convert('RGB'); S=im.size[0]/1920; o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o); W=im.size[0]; w=440*S; x=(W-w)/2; y=948*S
    fn=f(int(27*S),'SemiBold'); t='Varan-Dur'; tw=d.textlength(t,font=fn); d.text(((W-tw)/2,y-42*S),t,font=fn,fill=(245,240,240),stroke_width=int(3*S),stroke_fill=(10,6,10))
    d.rectangle((x,y,x+w,y+44*S),fill=(17,20,27,225),outline=(70,76,90,255),width=max(1,int(2*S))); d.rectangle((x+5*S,y+5*S,x+5*S+(w-10*S)*.97,y+39*S),fill=(120,18,26,255)); t='Deathrest 97%'; fn=f(int(22*S)); tw=d.textlength(t,font=fn); d.text(((W-tw)/2,y+8*S),t,font=fn,fill=(245,240,240))
    Image.alpha_composite(im.convert('RGBA'),o).convert('RGB').save(q)
