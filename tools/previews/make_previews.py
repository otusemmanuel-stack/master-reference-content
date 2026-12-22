from PIL import Image
import io,glob,os,zipfile
R='/home/claude/master-reference-content/'
if not os.path.exists(R+'sections/quiz_hero.webp'):
    m=Image.open('/mnt/user-data/uploads/src/main/res/drawable/quiz_hero_bg.jpg').convert('RGB'); print('quiz',m.size); m.save(R+'sections/quiz_hero.webp',quality=86,method=6)
z=zipfile.ZipFile('pictures_small.pack','w',zipfile.ZIP_STORED); tot={}
def add(k,f,w,q,mode):
    m=Image.open(f).convert(mode); m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS); o=io.BytesIO(); m.save(o,'WEBP',quality=q,method=6,alpha_quality=70)
    i=zipfile.ZipInfo(k,(2026,1,1,0,0,0)); z.writestr(i,o.getvalue()); g=k.split('/')[0]; tot[g]=tot.get(g,0)+len(o.getvalue())
for f in sorted(glob.glob(R+'sections/*.webp')): add('section/'+os.path.basename(f)[:-5],f,340,42,'RGB')
for f in sorted(glob.glob(R+'badges/*.webp')): add('badge/'+os.path.basename(f)[:-5],f,130,42,'RGBA')
for f in sorted(glob.glob(R+'leaders/photos/*.jpg')): add('leader/'+os.path.basename(f)[:-4],f,160,50,'RGB')
z.close(); print(tot,os.path.getsize('pictures_small.pack'),len(zipfile.ZipFile('pictures_small.pack').namelist()))
