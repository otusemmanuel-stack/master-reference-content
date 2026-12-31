"""Puts the many small pages in a few packs, so a new phone asks GitHub for six files and not for nine hundred.

The app reads them in ContentPack.kt. A pack is only written again when something in it changed.
Run: python tools/build_packs.py [folder of the master-reference-talks repository]
"""
import json, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TALKS = Path(sys.argv[1]) if len(sys.argv) > 1 else None

groups = {
    "historical": sorted((HERE / "historical").glob("*.json")),
    "mission": sorted((HERE / "mission").glob("*.json")),
    "explain_en": sorted((HERE / "explain/en").glob("*.txt")),
    "explain_fr": sorted((HERE / "explain/fr").glob("*.txt")),
}
if TALKS:
    for lang in ("en", "fr"):
        groups["talks_" + lang] = sorted(p for p in (TALKS / "talks" / lang).glob("*.json"))

out = HERE / "packs"
out.mkdir(exist_ok=True)
for name, files in groups.items():
    if len(files) < 10:
        sys.exit(f"{name}: only {len(files)} files, nothing is written")
    pages = {f.name: f.read_bytes() for f in files}
    for n, b in pages.items():
        if n.endswith(".json"):
            json.loads(b.decode("utf-8-sig"))
    target = out / f"{name}.zip"
    if target.exists():
        with zipfile.ZipFile(target) as z:
            if {i.filename: z.read(i) for i in z.infolist()} == pages:
                print(name, "is up to date")
                continue
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n, b in pages.items():
            info = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, b, compresslevel=9)
    print(name, len(pages), "pages", target.stat().st_size // 1024, "KB")
