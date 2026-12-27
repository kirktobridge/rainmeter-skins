"""Paints the Actions Middle-earth artwork, the beacons of Gondor (companion to ArdaNAS and ClaudeUsage). Needs Pillow and numpy.
Usage: python make-art.py <output folder>     (darkness.png is copied from ArdaNAS)"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
out=sys.argv[1]; K=4; W=300; SH=138
rng=np.random.default_rng(3018)
def new(w=W,h=SH): return Image.new('RGBA',(w*K,h*K),(0,0,0,0))
def save(im,n): im.resize((im.width//K,im.height//K),Image.LANCZOS).save(f'{out}/{n}.png')
def glow(im,x,y,r,c,a):
    yy,xx=np.mgrid[0:im.height,0:im.width]; g=np.hypot(xx-x*K,yy-y*K)/(r*K)
    l=Image.new('RGBA',im.size,c+(0,)); l.putalpha(Image.fromarray((np.clip(1-g,0,1)**2.2*a).astype('uint8'))); im.alpha_composite(l)
def poly(im,pts,c): ImageDraw.Draw(im).polygon([(a*K,b*K) for a,b in pts],fill=c)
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
# ---- scene
ridges=[]
sc=new(); t=np.linspace(0,1,SH*K)
stops=np.array([[13,18,40],[34,43,78],[98,84,104],[196,138,98]])
sky=np.stack([np.interp(t,[0,.4,.72,1],stops[:,i]) for i in range(3)],-1).astype('uint8')
sc.paste(Image.fromarray(np.repeat(sky[:,None],W*K,1),'RGB')); d=ImageDraw.Draw(sc)
for _ in range(90):
    x,y=rng.uniform(4,W-4),rng.uniform(3,62)*rng.uniform(.4,1); r=rng.uniform(.25,.7); d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=(235,235,255,int(rng.uniform(90,230))))
glow(sc,262,27,30,(210,220,255),110)                       # crescent moon
m=Image.new('L',sc.size,0); q=ImageDraw.Draw(m); q.ellipse([254*K,19*K,270*K,35*K],fill=255); q.ellipse([250*K,16.5*K,265.5*K,32*K],fill=0)
l=Image.new('RGBA',sc.size,(240,240,250,0)); l.putalpha(m); sc.alpha_composite(l)
for i,(base,amp,ro,seed,pk,c1,c2) in enumerate([
        (100,10,.62,8,((40,30,44),(104,44,50),(170,36,44),(232,46,50)),(116,106,132),(178,138,124)),
        (114,8,.6,14,((66,20,40),(150,24,42),(290,26,44)),(56,54,82),(104,84,94)),
        (128,6,.58,27,((110,12,40),(210,12,46)),(38,40,58),(62,54,62)),
        (137,2.5,.5,31,((30,17,46),(272,12,44)),(18,20,28),(24,21,22))]):
    x,y=ridge(base,amp,ro,seed,pk); ridges.append(y); fill(sc,x,y,c1,c2,SH)
    if i<3:
        f=new(); ImageDraw.Draw(f).ellipse([-40*K,(base-6)*K,(W+40)*K,(base+14)*K],fill=(214,180,160,46)); sc.alpha_composite(f.filter(ImageFilter.GaussianBlur(6*K)))
for _ in range(34):
    x=rng.uniform(78,300); h=rng.uniform(5,12); yb=rng.uniform(134,139)
    for q in range(4):
        w=h*.24*(q+1)/4+.5; yt=yb-h+h*q*.21; poly(sc,[(x,yt),(x-w,yt+h*.36),(x+w,yt+h*.36)],(11,13,15,255))
f=np.ones(SH*K); z=20*K; f[-z:]=np.linspace(1,0,z)**1.1
sc.putalpha(Image.fromarray(np.repeat((f*255).astype('uint8')[:,None],W*K,1)))
# ---- the beacons, nearest first, each on a rise: (x, ridge, size)
q=np.random.default_rng(4)
for i,(bx,k,z) in enumerate([(30,3,1.0),(272,3,.95),(110,2,.72),(210,2,.68),(150,1,.55)],1):
    by=float(ridges[k][int(bx*K)])
    for s in (-3,-1,1,3): poly(sc,[(bx+s*1.6*z-.8*z,by+1),(bx+s*.5*z,by-5*z),(bx+s*1.6*z+.8*z,by+1)],(14,11,12,255))   # stacked wood
    be=new(); glow(be,bx,by-7*z,44*z,(255,110,25),190); glow(be,bx,by-8*z,18*z,(255,180,70),230)
    for c,h0,w0 in (((255,120,30,235),17,5),((255,196,80,245),12,3.2),((255,244,200,255),7,1.7)):
        for o in (-.9,0,.9):
            x=bx+o*w0*z; h=h0*z*(1-.35*abs(o))*q.uniform(.88,1.1); w=w0*z*.8; b=by-2.5*z
            poly(be,[(x-w*.7,b),(x-w,b-h*.3),(x-w*.35,b-h*.65),(x+q.uniform(-1.2,1.2)*z,b-h),(x+w*.45,b-h*.6),(x+w,b-h*.28),(x+w*.7,b)],c)
    for _ in range(9):
        x,y=bx+q.normal(0,5)*z,by-q.uniform(14,30)*z; r=q.uniform(.25,.6); ImageDraw.Draw(be).ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=(255,190,90,200))
    save(be,f'beacon{i}')
# ---- one panel per number of limits shown
G=(176,137,66,255); g2=(112,84,40,255)
for rows in (1,2,3,4,5):
    H=202+58*rows; r=np.random.default_rng(1892); n=np.zeros((H*K,W*K))
    for s,a in ((6,3.2),(24,3.5),(90,4)):
        n+=(np.asarray(Image.fromarray(r.uniform(0,255,(H*K//s+2,W*K//s+2)).astype('uint8')).resize((W*K,H*K),Image.BICUBIC))/255-.5)*a*2
    yy,xx=np.mgrid[0:H*K,0:W*K]; v=np.hypot((xx/(W*K)-.5)*1.3,(yy/(H*K)-.55)*1.2)
    p=Image.fromarray(np.clip(np.stack([c+n*q-v*15 for c,q in ((35,1),(28,.85),(21,.65))],-1),0,255).astype('uint8'),'RGB').convert('RGBA')
    p.alpha_composite(sc); d=ImageDraw.Draw(p)
    for i,w,c,rad in ((2,1.4,G,9),(5.5,.6,g2,6.5)): d.rounded_rectangle([i*K,i*K,(W-i)*K-1,(H-i)*K-1],rad*K,outline=c,width=int(w*K))
    for cx,cy,a in ((9,9,0),(W-9,9,90),(9,H-9,270),(W-9,H-9,180)):
        for q in (4.2,2.2): d.ellipse([(cx-q)*K,(cy-q)*K,(cx+q)*K,(cy+q)*K],outline=G,width=int(.8*K))
        for q in (9,13): d.arc([(cx-q)*K,(cy-q)*K,(cx+q)*K,(cy+q)*K],a,a+90,fill=g2,width=int(.8*K))
    ov=new(W,H); d=ImageDraw.Draw(ov); y=182; c=W/2
    for x in range(22*K,(W-22)*K):
        u=abs(x/K-c)/(c-22)
        if u>.07: d.line([(x,y*K),(x,(y+.8)*K)],fill=(176,137,66,int(190*(1-u**2))))
    d.polygon([(c*K,(y-3.2)*K),((c+3.2)*K,(y+.4)*K),(c*K,(y+4)*K),((c-3.2)*K,(y+.4)*K)],outline=G,width=int(.9*K)); p.alpha_composite(ov)
    m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle([K,K,(W-1)*K,(H-1)*K],10*K,fill=255); p.putalpha(m); save(p,f'panel{rows}')
