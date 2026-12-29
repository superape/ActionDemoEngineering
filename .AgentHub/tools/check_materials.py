"""Read-only inventory check. Run from any directory with Python 3.10+ and Pillow."""
from collections import Counter, defaultdict
from hashlib import md5
import json
from pathlib import Path
from PIL import Image

base = Path(__file__).resolve().parents[2] / "Initialization" / "Materials"
rows = json.loads((base / "参考图清单.json").read_text(encoding="utf-8-sig"))
actual = {p.relative_to(base).as_posix(): p for p in base.rglob("*")
          if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}}
indexed = set()
groups = defaultdict(list)
counts = Counter()
errors = []
hd = full_hd = 0
for row in rows:
    name = row["file"].replace("\\", "/")
    if name in indexed or name.split("/")[0] != row["category"]:
        errors.append(f"index: {name}")
    indexed.add(name)
    if name not in actual:
        errors.append(f"missing: {name}")
        continue
    path = actual[name]
    try:
        digest = md5(path.read_bytes(), usedforsecurity=False).hexdigest()
        with Image.open(path) as im:
            im.load()
            w, h = im.size
        if (w, h, path.stat().st_size, digest) != tuple(row[k] for k in ("width", "height", "bytes", "md5")):
            errors.append(f"metadata: {name}")
        groups[digest].append(name)
        counts[row["category"]] += 1
        hd += max(w, h) >= 1280 and min(w, h) >= 720
        full_hd += max(w, h) >= 1920 and min(w, h) >= 1080
    except (OSError, ValueError) as exc:
        errors.append(f"{name}: {exc}")
errors.extend(f"unlisted: {name}" for name in sorted(actual.keys() - indexed))
if not rows:
    errors.append("empty inventory")
print(f"indexed={len(rows)} files={len(actual)} decoded={sum(counts.values())} distinct_md5={len(groups)}")
print(dict(counts), f"HD+={hd} FHD+={full_hd} (long/short sides)")
for names in groups.values():
    if len(names) > 1:
        print("duplicate:", " | ".join(names))
for error in errors:
    print(error)
print(f"errors={len(errors)}")
raise SystemExit(int(bool(errors)))
