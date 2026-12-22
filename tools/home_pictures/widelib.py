import cairocffi as C,numpy as np,cv2,math,random
W,H=684,800
TW=2240; DX=TW-W; XL=-DX
def MG(): y,x=np.mgrid[0:H,0:TW]; return y,x-DX
class L:
    def __init__(s): s.s=C.ImageSurface(C.FORMAT_ARGB32,TW,H); s.c=C.Context(s.s); s.c.translate(DX,0); s.c.set_line_cap(1); s.c.set_line_join(1)
    def arr(s): return np.frombuffer(s.s.get_data(),np.uint8).reshape(H,TW,4).astype(np.float32)/255
def over(b,l,blur=0,op=1):
    a=l.arr() if isinstance(l,L) else l
    if blur: a=cv2.GaussianBlur(a,(0,0),blur)
    return b*(1-a[...,3:]*op)+a[...,:3]*op
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def grad(stops,ang=90,):
    l=L(); g=C.LinearGradient(0,0,0,H) if ang==90 else C.LinearGradient(0,0,W,H)
    for p,h in stops: g.add_color_stop_rgb(p,*rgb(h))
    l.c.set_source(g); l.c.paint(); return l.arr()[...,:3].copy()
def glow(b,x,y,r,h,k=1):
    yy,xx=MG(); d=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]*k
    c=np.array(rgb(h)[::-1],np.float32); return 1-(1-b)*(1-d*c)
def bokeh(b,n,hs,rr,seed,box=(XL,0,W,H),k=.35):
    R=random.Random(seed); 
    for _ in range(n):
        l=L(); x,y=R.uniform(box[0],box[2]),R.uniform(box[1],box[3]); r=R.uniform(*rr); h=rgb(R.choice(hs)); a=R.uniform(.35,1)*k
        l.c.arc(x,y,r,0,7); l.c.set_source_rgba(*h,a); l.c.fill_preserve(); l.c.set_source_rgba(*h,a*.5); l.c.set_line_width(3); l.c.stroke()
        a=cv2.GaussianBlur(l.arr(),(0,0),2.5); b=1-(1-b)*(1-a[...,:3])
    return b
def noise(seed,sc,oct=4):
    r=np.random.RandomState(seed); o=np.zeros((H,TW),np.float32); amp=1
    for i in range(oct):
        s=max(2,int(sc/2**i)); n=r.rand(H//s+3,TW//s+3).astype(np.float32); o+=amp*cv2.resize(n,(TW,H),interpolation=cv2.INTER_CUBIC); amp*=.5
    o-=o.min(); return o/o.max()
def poly(c,p,close=True):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    if close: c.close_path()
def ridge(seed,y,amp,rough=.5):
    r=np.random.RandomState(seed); x=np.arange(XL,W+5,4); v=np.zeros(len(x))
    for f,a in ((1.1,1),(2.7,.5),(6,.16),(14,.07*rough*2),(30,.025*rough*2)): v+=a*np.sin(x/W*6.28*f+r.rand()*6.28)
    return [(int(a),y-amp*b) for a,b in zip(x,v)]
def fill(c,p,top,bot,y0,y1):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*rgb(top)); g.add_color_stop_rgb(1,*rgb(bot)); poly(c,p); c.set_source(g); c.fill()
def hill(b,seed,y,amp,top,bot,blur=0,rough=.5):
    l=L(); fill(l.c,ridge(seed,y,amp,rough)+[(W+4,H),(XL,H)],top,bot,y-amp,min(H,y+260)); return over(b,l,blur)
def tex(b,mask,n,k): return b*(1+mask[...,None]*(n[...,None]-.5)*k)
def leaf(c,x,y,a,s,h1,h2):
    c.save(); c.translate(x,y); c.rotate(a); g=C.LinearGradient(0,-s*.35,0,s*.35); g.add_color_stop_rgb(0,*rgb(h1)); g.add_color_stop_rgb(1,*rgb(h2))
    c.move_to(0,0); c.curve_to(s*.3,-s*.42,s*.75,-s*.32,s,0); c.curve_to(s*.75,s*.3,s*.3,s*.36,0,0); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.1,.25,.05,.25); c.set_line_width(1.2); c.stroke()
    c.move_to(0,0); c.curve_to(s*.35,-s*.05,s*.7,-s*.03,s*.95,0); c.set_source_rgba(1,1,.8,.55); c.set_line_width(2); c.stroke()
    for t in (.25,.42,.6,.76):
        for sg in(-1,1): c.move_to(s*t,-s*.03); c.line_to(s*(t+.13),sg*s*.2*(1-abs(t-.45))); c.set_source_rgba(1,1,.8,.25); c.set_line_width(1.2); c.stroke()
    c.restore()
def save(n,b):
    g=np.random.RandomState(1).normal(0,.008,(H,TW,1)); b=np.clip(b+g,0,1); b=np.clip((b-.5)*1.06+.51,0,1)
    cv2.imwrite(f'wide/{n}.png',(b*255).astype(np.uint8))
# 1 shoot from the root
