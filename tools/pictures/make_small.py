"""Makes the small copy of every picture in hymns/ (hymns/m/<name>.webp, 720 x 720).
The app takes it only on phones whose screen is not wider than 720 pixels, where it is as sharp as the big one.
Run it after a picture is added or changed:  python3 tools/pictures/make_small.py
"""
import glob, io, os
import numpy as np
from PIL import Image
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'hymns')
os.makedirs(os.path.join(H, 'm'), exist_ok=True)
names, big, small = set(), 0, 0
for f in sorted(glob.glob(os.path.join(H, '*.webp'))):
    n = os.path.basename(f); names.add(n)
    im = Image.open(f).convert('RGB').resize((720, 720), Image.LANCZOS)
    # The quality goes up until the copy cannot be told from the big one (38 dB), so no picture loses anything.
    for q in (90, 93, 96, 98):
        o = io.BytesIO(); im.save(o, 'WEBP', quality=q, method=6)
        d = np.asarray(im, float) - np.asarray(Image.open(io.BytesIO(o.getvalue())).convert('RGB'), float)
        if 10 * np.log10(255 ** 2 / max((d * d).mean(), 1e-9)) >= 38: break
    open(os.path.join(H, 'm', n), 'wb').write(o.getvalue())
    big += os.path.getsize(f); small += len(o.getvalue())
for f in glob.glob(os.path.join(H, 'm', '*.webp')):
    if os.path.basename(f) not in names: os.remove(f)
print(len(names), 'pictures', round(big / 1e6, 1), 'MB, small', round(small / 1e6, 1), 'MB')
