"""Paints the Lothlorien artwork for the Middle-earth theme: one scene for each time of day, the panels that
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
        for ax in (0,1):
            S=(lambda x,y:T(y,x)) if ax else T
            pts=spline([(9,9),(14,6.8),(20,7.6),(26,10.5),(19,12.6),(13,12)]); poly(p,[S(*q) for q in pts],(134,122,62,255))
            line(p,[S(9,9),S(16,9.4),S(26,10.5)],.6,(60,58,30,255))
            line(p,[S(*q) for q in spline([(24,10),(30,8),(34,10),(32,13),(29,11.5)],8,False)],.7,G)
        ell(p,cx,cy,2.6,2.6,G); ell(p,cx,cy,1.2,1.2,(60,58,30,255))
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
P={'dawn':dict(bg=[(44,72,84),(98,130,136),(178,194,184)],far=(150,174,172),mid=((176,192,188),(84,108,112)),near=((206,214,206),(62,80,84)),leaf=[(66,72,48),(142,124,58),(206,176,92)],gr=((62,84,74),(24,36,32)),lamp=.45,wiz=((232,236,234),(132,148,156)),mist=(214,226,220),ray=0),
'day':dict(bg=[(38,62,34),(88,112,54),(168,170,88)],far=(142,152,84),mid=((178,182,132),(80,92,54)),near=((210,210,176),(66,72,48)),leaf=[(92,90,28),(176,146,44),(238,206,92)],gr=((78,98,42),(30,42,24)),lamp=.25,wiz=((246,242,222),(150,150,128)),mist=(222,218,140),ray=1),
'dusk':dict(bg=[(20,30,42),(56,78,84),(160,136,98)],far=(116,120,108),mid=((146,142,128),(54,62,68)),near=((178,168,148),(38,44,52)),leaf=[(56,48,28),(136,100,40),(206,154,64)],gr=((40,52,46),(18,26,26)),lamp=.8,wiz=((226,214,196),(108,108,120)),mist=(190,168,128),ray=0),
'night':dict(bg=[(5,13,22),(14,40,52),(44,86,94)],far=(50,88,96),mid=((104,134,142),(24,46,56)),near=((150,172,176),(20,34,42)),leaf=[(34,38,26),(94,80,36),(176,142,64)],gr=((18,38,36),(8,20,20)),lamp=1,wiz=((210,222,232),(86,104,124)),mist=(90,140,146),ray=0)}
yy,xx=np.mgrid[0:SH*K,0:W*K]/K
def trunk(im,x,w,base,light,dark,lean=0,flare=.9,seed=0,lx=-1):
    r=np.random.default_rng(seed); cx=x+lean*(base-yy)/100+np.sin(yy/23+seed)*w*.05
    hw=w/2*(1+flare*np.exp(-(base-yy)/9)+.25*np.exp(-yy/14)); u=(xx-cx)/hw
    nz=np.interp((u+1)*9+np.sin(yy/11+seed)*.4,np.arange(20),r.uniform(-1,1,20))
    t=np.clip(.5+.5*u*-lx+nz*.16,0,1)[...,None]; c=np.array(dark)*(1-t)+np.array(light)*t
    a=np.clip((1-np.abs(u))*hw*K,0,1)*(yy<base+np.abs(u)*1.5)*255
    im.alpha_composite(Image.fromarray(np.dstack([c,a]).clip(0,255).astype('uint8'),'RGBA'))
LAMPS=[(277,53,1),(249,71,.85),(268,92,.95),(66,62,.7),(222,48,.65),(14,42,.9),(90,40,.55),(286,29,.8)]
def talan(im,x,y,w,c,rail):
    poly(im,[(x-w,y),(x+w,y),(x+w*.7,y+2.6),(x-w*.7,y+2.6)],c); poly(im,[(x-w*.45,y+2.4),(x+w*.45,y+2.4),(x,y+7)],c)
    line(im,[(x-w,y-3.4),(x+w,y-3.4)],.5,rail)
    for i in np.linspace(-w,w,7): line(im,[(x+i,y),(x+i,y-3.4)],.4,rail)
    poly(im,spline([(x-w*.55,y-9),(x,y-14),(x+w*.55,y-9),(x+w*.3,y-10),(x,y-11.5),(x-w*.3,y-10)],6),c)
def leaves(im,cols,seed,n,ymax,edge,size,al=255):
    r=np.random.default_rng(seed); L=[]
    while len(L)<n:
        x,y=r.uniform(-4,304),r.uniform(-4,66); e=abs(x/150-1); lim=ymax+edge*e**2+8*math.sin(x/13+seed)+4*math.sin(x/5.1)
        if y<lim*r.uniform(.55,1): L.append((y,x))
    for y,x in sorted(L,key=lambda q:-q[0]):
        k=min(2,max(0,int(r.normal(.55+y/42,.65)))); c=np.array(cols[k])*r.uniform(.82,1.14); a=r.uniform(-1,1)+math.pi/2; s=size*r.uniform(.7,1.3)
        p=[(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a))) for u,v in ((-1,0),(-.2,.42),(.5,.3),(1.1,0),(.5,-.3),(-.2,-.42))]
        poly(im,p,tuple(int(min(255,q)) for q in c)+(al,))
def wizard(im,X,g,light,dark):
    li,da=light+(255,),dark+(255,); mid=tuple((a*3+b*2)//5 for a,b in zip(light,dark))+(255,); s=tuple(int(q*.62) for q in dark)+(255,)
    poly(im,[(X-10.5,g),(X-8,g-12),(X-5.8,g-24),(X-3.5,g-30),(X+3.5,g-30),(X+5.5,g-24),(X+7,g-12),(X+9.5,g)],mid)
    poly(im,[(X-10.5,g),(X-8,g-12),(X-5.8,g-24),(X-3.5,g-30),(X-1.6,g-29),(X-4,g-14),(X-5.4,g)],da)
    poly(im,[(X+1.5,g-20),(X+5.4,g-23),(X+7,g-12),(X+9.5,g),(X+3,g)],li)
    for a,b in ((-2.6,-1.6),(1,.8),(5,3.4)): line(im,[(X+a,g-.5),(X+b,g-17)],.55,da)
    poly(im,[(X+2,g-28),(X+15,g-25),(X+15.5,g-22.5),(X+12.4,g-16),(X+3,g-20)],li); poly(im,[(X+12.4,g-16),(X+15.5,g-22.5),(X+13,g-22),(X+9,g-18.2)],da)
    line(im,[(X-6,g-18.6),(X+6.4,g-18)],.9,s)
    ell(im,X+.1,g-32,3.7,4,(196,162,138,255) if sum(light)>650 else tuple(int(q*.72) for q in light)+(255,))
    poly(im,spline([(X-1.5,g-31),(X+4.8,g-32),(X+5.4,g-26),(X+3.4,g-18),(X+.6,g-24)],6),li); line(im,[(X+2.6,g-29),(X+3,g-21)],.4,mid)
    poly(im,[(X-3.9,g-34),(X-4.8,g-24),(X-1.4,g-27),(X-1.4,g-33)],mid)
    ell(im,X+.2,g-34.4,10.2,1.8,da); ell(im,X+.4,g-34.9,9.6,1.2,li)
    poly(im,spline([(X-5.6,g-34.6),(X-3.7,g-42),(X-3,g-48),(X-6.5,g-53),(X-.5,g-50),(X+2,g-43),(X+5.8,g-34.6)],8),li)
    poly(im,spline([(X-5.6,g-34.6),(X-3.7,g-42),(X-3,g-48),(X-6.5,g-53),(X-2,g-49.6),(X-1.6,g-42),(X-2.2,g-34.6)],8),da); line(im,[(X-5.2,g-35.8),(X+5.4,g-35.8)],1,s)
    line(im,[(X+14,g+1),(X+15.5,g-44)],1.5,(236,230,214,255) if sum(light)>650 else tuple(int(q*.9) for q in light)+(255,))
def scene(h):
    p=P[h]; day=h in('day','dawn'); sc=sky(p['bg'],[0,.45,1]); r=np.random.default_rng(5)
    glow(sc,150,112,120,p['mist'],105)
    bg=np.array(p['bg'][1])
    for i in range(17):    # misty depths of the wood
        x=8+i*17.6+r.uniform(-6,6); t=r.uniform(.25,.7); c=tuple((np.array(p['far'])*t+bg*(1-t)).astype(int)); trunk(sc,x,r.uniform(2.4,5),r.uniform(117,122),c,tuple(int(q*.9) for q in c),r.uniform(-2,2),.6,i)
    haze(sc,112,p['mist'],80,22,7)
    leaves(sc,[tuple((np.array(c)*.6+bg*.4).astype(int)) for c in p['leaf']],2,900,20,18,2.4)
    x,y=ridge(121,2.5,.5,8); g0,g1=p['gr']; fill(sc,x,y,tuple((np.array(g0)*.75+np.array(p['mist'])*.25).astype(int)),g0,SH)
    ml,md=p['mid']
    for x,w,b,s in ((66,9,125,3),(90,5,122,4),(222,7,123,5),(249,11,127,6)): trunk(sc,x,w,b,ml,md,0,1,s)
    if p['ray']:
        ry=new()
        for a,w in ((90,12),(140,20),(196,10),(236,16)): poly(ry,[(a,-5),(a+w,-5),(a+w*2-62,138),(a-74,138)],(255,240,160,40))
        sc.alpha_composite(blur(ry,2.2))
    wood=tuple(int(q*.8) for q in md)+(255,); rail=tuple(int(q*.85) for q in ml)+(255,)
    talan(sc,249,78,15,wood,rail); talan(sc,66,69,10,wood,rail)
    x,y=ridge(130,2.5,.5,31,((29,6,44),(284,6,50))); fill(sc,x,y,g0,g1,SH); gy=float(y[30*K])+1.5
    nl,nd=p['near']; trunk(sc,3,22,136,nl,nd,0,.7,11,1); trunk(sc,280,20,136,nl,nd,0,.9,12)
    talan(sc,277,60,17,wood,rail)
    for i in range(22):                       # stair winding up the great mallorn
        t=i/21; a=t*math.pi*3.4; X=280+math.sin(a)*10; Y=130-t*68
        if math.cos(a)>-.25: poly(sc,[(X-3,Y),(X+3,Y),(X+2.6,Y+1.3),(X-2.6,Y+1.3)],rail)
    leaves(sc,p['leaf'],9,1500,13,26,2.5)
    q=np.random.default_rng(3)
    for _ in range(70):                       # elanor and niphredil in the grass
        x,yb=q.uniform(8,292),q.uniform(125,136); ell(sc,x,yb,.55,.45,((236,204,96) if q.random()<.6 else (226,236,232))+(210 if day else 140,))
    # Galadriel's mirror
    st=tuple(int(q*.8) for q in nl)+(255,); poly(sc,[(217,135),(219,127),(225,127),(227,135)],tuple(int(q*.6) for q in nl)+(255,)); ell(sc,222,126,8.5,2.5,st); ell(sc,222,125.5,7,1.7,tuple(int(c*.8) for c in p['bg'][2])+(255,))
    wizard(sc,29,gy,*p['wiz']); tip=(44.6,gy-46.5)
    for x,y,q in LAMPS: line(sc,[(x,y-6*q),(x,y-2*q)],.35,(40,36,30,255)); ell(sc,x,y,1.4*q,2*q,(52,50,46,255))
    ell(sc,*tip,1.2,1.2,(230,236,244,255)); return sc,tip
for h in P: sc,tip=scene(h); scenery(sc,'scene-'+h)
# ---- light: the wizard's staff and the lamps, with a stronger core and less glow by day
for day,base,suffix in ((0,1,''),(1,.3,'-day')):
    l=new(); glow(l,*tip,24 if day else 34,(190,215,255),190); glow(l,*tip,13,(225,238,255),240); glow(l,*tip,8 if day else 6,(255,255,255),255); ell(l,*tip,1.7,1.7,(255,255,255,255)); save(l,'staff'+suffix)
    l=new()
    for i,(x,y,s) in enumerate(LAMPS,1):
        glow(l,x,y,(15+11*base)*s,(255,206,110),int(120+110*base)); glow(l,x,y,6.5*s,(255,232,160),245); ell(l,x,y,1.7*s,2.3*s,(255,250,222,255)); save(l,f'lamps{i}'+suffix)
# ---- falling leaves, and the glow of something coming
em=new(); glow(em,262,116,64,(230,70,15),200); glow(em,264,122,32,(255,140,40),200); q=np.random.default_rng(3)
for _ in range(46):
    x,y=q.uniform(12,290),q.uniform(34,134); a=q.uniform(0,3.1); s=q.uniform(1.2,2.1); c=P['day']['leaf'][2] if q.random()<.6 else P['dusk']['leaf'][2]
    poly(em,[(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a))) for u,v in ((-1,0),(0,.45),(1.1,0),(0,-.45))],c+(255,))
save(em,'ember')
for day,suffix in ((0,''),(1,'-day')):
    ba=new(); bx,by=265,130; bk=(14,5,6,255)
    if day: glow(ba,bx,by-20,62,(70,16,6),255); glow(ba,bx,by-24,60,(60,12,6),235)      # its shadow, so the fire shows in daylight
    glow(ba,bx,by-24,48,(255,80,15),240); glow(ba,bx,by-20,28,(255,165,50),235)
    for s in(-1,1): poly(ba,[(bx+s*a,by-b) for a,b in((3,30),(13,47),(28,56),(25,44),(31,33),(23,31),(22,20),(14,23),(9,12),(3,16))],(26,8,8,245))
    poly(ba,[(bx-9,by+4),(bx-5,by-12),(bx-8.5,by-27),(bx-4,by-32),(bx+4,by-32),(bx+8.5,by-27),(bx+5,by-12),(bx+9,by+4)],bk); ell(ba,bx,by-34,3.8,5,bk)
    for s in(-1,1):
        poly(ba,[(bx+s*a,by-b) for a,b in((1.5,37.5),(6,39),(8.5,45),(8,37.5),(3.4,34))],bk); poly(ba,[(bx+s*.7,by-34),(bx+s*2.7,by-35.4),(bx+s*2.3,by-33.6)],(255,215,90,255))
    k=np.random.default_rng(4)
    for _ in range(16):
        x=bx+k.uniform(-13,13); hh=k.uniform(5,13); w=k.uniform(1.2,2.4); b=by+6; poly(ba,[(x-w,b),(x-w*.5,b-hh*.5),(x+k.uniform(-1.5,1.5),b-hh),(x+w*.6,b-hh*.45),(x+w,b)],(255,int(k.uniform(95,190)),35,225))
    save(ba,'balrog'+suffix)
# ---- no data: the wood goes dark, and only the Eye shows in Galadriel's mirror
dk=Image.new('RGBA',(W*K,SH*K),(5,7,12,214)); ell(dk,222,125.5,7,1.7,(2,2,4,255)); glow(dk,222,120,26,(200,50,14),170); glow(dk,222,125,11,(255,110,20),220)
ell(dk,222,125.5,4.6,1.1,(255,150,40,255)); ell(dk,222,125.5,.7,1.1,(10,2,2,255)); scenery(dk,'darkness')
panels(4,(17,33,35),(.7,.95,.95))
