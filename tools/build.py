"""Build the universal Skill ZIP and offline template gallery (Python 3.9+)."""
import argparse
import base64
import hashlib
import html
import io
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "slidecraft-3d-ppt"
NAME = "SlideCraft-3D-PPT"
CATEGORIES = [
    ("科技产品", [1, 2, 20, 21]),
    ("门店服务", [6, 7, 11, 24]),
    ("空间出行", [12, 13, 14, 15, 16]),
    ("教学科普", [10, 17, 18, 22, 23]),
    ("方案评估", [3, 4, 5, 8, 9, 19]),
]
ORDER = [24, 14, 20, 3, 21, 7, 15, 1, 23, 6, 12, 17, 4, 18, 22, 2, 13, 8, 19, 11, 16, 9, 5, 10]


def read_bytes(name):
    path = ROOT / name
    if path.is_symlink() or ROOT not in path.resolve().parents:
        raise ValueError(name)
    return path.read_bytes()


def encode(data):
    return base64.b64encode(data).decode('ascii')


def build(out, packs_only=False):
    out.mkdir(parents=True, exist_ok=True)
    md = read_bytes("SKILL.md").decode()
    assert md.startswith("---\nname: " + SLUG + "\n")
    files = ["SKILL.md", "assets/palettes.html"]
    group = {n: c for c, nums in CATEGORIES for n in nums}
    assert sorted(ORDER) == sorted(group) == list(range(1, 25))
    items = {}
    for n in range(1, 25):
        key = f"L{n:02d}"
        path = f"assets/templates/{key}/"
        files.extend(path + f for f in ["index.html", "preview.jpg", "slides.pptx"])
        deck = read_bytes(path + "index.html")
        data = json.JSONDecoder(strict=False).raw_decode(deck.decode().split("const data=", 1)[1])[0]
        ppt = read_bytes(path + "slides.pptx")
        with zipfile.ZipFile(io.BytesIO(ppt)) as z:
            assert not z.testzip()
            slides = [p for p in z.namelist() if re.fullmatch(r"ppt/slides/slide[0-9]+\.xml", p)]
            assert len(slides) == 5 and all(b"<a:t>" in z.read(f) for f in slides)
        assert key == data["id"] and len(data["pages"]) == 5
        items[n] = dict(key=key, category=group[n], name=data["subject"],
                        title=data["title"].replace("\n", ""), demo=data["lab"]["scenario"],
                        image=encode(read_bytes(path + "preview.jpg")), deck=encode(deck), ppt=encode(ppt))
    files.extend(sorted("references/" + p.name for p in (ROOT / "references").glob("*.jpg") if not p.name.startswith('.')))
    assert len(files) == len(set(files)) == 121
    for link in re.findall(r"\]\(([^)]+)\)", md):
        assert link in files, link
    package = out / f"{NAME}-V1.0.zip"
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            info = zipfile.ZipInfo(SLUG + "/" + path, date_time=(2026, 12, 21, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, read_bytes(path))
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None and len(z.namelist()) == len(files)
    products = [package]
    if not packs_only:
        gallery = out / f"{NAME}-Gallery.html"
        dataset = dict(items=[items[i] for i in ORDER], palettes=encode(read_bytes("assets/palettes.html")),
                       categories=[c for c, _ in CATEGORIES])
        template = read_bytes("tools/gallery.template.html").decode()
        assert template.count("@@DATA@@") == 1
        gallery.write_bytes(template.replace("@@DATA@@", json.dumps(dataset, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")).encode())
        products.append(gallery)
    checks = ''.join(hashlib.sha256(f.read_bytes()).hexdigest() + "  " + f.name + "\n" for f in products)
    (out / "SHA256SUMS.txt").write_bytes(checks.encode())
    print(checks, end="")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--out", type=Path, default=ROOT / "dist")
    args.add_argument("--packs-only", action="store_true")
    opts = args.parse_args()
    build(opts.out, opts.packs_only)
