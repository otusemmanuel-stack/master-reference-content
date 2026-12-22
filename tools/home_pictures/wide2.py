from widelib import *
import sys
def lg(c,x0,y0,x1,y1,st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,h in st: g.add_color_stop_rgb(p,*rgb(h))
    c.set_source(g)
def rg(c,x,y,r,st,fx=0,fy=0):
    g=C.RadialGradient(x+fx,y+fy,1,x,y,r)
    for p,h in st: g.add_color_stop_rgb(p,*rgb(h))
    c.set_source(g)
def shp(b,f,blur=.8,shadow=0,sx=6,sy=12):
    l=L(); f(l.c)
    if shadow:
        a=cv2.GaussianBlur(l.arr(),(0,0),12); a[...,:3]=0; a=np.roll(a,(sy,sx),(0,1)); a[:,:sx]=0; a[:sy]=0; b=over(b,a,0,shadow)
    return over(b,l,blur)
def sky(kind):
    k={'day':[(0,'6fa9dc'),(.4,'cfe3f0'),(.6,'fff1cf')],'dawn':[(0,'6d8fc4'),(.3,'e3b9ae'),(.55,'ffd796'),(.7,'ffe9bd')],'gold':[(0,'f7dc9a'),(.5,'eeb765'),(1,'9a6426')],'dusk':[(0,'243a72'),(.4,'7a6d9c'),(.65,'efa77c'),(.8,'ffd59a')],'night':[(0,'071230'),(.5,'16305f'),(.8,'3d5787')]}[kind]
    return grad(k)
def clouds(b,seed,k=.7,y=420,col=(1,1,1)):
    n=noise(seed,150,5); m=np.clip((n-.52)*3,0,k)*np.clip(1-np.arange(H)/y,0,1)[:,None]; return b*(1-m[...,None])+m[...,None]*np.array(col,np.float32)
def stars(b,seed,n=170,ym=520):
    R=random.Random(seed); l=L()
    for _ in range(int(n*3.27)): l.c.arc(R.uniform(XL,W),R.uniform(0,ym),R.choice([1,1.3,1.7,2.4]),0,7); l.c.set_source_rgba(1,1,.93,R.uniform(.3,.95)); l.c.fill()
    return over(b,l,.6)
def grass(b,y0,cols,seed,n=2200,k=1,bl=.8):
    R=random.Random(seed); l=L(); c=l.c
    for _ in range(int(n*3.27)):
        y=R.uniform(y0,H+20); x=R.uniform(XL,W); s=((y-y0)*.12+7)*k; c.move_to(x,y); c.line_to(x+R.uniform(-s*.45,s*.45),y-s); c.set_source_rgba(*rgb(R.choice(cols)),.85); c.set_line_width(max(1.2,s*.07)); c.stroke()
    return over(b,l,bl)
G=['7fae3d','5f8d2c','a3c95a','4a7422']
def sea(b,y,seed=1,sun=430,tint=(.3,.17,.06),refl=1):
    up=b[max(0,2*y-H):y][::-1].copy(); w=cv2.resize(up,(TW,H-y)).astype(np.float32); yy,xx=np.mgrid[0:H-y,0:TW].astype(np.float32); k=yy/90+.4
    mx=xx+np.sin(yy*.55/(1+yy/160)+np.sin(xx/70)*1.4)*3.2*k; my=yy+np.sin(yy*.35/(1+yy/200)+xx/45)*2.2*k
    w=cv2.remap(w,mx,np.clip(my,0,H-y-1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); b=b.copy(); b[y:]=w*.8+np.array(tint,np.float32)*.35
    R=random.Random(seed); l=L(); c=l.c
    for _ in range(int(170*refl)): v=y+4+R.random()**1.6*(H-y-20); s=(v-y)*.16+4; x=sun+R.gauss(0,18+(v-y)*.2); c.move_to(x-s,v); c.line_to(x+s,v); c.set_source_rgba(1,.95,.78,R.uniform(.25,.75)); c.set_line_width(1+s*.05); c.stroke()
    return over(b,l,1.1)
def tree(b,x,y,s,seed,cols,trunk=('8a6a48','3d2a1a'),bl=1,rnd=1):
    R=random.Random(seed); l=L(); c=l.c
    def br(x,y,a,ln,w,d):
        x2=x+math.cos(a)*ln; y2=y+math.sin(a)*ln; c.move_to(x,y); c.curve_to(x+math.cos(a+.3)*ln*.4,y+math.sin(a+.3)*ln*.4,x+math.cos(a-.2)*ln*.7,y+math.sin(a-.2)*ln*.7,x2,y2); lg(c,x-w,0,x+w,0,[(0,trunk[0]),(1,trunk[1])]); c.set_line_width(w); c.stroke()
        if d: 
            for q in (-.55,.05,.6): br(x2,y2,a+q+R.uniform(-.2,.2),ln*.68,w*.55,d-1)
        else: tips.append((x2,y2))
    tips=[]; br(x,y,-1.57,s*.34,s*.11,3); b=over(b,l,bl)
    l=L(); c=l.c; tips.sort(key=lambda p:p[1])
    for t in range(3):
        for tx,ty in tips:
            for _ in range(9):
                px,py=tx+R.gauss(0,s*.07),ty+R.gauss(0,s*.055); r=s*R.uniform(.018,.04); c.save(); c.translate(px,py); c.rotate(R.uniform(0,6)); c.scale(1,.5); c.arc(0,0,r,0,7); c.restore(); c.set_source_rgba(*rgb(cols[min(len(cols)-1,t+R.choice([0,0,1]))]),.9); c.fill()
    return over(b,l,bl)
def rays(b,x,y,n,seed,k=.25,col='ffeeb8',a0=.9,a1=2.4,ln=900):
    R=random.Random(seed); l=L(); c=l.c
    for _ in range(n): a=R.uniform(a0,a1); w=R.uniform(.02,.06); poly(c,[(x,y),(x+math.cos(a-w)*ln,y+math.sin(a-w)*ln),(x+math.cos(a+w)*ln,y+math.sin(a+w)*ln)]); g=C.RadialGradient(x,y,20,x,y,ln*.8); g.add_color_stop_rgba(0,*rgb(col),R.uniform(.3,.9)); g.add_color_stop_rgba(1,*rgb(col),0); c.set_source(g); c.fill()
    a=cv2.GaussianBlur(l.arr(),(0,0),9); return 1-(1-b)*(1-a[...,:3]*k)
def wood(b,y,seed=3,t='a8743c',d='4b2d12',blur=2):
    l=L(); l.c.rectangle(XL,y,TW,H-y); lg(l.c,0,y,0,H,[(0,t),(1,d)]); l.c.fill(); m=l.arr()[...,3]; b=over(b,l,blur); n=cv2.resize(np.random.RandomState(seed).rand(60,16).astype(np.float32),(TW,H),interpolation=cv2.INTER_CUBIC); return tex(b,m,n,.45)
def sunrise():
    b=sky('dawn'); b=clouds(b,3,.5,380,(.72,.78,.98)); b=glow(b,430,455,170,'ffe6a8',1); b=glow(b,430,455,46,'ffffff',1); b=sea(b,470); save('sunrise',b)
def lamp():
    b=grad([(0,'20140c'),(.6,'5e3a18'),(1,'2a180b')]); b=glow(b,300,420,180,'e79a3c',.85); b=bokeh(b,12,['ffb85a','ffd68a'],(16,40),3,(100,40,W,420),.2); b=wood(b,640)
    def f(c):
        c.move_to(300,520); c.curve_to(330,500,360,500,395,498); c.curve_to(430,470,540,470,575,505); c.curve_to(605,535,590,600,520,625); c.line_to(420,625); c.curve_to(370,610,350,560,300,545); c.close_path(); rg(c,470,520,190,[(0,'f1c88c'),(.5,'b5793f'),(1,'5c3416')],-60,-30); c.fill()
        c.arc(600,545,34,0,7); lg(c,560,0,640,0,[(0,'a86b34'),(1,'5a3417')]); c.set_line_width(14); c.stroke(); c.save(); c.translate(482,484); c.scale(1,.3); c.arc(0,0,42,0,7); c.restore(); c.set_source_rgb(*rgb('4a2a12')); c.fill()
        c.rectangle(425,622,90,18); lg(c,0,620,0,642,[(0,'a66a34'),(1,'5a3417')]); c.fill()
    b=shp(b,f,1,.5); x=302
    def fl(c): c.move_to(x,392); c.curve_to(x+30,450,x+28,515,x,522); c.curve_to(x-28,515,x-26,455,x,392); lg(c,0,392,0,522,[(0,'ffd15c'),(.5,'fff6cf'),(.9,'ffd77a'),(1,'f59a3a')]); c.fill()
    b=glow(b,x,460,80,'ffb347',.9); b=shp(b,fl,2); b=glow(b,x,470,22,'ffffff',.8); b=np.roll(b,60,1); b[:,:60]=b[:,60:61]; save('lamp',b)
def boat():
    b=sky('dawn'); b=glow(b,300,400,170,'ffe9b8',1); b=hill(b,5,430,30,'8d97b5','b7a9a4',3); b=sea(b,450,2,300)
    def f(c):
        c.move_to(455,560); c.line_to(455,255); c.set_source_rgb(*rgb('4a3322')); c.set_line_width(8); c.stroke()
        c.move_to(463,268); c.curve_to(560,350,590,450,585,520); c.line_to(463,535); c.close_path(); lg(c,460,0,600,0,[(0,'fffaf0'),(1,'d8c3a0')]); c.fill()
        c.move_to(447,300); c.curve_to(400,380,360,450,345,525); c.line_to(447,535); c.close_path(); lg(c,345,0,450,0,[(0,'e6d2b0'),(1,'fff6e4')]); c.fill()
        c.move_to(320,552); c.curve_to(400,572,540,572,625,545); c.curve_to(600,610,560,625,460,625); c.curve_to(380,625,340,605,320,552); lg(c,0,550,0,625,[(0,'a87242'),(1,'4f2f17')]); c.fill()
    b=shp(b,f,1); l=L(); f(l.c); a=l.arr()[::-1]; a=np.roll(a,2*622-H,0); a[:624]=0; b=over(b,a,7,.35); save('boat',b)
def rock():
    b=sky('day'); b=clouds(b,13,.8); b=glow(b,300,300,140,'fff3cf',.9); b=sea(b,520,3,300,(.35,.28,.12),.8)
    def f(c): poly(c,[(250,800),(300,640),(360,600),(385,560),(450,540),(560,535),(640,580),(684,590),(684,800)]); lg(c,260,520,684,800,[(0,'b9a68c'),(.5,'7d6a55'),(1,'41352a')]); c.fill()
    l=L(); f(l.c); m=l.arr()[...,3]; b=over(b,l,1); b=tex(b,m,noise(4,70,6),.9)
    def h(c):
        poly(c,[(478,545),(490,300),(550,300),(562,545)]); lg(c,478,0,562,0,[(0,'ffffff'),(.55,'f3e8d2'),(1,'b9a88c')]); c.fill()
        for y in (360,440,505): c.rectangle(484-(y-300)*.03,y,72+(y-300)*.06,24); lg(c,478,0,562,0,[(0,'33507f'),(1,'16294c')]); c.fill()
        c.rectangle(482,286,76,14); c.set_source_rgb(*rgb('22324f')); c.fill(); c.rectangle(497,240,46,46); lg(c,497,0,543,0,[(0,'fff3b8'),(1,'ffd36b')]); c.fill(); c.move_to(488,240); c.line_to(520,205); c.line_to(552,240); c.close_path(); c.set_source_rgb(*rgb('22324f')); c.fill()
    b=shp(b,h,.8,.25); b=glow(b,520,262,46,'ffe08a',.8); save('rock',b)
def olive():
    b=sky('gold'); b=glow(b,300,280,190,'fff3c4',1); b=hill(b,5,560,36,'c9b06a','8c7a3c',6); b=hill(b,8,620,18,'9c9a4c','55602a',2); b=grass(b,630,['a9a14c','7f8638','c9bb66','5f6b2c'],3,1800); b=tree(b,455,660,430,4,['5b6b38','86984f','b9c67c','dfe0a0']); save('olive',b)
def seedling():
    b=grad([(0,'dfeebc'),(.5,'a9c777'),(1,'4f6b2e')]); b=glow(b,420,180,180,'fffbd6',.95); b=bokeh(b,22,['fffbd0','e2f2a6'],(16,54),8,(100,0,W,430),.3)
    b=hill(b,12,610,14,'7a5535','2b1a0e',1.5); m=np.zeros((H,TW),np.float32); m[620:]=1; b=tex(b,m,noise(6,18,4),1)
    for x,s,bl in ((290,.55,3),(590,.6,2.4),(440,1.25,.7)):
        def f(c,x=x,s=s): c.move_to(x,625); c.curve_to(x+8*s,560,x-10*s,500,x,625-150*s); lg(c,0,470,0,630,[(0,'a6d158'),(1,'5a8a2c')]); c.set_line_width(10*s); c.stroke(); leaf(c,x,625-148*s,-.5,120*s,'d6f07f','5fa02c'); leaf(c,x,625-148*s,-2.65,120*s,'c8e872','559227'); leaf(c,x,625-150*s,-1.45,60*s,'e2f79a','7fb83e')
        b=shp(b,f,bl,.25)
    save('seedling',b)
def bread():
    b=grad([(0,'f3e8d3'),(.6,'d9c3a0'),(1,'a98a62')]); b=glow(b,300,150,220,'fffaf0',.9)
    l=L(); l.c.rectangle(XL,560,TW,240); lg(l.c,0,560,0,800,[(0,'ffffff'),(1,'d8cdbb')]); l.c.fill(); b=over(b,l,4)
    def cup(c):
        c.move_to(500,360); c.line_to(620,360); c.line_to(606,570); c.curve_to(590,585,530,585,514,570); c.close_path(); lg(c,500,0,620,0,[(0,'f7fbff'),(.3,'c7d9e8'),(.6,'eaf4fb'),(1,'9db6ca')]); c.fill(); c.save(); c.translate(560,360); c.scale(1,.2); c.arc(0,0,60,0,7); c.restore(); c.set_source_rgb(*rgb('ffffff')); c.fill(); c.save(); c.translate(560,372); c.scale(1,.18); c.arc(0,0,54,0,7); c.restore(); c.set_source_rgb(*rgb('bcd6e6')); c.fill()
    b=shp(b,cup,1,.3)
    def ld(c):
        c.move_to(230,640); c.curve_to(225,510,330,470,420,480); c.curve_to(520,488,560,560,545,640); c.curve_to(500,672,280,672,230,640); rg(c,370,560,220,[(0,'f3c27a'),(.55,'c98438'),(1,'7d4617')],-40,-70); c.fill()
        for i in range(4): x=290+i*58; c.move_to(x,515); c.curve_to(x+20,535,x+30,560,x+24,590); c.set_source_rgba(*rgb('ffe7bb'),.85); c.set_line_width(9); c.stroke()
    l=L(); ld(l.c); m=l.arr()[...,3]; b=shp(b,ld,1,.4); b=tex(b,m,noise(9,16,4),.3); save('bread',b)
def stream():
    b=sky('day'); b=glow(b,430,250,170,'fff6d6',.9); b=hill(b,6,380,44,'8fb09a','a5bf7c',5); b=hill(b,15,440,24,'7fa64f','3f6a26',2); b=grass(b,440,G,4,2600)
    l=L(); c=l.c; c.move_to(420,440); c.curve_to(470,500,330,540,400,610); c.curve_to(460,680,250,720,220,800); c.line_to(600,800); c.curve_to(600,730,560,680,520,610); c.curve_to(480,540,500,490,446,440); c.close_path(); lg(c,0,440,0,800,[(0,'eaf7ff'),(.4,'9cc9e2'),(1,'3f7ea6')]); c.fill(); m=l.arr()[...,3]; b=over(b,l,2); R=random.Random(2); l=L(); c=l.c
    for _ in range(420):
        x,y=R.uniform(200,620),R.uniform(445,800)
        if m[int(min(799,y)),int(x+DX)]>.5: s=(y-430)*.1+3; c.move_to(x-s,y); c.curve_to(x-s*.3,y-s*.2,x+s*.3,y+s*.2,x+s,y); c.set_source_rgba(1,1,1,R.uniform(.2,.75)); c.set_line_width(1.4+s*.04); c.stroke()
    b=over(b,l,1)
    for x,y,r in ((345,640,46),(560,700,60),(300,720,38),(520,585,26)): b=shp(b,lambda c:(c.save(),c.translate(x,y),c.scale(1,.6),c.arc(0,0,r,0,7),c.restore(),rg(c,x,y,r,[(0,'d8d2c4'),(1,'6c665a')],-r*.3,-r*.4),c.fill()),.9,.35)
    save('stream',b)
def grove():
    b=grad([(0,'f4f1b0'),(.4,'c6d47a'),(.7,'7f9c3f'),(1,'31491a')]); b=glow(b,430,120,190,'fffbe0',1); R=random.Random(3)
    for lay,(n,w,bl,c1,c2) in enumerate(((16,20,7,'a9b56a','8a9a50'),(10,36,3,'7f8248','56602c'),(5,64,1.2,'6a5232','2e2212'))):
        for i in range(-int(2.27*n),n):
            x=(i+R.uniform(.1,.9))*W/n
            if lay==2 and i>=0: x=[60,215,330,585,665][i]
            def f(c): c.move_to(x-w*.4,0); c.curve_to(x-w*.45,400,x-w*.5,600,x-w*.9,700+lay*24); c.line_to(x+w*.9,700+lay*24); c.curve_to(x+w*.5,600,x+w*.4,400,x+w*.4,0); c.close_path(); lg(c,x-w*.6,0,x+w*.6,0,[(0,c1),(1,c2)]); c.fill()
            b=shp(b,f,bl)
        b=hill(b,20+lay,590+lay*55,10,['a3b558','6f8f38','3f6322'][lay],['7f9c3f','42661f','1d3510'][lay],6-lay*2)
    b=grass(b,660,G,5,1600); l=L(); 
    for _ in range(2300): x,y=R.uniform(XL,W),abs(R.gauss(0,70)); leaf(l.c,x,y,R.uniform(0,6),R.uniform(14,30),R.choice(['cfe07a','9fbf45','6f9a35']),'4f7a24')
    b=over(b,l,1.6); b=rays(b,440,-60,16,4,.55); save('grove',b)
def book():
    b=grad([(0,'33220f'),(.5,'7a5226'),(1,'2a1a0c')]); b=glow(b,420,250,210,'f3b75a',.8); b=bokeh(b,16,['ffd58a','ffb95c'],(14,46),2,(80,20,W,430),.25); b=wood(b,640,5)
    def bk(x,y,w,h,c1,c2,gt=1):
        def f(c):
            c.rectangle(x+8,y+7,w-6,h-14); lg(c,0,y,0,y+h,[(0,'fff0c0'),(.5,'e3b85c'),(1,'a87826')]); c.fill()
            for i in range(6): c.move_to(x+8,y+10+i*(h-20)/5); c.line_to(x+w,y+10+i*(h-20)/5); c.set_source_rgba(.4,.25,.05,.3); c.set_line_width(1.5); c.stroke()
            for yy in (y,y+h-9): c.rectangle(x,yy,w+8,9); lg(c,x,0,x+w,0,[(0,c1),(1,c2)]); c.fill()
            c.move_to(x+14,y); c.curve_to(x-16,y+h*.25,x-16,y+h*.75,x+14,y+h); c.line_to(x+30,y+h); c.line_to(x+30,y); c.close_path(); lg(c,x-10,0,x+30,0,[(0,c1),(1,c2)]); c.fill()
            for q in (.25,.75): c.move_to(x-6,y+h*q); c.line_to(x+30,y+h*q); c.set_source_rgb(*rgb('e8c06a')); c.set_line_width(3); c.stroke()
        return f
    b=shp(b,bk(250,565,390,76,'3a2412','1c1008'),.8,.5); b=shp(b,bk(280,492,340,72,'24427a','0d1c3c'),.8,.4)
    def op(c):
        for sg in(-1,1): c.move_to(445,470); c.curve_to(445+sg*60,425,445+sg*140,428,445+sg*200,452); c.line_to(445+sg*190,494); c.curve_to(445+sg*130,470,445+sg*60,468,445,496); c.close_path(); lg(c,445,0,445+sg*200,0,[(0,'d9b577'),(.3,'fff6de'),(1,'f3dcae')]); c.fill()
    b=shp(b,op,.8,.35); b=glow(b,445,420,110,'ffe6a0',.45); save('book',b)
def temple():
    b=sky('dusk'); b=clouds(b,8,.35,400,(.75,.7,.95)); b=glow(b,430,560,220,'ffdf9e',.7); b=hill(b,5,590,34,'4f5a86','6a6480',3)
    def f(c):
        W1=[(0,'ffffff'),(.55,'f7eedb'),(1,'c3b194')]
        for x0,x1,y0 in ((270,620,520),(330,560,440)): c.rectangle(x0,y0,x1-x0,650-y0); lg(c,x0,0,x1,0,W1); c.fill()
        for x in (290,600): poly(c,[(x-18,520),(x,440),(x+18,520)]); lg(c,x-18,0,x+18,0,W1); c.fill()
        c.rectangle(405,320,80,130); lg(c,405,0,485,0,W1); c.fill(); c.rectangle(418,255,54,70); lg(c,418,0,472,0,W1); c.fill(); poly(c,[(416,256),(445,110),(474,256)]); lg(c,416,0,474,0,W1); c.fill()
        for x in range(288,616,34):
            c.move_to(x,625); c.line_to(x,566); c.curve_to(x,552,x+14,552,x+14,566); c.line_to(x+14,625); c.close_path(); lg(c,0,550,0,625,[(0,'fff0b0'),(1,'ffc65a')]); c.fill()
        for x in range(346,550,34): c.rectangle(x,462,12,40); lg(c,0,460,0,502,[(0,'fff0b0'),(1,'ffc65a')]); c.fill()
        c.rectangle(436,345,18,70); c.set_source_rgb(*rgb('ffd77a')); c.fill()
    b=shp(b,f,.8); b=glow(b,445,520,150,'ffe0a0',.28); b=hill(b,9,652,8,'2f4a2c','10200f',1.5); b=grass(b,665,['3f6a34','2c5026','5a8544'],6,900); save('temple',b)
def home():
    b=sky('dusk'); b=stars(b,4,50,250); b=glow(b,250,520,170,'ffc98a',.7); b=hill(b,6,560,40,'3a4a72','4b4d66',3); b=hill(b,13,630,14,'2f4a38','122016',1.5)
    def f(c):
        c.rectangle(340,470,250,175); lg(c,340,0,590,0,[(0,'f2dfbf'),(1,'a98a66')]); c.fill(); poly(c,[(312,478),(465,350),(618,478)]); lg(c,0,350,0,478,[(0,'7c4f33'),(1,'46291a')]); c.fill(); c.rectangle(535,372,30,70); c.set_source_rgb(*rgb('6b4a38')); c.fill()
        for x,y,w,h in ((372,520,56,58),(505,520,56,58)): c.rectangle(x,y,w,h); lg(c,0,y,0,y+h,[(0,'fff2bd'),(1,'ffbf54')]); c.fill(); c.move_to(x+w/3,y); c.line_to(x+w/3,y+h); c.move_to(x+2*w/3,y); c.line_to(x+2*w/3,y+h); c.move_to(x,y); c.line_to(x+w,y); c.set_source_rgb(*rgb('6b4a38')); c.set_line_width(4); c.stroke()
        c.move_to(444,645); c.line_to(444,560); c.curve_to(444,540,488,540,488,560); c.line_to(488,645); c.close_path(); lg(c,0,545,0,645,[(0,'ffdf96'),(1,'e09a3a')]); c.fill()
    b=shp(b,f,.8,.3); b=glow(b,466,560,120,'ffc864',.4); l=L(); poly(l.c,[(446,645),(486,645),(560,800),(360,800)]); l.c.set_source_rgba(*rgb('ffd08a'),.6); l.c.fill(); b=over(b,l,8); b=grass(b,665,['3d6640','27472c','5a7f4c'],2,900); b=tree(b,640,660,250,7,['1f3a28','355a38','4e7a48']); save('home',b)
def cosmos():
    b=grad([(0,'050a22'),(.5,'13204f'),(1,'0a1233')]); n=noise(5,170,6); yy,xx=MG(); d=np.exp(-((yy-(xx-430)*-.75-370)**2)/(2*120**2)); m=np.clip(n*d*1.5-.28,0,1)[...,None]
    b=1-(1-b)*(1-m*np.array([.95,.62,.75],np.float32)*.8); b=1-(1-b)*(1-np.clip(m-.3,0,1)*np.array([.6,.85,1.],np.float32)*1.1); b=stars(b,3,520,H); b=stars(b,9,60,H)
    for x,y in ((470,190),(560,520),(350,600)): b=glow(b,x,y,16,'dfe8ff',.9); b=glow(b,x,y,4,'ffffff',1)
    b=hill(b,8,735,26,'0a1026','03050f',1.5); save('cosmos',b)
def dove():
    b=sky('day'); b=clouds(b,21,.9,700); b=glow(b,440,280,210,'fff6da',.95); b=rays(b,440,-80,14,6,.5,'fff6d8')
    def f(c):
        c.move_to(300,440); c.curve_to(330,400,380,395,420,405); c.curve_to(480,410,540,450,600,520); c.line_to(560,520); c.line_to(575,555); c.line_to(530,530); c.curve_to(470,520,380,520,335,470); c.curve_to(322,462,310,458,300,440); lg(c,0,395,0,540,[(0,'ffffff'),(1,'c9d3e2')]); c.fill()
        c.arc(332,432,30,0,7); rg(c,332,432,31,[(0,'ffffff'),(1,'e3e9f2')],-8,-10); c.fill(); poly(c,[(306,430),(284,442),(306,446)]); c.set_source_rgb(*rgb('d99a3c')); c.fill(); c.arc(324,428,3.6,0,7); c.set_source_rgb(.15,.15,.2); c.fill()
        c.move_to(400,415); c.curve_to(380,330,420,220,520,170); c.curve_to(505,205,515,215,545,205); c.curve_to(525,240,540,250,570,250); c.curve_to(540,285,550,295,575,300); c.curve_to(545,325,545,340,560,352); c.curve_to(520,370,500,410,490,440); c.close_path(); lg(c,400,0,580,0,[(0,'ffffff'),(1,'c3cfe0')]); c.fill()
        c.move_to(385,412); c.curve_to(340,340,330,260,350,190); c.curve_to(365,220,380,220,392,200); c.curve_to(395,240,410,250,428,238); c.curve_to(420,290,430,340,455,415); c.close_path(); lg(c,330,0,455,0,[(0,'dbe4f0'),(1,'ffffff')]); c.fill()
        for i in range(5): c.move_to(440+i*8,400-i*8); c.curve_to(460+i*12,340-i*10,490+i*10,290-i*16,530+i*6,240+i*24); c.set_source_rgba(.6,.68,.8,.35); c.set_line_width(2); c.stroke()
    b=shp(b,f,.8,.15); save('dove',b)
def rainbow():
    b=grad([(0,'6d8fb0'),(.4,'b9cfdd'),(.62,'f3ecd2')]); b=clouds(b,5,.75,520,(.93,.95,.98)); b=glow(b,300,430,160,'fff0c4',.8); yy,xx=MG(); d=np.hypot(xx-330,yy-640)
    for i,h in enumerate(('8f7bd0','5b8fe0','58b98a','f2dc6a','f0b05a','e8926a')): a=np.exp(-((d-(330+i*15))**2)/(2*9**2))[...,None]*.42*np.clip((560-yy)/200,0,1)[...,None]; b=b*(1-a)+a*np.array(rgb(h)[::-1],np.float32)
    b=hill(b,5,560,40,'8aa88c','8fae5c',4); b=hill(b,11,630,24,'86b14a','3f6a24',1.5); b=grass(b,640,G,8,2000); b=tree(b,590,650,170,5,['3f6a2c','639040','93bb58']); save('rainbow',b)
def snow():
    b=grad([(0,'8fb4da'),(.4,'dbe8f3'),(.6,'fff3df')]); b=glow(b,430,330,150,'fff6df',.9); b=hill(b,4,430,80,'b9cbe2','e6eef7',2.5); b=hill(b,18,540,46,'dbe6f2','c3d3e6',1.5); b=hill(b,31,640,24,'ffffff','cddbeb',1.5); R=random.Random(3)
    for x,y,s in ((330,560,60),(380,556,46),(560,600,120),(640,590,96),(500,570,54)):
        def f(c):
            c.rectangle(x-s*.05,y,s*.1,s*.2); c.set_source_rgb(*rgb('4a3a2e')); c.fill()
            for i in range(4): t=y-s*1.3+i*s*.33; w=s*(.22+i*.12); poly(c,[(x,t-s*.12),(x+w,t+s*.42),(x-w,t+s*.42)]); lg(c,0,t,0,t+s*.42,[(0,'f6fbff'),(.45,'bcd0de'),(1,'4f7068')]); c.fill()
        b=shp(b,f,.9)
    l=L()
    for _ in range(430): l.c.arc(R.uniform(XL,W),R.uniform(0,H),R.uniform(1.5,5),0,7); l.c.set_source_rgba(1,1,1,R.uniform(.4,.95)); l.c.fill()
    b=over(b,l,1.2); save('snow',b)
def door():
    b=np.ones((H,TW,3),np.float32)*np.array(rgb('7d6750')[::-1],np.float32); l=L(); c=l.c; R=random.Random(4)
    for j in range(17):
        for i in range(-17,8): x=i*104+(j%2)*52; y=j*50; c.rectangle(x+2,y+2,100,46); v=R.uniform(.75,1.15); q=[min(1,k*v) for k in rgb('9a8064')]; c.set_source_rgb(*q); c.fill()
    b=over(b,l,1.2); b*=(.6+noise(6,50,5)*.7)[...,None]; b=glow(b,440,420,220,'ffd48a',.35)
    def ar(c,g): c.move_to(320-g,700); c.line_to(320-g,360); c.curve_to(320-g,200-g,560+g,200-g,560+g,360); c.line_to(560+g,700); c.close_path()
    b=shp(b,lambda c:(ar(c,26),lg(c,290,0,590,0,[(0,'e6d2ac'),(1,'8a7150')]),c.fill()),1,.4); b=shp(b,lambda c:(ar(c,0),lg(c,0,240,0,700,[(0,'fffdf0'),(.6,'ffeebc'),(1,'d8c98a')]),c.fill()),1)
    b=shp(b,lambda c:(poly(c,[(560,250),(684,190),(684,800),(560,700)]),lg(c,560,0,684,0,[(0,'8a5a2c'),(1,'4a2c12')]),c.fill()),1); b=shp(b,lambda c:[(c.move_to(560+i*41,250-i*20),c.line_to(560+i*41,700+i*33),c.set_source_rgba(.2,.1,.02,.6),c.set_line_width(4),c.stroke()) for i in (1,2)] and None,1)
    l=L(); c=l.c; c.rectangle(XL,700,TW,100); lg(c,0,700,0,800,[(0,'9c835f'),(1,'4c3b28')]); c.fill(); b=over(b,l,1.5); l=L(); poly(l.c,[(322,700),(558,700),(600,800),(150,800)]); l.c.set_source_rgba(1,.94,.72,.8); l.c.fill(); a=cv2.GaussianBlur(l.arr(),(0,0),12); b=1-(1-b)*(1-a[...,:3]*.75); b=glow(b,440,430,130,'fff6d6',.6); save('door',b)
def key():
    b=grad([(0,'1c2a4c'),(.5,'31466f'),(1,'101a30')]); b=glow(b,440,300,210,'f3cd7e',.65); b=bokeh(b,16,['ffe0a0','f4c56a'],(14,42),6,(80,20,W,500),.22); b=wood(b,620,2,'6b4a2a','2a190b')
    GD=[(0,'fff0b8'),(.4,'dba63c'),(.7,'9a6a14'),(1,'f0c968')]
    def f(c):
        c.save(); c.translate(455,440); c.rotate(-.75); 
        c.arc(-120,0,58,0,7); lg(c,0,-60,0,60,GD); c.set_line_width(24); c.stroke(); c.arc(-120,0,20,0,7); lg(c,0,-20,0,20,GD); c.set_line_width(9); c.stroke()
        c.rectangle(-60,-13,250,26); lg(c,0,-13,0,13,GD); c.fill(); c.rectangle(-58,-21,20,42); lg(c,0,-20,0,20,GD); c.fill()
        for x,h in ((120,62),(152,46),(174,62)): c.rectangle(x,8,16,h); lg(c,x,0,x+16,0,GD); c.fill()
        c.restore()
    b=shp(b,f,.8,.5,10,20); save('key',b)
def scales():
    b=grad([(0,'f1e6cf'),(.6,'c9ae82'),(1,'7a5c38')]); b=glow(b,400,220,220,'fffaf0',.8); b=wood(b,660,8,'8a5e34','3a220f'); GD=[(0,'8a5d12'),(.35,'f2ce73'),(.6,'c9952f'),(1,'6f4a0c')]
    def f(c):
        c.rectangle(437,270,16,370); lg(c,437,0,453,0,GD); c.fill(); c.save(); c.translate(445,648); c.scale(1,.22); c.arc(0,0,92,0,7); c.restore(); lg(c,350,0,540,0,GD); c.fill(); c.rectangle(270,284,350,12); lg(c,0,284,0,296,[(0,'f6dc92'),(1,'8a5d12')]); c.fill(); c.arc(445,262,20,0,7); rg(c,445,262,21,[(0,'fff0b8'),(1,'a87820')],-6,-6); c.fill()
        for x in (280,610):
            for d in(-62,62): c.move_to(x,294); c.line_to(x+d,460); c.set_source_rgb(*rgb('b8862c')); c.set_line_width(2.5); c.stroke()
            c.move_to(x-74,460); c.curve_to(x-60,520,x+60,520,x+74,460); c.close_path(); lg(c,x-74,0,x+74,0,GD); c.fill()
    b=shp(b,f,.8,.3); save('scales',b)
def glass():
    b=grad([(0,'e7eef6'),(.5,'c3cfdf'),(1,'7d8aa0')]); b=glow(b,330,220,200,'fff6df',.9); b=wood(b,650,4,'9a6c40','40260f'); WD=[(0,'5a3416'),(.35,'b57b42'),(1,'4a2a10')]
    def f(c):
        c.move_to(368,280); c.curve_to(368,420,440,430,442,470); c.curve_to(440,510,368,520,368,640); c.line_to(532,640); c.curve_to(532,520,460,510,458,470); c.curve_to(460,430,532,420,532,280); c.close_path(); g=C.LinearGradient(368,0,532,0); [g.add_color_stop_rgba(p,.95,.98,1,a) for p,a in ((0,.75),(.25,.3),(.7,.35),(1,.7))]; c.set_source(g); c.fill()
        c.move_to(384,370); c.curve_to(392,425,442,436,449,470); c.curve_to(458,436,508,425,516,370); c.curve_to(480,384,420,384,384,370); lg(c,0,370,0,470,[(0,'f2cf86'),(1,'c08c34')]); c.fill(); c.rectangle(448,465,4,130); c.set_source_rgb(*rgb('dba84c')); c.fill(); c.move_to(376,638); c.curve_to(380,600,430,580,450,560); c.curve_to(470,580,520,600,524,638); c.close_path(); lg(c,0,560,0,640,[(0,'f7dc9c'),(1,'b98028')]); c.fill()
        for x in (352,536): c.rectangle(x,270,13,378); lg(c,x,0,x+13,0,WD); c.fill()
        for y in (252,636): c.rectangle(335,y,230,24); lg(c,335,0,565,0,WD); c.fill()
    b=shp(b,f,.8,.3); save('time',b)
def flowers():
    b=sky('day'); b=glow(b,400,260,180,'fff6d6',.9); b=hill(b,7,430,36,'a6c08c','a9c56e',5); b=hill(b,12,500,20,'93b850','436e26',2.5); b=grass(b,520,G,3,2600); R=random.Random(5); pts=sorted([(R.uniform(XL,W),R.uniform(500,760)) for _ in range(90)],key=lambda p:p[1])
    for x,y in pts:
        s=(y-440)*.17
        def f(c):
            c.move_to(x,y+s*2.6); c.curve_to(x+s*.2,y+s*1.6,x-s*.2,y+s*.8,x,y); c.set_source_rgb(*rgb('5f8f33')); c.set_line_width(max(1.5,s*.12)); c.stroke()
            for i in range(6): 
                a=-1.57+(i-2.5)*.48; c.save(); c.translate(x,y+s*.25); c.rotate(a); c.move_to(0,0); c.curve_to(s*.4,-s*.36,s*1.0,-s*.26,s*1.3,0); c.curve_to(s*1.0,s*.26,s*.4,s*.36,0,0); lg(c,0,0,s*1.3,0,[(0,'f3e3a0'),(.4,'ffffff'),(1,'f3eef8')]); c.fill_preserve(); c.set_source_rgba(.6,.6,.72,.35); c.set_line_width(1); c.stroke(); c.restore()
            for i in (-1,0,1): c.move_to(x,y+s*.1); c.line_to(x+i*s*.25,y-s*.55); c.set_source_rgb(*rgb('e0a63a')); c.set_line_width(max(1,s*.07)); c.stroke()
        b=shp(b,f,max(.7,(690-y)*.02),.12,2,4)
    save('flowers',b)
def basket():
    b=grad([(0,'fbeecb'),(.55,'dcb676'),(1,'7a5126')]); b=glow(b,330,180,220,'fffbe8',.9); b=bokeh(b,16,['fff6d0','ffe39a'],(16,48),3,(60,0,W,380),.3); b=wood(b,650,6,'b07c48','4a2c12'); R=random.Random(2)
    for x,y,r,a,d in ((340,500,56,'f4d06a','b9791c'),(545,505,58,'e6b04e','a56a18'),(440,470,66,'b8d060','5f8a24'),(390,440,46,'f2a64e','b4611c'),(500,430,50,'f6d880','c78a24'),(445,395,42,'c9dc78','6f9a2e')): b=shp(b,lambda c:(c.arc(x,y,r,0,7),rg(c,x,y,r*1.15,[(0,'fff6d2'),(.25,a),(1,d)],-r*.35,-r*.4),c.fill(),c.move_to(x,y-r+4),c.line_to(x+6,y-r-14),c.set_source_rgb(*rgb('5a3a18')),c.set_line_width(5),c.stroke()),.8,.3)
    for x,y,a in ((470,372,-.4),(420,385,-2.6)): b=shp(b,lambda c:leaf(c,x,y,a,70,'b9d860','4f8024'),.8,.2)
    def k(c):
        c.move_to(262,520); c.line_to(628,520); c.curve_to(618,600,600,640,580,668); c.line_to(310,668); c.curve_to(290,640,272,600,262,520); lg(c,262,0,628,0,[(0,'c58c4c'),(.4,'e2b274'),(1,'7a4c20')]); c.fill()
        for j in range(5):
            for i in range(17): x=266+i*22+(j%2)*11; y=530+j*28; c.save(); c.translate(x+8,y+8); c.scale(1,.55); c.arc(0,0,12,0,7); c.restore(); c.set_source_rgba(*rgb('f3cf98' if (i+j)%2 else '9a6630'),.7); c.fill()
        c.rectangle(252,508,386,20); lg(c,252,0,638,0,[(0,'d9a362'),(1,'8a5a28')]); c.fill()
    b=shp(b,k,.8,.35); save('basket',b)
def vine():
    b=grad([(0,'eef4c4'),(.5,'b5cc72'),(1,'4f7028')]); b=glow(b,330,160,200,'fffde0',.95); b=bokeh(b,24,['fffdd0','dff0a0'],(16,54),7,(60,0,W,H),.28)
    b=shp(b,lambda c:(c.move_to(120,150),c.curve_to(280,90,450,190,684,110),lg(c,0,90,0,180,[(0,'a57a4c'),(1,'4a3018')]),c.set_line_width(24),c.stroke(),c.move_to(455,150),c.curve_to(450,190,455,215,450,240),c.set_line_width(9),c.stroke()),1); R=random.Random(4)
    P=[(450+(i-(6-j)/2)*52+R.uniform(-5,5),270+j*48,R.uniform(27,32)) for j in range(7) for i in range(7-j)]
    for x,y,r in P[::-1]: b=shp(b,lambda c:(c.arc(x,y,r,0,7),rg(c,x,y,r*1.1,[(0,'e6d4ff'),(.3,'8a62b8'),(1,'2f1650')],-r*.35,-r*.4),c.fill()),.7,.25,3,6)
    for x,y,a,s in ((330,170,2.2,150),(560,160,.7,160),(420,150,-2.4,110)): b=shp(b,lambda c:(leaf(c,x,y,a-.5,s*.8,'c9e070','4f8a26'),leaf(c,x,y,a+.5,s*.8,'c0da66','467f22'),leaf(c,x,y,a,s,'d8ec86','5a9630')),.8,.25)
    save('vine',b)
def manger():
    b=grad([(0,'1d130c'),(.5,'4c3018'),(1,'1f130a')]); b=glow(b,450,330,230,'f0b45c',.85); b=shp(b,lambda c:[(c.move_to(x,0),c.line_to(x+R*0,H),c.set_source_rgba(.1,.05,.02,.45),c.set_line_width(5),c.stroke()) for x,R in ((40,0),(150,0),(260,0),(370,0),(480,0),(590,0))] and None,3); b=rays(b,450,-60,12,3,.6,'ffe6a8'); b=wood(b,690,3,'6b4a26','22140a',4)
    def tr(c):
        for a,bx in ((300,360),(600,540)): c.move_to(a,740); c.line_to(bx,480); c.move_to(bx+(-60 if a<450 else 60)*-1,740); 
        c.set_source_rgb(*rgb('5a3a1c')); c.set_line_width(18); c.stroke(); poly(c,[(270,500),(630,500),(590,640),(310,640)]); lg(c,0,500,0,640,[(0,'b57e44'),(1,'5a3818')]); c.fill()
        for y in (545,592): c.move_to(284,y); c.line_to(616,y); c.set_source_rgba(.2,.1,.03,.6); c.set_line_width(4); c.stroke()
    b=shp(b,tr,1,.5); R=random.Random(8); l=L(); c=l.c
    for _ in range(620): x=R.uniform(265,635); y=505-abs(R.gauss(0,1))*24*(1-((x-450)/210)**2); a=R.uniform(-.7,.7); s=R.uniform(24,62); c.move_to(x,y); c.line_to(x+math.cos(a)*s*R.choice((-1,1)),y+math.sin(a)*s*.5); c.set_source_rgba(*rgb(R.choice(['ffe49a','e3b554','c08c34','fff2c4'])),.9); c.set_line_width(R.uniform(1.6,3)); c.stroke()
    b=over(b,l,.7)
    b=shp(b,lambda c:(c.move_to(345,490),c.curve_to(370,430,520,425,560,485),c.curve_to(520,512,390,512,345,490),lg(c,0,430,0,510,[(0,'ffffff'),(1,'d8c8a8')]),c.fill()),1.2,.2); b=glow(b,450,450,100,'fff0c0',.55); save('manger',b)
def scroll():
    b=grad([(0,'3a2612'),(.5,'86592a'),(1,'2c1b0c')]); b=glow(b,400,230,220,'f6c878',.75); b=wood(b,600,9,'8f6234','361f0d')
    def f(c):
        c.rectangle(300,300,300,320); lg(c,300,0,600,0,[(0,'d8b77c'),(.15,'fbeac2'),(.85,'f3dbaa'),(1,'c79c5c')]); c.fill()
        R=random.Random(3)
        for i in range(10): y=345+i*26; c.move_to(338,y); c.line_to(338+R.uniform(180,225),y); c.set_source_rgba(.3,.18,.07,.55); c.set_line_width(4); c.set_dash([R.uniform(18,40),8,R.uniform(10,24),7]); c.stroke(); c.set_dash([])
        for y in (285,610):
            c.rectangle(285,y,330,34); lg(c,0,y,0,y+34,[(0,'c89a5a'),(.4,'fff0cc'),(1,'a87a3c')]); c.fill()
            for x in (262,615): c.rectangle(x,y+5,24,24); lg(c,0,y,0,y+34,[(0,'8a5a28'),(.4,'c98e4c'),(1,'4a2c10')]); c.fill(); c.arc(x+(0 if x<400 else 24),y+17,15,0,7); rg(c,x+(0 if x<400 else 24),y+17,16,[(0,'e2b274'),(1,'5a3614')],-4,-5); c.fill()
    b=shp(b,f,.8,.45); save('scroll',b)
def palm():
    b=sky('gold'); b=glow(b,300,260,200,'fff6d0',1); b=hill(b,9,610,26,'d9bd80','a07c44',5)
    def fr(c,x,y,a,s,bend):
        px,py=x,y; 
        for i in range(26):
            t=i/26; ang=a+bend*t; nx,ny=px+math.cos(ang)*s/26,py+math.sin(ang)*s/26; c.move_to(px,py); c.line_to(nx,ny); c.set_source_rgb(*rgb('7a8a34')); c.set_line_width(6*(1-t)+2); c.stroke()
            for sg in(-1,1): ln=s*.34*math.sin(math.pi*(.12+t*.85)); q=ang+sg*(1.0-.45*t); c.move_to(nx,ny); c.curve_to(nx+math.cos(q)*ln*.5,ny+math.sin(q)*ln*.5-4,nx+math.cos(q)*ln*.8,ny+math.sin(q)*ln*.8,nx+math.cos(q-.1*sg)*ln,ny+math.sin(q-.1*sg)*ln+8); lg(c,nx,ny-40,nx,ny+60,[(0,'c6d468'),(1,'4d7a2a')]); c.set_line_width(5.5*(1-t*.5)); c.stroke()
            px,py=nx,ny
    for x,y,a,s,bd,bl in ((700,150,2.5,420,.5,3),(520,830,-2.0,520,.7,1.2),(640,820,-1.75,600,-.35,.8),(400,840,-1.5,430,-.6,1.6)): b=shp(b,lambda c:fr(c,x,y,a,s,bd),bl,.12)
    save('palm',b)
def camels():
    b=grad([(0,'0b1a3e'),(.45,'32508a'),(.7,'b58a86'),(.85,'f0b97c')]); b=stars(b,7,150,420); b=glow(b,560,130,70,'fff0c0',.9); b=glow(b,560,130,12,'ffffff',1)
    b=shp(b,lambda c:[(poly(c,[(560-w*(dy!=0),130-w*(dx!=0)),(560+dx,130+dy),(560+w*(dy!=0),130+w*(dx!=0))]),c.set_source_rgba(1,1,.92,.85),c.fill(),c.save(),c.translate(560,130),c.rotate(.785),c.translate(-560,-130),poly(c,[(560-3*(dy!=0),130-3*(dx!=0)),(560+dx*.6,130+dy*.6),(560+3*(dy!=0),130+3*(dx!=0))]),c.fill(),c.restore()) for dx,dy,w in ((0,84,5),(0,-84,5),(84,0,5),(-84,0,5))] and None,1.6); b=hill(b,5,560,46,'a06c5c','7a4c40',3,.1); b=hill(b,14,640,40,'6b4038','331d1c',1,.05)
    def cm(c,x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*rgb('1d1218'))
        c.move_to(-50,-60); c.curve_to(-30,-78,-20,-108,0,-108); c.curve_to(20,-108,28,-78,48,-66); c.curve_to(66,-60,74,-90,82,-112); c.curve_to(86,-126,110,-126,122,-116); c.line_to(120,-106); c.curve_to(106,-104,100,-100,98,-88); c.curve_to(94,-60,78,-36,50,-34); c.line_to(-46,-34); c.curve_to(-58,-40,-58,-52,-50,-60); c.fill()
        for lx in (-44,-30,34,48): c.move_to(lx,-40); c.line_to(lx+3,0); c.set_line_width(7); c.stroke()
        c.arc(0,-150,10,0,7); c.fill(); c.move_to(-18,-100); c.curve_to(-16,-140,16,-140,20,-100); c.close_path(); c.fill(); c.restore()
    b=shp(b,lambda c:(cm(c,300,622,.7),cm(c,430,632,.85),cm(c,575,650,1.0)),.7); save('camels',b)
def well():
    b=sky('gold'); b=glow(b,300,220,200,'fff6d0',1); b=hill(b,7,520,30,'d3b36e','94783c',5); b=hill(b,3,620,12,'b39252','5c4320',2)
    l=L(); c=l.c; c.move_to(290,560); c.line_to(300,730); c.curve_to(360,770,540,770,600,730); c.line_to(610,560); c.close_path(); lg(c,290,0,610,0,[(0,'e0cba4'),(.5,'b39a74'),(1,'5f4c34')]); c.fill(); m=l.arr()[...,3]; b=shp(b,lambda c:None,.5); b=over(b,l,1); R=random.Random(3); l=L(); c=l.c
    for j in range(5):
        for i in range(8): x=296+i*40+(j%2)*18; y=572+j*36+10*math.sin((x-290)/320*3.14); c.rectangle(x,y,37,33); v=R.uniform(-.12,.12); c.set_source_rgba(*(0,0,0) if v<0 else (1,1,.9),abs(v)*1.6); c.fill_preserve(); c.set_source_rgba(.25,.17,.08,.5); c.set_line_width(2.4); c.stroke()
    a=l.arr()*m[...,None]; b=over(b,a,.7); b=tex(b,m,noise(8,30,4),.35)
    def rm(c): c.save(); c.translate(450,560); c.scale(1,.26); c.arc(0,0,172,0,7); c.restore(); lg(c,280,0,620,0,[(0,'f0dfbc'),(1,'a58a60')]); c.fill(); c.save(); c.translate(450,562); c.scale(1,.25); c.arc(0,0,126,0,7); c.restore(); lg(c,0,530,0,595,[(0,'2f5f80'),(1,'a8d6ea')]); c.fill()
    b=shp(b,rm,.8); b=glow(b,440,572,50,'ffffff',.5)
    def pt(c): c.move_to(548,545); c.curve_to(505,500,520,440,560,430); c.line_to(560,405); c.curve_to(550,398,622,398,612,405); c.line_to(612,430); c.curve_to(652,440,667,500,624,545); c.close_path(); rg(c,586,480,90,[(0,'eeb27a'),(.5,'b8703a'),(1,'5e3214')],-24,-30); c.fill()
    b=shp(b,pt,.8,.35); save('well',b)
def bridge():
    b=sky('dawn'); b=glow(b,430,330,170,'fff0c4',1); b=hill(b,6,430,50,'8b9dae','a9ae8a',4); b=hill(b,15,490,30,'6f8f52','3f642c',2); b=sea(b,560,4,430,(.3,.26,.14),.7)
    l=L(); c=l.c; c.move_to(200,560); c.curve_to(320,440,560,440,684,540); c.line_to(684,640); c.line_to(600,640); c.curve_to(590,520,320,520,300,640); c.line_to(200,640); c.close_path(); lg(c,0,460,0,640,[(0,'e3d3b6'),(1,'75624a')]); c.fill(); m=l.arr()[...,3]; r=np.roll(l.arr()[::-1],2*640-H,0); r[:642]=0; b=over(b,r,6,.4); b=over(b,l,1); b=tex(b,m,cv2.resize(np.random.RandomState(2).rand(38,85).astype(np.float32),(TW,H),interpolation=cv2.INTER_NEAREST),.28); b=tex(b,m,noise(5,30,4),.4)
    b=shp(b,lambda c:(c.move_to(196,552),c.curve_to(320,428,560,428,690,530),lg(c,0,430,0,560,[(0,'f6e9cf'),(1,'a89270')]),c.set_line_width(16),c.stroke()),1); b=tree(b,250,560,230,3,['4a6a30','74954a','a3bf66'],bl=1.4); save('bridge',b)
def garden():
    b=grad([(0,'08132f'),(.5,'1d3866'),(.75,'3f5a7c')]); b=stars(b,5,110,400); b=glow(b,360,170,120,'dfe9ff',.55); b=glow(b,360,170,30,'ffffff',1); b=hill(b,8,560,36,'22385a','182a3a',4); b=hill(b,3,640,16,'24402f','0b170f',1.5); b=rays(b,360,170,12,3,.35,'cfe0ff',.8,2.2)
    b=tree(b,540,680,440,9,['16301f','2c5038','5a8066','a9c4b0'],('6a6a66','1f1c1a')); b=tree(b,240,650,220,5,['13281c','284632','4d6f58'],('4a4a48','1a1816'),2)
    b=shp(b,lambda c:(c.move_to(300,740),c.curve_to(300,680,350,660,400,664),c.curve_to(450,660,480,700,484,740),c.close_path(),lg(c,300,650,480,740,[(0,'aebfd2'),(1,'3a4656')]),c.fill()),1,.4); b=grass(b,690,['2c5038','1b3a26','46705a'],2,900); save('garden',b)
def glory():
    b=grad([(0,'fff6da'),(.4,'ffe0a0'),(.75,'c9a7a0'),(1,'6f7ba6')]); n=noise(4,200,6); yy=np.arange(H)[:,None]/H
    for t,cw,cd in ((.44,(1,1,1),(.62,.6,.75)),(.55,(1,.97,.95),(.66,.58,.62))): m=np.clip((n+yy*.32-t-.12)*5,0,1)[...,None]; s=np.clip((n-t)*2.2,0,1)[...,None]; b=b*(1-m*.8)+(np.array(cw[::-1],np.float32)*s+np.array(cd[::-1],np.float32)*(1-s))*m*.8
    b=glow(b,440,190,150,'fffbe8',1); b=rays(b,440,190,26,7,.75,'fff6d8',0,6.28); b=glow(b,440,190,60,'ffffff',1); save('glory',b)
def compass():
    b=grad([(0,'ecd9b0'),(.6,'c69c5c'),(1,'5f3f1c')]); b=glow(b,300,180,220,'fff6dc',.85); b=wood(b,430,7,'b98a50','4c2e14',5); GD=[(0,'fff0b8'),(.4,'dba63c'),(.75,'94650f'),(1,'edc562')]; x,y=450,450
    def f(c):
        c.arc(x,y,175,0,7); lg(c,x-170,y-170,x+170,y+170,GD); c.fill(); c.arc(x,y,148,0,7); rg(c,x,y,150,[(0,'fffaf0'),(.8,'f3e6c8'),(1,'cdb684')],-40,-50); c.fill()
        for i in range(48): a=i*math.pi/24; r=118 if i%6==0 else 130; c.move_to(x+math.cos(a)*r,y+math.sin(a)*r); c.line_to(x+math.cos(a)*138,y+math.sin(a)*138); c.set_source_rgba(.2,.13,.05,.8); c.set_line_width(4 if i%6==0 else 1.8); c.stroke()
        for i in range(8):
            a=i*math.pi/4; r=100 if i%2==0 else 58
            for sg,h in((-1,'c9a45c'),(1,'7a5a24')): poly(c,[(x,y),(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a+sg*.4)*24,y+math.sin(a+sg*.4)*24)]); c.set_source_rgba(*rgb(h),.55); c.fill()
        for a,h1,h2 in ((-1.0,'2f5796','122a54'),(-1.0+math.pi,'f0ead8','b0a486')):
            for sg,h in((-1,h1),(1,h2)): poly(c,[(x,y),(x+math.cos(a)*124,y+math.sin(a)*124),(x+math.cos(a+sg*1.57)*15,y+math.sin(a+sg*1.57)*15)]); c.set_source_rgb(*rgb(h)); c.fill()
        c.arc(x,y,12,0,7); rg(c,x,y,13,[(0,'fff0b8'),(1,'94650f')],-4,-4); c.fill()
    b=shp(b,f,.8,.5,8,18); save('compass',b)
def hive():
    b=grad([(0,'fff0c0'),(.5,'f0c468'),(1,'a87424')]); b=glow(b,330,180,200,'fffbe4',.95); b=bokeh(b,20,['fff6cc','ffe08a'],(16,50),5,(60,0,W,420),.3); b=wood(b,660,3,'b98444','55330f')
    for i in range(8):
        t=i/7; w=70+130*math.sin((.18+t*.72)*1.75); y=330+i*44; b=shp(b,lambda c:(c.save(),c.translate(450,y),c.scale(1,.30),c.arc(0,0,w,0,7),c.restore(),lg(c,450-w,0,450+w,0,[(0,'c98f38'),(.35,'ffe2a0'),(.6,'e8b352'),(1,'8a5a14')]),c.fill()),1.2,.18,0,8)
    b=shp(b,lambda c:(c.arc(450,622,26,3.14,6.29),c.line_to(476,650),c.line_to(424,650),c.close_path(),c.set_source_rgb(*rgb('3a220a')),c.fill()),1)
    for x,y,s in ((280,360,1.),(600,300,1.2),(560,470,.9),(330,520,.8)):
        def be(c):
            for sg in(-1,1): c.save(); c.translate(x,y-8*s); c.rotate(sg*.6-1.57); c.scale(1,.45); c.arc(16*s,0,17*s,0,7); c.restore(); c.set_source_rgba(1,1,1,.75); c.fill()
            c.save(); c.translate(x,y); c.scale(1,.62); c.arc(0,0,20*s,0,7); c.restore(); lg(c,0,y-12,0,y+12,[(0,'ffd35c'),(1,'c98a1c')]); c.fill()
            for d in(-7,3,12): c.move_to(x+d*s,y-10*s); c.line_to(x+d*s,y+10*s); c.set_source_rgb(*rgb('3a220a')); c.set_line_width(5*s); c.stroke()
        b=shp(b,be,.9)
    save('hive',b)
def pray():
    # a quiet corner: a kneeling bench by a window with morning light, scriptures open
    b=grad([(0,'4a3c34'),(.6,'6f5946'),(1,'33261c')]); b=glow(b,430,260,200,'ffe2a8',.5)
    def w(c):
        c.move_to(330,430); c.line_to(330,190); c.curve_to(330,70,550,70,550,190); c.line_to(550,430); c.close_path(); lg(c,0,90,0,430,[(0,'cfe4f4'),(.6,'fff3cc'),(1,'ffe3a0')]); c.fill_preserve(); lg(c,320,0,560,0,[(0,'e8d6b4'),(1,'8f7450')]); c.set_line_width(18); c.stroke()
        c.save(); c.move_to(330,430); c.line_to(330,190); c.curve_to(330,70,550,70,550,190); c.line_to(550,430); c.close_path(); c.clip()
        for k in range(-8,12): c.move_to(300+k*46,60); c.line_to(300+k*46+190,440); c.move_to(600-k*46,60); c.line_to(600-k*46-190,440)
        c.set_source_rgba(*rgb('a98a5c'),.75); c.set_line_width(4); c.stroke(); c.restore()
    b=shp(b,w,1); b=wood(b,700,2,'7a5532','2c1a0c'); b=rays(b,440,120,10,2,.5,'ffeab4',1.5,2.5)
    def bn(c):
        c.rectangle(290,560,330,34); lg(c,0,560,0,594,[(0,'d0985a'),(1,'70451e')]); c.fill()
        for x in (312,576): c.rectangle(x,594,24,130); lg(c,x,0,x+24,0,[(0,'a87040'),(1,'56341a')]); c.fill()
        for sg in(-1,1): c.move_to(455,552); c.curve_to(455+sg*40,522,455+sg*90,524,455+sg*130,540); c.line_to(455+sg*124,566); c.curve_to(455+sg*90,550,455+sg*40,550,455,572); c.close_path(); lg(c,455,0,455+sg*130,0,[(0,'d0b07a'),(.3,'fffaea'),(1,'efdcb4')]); c.fill()
    b=shp(b,bn,.9,.4); b=glow(b,440,300,90,'fff6da',.4); save('pray',b)
N=['sunrise','lamp','boat','rock','olive','seedling','bread','stream','grove','book','temple','home','cosmos','dove','rainbow','snow','door','key','scales','glass','flowers','basket','vine','manger','scroll','palm','camels','well','bridge','garden','glory','compass','hive','pray']

if __name__=='__main__':
    import glob
    for f in (sys.argv[1:] or N):
        try: globals()[f]()
        except Exception as e: print(f,repr(e))
    r=[cv2.resize(cv2.imread(f"wide/{'time' if n=='glass' else n}.png"),(840,300),interpolation=cv2.INTER_AREA)[34:261] for n in N]
    cv2.imwrite('/tmp/w2.png',np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r)-len(r)%2,2)]))
    print(len(r))
