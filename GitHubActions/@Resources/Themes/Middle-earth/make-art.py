"""Paints the Rohan artwork for the Middle-earth theme: one scene for each time of day, the panels that
frame it, and the pieces that show the status. Needs Pillow and numpy.
Usage: python make-art.py <output folder>"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
out=sys.argv[1]; K=4; W=300; SH=138     # drawn at 4x, saved at 1x; SH = scene height
def save(im,n): im.resize((im.width//K,im.height//K),Image.LANCZOS).save(f'{out}/{n}.png',optimize=True)
def new(w=W,h=SH): return Image.new('RGBA',(w*K,h*K),(0,0,0,0))
def glow(im,x,y,r,c,a):
    yy,xx=np.mgrid[0:im.height,0:im.width]; g=np.hypot(xx-x*K,yy-y*K)/(r*K)
    l=Image.new('RGBA',im.size,tuple(c)+(0,)); l.putalpha(Image.fromarray((np.clip(1-g,0,1)**2.2*a).astype('uint8'))); im.alpha_composite(l)
def poly(im,pts,c): ImageDraw.Draw(im).polygon([(a*K,b*K) for a,b in pts],fill=tuple(c))
def ell(im,x,y,rx,ry,c): ImageDraw.Draw(im).ellipse([(x-rx)*K,(y-ry)*K,(x+rx)*K,(y+ry)*K],fill=tuple(c))
def line(im,pts,w,c): ImageDraw.Draw(im).line([(a*K,b*K) for a,b in pts],fill=tuple(c),width=max(1,int(w*K)),joint='curve')
def blur(im,r): return im.filter(ImageFilter.GaussianBlur(r*K))
def spline(P,n=10,closed=True):
    P=np.array(P,float); N=len(P); out=[]
    for i in range(N if closed else N-1):
        g=(lambda j:P[j%N]) if closed else (lambda j:P[min(max(j,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return [tuple(p) for p in out]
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
def sky(stops,p):
    t=np.linspace(0,1,SH*K); s=np.array(stops,float)
    c=np.stack([np.interp(t,p,s[:,i]) for i in range(3)],-1).astype('uint8')
    return Image.fromarray(np.repeat(c[:,None],W*K,1),'RGB').convert('RGBA')
def haze(im,base,c,a=46,h=14,bl=6):
    m=new(); ImageDraw.Draw(m).ellipse([-40*K,(base-6)*K,(W+40)*K,(base+h)*K],fill=tuple(c)+(a,)); im.alpha_composite(blur(m,bl))
def scenery(im,n):      # clipped to the panel's rounded top corners
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([K,K,(W-1)*K,(SH+40)*K],10*K,fill=255); im.putalpha(ImageChops.multiply(im.getchannel('A'),m)); save(im,n)
def panels(most,rgb,gain):      # one per number of rows; the scene shows through the clear top and fades into the panel
    for rows in range(1,most+1):
        H=202+58*rows; p=leather(H,rgb,gain); a=np.full(H*K,255.); z=20*K; a[:SH*K]=0; a[SH*K-z:SH*K]=255*(1-np.linspace(1,0,z)**1.1)
        p.putalpha(Image.fromarray(np.repeat(a.astype('uint8')[:,None],W*K,1))); save(frame(p,H,182),f'panel{rows}')
G=(176,137,66,255); g2=(112,84,40,255)
def leather(H,rgb,gain,rng=None):
    r=np.random.default_rng(1892); n=np.zeros((H*K,W*K))
    for s,a in ((6,3.2),(24,3.5),(90,4)):
        n+=(np.asarray(Image.fromarray(r.uniform(0,255,(H*K//s+2,W*K//s+2)).astype('uint8')).resize((W*K,H*K),Image.BICUBIC))/255-.5)*a*2
    if gain=='wood':   # long horizontal grain and plank seams
        g=Image.fromarray(r.uniform(0,255,(H*K//5+1,14)).astype('uint8')).resize((W*K,H*K),Image.BICUBIC); n=n*.5+(np.asarray(g)/255-.5)*11
        n[(np.arange(H*K)//K%46)==0]-=9; gain=(1,.62,.5)
    yy,xx=np.mgrid[0:H*K,0:W*K]; v=np.hypot((xx/(W*K)-.5)*1.3,(yy/(H*K)-.55)*1.2)
    return Image.fromarray(np.clip(np.stack([c+n*q-v*15 for c,q in zip(rgb,gain)],-1),0,255).astype('uint8'),'RGB').convert('RGBA')
def corners(p,H):
    d=ImageDraw.Draw(p)
    for sx,sy in ((0,0),(1,0),(0,1),(1,1)):
        T=lambda x,y:(((W-x) if sx else x),((H-y) if sy else y))
        cx,cy=T(9,9)
        # horse head
        U=lambda x,y:T(6+x,(6+(18-y)) if sy else 6+y)
        hd=[(1,17),(1.6,10),(4,5),(6.4,2.6),(6.9,.2),(8.2,2.4),(11,5),(15,9.6),(15.6,11.8),(13.8,12.8),(10.6,10.8),(8.6,10.6),(8.6,13.4),(10,17)]
        poly(p,[U(*q) for q in hd],G); line(p,[U(3.4,16.5),U(3.8,10.5),U(6,6)],.7,(66,38,20,255)); ell(p,*U(8.4,5.8),.7,.7,(50,24,14,255))
        line(p,[T(5.6,25.5),T(20,25.5)] if 0 else [U(0,18.4),U(12,18.4)],.8,g2)
def frame(p,H,rule):
    d=ImageDraw.Draw(p)
    for i,w,c,rad in ((2,1.4,G,9),(5.5,.6,g2,6.5)): d.rounded_rectangle([i*K,i*K,(W-i)*K-1,(H-i)*K-1],rad*K,outline=c,width=int(w*K))
    corners(p,H)
    if rule:
        ov=new(W,H); d=ImageDraw.Draw(ov); y=rule; c=W/2
        for x in range(22*K,(W-22)*K):
            u=abs(x/K-c)/(c-22)
            if u>.07: d.line([(x,y*K),(x,(y+.8)*K)],fill=(176,137,66,int(190*(1-u**2))))
        d.polygon([(c*K,(y-3.2)*K),((c+3.2)*K,(y+.4)*K),(c*K,(y+4)*K),((c-3.2)*K,(y+.4)*K)],outline=G,width=int(.9*K)); p.alpha_composite(ov)
    m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle([K,K,(W-1)*K,(H-1)*K],10*K,fill=255); p.putalpha(ImageChops.multiply(p.getchannel('A'),m)); return p
P={'dawn':dict(s=[(54,66,108),(142,108,116),(228,158,92),(255,212,128)],mt=((150,120,132),(224,168,128)),snow=(250,214,186),far=((176,136,78),(150,112,60)),near=((132,98,48),(58,42,26)),blade=(206,160,78),cl=(255,196,132),sun=1,k=1,lum=1),
'day':dict(s=[(42,86,132),(78,122,154),(132,162,166),(188,192,162)],mt=((108,134,152),(156,172,160)),snow=(222,230,228),far=((146,150,80),(128,134,66)),near=((106,114,52),(50,54,28)),blade=(182,180,96),cl=(236,238,226),sun=0,k=1,lum=.9),
'dusk':dict(s=[(48,30,56),(118,54,60),(204,98,52),(246,162,74)],mt=((106,62,74),(176,92,66)),snow=(214,136,110),far=((150,86,46),(122,68,38)),near=((96,54,32),(44,26,22)),blade=(190,112,54),cl=(250,130,76),sun=-1,k=.85,lum=.7),
'night':dict(s=[(6,10,26),(14,24,48),(36,52,82),(74,92,116)],mt=((30,42,66),(38,52,74)),snow=(74,92,122),far=((46,60,70),(36,48,56)),near=((26,36,42),(14,18,22)),blade=(88,108,116),cl=(70,86,120),sun=0,k=.45,lum=.28)}
def mul(c,k): return tuple(int(min(255,q*k)) for q in c)+(255,)
def limb(im,T,pts,w0,w1,c):
    n=len(pts)-1
    for i in range(n):
        a=w0+(w1-w0)*i/n; b=w0+(w1-w0)*(i+1)/n; (x0,y0),(x1,y1)=pts[i],pts[i+1]; L=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/L,(x1-x0)/L
        poly(im,[T(x0+nx*a/2,y0+ny*a/2),T(x1+nx*b/2,y1+ny*b/2),T(x1-nx*b/2,y1-ny*b/2),T(x0-nx*a/2,y0-ny*a/2)],c); X,Y=T(x1,y1); r=b/2*T.s; ell(im,X,Y,r,r,c)
COAT=[(214,206,192),(112,68,38),(150,146,142),(74,48,34),(168,112,58)]
def horse(im,x,y,s,i,k,rider=True,pose='gallop',torch=False,ph=0):
    """x,y = ground under the horse; facing right; units are roughly pixels at s=1"""
    class TT:
        def __call__(self,a,b): return (x+a*s,y+b*s)
    T=TT(); T.s=s; c=mul(COAT[i%5],k); dk=mul(COAT[i%5],k*.68); mane=mul((60,40,28) if i%5 not in(0,2) else (238,232,216),k)
    if pose=='gallop':
        A=[[(-7,-10),(-11,-6.5),(-15.5,-4.5+ph)],[(5.5,-9),(11,-7.5),(15.5,-5-ph)]]; B=[[(-6,-10),(-8,-5.5),(-12.5,-2+ph)],[(6.5,-9),(12.5,-9.5),(15.5,-7)]]
    else:
        A=[[(-6.6,-10),(-7.6,-5),(-6.8,0)],[(5.6,-9),(5.8,-4.6),(5.6,0)]]; B=[[(-5,-10),(-5.2,-5),(-4.4,-.3)],[(7,-9),(7.6,-5),(7,-.3)]]
    for L in B: limb(im,T,L,2.6,1.1,dk)
    poly(im,[T(*q) for q in spline([(-7.5,-14.5),(-12,-15.5 if pose=='gallop' else -13),(-17,-13.5 if pose=='gallop' else -7),(-13,-12 if pose=='gallop' else -6),(-8,-11.5)],6)],mane)
    poly(im,[T(*q) for q in spline([(-8.8,-12),(-7.4,-15),(-3,-15),(2,-14.6),(6.5,-15.6),(8.6,-12.4),(6.6,-8.4),(1,-7.8),(-4,-8.2),(-7.6,-8.4)],8)],c)
    if pose=='graze': N=[(5,-15),(9,-13.8),(13.4,-9),(15.8,-4),(14.8,-1.4),(12.4,-3),(11,-7),(6.6,-9)]
    elif pose=='gallop': N=[(4,-14.8),(8,-18.6),(12,-21),(13,-22.6),(13.6,-20.8),(18.2,-17.6),(17.8,-15.8),(13.8,-16.8),(11.4,-14.6),(7.6,-10)]
    else: N=[(4,-14.8),(6.8,-19.6),(9.6,-22.6),(10.3,-24.4),(11.2,-22.4),(15.2,-18.6),(14.6,-16.8),(11,-18),(9.6,-15),(7.6,-10)]
    poly(im,[T(*q) for q in spline(N,5)],c)
    limb(im,T,[N[0],N[1],N[2]],2.4,1.4,mane)
    for L in A: limb(im,T,L,3,1.2,c)
    if not rider:
        poly(im,[T(-2.6,-15.4),T(2.6,-15.2),T(2.8,-11.6),T(-2.6,-11.6)],mul((92,34,26),k)); return
    gr=mul((44,92,50),k); gd=mul((212,168,76),k); st=mul((176,180,180),k); lean=1.6 if pose=='gallop' else 0
    poly(im,[T(*q) for q in spline([(lean,-24.5),(-3,-22),(-10-lean*2 if lean else -4.4,-18.4),(-8.5-lean if lean else -4.8,-13.6),(-2,-14.4),(1,-15)],6)],gr)
    poly(im,[T(-2.6,-14),T(-1.4+lean,-23.6),T(2.4+lean,-23.4),T(2.6,-14)],mul((96,74,48),k)); limb(im,T,[(0,-14.6),(3,-11.2),(1.6,-7)],2.6,1.6,mul((70,46,32),k))
    if torch: limb(im,T,[(1.6+lean,-22),(6,-22.6),(6.4,-29)],1.3,.8,mul((110,76,44),max(k,.6)))
    else:
        a,b=((-6,-18),(17,-28.6)) if pose=='gallop' else ((5,-3),(6,-37)); limb(im,T,[a,b],.8,.8,mul((150,116,74),k)); q=(b[0]+3.2,b[1]-1.4) if pose=='gallop' else (b[0],b[1]-3.6)
        limb(im,T,[b,q],1.7,.3,st); fx=(b[0]-2,b[1]+.9) if pose=='gallop' else (b[0],b[1]+1)
        poly(im,[T(*fx),T(fx[0]-8,fx[1]+.4),T(fx[0]-6.4,fx[1]+2.2),T(fx[0]-8,fx[1]+4.2),T(fx[0],fx[1]+3.6)],gr); limb(im,T,[(1.6+lean,-22),(5,-20.5),(5.4,-22)],1.4,1,mul((96,74,48),k))
    X,Y=T(.8+lean,-25.6); ell(im,X,Y,1.9*s,2.2*s,mul((206,160,124),k)); poly(im,[T(*q) for q in((-1.6+lean,-24.6),(-1.5+lean,-27),(.6+lean,-28.6),(2.9+lean,-27),(2.9+lean,-26),(.6+lean,-25.6))],gd)
    poly(im,[T(*q) for q in((.6+lean,-28.8),(-3+lean,-29.4),(-6+lean,-26.4),(-3+lean,-26.8),(-.8+lean,-27.4))],mul((236,228,206),k))
    X,Y=T(-1.4+lean*.5,-18.4); ell(im,X,Y,3.4*s,3.6*s,gd); ell(im,X,Y,2.7*s,2.9*s,gr); ell(im,X,Y,.9*s,.9*s,gd)
    if torch:
        X,Y=T(6.6,-31); glow(im,X,Y,24*s,(255,130,40),190); glow(im,X,Y,9*s,(255,200,100),240); poly(im,[(X-1.5*s,Y+2*s),(X-1.8*s,Y),(X-.4*s,Y-4.6*s),(X+1.8*s,Y),(X+1.4*s,Y+2*s)],(255,226,140,255))
def dust(im,x,y,s,c,a=120):
    r=np.random.default_rng(int(x)); l=new()
    for i in range(22): t=r.uniform(0,1); q=(1.4+t*4.4)*s; ell(l,x-10*s-t*34*s,y-t*5*s+r.uniform(-1,1.5),q,q*.6,c[:3]+(int(a*(1-t)**.7),))
    im.alpha_composite(blur(l,1))
def edoras(sc,p,h):
    k={'dawn':1.05,'day':1,'dusk':.85,'night':.42}[h]; g=lambda c,m=1:mul(c,k*m)
    x,y=ridge(121,.8,.5,3); y=y-15*np.exp(-((x-50)/21)**4)-3*np.exp(-((x-50)/40)**4); y=np.where(x>104,200,y); a,b=p['far']; fill(sc,x,y,tuple((np.array(a)*1.02).clip(0,255).astype(int)),b,132)
    top=lambda X: float(y[int(X*K)])
    for off,x0,x1 in((3.4,18,84),(8.6,12,92)):      # palisades
        for X in np.arange(x0,x1,1.5): Y=top(X)+off; poly(sc,[(X,Y+1.6),(X,Y-1),(X+.6,Y-1.9),(X+1.2,Y-1),(X+1.2,Y+1.6)],g((104,74,44)))
    r=np.random.default_rng(8)
    for X in(20,27,34,66,72,79,24,31,69,76):          # thatched houses
        Y=top(X)+r.uniform(1,6.5); w=r.uniform(2.4,3.4); poly(sc,[(X-w,Y),(X+w,Y),(X+w,Y-1.8),(X-w,Y-1.8)],g((96,66,42))); poly(sc,[(X-w-.7,Y-1.5),(X-w*.5,Y-4),(X+w*.5,Y-4),(X+w+.7,Y-1.5)],g((178,140,72)))
        if h in('night','dusk'): ell(sc,X,Y-.8,.55,.55,(255,206,110,255))
    Y=top(50)+1; poly(sc,[(38,Y+2),(62,Y+2),(61,Y),(39,Y)],g((150,140,124)))             # Meduseld
    poly(sc,[(40,Y),(60,Y),(60,Y-3.6),(40,Y-3.6)],g((112,72,40)))
    for X in np.arange(41,60,2.6): line(sc,[(X,Y),(X,Y-3.6)],.6,g((214,166,74)))
    poly(sc,[(37.4,Y-3),(41.5,Y-9.4),(58.5,Y-9.4),(62.6,Y-3)],g((236,182,62),1.08)); poly(sc,[(37.4,Y-3),(41.5,Y-9.4),(44,Y-9.4),(41,Y-3)],g((176,122,40)))
    for i in range(1,4): line(sc,[(41,Y-3-i*1.6),(60.6-i*.9,Y-3-i*1.6)],.35,g((190,136,44)))
    for X,s in((41.5,-1),(58.5,1)): line(sc,[(X,Y-9.2),(X+s*1.6,Y-12),(X+s*3,Y-11.6)],.8,g((236,182,62)))
    if h!='day': glow(sc,50,Y-7,24,(255,190,80),{'dawn':190,'dusk':120,'night':120}[h])
    if h=='night': ell(sc,50,Y-1.4,1.1,1.5,(255,214,120,255))
    line(sc,[(33,top(33)+3),(33,Y-11)],.6,g((140,106,66))); poly(sc,spline([(33,Y-11),(29,Y-11.8),(25,Y-10.6),(21,Y-11),(22,Y-8.4),(21,Y-6),(26,Y-5.6),(33,Y-6.4)],5),g((48,108,58))); poly(sc,[(30.5,Y-7.4),(29.5,Y-9.8),(26.5,Y-10.2),(24.8,Y-9),(26.4,Y-8.7),(26.2,Y-7),(27.4,Y-8.2),(29.2,Y-7)],g((240,236,222)))
def scene(h):
    p=P[h]; sc=sky(p['s'],[0,.4,.68,.86]); r=np.random.default_rng(6)
    if h=='night':
        for _ in range(150): x,y,q=r.uniform(4,296),r.uniform(3,92),r.uniform(.2,.55); ell(sc,x,y,q,q,(225,230,250,int(r.uniform(70,220))))
        glow(sc,262,30,34,(200,215,245),130); m=Image.new('L',sc.size,0); q=ImageDraw.Draw(m); q.ellipse([253*K,21*K,271*K,39*K],fill=255); sc.paste((226,232,242,255),mask=m); ell(sc,259,27,2.4,2,(200,208,224,255)); ell(sc,265,32,3,2.4,(204,212,226,255))
    if p['sun']==1:
        glow(sc,238,103,150,(255,196,96),190); glow(sc,238,103,52,(255,226,150),235)
        l=new()
        for a in np.linspace(math.pi*1.04,math.pi*1.96,15): poly(l,[(238,103),(238+340*math.cos(a-.028),103+340*math.sin(a-.028)),(238+340*math.cos(a+.028),103+340*math.sin(a+.028))],(255,224,150,20))
        sc.alpha_composite(blur(l,1.2)); ell(sc,238,103,10,10,(255,246,206,255))
    if p['sun']==-1: glow(sc,6,106,150,(255,120,50),170); glow(sc,6,106,50,(255,190,96),200)
    cl=new()
    for _ in range(34): x,y=r.uniform(-10,310),r.choice([18,33,47,84])+r.uniform(-5,5); ell(cl,x,y,r.uniform(16,52),r.uniform(.7,2.4),p['cl']+(70,))
    sc.alpha_composite(blur(cl,1.2))
    x,y=ridge(106,5,.6,15,((132,9,34),(176,13,30),(206,8,26),(286,15,44))); fill(sc,x,y,*p['mt'],SH)
    m=Image.new('L',sc.size,0); d=ImageDraw.Draw(m); d.polygon([(0,0)]+[(a*K,(b)*K) for a,b in zip(x,y)]+[(W*K,0)],fill=255); m=ImageChops.invert(m); z=np.zeros((SH*K,W*K),'uint8'); lim=98+3*np.sin(np.arange(W*K)/K/2.3)+1.5*np.sin(np.arange(W*K)/K*1.9); z[np.arange(SH*K)[:,None]/K<lim]=150
    sc.paste(Image.new('RGBA',sc.size,p['snow']+(255,)),mask=ImageChops.multiply(m,Image.fromarray(z)))
    haze(sc,108,p['cl'],60,12,5)
    x,y=ridge(113,1.6,.5,21); fill(sc,x,y,*p['far'],SH); edoras(sc,p,h)
    if p['sun']==1: glow(sc,238,113,80,(255,220,130),120)
    x,y=ridge(120,2.2,.5,44,((250,3,70),)); fill(sc,x,y,*p['near'],SH)
    b=p['blade']; n=np.array(p['near'][0])
    for _ in range(1500):       # wind-blown grass
        x,yb=r.uniform(-4,300),r.uniform(120,138)**1; t=r.uniform(0,.75); hh=1+(yb-118)/8*r.uniform(.6,1.2); c=(n*(1-t)+np.array(b)*t).astype(int); line(sc,[(x,yb),(x+hh*.7,yb-hh)],.3,tuple(c)+(180,))
    return sc
for h in P: scenery(scene(h),'scene-'+h)
# ---- the riders, one per row, on 70 px wide strips (so none sticks out of the 300 px panel) with the rider's place at x=35; torches at night
LANES=[(124,.74),(129,.86),(134,.98),(126.5,.8),(131.5,.92)]
for i,(y,s) in enumerate(LANES):
    for night,suffix in ((False,''),(True,'-night')):
        k=.5 if night else 1
        im=new(70); dust(im,35,y,s*.8,(204,196,180) if not night else (90,100,120)); ell(im,35,y+.4,12*s,1.5*s,(10,8,8,80)); horse(im,35,y,s,i,k,True,'gallop',night,(i%3-1)*1.0); save(im,f'ride{i+1}'+suffix)
        im=new(70); ell(im,35,y,9*s,1.4,(10,8,8,90)); horse(im,35,y,s,i,k,True,'stand',night); save(im,f'wait{i+1}'+suffix)
# ---- the last run failed: a riderless horse and a fallen banner
for k,suffix in ((1,''),(.55,'-night')):
    im=new(); ell(im,172,130,12,1.8,(10,8,8,100)); horse(im,172,130,.98,0,k,False,'graze'); line(im,[(196,133),(226,122)],.9,mul((150,116,74),k))
    poly(im,spline([(226,122),(214,126.6),(212,130),(216,133),(225,132),(231,129),(230,124)],6),mul((48,108,58),k)); poly(im,[(218,130.4),(220,127.6),(224,127),(226,128.4),(223.6,129),(223,131),(221,129.6)],mul((240,236,222),k)); save(im,'fallen'+suffix)
# ---- no connection: the storm of Mordor
dk=Image.new('RGBA',(W*K,SH*K),(14,8,12,184)); l=new(); q=np.random.default_rng(2)
for _ in range(190): x=q.uniform(20,330); y=q.uniform(-10,30+(x/300)*82); a=q.uniform(14,34); c=q.uniform(8,34); ell(l,x,y,a,a*.42,(int(c*1.25),int(c*.95),int(c),150))
dk.alpha_composite(blur(l,3)); glow(dk,304,100,86,(190,40,14),190)
L=[(262,30),(256,48),(263,56),(254,74),(260,82),(253,101)]; g=new(); line(g,L,2.4,(255,90,50,200)); dk.alpha_composite(blur(g,2.4)); line(dk,L,.7,(255,206,170,255)); line(dk,[(263,56),(272,68),(270,78)],.5,(255,180,140,230))
scenery(dk,'storm')
panels(5,(50,24,17),'wood')
