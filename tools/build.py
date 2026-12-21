"""Build both Skill ZIPs, the offline gallery and verified example archive (Python 3.9+)."""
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


CODEX_NOTE = "在 Codex 中从本技能目录定位资源。将演示和可编辑稿另存到当前项目交付目录，使用本地浏览器和可用的文稿工具复核。不要改写已安装的模板。"
DOUBAO_NOTE = "在豆包教师工作台中从已上传技能定位资源。自行完成制作、内置网页试播和修订，将用户要求的文件作为可下载附件返回，保留模板原件。"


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
    packs = []
    for host in ("Doubao", "Codex"):
        package = out / f"{NAME}-{host}-V1.0.zip"
        packs.append(package)
        members = files + (["agents/openai.yaml"] if host == "Codex" else [])
        with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for path in members:
                info = zipfile.ZipInfo(SLUG + "/" + path, date_time=(2026, 12, 21, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                blob = read_bytes(path)
                if path == "SKILL.md" and host == "Doubao":
                    blob = md.replace(CODEX_NOTE, DOUBAO_NOTE).encode()
                    assert blob != md.encode()
                z.writestr(info, blob)
        with zipfile.ZipFile(package) as z:
            assert z.testzip() is None and len(z.namelist()) == len(members)
    if packs_only:
        return
    gallery = out / f"{NAME}-Gallery.html"
    dataset = dict(items=[items[i] for i in ORDER], palettes=encode(read_bytes("assets/palettes.html")),
                   categories=[c for c, _ in CATEGORIES])
    template = read_bytes("tools/gallery.template.html").decode()
    assert template.count("@@DATA@@") == 1
    gallery.write_bytes(template.replace("@@DATA@@",json.dumps(dataset, ensure_ascii=False, separators=(",",":")).replace("<",r"\u003c")).encode())
    products = [*packs, gallery]
    if (ROOT / "examples/checksums.json").exists():
        sample = out / f"{NAME}-Examples.zip"
        manifest = json.loads(read_bytes("examples/checksums.json"))
        by_name = {r["file"]: r for r in manifest}
        assert len(by_name) == len(manifest) == 8
        with zipfile.ZipFile(sample, "w") as z:
            def write_example(dest, source):
                data = read_bytes(source)
                if dest in by_name:
                    assert hashlib.sha256(data).hexdigest() == by_name[dest]["sha256"], dest
                info = zipfile.ZipInfo(dest, date_time=(2026, 12, 21, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, data)
            for host in ("doubao", "codex"):
                for case in ("city", "coffee"):
                    for suffix in ("html", "pptx"):
                        dest = f"{host}/{case}.{suffix}"
                        assert dest in by_name
                        source = "examples/" + dest
                        if case == "city":
                            source = "assets/templates/L24/" + ("index.html" if suffix == "html" else "slides.pptx")
                        write_example(dest, source)
            for extra in ("prompts.txt", "checksums.json"):
                write_example(extra, "examples/" + extra)
        products.append(sample)
    checks = ''.join(hashlib.sha256(f.read_bytes()).hexdigest() + "  " + f.name + "\n" for f in products)
    (out / "SHA256SUMS.txt").write_bytes(checks.encode())
    print(checks, end="")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--out", type=Path, default=ROOT / "dist")
    args.add_argument("--packs-only", action="store_true")
    opts = args.parse_args()
    build(opts.out, opts.packs_only)
