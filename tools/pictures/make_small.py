"""Makes the small copy of every picture in hymns/ (hymns/m/<name>.webp, 720 x 720).
The app takes the small one on mobile data, and on phones whose screen is not wider than about 800 pixels.
Run it after a picture is added or changed:  python3 tools/pictures/make_small.py
"""
import glob, io, os
from PIL import Image
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'hymns')
os.makedirs(os.path.join(H, 'm'), exist_ok=True)
names, big, small = set(), 0, 0
for f in sorted(glob.glob(os.path.join(H, '*.webp'))):
    n = os.path.basename(f); names.add(n)
    im = Image.open(f).convert('RGB').resize((720, 720), Image.LANCZOS)
    # A calm dark sky needs a higher quality, or it shows bands. It is small anyway.
    for q in (82, 88, 92, 95):
        o = io.BytesIO(); im.save(o, 'WEBP', quality=q, method=6)
        if len(o.getvalue()) > 24_000: break
    open(os.path.join(H, 'm', n), 'wb').write(o.getvalue())
    big += os.path.getsize(f); small += len(o.getvalue())
for f in glob.glob(os.path.join(H, 'm', '*.webp')):
    if os.path.basename(f) not in names: os.remove(f)
print(len(names), 'pictures', round(big / 1e6, 1), 'MB, small', round(small / 1e6, 1), 'MB')
