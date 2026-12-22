"""Build the universal SlideCraft 3D-PPT Skill ZIP (Python 3.9+)."""
import argparse
import hashlib
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "slidecraft-3d-ppt"
NAME = "SlideCraft-3D-PPT"


def read_bytes(name):
    path = ROOT / name
    if path.is_symlink() or ROOT not in path.resolve().parents:
        raise ValueError(name)
    return path.read_bytes()


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    md = read_bytes("SKILL.md").decode()
    assert md.startswith("---\nname: " + SLUG + "\n")
    files = [
        "SKILL.md",
        "assets/palettes.html",
        "assets/themes.css",
        "scripts/inspect.js",
    ]
    files.extend(
        sorted(
            "references/" + p.name
            for p in (ROOT / "references").glob("*.jpg")
            if not p.name.startswith(".")
        )
    )
    assert len(files) == len(set(files)) == 50, f"Expected 50 files, got {len(files)}"
    for link in re.findall(r"\]\(([^)]+)\)", md):
        if not link.startswith("http"):
            assert link in files, f"Broken link in SKILL.md: {link}"

    package = out / f"{NAME}-V1.0.zip"
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            info = zipfile.ZipInfo(SLUG + "/" + path, date_time=(2026, 12, 22, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, read_bytes(path))
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None and len(z.namelist()) == len(files)

    checks = hashlib.sha256(package.read_bytes()).hexdigest() + "  " + package.name + "\n"
    (out / "SHA256SUMS.txt").write_bytes(checks.encode())
    print(checks, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    opts = parser.parse_args()
    build(opts.out)
