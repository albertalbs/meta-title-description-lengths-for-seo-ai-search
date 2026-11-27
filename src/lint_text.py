#!/usr/bin/env python3
"""
lint_text.py

Scans the repository's text files for characters we keep out of our own
writing: en and em dashes, arrows, check marks, the single-character ellipsis,
and invisible characters (zero-width spaces and joiners, word joiner, byte
order mark, soft hyphen, no-break spaces, Unicode tag characters).

Invisible characters matter beyond style: they can hide inside copied text,
break search and diff tools, and some text tools use them as hidden markers.

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.

Usage: py src/lint_text.py [paths...]     exit code 1 when something is found
       py src/lint_text.py --fix          replace dashes, arrows and invisible characters
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTS = {".md", ".html", ".py", ".js", ".yml", ".yaml", ".cff", ".txt", ".json", ".ps1", ".sh", ".cmd", ".css"}
SKIP = {".git", "dist", "__pycache__", ".claude", "node_modules"}

BANNED = {
    0x2013: ("en dash", "-"),
    0x2014: ("em dash", ", "),
    0x2015: ("horizontal bar", "-"),
    0x2190: ("arrow", ""),
    0x2192: ("arrow", ""),
    0x21D2: ("arrow", ""),
    0x2794: ("arrow", ""),
    0x27A4: ("arrow", ""),
    0x2713: ("check mark", ""),
    0x2714: ("check mark", ""),
    0x2705: ("check mark emoji", ""),
    0x2026: ("ellipsis character", "..."),
    0x200B: ("zero width space", ""),
    0x200C: ("zero width non-joiner", ""),
    0x200D: ("zero width joiner", ""),
    0x2060: ("word joiner", ""),
    0xFEFF: ("byte order mark", ""),
    0x00AD: ("soft hyphen", ""),
    0x00A0: ("no-break space", " "),
    0x202F: ("narrow no-break space", " "),
}


def name_of(cp):
    if cp in BANNED:
        return BANNED[cp][0]
    if 0xE0000 <= cp <= 0xE007F:
        return "Unicode tag character"
    return None


def files(args):
    if args:
        for a in args:
            p = Path(a).resolve()
            for f in (p.rglob("*") if p.is_dir() else [p]):
                if "data" in f.parts and "live-test" in f.parts:
                    continue  # captured evidence
                yield f
        return
    for p in ROOT.rglob("*"):
        parts = p.relative_to(ROOT).parts
        if any(part in SKIP for part in parts):
            continue
        if parts[:3] == ("src", "live-test", "data"):
            continue  # captured evidence stays exactly as Google showed it
        yield p


def main():
    fix = "--fix" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--fix"]
    hits = 0
    for p in files(args):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if fix:
            out = "".join(BANNED[ord(c)][1] if ord(c) in BANNED else ("" if 0xE0000 <= ord(c) <= 0xE007F else c) for c in text)
            if out != text:
                p.write_text(out, encoding="utf-8")
                print("fixed:", p.relative_to(ROOT))
            continue
        for ln, line in enumerate(text.splitlines(), 1):
            for col, ch in enumerate(line, 1):
                n = name_of(ord(ch))
                if n:
                    hits += 1
                    if hits <= 200:
                        print(f"{p.relative_to(ROOT)}:{ln}:{col}: {n} (U+{ord(ch):04X})")
    if not fix:
        print(f"lint_text: {hits} problem(s)" if hits else "lint_text: clean")
        sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
