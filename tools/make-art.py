"""Paints the Middle-earth theme artwork. Needs Pillow and numpy.
Usage: python make-art.py ArdaNAS/@Resources/Themes/Middle-earth"""
import sys, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
K=4; W,H=300,476; SH=138                # SH = scene height
rng=np.random.default_rng(1892)
def new(w=W,h=H): return Image.new('RGBA',(w*K,h*K),(0,0,0,0))
def save(im,n): im.resize((im.width//K,im.height//K),Image.LANCZOS).save(f'{out}/{n}.png')
def glow(im,x,y,r,c,a):
    g=np.hypot(*(np.mgrid[0:im.height,0:im.width][::-1]-np.array([x*K,y*K])[:,None,None]))/(r*K)
    al=(np.clip(1-g,0,1)**2.2*a).astype('uint8')
    l=Image.new('RGBA',im.size,c+(0,)); l.putalpha(Image.fromarray(al)); im.alpha_composite(l)
def ridge(base,amp,rough,seed,peaks=()):
    r=np.random.default_rng(seed); x=np.arange(W*K+1)/K; y=np.zeros_like(x)
    for o in range(7):
        f=2**o/110; n=int(W*f)+3; y+=np.interp(x*f,np.arange(n),r.uniform(-1,1,n))*amp*rough**o
    for px,ph,pw in peaks: y+=ph*np.clip(1-np.abs(x-px)/pw,0,1)**1.25
    return x,base-y
def fill(im,x,y,c1,c2,bot):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(0,im.height)]+[(a*K,b*K) for a,b in zip(x,y)]+[(im.width,im.height)],fill=255)
    t=np.clip((np.arange(im.height)/K-y.min())/(bot-y.min()),0,1)[:,None]
    col=(np.array(c1)*(1-t)+np.array(c2)*t).astype('uint8')
    l=Image.fromarray(np.repeat(col[:,None,:],im.width,1),'RGB').convert('RGBA'); l.putalpha(m); im.alpha_composite(l)
# ---- panel: dark aged leather/vellum
n=np.zeros((H*K,W*K))
for s,a in ((6,3.2),(24,3.5),(90,4)):
    t=Image.fromarray(rng.uniform(0,255,(H*K//s+2,W*K//s+2)).astype('uint8')).resize((W*K,H*K),Image.BICUBIC); n+=(np.asarray(t)/255-.5)*a*2
yy,xx=np.mgrid[0:H*K,0:W*K]; v=np.hypot((xx/(W*K)-.5)*1.3,(yy/(H*K)-.55)*1.2)
b=np.stack([c+n*q-v*15 for c,q in ((35,1),(28,.85),(21,.65))],-1)
panel=Image.fromarray(np.clip(b,0,255).astype('uint8'),'RGB').convert('RGBA')
# ---- scene
sc=new(W,SH); t=np.linspace(0,1,SH*K)[:,None]
stops=np.array([[13,18,40],[34,43,78],[98,84,104],[196,138,98]]); p=np.array([0,.4,.72,1])
sky=np.stack([np.interp(t[:,0],p,stops[:,i]) for i in range(3)],-1).astype('uint8')
sc.paste(Image.fromarray(np.repeat(sky[:,None],W*K,1),'RGB'))
d=ImageDraw.Draw(sc)
for _ in range(90):
    x,y=rng.uniform(4,W-4),rng.uniform(3,62)*rng.uniform(.4,1); r=rng.uniform(.25,.7); d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=(235,235,255,int(rng.uniform(90,230))))
sx,sy=246,24; glow(sc,sx,sy,20,(200,220,255),150)          # Earendil
d=ImageDraw.Draw(sc)
for a,l in ((0,10),(90,13),(45,4.5),(135,4.5)):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); w=.8
    d.polygon([((sx+c*l)*K,(sy+s*l)*K),((sx-s*w)*K,(sy+c*w)*K),((sx-c*l)*K,(sy-s*l)*K),((sx+s*w)*K,(sy-c*w)*K)],fill=(245,248,255,255))
layers=[(98,11,.62,5,((60,34,48),(150,24,40),(222,30,46)),(116,106,132),(178,138,124)),
        (112,9,.6,11,((20,20,40),(112,28,44),(272,34,46)),(56,54,82),(104,84,94)),
        (126,7,.58,23,((58,24,42),(196,18,46)),(38,40,58),(62,54,62)),
        (136,4,.5,31,((0,14,60),(300,12,60)),(18,20,28),(24,21,22))]
B=[]
for i,(base,amp,ro,seed,pk,c1,c2) in enumerate(layers):
    x,y=ridge(base,amp,ro,seed,pk); fill(sc,x,y,c1,c2,SH)
    if i==1:
        j=np.argmin(np.where(x>225,y,999)); B.append((x[j],y[j],.8))
    if i==2:
        j=np.argmin(np.where(x<100,y,999)); B.append((x[j],y[j],1.25))
        j=np.argmin(np.where((x>160)&(x<235),y,999)); B.append((x[j],y[j],1.0))
    if i<3:
        m=Image.new('RGBA',sc.size,(0,0,0,0)); ImageDraw.Draw(m).ellipse([-40*K,(base-6)*K,(W+40)*K,(base+14)*K],fill=(214,180,160,46)); sc.alpha_composite(m.filter(ImageFilter.GaussianBlur(6*K)))
d=ImageDraw.Draw(sc)
for x0,y0,s in B: d.polygon([((x0-2.2*s)*K,(y0+1.5)*K),((x0+2.2*s)*K,(y0+1.5)*K),((x0+.8*s)*K,(y0-2*s)*K),((x0-.8*s)*K,(y0-2*s)*K)],fill=(24,20,22,255))
# pines
for _ in range(46):
    x=rng.choice([rng.uniform(0,80),rng.uniform(225,300)]); h=rng.uniform(6,15); yb=rng.uniform(132,139)
    for q in range(4):
        w=h*.24*(q+1)/4+.5; yt=yb-h+h*q*.21; d.polygon([(x*K,yt*K),((x-w)*K,(yt+h*.36)*K),((x+w)*K,(yt+h*.36)*K)],fill=(11,13,15,255))
# fade into panel
f=np.ones(SH*K); z=int(20*K); f[-z:]=np.linspace(1,0,z)**1.1
sc.putalpha(Image.fromarray(np.repeat((f*255).astype('uint8')[:,None],W*K,1))); panel.alpha_composite(sc)
# ---- border
d=ImageDraw.Draw(panel); G=(176,137,66,255); g2=(112,84,40,255)
def rr(i,w,c,r): d.rounded_rectangle([i*K,i*K,(W-i)*K-1,(H-i)*K-1],r*K,outline=c,width=int(w*K))
rr(2,1.4,G,9); rr(5.5,.6,g2,6.5)
for cx,cy,ax,ay in ((9,9,1,1),(W-9,9,-1,1),(9,H-9,1,-1),(W-9,H-9,-1,-1)):   # knotwork corners
    for r in (4.2,2.2): d.ellipse([(cx-r)*K,(cy-r)*K,(cx+r)*K,(cy+r)*K],outline=G,width=int(.8*K))
    for r in (9,13): d.arc([(cx-r)*K,(cy-r)*K,(cx+r)*K,(cy+r)*K],*( (0,90) if (ax,ay)==(1,1) else (90,180) if (ax,ay)==(-1,1) else (270,360) if (ax,ay)==(1,-1) else (180,270)),fill=g2,width=int(.8*K))
def rule(y):
    for x in range(22*K,(W-22)*K):
        u=abs(x/K-W/2)/(W/2-22); d.line([(x,y*K),(x,(y+.8)*K)],fill=(176,137,66,int(190*(1-u**2)))) if u>.07 else None
    c=W/2; d.polygon([(c*K,(y-3.2)*K),((c+3.2)*K,(y+.4)*K),(c*K,(y+4)*K),((c-3.2)*K,(y+.4)*K)],outline=G,width=int(.9*K))
ov=new(); dd=d; d=ImageDraw.Draw(ov)
for y in (228,357,388): rule(y)
panel.alpha_composite(ov)
mask=Image.new('L',panel.size,0); ImageDraw.Draw(mask).rounded_rectangle([K,K,(W-1)*K,(H-1)*K],10*K,fill=255)
panel.putalpha(ImageChops.multiply(panel.getchannel('A'),mask)); save(panel,'panel')
# ---- beacons
def flame(im,x,y,s):
    glow(im,x,y-3*s,26*s,(255,120,30),190); glow(im,x,y-3*s,11*s,(255,190,80),235); q=ImageDraw.Draw(im)
    for w,h,c in ((2.8,10,(255,120,30,255)),(1.9,7,(255,185,60,255)),(1,4,(255,245,200,255))):
        pts=[(x+w*s*math.sin(a)*(.5+.5*math.cos(a/2))*1.3, y-h*s*(1-math.cos(a/1))/2*(1 if a<=math.pi else 1)) for a in np.linspace(0,2*math.pi,40)]
        q.polygon([(a*K,b*K) for a,b in pts],fill=c)
one=new(W,SH); flame(one,*B[1]); save(one,'beacon-first')
al=new(W,SH); flame(al,*B[0]); flame(al,*B[2]); save(al,'beacon-rest')
# ---- darkness + eye
dk=new(W,SH); a=np.zeros((SH*K,W*K,4),'uint8'); a[...,0]=16; a[...,1]=4; a[...,2]=6
a[...,3]=(np.minimum(1,(SH-np.arange(SH*K)/K)/22)*205)[:,None]
dk=Image.fromarray(a,'RGBA'); ex,ey=254,72
glow(dk,ex,ey,78,(190,40,10),170); d=ImageDraw.Draw(dk)
tw=[(142,138),(144.5,84),(143,80),(141,64),(142.5,53),(145,70),(147,72),(153,72),(155,70),(157.5,53),(159,64),(157,80),(155.5,84),(158,138)]
d.polygon([((x+ex-150)*K,min(138,y+ey-58)*K) for x,y in tw],fill=(8,5,7,255))
for r,c,al_ in ((30,(255,90,10),220),(17,(255,170,50),230)): glow(dk,ex,ey,r,c,al_)
d=ImageDraw.Draw(dk)
def lens(w,h,c): d.polygon([((ex+w*math.cos(t))*K,(ey+h*math.sin(t)*abs(math.sin(t))**.6)*K) for t in np.linspace(0,2*math.pi,120)],fill=c)
lens(13,6.8,(214,70,12,255)); lens(10.5,5.2,(255,150,36,255)); lens(6.5,4,(255,214,110,255))
d.polygon([(ex*K,(ey-5.6)*K),((ex+1.5)*K,ey*K),(ex*K,(ey+5.6)*K),((ex-1.5)*K,ey*K)],fill=(12,2,2,255)); save(dk,'darkness')
# ---- the ring (100x100), and its fire-writing
R=100; ring=new(R,R); yy,xx=np.mgrid[0:R*K,0:R*K]/K-R/2+.5/K; r=np.hypot(xx,yy); th=np.arctan2(yy,xx)
ro,ri=39,29.5; u=np.clip((r-ri)/(ro-ri),0,1); prof=np.sin(u*math.pi)**.55
lt=.52+.34*np.cos(th+2.3)*(1-2*(u-.5))*.8+.30*np.cos(2*(th+2.3))**8*prof
v=np.clip(prof*lt+.12,0,1.15)[...,None]
c=np.clip(np.where(v<.55,np.array([70,38,8])+(np.array([206,146,44])-np.array([70,38,8]))*v/.55,np.array([206,146,44])+(np.array([255,240,186])-np.array([206,146,44]))*(v-.55)/.5),0,255)
al2=np.clip(np.minimum(ro-r,r-ri)*K,0,1)*255
ring=Image.fromarray(np.dstack([c,al2]).astype('uint8'),'RGBA')
sh=new(R,R); glow(sh,50,53,49,(0,0,0),200); sh.alpha_composite(ring); save(sh,'ring')
wr=new(R,R); d=ImageDraw.Draw(wr); rm=(ro+ri)/2; q=np.random.default_rng(9)
def P(a,rad): return ((50+rad*math.cos(a))*K,(50+rad*math.sin(a))*K)
a=0
while a<2*math.pi-.09:       # invented flowing script, not real tengwar
    w=.075; k=q.integers(0,4); pts=[P(a+w*(.5+.5*math.cos(s)),rm+1.5*math.sin(s)) for s in np.linspace(.4,5.6,14)]
    d.line(pts,fill=(255,150,40,255),width=int(.75*K))
    if k!=1: d.line([P(a+w,rm-(3.4 if k==0 else 1.4)),P(a+w*.9,rm+(3.4 if k==2 else 1.5))],fill=(255,150,40,255),width=int(.75*K))
    if k==3: d.line([P(a+.01,rm+3),P(a+w*.5,rm+3.5),P(a+w,rm+2.9)],fill=(255,190,90,255),width=int(.6*K))
    a+=w+.045
al=wr.getchannel('A'); gg=Image.new('RGBA',wr.size,(0,0,0,0))
def tint(c,m): q=Image.new('RGBA',wr.size,c+(0,)); q.putalpha(m); gg.alpha_composite(q)
band=Image.fromarray((np.clip(np.minimum(ro-r,r-ri)/1.5,0,1)*150).astype('uint8')); tint((90,22,0),band)
wide=al.filter(ImageFilter.GaussianBlur(2.2*K)); tint((255,70,0),wide); tint((255,110,10),al.filter(ImageFilter.GaussianBlur(.8*K))); tint((255,226,130),al); save(gg,'ring-writing')
print('beacons',[(round(float(x)),round(float(y))) for x,y,_ in B])
