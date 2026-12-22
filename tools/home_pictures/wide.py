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
def shoot():
    b=grad([(0,'f6e3b0'),(.45,'cdbb7c'),(.75,'7d8a4e'),(1,'3f4a26')]); b=glow(b,430,120,190,'ffe9a8',.9); b=bokeh(b,26,['fff0b8','ffe08a','d9e79a'],(18,60),4,(120,0,W,430),.3)
    b=hill(b,3,640,18,'5f6b34','2c331a',14)
    l=L();c=l.c; g=C.LinearGradient(210,0,650,0); [g.add_color_stop_rgb(p,*rgb(h)) for p,h in ((0,'3c2814'),(.3,'8a6438'),(.6,'a97e49'),(1,'4a321b'))]
    c.move_to(235,560); c.curve_to(250,650,215,720,120,790); c.line_to(120,800); c.line_to(684,800); c.curve_to(650,730,632,660,632,560); c.close_path(); c.set_source(g); c.fill()
    m=l.arr()[...,3]; n=noise(5,40,4); n2=cv2.resize(np.random.RandomState(3).rand(12,557).astype(np.float32),(TW,H),interpolation=cv2.INTER_CUBIC)
    b=over(b,l); b=tex(b,m,n2,.95); b=tex(b,m,n,.5)
    l=L();c=l.c; c.save(); c.translate(433,560); c.scale(1,.24); c.arc(0,0,200,0,7); c.restore(); g=C.RadialGradient(440,555,8,433,560,205); g.add_color_stop_rgb(0,*rgb('d3a96c')); g.add_color_stop_rgb(1,*rgb('e6c48c')); c.set_source(g); c.fill()
    for i in range(1,12):
        c.save(); c.translate(438-i*.4,558); c.scale(1,.24); c.arc(0,0,i*17+random.Random(i).uniform(-3,3),0,7); c.restore(); c.set_source_rgba(.42,.27,.12,.5); c.set_line_width(2.2); c.stroke()
    c.move_to(438,558); c.line_to(330,590); c.move_to(438,558); c.line_to(560,585); c.set_source_rgba(.3,.18,.08,.55); c.set_line_width(2.5); c.stroke(); b=over(b,l,.6)
    l=L();c=l.c; c.move_to(470,556); c.curve_to(486,470,440,380,462,262); g=C.LinearGradient(0,260,0,560); g.add_color_stop_rgb(0,*rgb('a9cf57')); g.add_color_stop_rgb(1,*rgb('5a7a2a')); c.set_source(g); c.set_line_width(11); c.stroke()
    for x,y,a,s in ((472,470,-.45,135),(464,430,-2.65,140),(456,365,-.75,120),(454,345,-2.35,118),(460,285,-1.1,100),(461,280,-2.0,96),(462,266,-1.57,84)): leaf(c,x,y,a,s,'d3ee7c','5f9a2c')
    sh=cv2.GaussianBlur(l.arr(),(0,0),9); sh[...,:3]=0; sh=np.roll(sh,(14,-8),(0,1)); b=over(b,sh,0,.3); b=over(b,l,.7); b=glow(b,470,200,130,'fff3c0',.35); save('shoot',b)
def star():
    b=grad([(0,'081634'),(.45,'1c3a6e'),(.68,'6a7da6'),(.8,'e0b07a')]); R=random.Random(2)
    l=L()
    for _ in range(560): x,y=R.uniform(XL,W),R.uniform(0,480); r=R.choice([1,1.3,1.6,2.3]); l.c.arc(x,y,r,0,7); l.c.set_source_rgba(1,1,.93,R.uniform(.3,.95)); l.c.fill()
    b=over(b,l,.6)
    x,y=430,190; b=glow(b,x,y,120,'9fc0ff',.55); b=glow(b,x,y,38,'fff2c4',1); b=glow(b,x,y,12,'ffffff',1)
    l=L();c=l.c
    for dx,dy,w in ((0,165,9),(105,0,8),(-105,0,8),(0,-150,9),(70,70,6),(-70,70,6),(70,-70,6),(-70,-70,6)):
        n=math.hypot(dx,dy); px,py=-dy/n*w,dx/n*w; poly(c,[(x+px,y+py),(x+dx,y+dy),(x-px,y-py)]); g=C.LinearGradient(x,y,x+dx,y+dy); g.add_color_stop_rgba(0,1,1,.95,1); g.add_color_stop_rgba(1,1,.95,.75,0); c.set_source(g); c.fill()
    b=over(b,l,1.2); b=glow(b,430,600,170,'ffd08a',.5)
    b=hill(b,8,590,30,'33466f','1b294a',3); b=hill(b,11,650,26,'18233f','0a1224',1)
    l=L();c=l.c; R=random.Random(6)
    for i in range(17):
        x=250+i*24+R.uniform(-6,6); w=R.uniform(26,46); h=R.uniform(26,66); y=655-abs(i-8)*-2; c.rectangle(x,y-h,w,h+30); c.set_source_rgb(*rgb(R.choice(['2a3553','222c48','343f5e']))); c.fill()
        if R.random()<.3: c.arc(x+w/2,y-h,w*.36,3.14,6.29); c.set_source_rgb(*rgb('3b4767')); c.fill()
        if R.random()<.75: c.rectangle(x+w*.35,y-h*.6,6,10); c.set_source_rgb(*rgb('ffcf73')); c.fill()
    g=l.arr(); b=over(b,l,.7); lt=np.where((g[...,2:3]>.9),g[...,:3],0); b=1-(1-b)*(1-np.clip(cv2.GaussianBlur(lt,(0,0),9)*3,0,1))
    b=hill(b,21,725,16,'0c1428','050914',1.5); save('star',b)
def hills():
    b=grad([(0,'5f94cf'),(.35,'b9d0e6'),(.55,'ffe0ab'),(.7,'ffd08a')]); b=glow(b,440,330,150,'fff0c0',1); b=glow(b,440,330,42,'ffffff',1)
    n=noise(9,150,5); cl=np.clip((n-.56)*3,0,.75)*np.clip(1-np.arange(H)/420,0,1)[:,None]; b=b*(1-cl[...,None])+cl[...,None]*np.array([.93,.96,1.],np.float32)
    for s,y,a,t,bo,bl,k in ((4,440,80,'8f9fc4','c6b9b4',2,1),(18,505,56,'66799f','a59a93',1.4,1),(23,575,52,'465f70','6f7a5c',1,.8),(31,660,34,'3f5a35','26391f',.8,.6),(41,745,22,'2b4224','14230f',1.5,.5)): b=hill(b,s,y,a,t,bo,bl,k)
    yy,xx=MG(); 
    b=glow(b,440,430,150,'ffdf9a',.45); save('hills',b)
def path():
    b=grad([(0,'8fc0e4'),(.3,'dbe6e4'),(.48,'fff0c4'),(.52,'cfd48a'),(1,'5d7d2c')]); b=glow(b,430,370,170,'fff3c4',1)
    b=hill(b,4,400,26,'a8b88a','9fb062',5); b=hill(b,14,440,14,'9db658','4f7426',2)
    l=L();c=l.c; c.move_to(424,428); c.curve_to(410,480,520,500,470,560); c.curve_to(420,630,250,690,170,800); c.line_to(560,800); c.curve_to(560,700,600,640,560,565); c.curve_to(530,500,432,480,436,428); c.close_path(); g=C.LinearGradient(0,430,0,800); g.add_color_stop_rgb(0,*rgb('fff2cc')); g.add_color_stop_rgb(1,*rgb('c69b62')); c.set_source(g); c.fill(); m=cv2.GaussianBlur(l.arr()[...,3],(0,0),2)
    b=over(b,l,2.5); b=tex(b,m,noise(3,26,4),.35)
    R=random.Random(5)
    for lay in range(3):
        l=L();c=l.c
        for _ in range(4900):
            y=R.uniform(450+lay*90,560+lay*130); x=R.uniform(XL,W); yi,xi=int(min(H-1,y)),int(min(TW-1,x+DX))
            if m[yi,xi]>.3: continue
            s=(y-420)*.13+4; c.move_to(x,y); c.curve_to(x+R.uniform(-3,3),y-s*.5,x+R.uniform(-s*.3,s*.3),y-s*.8,x+R.uniform(-s*.5,s*.5),y-s); c.set_source_rgba(*rgb(R.choice(['6f9a35','8bb544','4c7626','a9c95a','c7d670'])),.85); c.set_line_width(max(1,s*.06)); c.stroke()
            if R.random()<.05: c.arc(x,y-s,max(1.5,s*.09),0,7); c.set_source_rgb(*rgb(R.choice(['fff6d8','ffe07a','ffffff']))); c.fill()
        b=over(b,l,.7 if lay<2 else 1.6)
    b=glow(b,430,390,120,'fff0b8',.6); save('path',b)
def wheat():
    b=grad([(0,'ffe9b0'),(.4,'f3c266'),(.75,'b57a26'),(1,'6b430f')]); b=glow(b,440,150,170,'fff6d0',1); b=bokeh(b,30,['fff0b8','ffd877'],(14,52),9,(60,0,W,420),.28); R=random.Random(3)
    for lay,(n,bl,k,al) in enumerate(((190,8,.7,.6),(75,3,.95,.85),(8,.8,1.35,1))):
        l=L();c=l.c
        for i in range(n):
            x=R.uniform(XL,W+40) if lay<2 else 240+i*58+R.uniform(-14,14); top=R.uniform(300,520) if lay<2 else R.uniform(190,400); ln=R.uniform(-60,60)*k; c.move_to(x,H+10); c.curve_to(x,600,x+ln*.2,top+160,x+ln,top); c.set_source_rgba(*rgb('c48f34'),al); c.set_line_width(5*k); c.stroke()
            an=math.atan2(-160,ln*.8)
            for j in range(11):
                t=j*13*k; px,py=x+ln+math.cos(an)*(t-70*k),top+math.sin(an)*(t-70*k)
                for sg in(-1,1):
                    c.save(); c.translate(px,py); c.rotate(an+sg*.42); g=C.LinearGradient(0,-6*k,0,7*k); g.add_color_stop_rgba(0,*rgb('ffe39a'),al); g.add_color_stop_rgba(1,*rgb('b77a20'),al); c.scale(1,.42); c.arc(13*k,sg*8*k,12.5*k,0,7); c.set_source(g); c.fill(); c.restore()
                    if j>3: c.move_to(px,py); c.line_to(px+math.cos(an+sg*.22)*70*k,py+math.sin(an+sg*.22)*70*k); c.set_source_rgba(*rgb('ffe6a6'),al*.6); c.set_line_width(1.3*k); c.stroke()
        b=over(b,l,bl)
    b=glow(b,440,170,120,'fff3c8',.4); save('wheat',b)
def lake():
    b=grad([(0,'7fa8cf'),(.28,'e5d6cf'),(.42,'ffd9a0'),(.5,'ffcf92')]); b=glow(b,440,330,120,'fff0c8',1)
    b=hill(b,5,385,42,'8a93b4','a79fa8',3); b=hill(b,16,415,26,'4f6480','5c6572',1.6)
    up=b[60:430].copy(); w=cv2.resize(up[::-1],(TW,H-430)); yy,xx=np.mgrid[0:H-430,0:TW].astype(np.float32); k=(yy/90+.4)
    mx=xx+np.sin(yy*.55/(1+yy/160)+np.sin(xx/70)*1.4)*3.2*k; my=yy+np.sin(yy*.35/(1+yy/200)+xx/45)*2.2*k
    w=cv2.remap(w.astype(np.float32),mx.astype(np.float32),np.clip(my,0,H-431).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); w=w*.86+np.array([.16,.10,.05],np.float32)*.5; b[430:]=w
    l=L();c=l.c; R=random.Random(1)
    for _ in range(150): y=434+R.random()**1.6*330; s=(y-425)*.16+4; x=440+R.gauss(0,20+(y-430)*.18); c.move_to(x-s,y); c.line_to(x+s,y); c.set_source_rgba(1,.95,.78,R.uniform(.3,.8)); c.set_line_width(1+s*.05); c.stroke()
    b=over(b,l,1.1)
    l=L();c=l.c
    for i in range(34):
        x=560+R.uniform(-20,130); h=R.uniform(110,300); d=R.uniform(-45,20); c.move_to(x,H); c.curve_to(x,H-h*.5,x+d*.3,H-h*.8,x+d,H-h); c.set_source_rgb(*rgb(R.choice(['26331f','3a4a26','55602d']))); c.set_line_width(R.uniform(2.5,5)); c.stroke()
    b=over(b,l,1.3); save('lake',b)
def candle():
    b=grad([(0,'2a1a10'),(.5,'5b3818'),(1,'1f120a')]); x=455; b=glow(b,x,300,210,'e08a2e',.8); b=bokeh(b,16,['ffb85a','ffd68a'],(16,46),12,(60,60,W,520),.22)
    # open book, soft in front
    l=L();c=l.c; g=C.LinearGradient(0,600,0,790); g.add_color_stop_rgb(0,*rgb('ffe9bd')); g.add_color_stop_rgb(1,*rgb('b98548'))
    c.move_to(392,640); c.curve_to(330,590,190,598,60,640); c.line_to(20,770); c.curve_to(180,722,320,725,392,775); c.close_path(); c.set_source(g); c.fill()
    c.move_to(392,640); c.curve_to(460,590,590,598,684,628); c.line_to(684,752); c.curve_to(590,722,470,725,392,775); c.close_path(); c.set_source(g); c.fill()
    for i in range(9):
        t=i/9; 
        for sg in (-1,1): y=650+t*98; c.move_to(392+sg*28,y+2); c.curve_to(392+sg*100,y-28,392+sg*190,y-30,392+sg*265,y-14); c.set_source_rgba(.32,.2,.1,.5); c.set_line_width(3.2); c.stroke()
    c.move_to(392,640); c.line_to(392,775); c.set_source_rgba(.3,.17,.07,.7); c.set_line_width(4); c.stroke()
    l2=L();c=l2.c; g=C.LinearGradient(x-48,0,x+48,0); [g.add_color_stop_rgb(p,*rgb(h)) for p,h in ((0,'b9834a'),(.35,'fff0cf'),(.7,'f1d3a0'),(1,'9c6833'))]; c.rectangle(x-46,372,92,250); c.set_source(g); c.fill(); c.save(); c.translate(x,372); c.scale(1,.24); c.arc(0,0,46,0,7); c.restore(); c.set_source_rgb(*rgb('fff3cf')); c.fill(); c.move_to(x,372); c.curve_to(x+2,358,x-2,350,x+1,340); c.set_source_rgb(.2,.1,.05); c.set_line_width(5); c.stroke()
    b=over(b,l2,1); b=over(b,l,1.2)
    b=glow(b,x,378,60,'ffc86a',.7); b=glow(b,x,285,75,'ffb347',.9)
    l=L();c=l.c; c.move_to(x,190); c.curve_to(x+38,270,x+34,345,x,350); c.curve_to(x-34,345,x-34,280,x,190); g=C.LinearGradient(0,190,0,352); [g.add_color_stop_rgb(p,*rgb(h)) for p,h in ((0,'ffd15c'),(.45,'fff6cf'),(.85,'ffe08a'),(1,'f59a3a'))]; c.set_source(g); c.fill(); b=over(b,l,2.2); b=glow(b,x,300,22,'ffffff',.8); save('candle',b)
def tomb():
    b=np.ones((H,TW,3),np.float32)*np.array(rgb('4a3a2b')[::-1],np.float32); n=noise(7,120,6); n2=noise(17,34,4); b*=(.55+n*.7+n2*.25)[...,None]
    yy,xx=MG(); b*=np.clip(1.25-np.hypot(xx-430,yy-430)/620,.35,1.2)[...,None]
    l=L();c=l.c; c.move_to(300,690); c.curve_to(290,480,320,300,440,290); c.curve_to(560,300,590,480,585,690); c.close_path(); c.set_source_rgb(1,1,1); c.fill(); m=cv2.GaussianBlur(l.arr()[...,3:],(0,0),1.5)[...,None] if l.arr().ndim==2 else cv2.GaussianBlur(l.arr()[...,3],(0,0),1.5)[...,None]
    o=grad([(0,'fff3c8'),(.45,'fff6d8'),(.62,'ffe2a0'),(.8,'c9c47a'),(1,'7f8f47')]); o=glow(o,440,440,120,'ffffff',1); o=hill(o,6,600,16,'d9cf8c','8f9a50',6); o=hill(o,12,650,9,'9cac58','66783a',3)
    b=b*(1-m)+o*m
    rim=np.clip(cv2.GaussianBlur(m[...,0],(0,0),26)-m[...,0],0,1)[...,None]; b=1-(1-b)*(1-rim*np.array([.45,.75,1.],np.float32)*.9)
    # stone rolled aside
    l=L();c=l.c; c.arc(640,560,150,0,7); g=C.RadialGradient(560,490,10,640,560,155); g.add_color_stop_rgb(0,*rgb('d9bb8d')); g.add_color_stop_rgb(.6,*rgb('8c6d4a')); g.add_color_stop_rgb(1,*rgb('4a3826')); c.set_source(g); c.fill(); sm=l.arr()[...,3]; b=over(b,l,1); b=tex(b,sm,n2,.5); b=tex(b,sm,noise(31,60,4),.5)
    fl=np.clip((yy-690)/40,0,1)[...,None]; f=np.ones_like(b)*np.array(rgb('6b5338')[::-1],np.float32)*(.6+n2*.7)[...,None]; b=b*(1-fl)+f*fl
    l=L();c=l.c; poly(c,[(302,690),(584,690),(470,800),(60,800)]); c.set_source_rgba(1,.9,.62,.75); c.fill(); a=cv2.GaussianBlur(l.arr(),(0,0),14); b=1-(1-b)*(1-a[...,:3]*.7)
    b=glow(b,440,470,170,'fff0be',.55); save('tomb',b)
def sheep():
    b=grad([(0,'8dbfe6'),(.32,'dfeaf0'),(.48,'fff2cf'),(.55,'c9d68c'),(1,'5e8a30')]); b=glow(b,300,240,170,'fff6d8',.8); n=noise(19,140,5); cl=np.clip((n-.52)*3,0,.8)*np.clip(1-np.arange(H)/380,0,1)[:,None]; b=b*(1-cl[...,None])+cl[...,None]
    b=hill(b,5,400,40,'9fb79c','a9bd72',4); b=hill(b,9,470,34,'a5c25c','6e9a37',2); b=hill(b,26,560,26,'8db748','4a7422',1.2); R=random.Random(4)
    l=L();c=l.c
    for _ in range(8500): y=R.uniform(560,800); x=R.uniform(XL,W); s=(y-520)*.09+4; c.move_to(x,y); c.line_to(x+R.uniform(-s*.4,s*.4),y-s); c.set_source_rgba(*rgb(R.choice(['7fae3d','5f8d2c','a3c95a','4a7422'])),.8); c.set_line_width(1.6); c.stroke()
    b=over(b,l,.8)
    def sh(x,y,s,fl,bl):
        nonlocal b
        l=L();c=l.c; c.save(); c.translate(x,y+s*.62); c.scale(1,.2); c.arc(0,0,s*.95,0,7); c.restore(); c.set_source_rgba(.1,.2,.05,.4); c.fill(); b=over(b,l,s*.07)
        l=L();c=l.c; c.set_source_rgb(*rgb('4b3f36')); c.set_line_width(s*.13)
        for d in(-.5,-.3,.3,.48): c.move_to(x+d*s,y+s*.25); c.line_to(x+d*s,y+s*.62); c.stroke()
        R2=random.Random(int(x)); pts=[(math.cos(t)*.72,math.sin(t)*.42) for t in np.arange(0,6.28,.33)]+[(R2.uniform(-.55,.55),R2.uniform(-.3,.3)) for _ in range(46)]
        pts.sort(key=lambda p:-p[1])
        for px,py in pts:
            cx,cy=x+px*s,y+py*s; r=s*.17; g=C.RadialGradient(cx-r*.3,cy-r*.4,1,cx,cy,r); v=.98-.2*(py+.42)/.84; g.add_color_stop_rgb(0,min(1,v+.03),v,v*.94); g.add_color_stop_rgb(1,v*.86,v*.82,v*.72); c.arc(cx,cy,r,0,7); c.set_source(g); c.fill()
        hx,hy=x+fl*s*.86,y-s*.2; c.save(); c.translate(hx,hy); c.rotate(fl*.5); c.scale(1,.72); c.arc(0,0,s*.25,0,7); c.restore(); c.set_source_rgb(*rgb('5a4c41')); c.fill()
        c.save(); c.translate(hx-fl*s*.17,hy-s*.1); c.rotate(-fl*.5); c.scale(1,.42); c.arc(0,0,s*.15,0,7); c.restore(); c.set_source_rgb(*rgb('6b5b4e')); c.fill()
        c.arc(hx-fl*s*.12,hy-s*.2,s*.14,0,7); c.set_source_rgb(.95,.92,.84); c.fill()
        b=over(b,l,bl)
    sh(330,462,24,1,1.2); sh(400,472,28,-1,1.2); sh(600,455,24,-1,1.2); sh(560,540,56,-1,.9); sh(420,620,96,1,.8); save('sheep',b)

import os
os.makedirs('wide',exist_ok=True)
N=['shoot','star','tomb','path','lake','wheat','sheep','hills','candle']
for f in N: globals()[f]()
cv2.imwrite('/tmp/w.png',np.vstack([cv2.resize(cv2.imread(f'wide/{n}.png'),(1120,400),interpolation=cv2.INTER_AREA)[50:353] for n in N[:9]]))
