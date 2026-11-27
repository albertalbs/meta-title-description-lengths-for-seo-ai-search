#!/usr/bin/env python3
"""
build.py

One command to keep the repository consistent:
  1. copies the SOP into README.md (between the SOP:START and SOP:END markers),
  2. copies the SOP and the live test into the skill's references/ folder with
     absolute GitHub links, so the skill works on its own,
  3. checks that the SOP, skill and script versions match,
  4. builds dist/meta-title-description-sop.zip and .skill for upload,
  5. rebuilds docs/index.html from the markdown (src/build_site.py),
  6. runs the text lint.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage: py src/build.py   (or python3 src/build.py)
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_BLOB = "https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/"
SOP = ROOT / "sop" / "meta-title-description-sop.md"
LIVE = ROOT / "research" / "live-tests" / "2026-11-google-serp-aio-ai-mode.md"
README = ROOT / "README.md"
SKILL = ROOT / "skill" / "meta-title-description-sop"
DIST = ROOT / "dist"
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)")


def absolutize(text, src):
    def fix(m):
        target, _, frag = m.group(1).partition("#")
        path = (src.parent / target).resolve().relative_to(ROOT).as_posix()
        return "](" + REPO_BLOB + path + ("#" + frag if frag else "") + ")"
    return LINK.sub(fix, text)


def sop_version():
    m = re.search(r"\|\s*Version\s*\|\s*([0-9.]+)", SOP.read_text(encoding="utf-8"))
    return m.group(1) if m else "?"


def readme_block():
    text = SOP.read_text(encoding="utf-8")
    body = text[text.index("## 1. Objective"): text.rindex("\n---\n")].strip()
    lines, fence = [], False
    for line in body.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and re.match(r"#{1,5} ", line):
            line = "#" + line
        lines.append(line)
    body = "\n".join(lines).replace("](../", "](")
    head = f"SOP v{sop_version()}. Canonical file: [sop/meta-title-description-sop.md](sop/meta-title-description-sop.md).\n\n"
    return head + body


def sync_readme():
    text = README.read_text(encoding="utf-8")
    start = re.search(r"<!-- SOP:START[^>]*-->", text)
    end = text.find("<!-- SOP:END -->")
    if not start or end < 0:
        sys.exit("README markers not found")
    new = text[: start.end()] + "\n" + readme_block() + "\n" + text[end:]
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md: SOP block updated")
    else:
        print("README.md: SOP block already current")


def sync_skill_references():
    ref = SKILL / "references"
    ref.mkdir(exist_ok=True)
    for src, name in ((SOP, "meta-title-description-sop.md"), (LIVE, "live-test-2026-11.md")):
        out = absolutize(src.read_text(encoding="utf-8"), src)
        (ref / name).write_text(out, encoding="utf-8")
        print("skill/references/" + name + ": written")
    install = ROOT / "INSTALL.md"
    (SKILL / "INSTALL.md").write_text(absolutize(install.read_text(encoding="utf-8"), install), encoding="utf-8")
    print("skill/INSTALL.md: written")


def check_versions():
    v = sop_version()
    skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    script = (SKILL / "scripts" / "meta_check.py").read_text(encoding="utf-8")
    found = {
        "SOP": v,
        "SKILL.md": (re.search(r"version:\s*([0-9.]+)", skill_md) or [None, "?"])[1],
        "meta_check.py": (re.search(r'SOP_VERSION = "([0-9.]+)"', script) or [None, "?"])[1],
    }
    if len(set(found.values())) != 1:
        sys.exit("Version mismatch: " + str(found))
    print("Versions match:", v)
    return v


def build_zip(version):
    DIST.mkdir(exist_ok=True)
    zpath = DIST / "meta-title-description-sop.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                info = zipfile.ZipInfo(str(Path("meta-title-description-sop") / f.relative_to(SKILL)).replace("\\", "/"))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (0o755 if f.suffix in (".py", ".sh") else 0o644) << 16
                z.writestr(info, f.read_bytes())
    skill_file = DIST / "meta-title-description-sop.skill"
    skill_file.write_bytes(zpath.read_bytes())
    print(f"dist: {zpath.name} and {skill_file.name} (v{version})")


def main():
    sync_readme()
    sync_skill_references()
    v = check_versions()
    build_zip(v)
    site = subprocess.run([sys.executable, str(ROOT / "src" / "build_site.py")])
    if site.returncode:
        sys.exit("build_site.py failed; docs/index.html was not updated")
    r = subprocess.run([sys.executable, str(ROOT / "src" / "lint_text.py")])
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
