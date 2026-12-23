import cv2,numpy as np
S='/home/claude/master-reference-content/sections/'
N=['general_beliefs','godhead_nature','joseph_smith_restoration','apostasy_restoration']
def ld(n): return cv2.imread(S+n+'.webp').astype(np.float32)/255
def sm(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def tone(im,hue,lo=150,hi=265,sat=1.,val=1.,k=1.,mid=None,spread=.35,s0=.08,s1=.25):
    """Move only the blue/teal part of a picture to another hue. Whites, skin, gold and wood stay."""
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,Sx,V=cv2.split(h)
    m=sm(H,lo-18,lo+6)*(1-sm(H,hi-6,hi+18))*sm(Sx,s0,s1)*k
    m=cv2.GaussianBlur(m,(0,0),1.6)
    c=(lo+hi)/2 if mid is None else mid
    H2=(hue+(H-c)*spread)%360
    g=cv2.cvtColor(cv2.merge([H2,np.clip(Sx*sat,0,1),np.clip(V*val,0,1)]),cv2.COLOR_HSV2BGR)
    # keep the same brightness as before (times val)
    w=np.array([.114,.587,.299],np.float32); l0=(im@w)*val; l1=g@w+1e-4
    g=np.clip(g*(1+.65*(np.clip(l0/l1,.4,1.8)-1))[...,None],0,1)
    return im*(1-m[...,None])+g*m[...,None]
def gain(im,r,g,b): return np.clip(im*np.array([b,g,r],np.float32),0,1)
def dawn(im):
    # the sky from violet at the top to rose and peach near the ground
    h=im.shape[0]; out=np.zeros_like(im); y=np.linspace(0,1,h,dtype=np.float32)[:,None,None]
    q=dict(hi=320,s0=.02,s1=.12); a=tone(im,272,sat=.55,val=1.35,**q); b=tone(im,340,sat=.48,val=1.5,**q); c=tone(im,20,sat=.62,val=1.45,**q)
    t1=sm(y,.12,.55); t2=sm(y,.5,.95); return (a*(1-t1)+b*t1)*(1-t2)+c*t2
I={n:ld(n) for n in N}
g,o,j,a=[I[n] for n in N]
R={'N':[g,o,j,a],
'A':[tone(g,208,sat=.86,val=1.6,mid=220,spread=.6), gain(tone(o,42,sat=.8,val=1.3),1.05,1,.9), tone(j,128,lo=140,sat=.8,val=1.12), gain(tone(a,18,sat=.62,val=1.1),1.07,.97,.88)],
'B':[dawn(g), gain(tone(o,42,sat=.8,val=1.3),1.05,1,.9), tone(j,128,lo=140,sat=.8,val=1.12), tone(a,285,sat=.55,val=1.05)],
'C':[tone(g,214,sat=.62,val=1.2,mid=220,spread=.6), tone(o,120,sat=.5,val=.95,k=.7), tone(j,150,lo=140,sat=.7,val=1.08,k=.7), gain(tone(a,35,sat=.45,val=1.1,k=.7),1.03,1,.95)]}
rows=[]
for k,v in R.items():
    for n,im in zip(N,v): cv2.imwrite(f'{k}_{n}.webp',(np.clip(im,0,1)*255).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
    rows.append(np.vstack([cv2.resize(x,(800,200),interpolation=cv2.INTER_AREA) for x in v]))
s=np.vstack([np.hstack(rows[:2]),np.ones((20,1600,3),np.float32),np.hstack(rows[2:])]); cv2.imwrite('/tmp/t.png',(s*255).astype(np.uint8))
