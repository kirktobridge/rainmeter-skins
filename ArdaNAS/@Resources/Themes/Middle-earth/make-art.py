"""Paints the Middle-earth theme artwork. Needs Pillow and numpy.
Usage: python make-art.py <output folder>"""
import sys, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
K=4; W,H=300,568; SH=138                # SH = scene height
H0=476                             # first height; keeps the random stars and trees the same when H grows
rng=np.random.default_rng(1892); rng2=np.random.default_rng(3018)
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
    t=np.vstack([rng.uniform(0,255,(H0*K//s+2,W*K//s+2)),rng2.uniform(0,255,((H-H0)*K//s,W*K//s+2))]).astype('uint8')
    t=Image.fromarray(t).resize((W*K,H*K),Image.BICUBIC); n+=(np.asarray(t)/255-.5)*a*2
yy,xx=np.mgrid[0:H*K,0:W*K]; v=np.hypot((xx/(W*K)-.5)*1.3,(yy/(H*K)-.55)*1.2)
b=np.stack([c+n*q-v*15 for c,q in ((35,1),(28,.85),(21,.65))],-1)
panel=Image.fromarray(np.clip(b,0,255).astype('uint8'),'RGB').convert('RGBA')
def poly(im,pts,c): ImageDraw.Draw(im).polygon([(a*K,b*K) for a,b in pts],fill=tuple(c))
def ell(im,x,y,rx,ry,c): ImageDraw.Draw(im).ellipse([(x-rx)*K,(y-ry)*K,(x+rx)*K,(y+ry)*K],fill=tuple(c))
def blur(im,r): return im.filter(ImageFilter.GaussianBlur(r*K))
def sky(stops,p):
    t=np.linspace(0,1,SH*K); s=np.array(stops,float); c=np.stack([np.interp(t,p,s[:,i]) for i in range(3)],-1).astype('uint8')
    return Image.fromarray(np.repeat(c[:,None],W*K,1),'RGB').convert('RGBA')
def haze(im,base,c,a=46,h=14,bl=6):
    m=new(W,SH); ImageDraw.Draw(m).ellipse([-40*K,(base-6)*K,(W+40)*K,(base+h)*K],fill=tuple(c)+(a,)); im.alpha_composite(blur(m,bl))
def scenery(im,n):      # clipped to the panel's rounded top corners
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([K,K,(W-1)*K,(SH+40)*K],10*K,fill=255); im.putalpha(ImageChops.multiply(im.getchannel('A'),m)); save(im,n)
# ---- scenes, one for each time of day
STREAM=rng.bit_generator.state
HOURS={'dusk':dict(s=[[13,18,40],[34,43,78],[98,84,104],[196,138,98]],L=[((116,106,132),(178,138,124)),((56,54,82),(104,84,94)),((38,40,58),(62,54,62)),((18,20,28),(24,21,22))],h=(214,180,160),pine=(11,13,15),star=1,ear=1),
'dawn':dict(s=[[40,50,92],[96,88,132],[186,122,136],[240,184,150]],L=[((140,108,138),(208,152,146)),((88,70,104),(146,108,122)),((54,48,68),(84,68,76)),((24,23,32),(28,24,26))],h=(246,196,180),pine=(15,14,20),star=.25,ear=.9),
'day':dict(s=[[40,74,116],[66,104,142],[108,140,162],[156,174,174]],L=[((94,122,146),(136,156,162)),((64,90,108),(98,120,124)),((42,64,68),(64,82,74)),((22,32,28),(26,26,20))],h=(196,214,216),pine=(13,22,19),star=0,ear=0),
'night':dict(s=[[4,7,20],[9,16,42],[20,32,64],[42,56,88]],L=[((38,50,82),(52,64,94)),((23,31,56),(34,44,68)),((13,19,35),(20,26,40)),((6,8,15),(15,14,15))],h=(90,110,150),pine=(4,6,11),star=1.35,ear=1.15)}
def scene(h):
    p=HOURS[h]; rng=np.random.default_rng(); rng.bit_generator.state=STREAM      # the same stars and trees at every hour
    sc=sky(p['s'],[0,.4,.72,1]); st=new(W,SH); d=ImageDraw.Draw(st)
    for _ in range(90):
        x,y=rng.uniform(4,W-4),rng.uniform(3,62)*rng.uniform(.4,1); r=rng.uniform(.25,.7); a=rng.uniform(90,230)
        if p['star']: d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=(235,235,255,255 if p['star']==1 else int(min(255,a*p['star']))))
    if p['star']>1:
        q=np.random.default_rng(7)
        for _ in range(150):
            x,y,r=q.uniform(4,296),q.uniform(3,88),q.uniform(.15,.4); ell(st,x,y,r,r,(215,222,255,int(q.uniform(60,190))))
    sc.alpha_composite(st); e=p['ear']
    if e:
        sx,sy=246,24; glow(sc,sx,sy,20*max(1,e),(200,220,255),min(255,int(150*e)))
        for a,l in ((0,10),(90,13),(45,4.5),(135,4.5)):
            c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); w=.8
            poly(sc,[(sx+c*l,sy+s*l),(sx-s*w,sy+c*w),(sx-c*l,sy-s*l),(sx+s*w,sy-c*w)],(245,248,255,255))
    if h=='day':
        q=np.random.default_rng(12); cl=new(W,SH)
        for _ in range(26):
            x,y=q.uniform(0,300),q.choice([16,30,44])+q.uniform(-4,4); ell(cl,x,y,q.uniform(14,38),q.uniform(1,2.6),(214,226,230,54))
        sc.alpha_composite(blur(cl,2))
    G=[(98,11,.62,5,((60,34,48),(150,24,40),(222,30,46))),(112,9,.6,11,((20,20,40),(112,28,44),(272,34,46))),(126,7,.58,23,((58,24,42),(196,18,46))),(136,4,.5,31,((0,14,60),(300,12,60)))]
    B=[]
    for i,(b,am,ro,seed,pk) in enumerate(G):
        x,y=ridge(b,am,ro,seed,pk); fill(sc,x,y,*p['L'][i],SH)
        if i==1: j=np.argmin(np.where(x>225,y,999)); B.append((x[j],y[j],.8))
        if i==2:
            for m,s in ((x<100,1.25),((x>160)&(x<235),1.0)): j=np.argmin(np.where(m,y,999)); B.append((x[j],y[j],s))
        if i<3: haze(sc,b,p['h'])
    for x0,y0,s in B: poly(sc,[(x0-2.2*s,y0+1.5),(x0+2.2*s,y0+1.5),(x0+.8*s,y0-2*s),(x0-.8*s,y0-2*s)],(24,20,22,255))
    for _ in range(46):
        x=rng.choice([rng.uniform(0,80),rng.uniform(225,300)]); hh=rng.uniform(6,15); yb=rng.uniform(132,139)
        for q in range(4):
            w=hh*.24*(q+1)/4+.5; yt=yb-hh+hh*q*.21; poly(sc,[(x,yt),(x-w,yt+hh*.36),(x+w,yt+hh*.36)],p['pine']+(255,))
    return sc,B
for h in HOURS: sc,B=scene(h); scenery(sc,'scene-'+h)
# the panel is clear where the scene shows, and fades in under it
a=np.full(H*K,255.); z=int(20*K); a[:SH*K]=0; a[SH*K-z:SH*K]=255*(1-np.linspace(1,0,z)**1.1)
panel.putalpha(Image.fromarray(np.repeat(a.astype('uint8')[:,None],W*K,1)))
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
for y in (228,357,388,462): rule(y)
panel.alpha_composite(ov)
mask=Image.new('L',panel.size,0); ImageDraw.Draw(mask).rounded_rectangle([K,K,(W-1)*K,(H-1)*K],10*K,fill=255)
panel.putalpha(ImageChops.multiply(panel.getchannel('A'),mask)); save(panel,'panel')
# ---- beacons: fire by night, a taller flame and a column of smoke by day
def smoke(im,x,y,s,day):
    q=np.random.default_rng(int(x)); l=new(W,SH); a,c=(150,(52,48,50)) if day else (46,(120,84,70))
    for i in range(34):
        t=i/33; xx=x+t*t*30*s+math.sin(t*7)*2.4*s+q.uniform(-1,1)*t*3; yy=y-4*s-t*46*s; r=(1.1+t*6.2)*s
        ell(l,xx,yy,r,r*.85,c+(int(a*(1-t)**.8),))
    im.alpha_composite(blur(l,1.1))
def flame(im,x,y,s,day):
    if day: glow(im,x,y-3*s,15*s,(255,140,40),230); s*=1.25
    glow(im,x,y-3*s,26*s,(255,120,30),190); glow(im,x,y-3*s,11*s,(255,190,80),235)
    for w,h,c in ((2.8,10,(255,120,30,255)),(1.9,7,(255,185,60,255)),(1,4,(255,245,200,255))):
        poly(im,[(x+w*s*math.sin(a)*(.5+.5*math.cos(a/2))*1.3,y-h*s*(1-math.cos(a))/2) for a in np.linspace(0,2*math.pi,40)],c)
for day,suffix in ((False,''),(True,'-day')):
    for n,lit in (('beacon-first',B[1:2]),('beacon-rest',[B[0],B[2]])):
        im=new(W,SH)
        for b in lit: smoke(im,*b,day)
        for b in lit: flame(im,*b,day)
        save(im,n+suffix)
# ---- darkness + eye
dk=new(W,SH); a=np.zeros((SH*K,W*K,4),'uint8'); a[...,0]=16; a[...,1]=4; a[...,2]=6
a[...,3]=214
dk=Image.fromarray(a,'RGBA'); ex,ey=254,72
glow(dk,ex,ey,78,(190,40,10),170); d=ImageDraw.Draw(dk)
tw=[(142,138),(144.5,84),(143,80),(141,64),(142.5,53),(145,70),(147,72),(153,72),(155,70),(157.5,53),(159,64),(157,80),(155.5,84),(158,138)]
d.polygon([((x+ex-150)*K,min(138,y+ey-58)*K) for x,y in tw],fill=(8,5,7,255))
for r,c,al_ in ((30,(255,90,10),220),(17,(255,170,50),230)): glow(dk,ex,ey,r,c,al_)
d=ImageDraw.Draw(dk)
def lens(w,h,c): d.polygon([((ex+w*math.cos(t))*K,(ey+h*math.sin(t)*abs(math.sin(t))**.6)*K) for t in np.linspace(0,2*math.pi,120)],fill=c)
lens(13,6.8,(214,70,12,255)); lens(10.5,5.2,(255,150,36,255)); lens(6.5,4,(255,214,110,255))
d.polygon([(ex*K,(ey-5.6)*K),((ex+1.5)*K,ey*K),(ex*K,(ey+5.6)*K),((ex-1.5)*K,ey*K)],fill=(12,2,2,255)); scenery(dk,'darkness')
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
