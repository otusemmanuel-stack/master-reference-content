import cv2,numpy as np
D='/home/claude/master-reference-content/sections/'
P={
'general_beliefs':dict(out=[[(872,0),(925,0),(925,60),(938,130),(955,190),(968,290),(1000,312),(998,268),(1012,268),(1022,345),(1102,355),(1112,380),(670,380),(675,360),(745,345),(785,345),(792,300),(835,290),(840,220),(850,190),(868,130),(885,60)]],
 fg=[[(899,75),(890,140),(882,145),(880,200),(865,210),(858,300),(815,312),(805,378),(1010,378),(1010,340),(955,322),(945,300),(940,210),(925,205),(922,145),(908,75)],[(899,20),(907,20),(906,60),(898,60)]]),
'godhead_nature':dict(out=[[(300,309),(318,240),(345,175),(405,160),(415,110),(430,60),(470,42),(515,50),(535,110),(535,175),(575,200),(600,260),(640,190),(715,165),(708,110),(715,55),(755,35),(800,50),(820,100),(830,165),(890,190),(915,250),(930,309)]],
 fg=[[(325,305),(350,190),(415,175),(440,120),(445,70),(480,58),(510,75),(520,130),(515,180),(560,210),(580,280),(585,305)],[(620,305),(655,200),(730,175),(735,130),(728,70),(760,50),(795,70),(805,120),(812,170),(880,200),(900,270),(910,305)]]),
'joseph_smith_restoration':dict(out=[[(595,309),(640,225),(650,205),(605,178),(568,140),(575,90),(605,65),(620,32),(635,38),(630,85),(625,110),(655,155),(695,175),(735,125),(790,118),(832,150),(832,205),(805,245),(790,309)]],
 fg=[[(620,305),(665,215),(655,200),(600,160),(585,135),(595,110),(612,108),(645,165),(690,190),(705,195),(735,175),(745,140),(790,132),(820,160),(815,205),(790,240),(780,305)],[(606,95),(618,55),(626,45),(622,85),(615,100)]]),
'apostasy_restoration':dict(out=[[(315,240),(405,212),(400,180),(470,180),(475,162),(545,160),(550,145),(620,150),(625,125),(700,140),(715,105),(790,120),(822,125),(805,0),(960,0),(955,40),(945,95),(965,105),(1002,260),(985,309),(335,309),(338,250)]],
 fg=[[(345,250),(430,220),(640,170),(830,145),(832,30),(940,30),(938,105),(955,115),(985,255),(975,305),(355,305)]])}
for n,p in P.items():
    im=cv2.imread(D+n+'.webp'); S=2; big=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4); h,w=big.shape[:2]
    m=np.full((h,w),cv2.GC_BGD,np.uint8)
    for o in p['out']: cv2.fillPoly(m,[np.array(o)*S],cv2.GC_PR_BGD)
    a=np.zeros((h,w),np.uint8)
    for f in p['fg']: cv2.fillPoly(a,[np.array(f)*S],1)
    pr=cv2.dilate(a,np.ones((13,13)))&(m==cv2.GC_PR_BGD); m[pr>0]=cv2.GC_PR_FGD; m[a>0]=cv2.GC_FGD
    b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(big,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
    k=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))); c,l,s,_=cv2.connectedComponentsWithStats(k)
    for i in range(1,c):
        if s[i,4]<900: k[l==i]=0
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((7,7)))
    soft=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))),(0,0),1.3)
    if n=='general_beliefs':
        r=big[0:272,1744:1880].astype(float); al=np.clip((r[...,2]-r[...,0]+72)/45,0,1)
        al[:, :]*=1; soft[0:272,1744:1880]=(cv2.GaussianBlur(al,(0,0),.7)*255).astype(np.uint8)
        k[0:272,1744:1880]=np.where(al>.3,255,0)
    cv2.imwrite(f'{n}_cut.png',np.dstack([big,soft]))
    # background with the subject filled in
    d=cv2.dilate(cv2.resize(k,(im.shape[1],im.shape[0])),np.ones((15,15)))
    bg=cv2.inpaint(im,(d>40).astype(np.uint8)*255,9,cv2.INPAINT_TELEA)
    # smooth fill inside hole
    sm=cv2.GaussianBlur(bg,(0,0),14); al=cv2.GaussianBlur(d,(0,0),5)[...,None]/255.
    bg=(bg*(1-al)+sm*al).astype(np.uint8); cv2.imwrite(f'{n}_bg.png',bg)
    g=np.full_like(big,(200,60,200)); t=soft[...,None]/255.; o=(big*t+g*(1-t)).astype(np.uint8)
    cv2.imwrite(f'/tmp/c_{n}.png',cv2.resize(np.vstack([o[:, :2472],cv2.resize(bg,(w,h))[:, :2472]]),None,fx=.5,fy=.5))
