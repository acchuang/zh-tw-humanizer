#!/usr/bin/env python3
"""Sync mechanical checker data from SKILL.md and scripts/check.py into site/public/index.html."""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_HTML = ROOT / "site" / "public" / "index.html"
START_MARKER = "/* CHECKER_DATA_START */"
END_MARKER = "/* CHECKER_DATA_END */"

sys.path.insert(0, str(ROOT / "scripts"))
import check  # noqa: E402


def build_data():
    return {
        "vocab": check.load_vocab(ROOT / "SKILL.md"),
        "contextTerms": check.load_context_terms(ROOT / "SKILL.md"),
        "exempt": check.load_exempt(ROOT / "SKILL.md"),
        "simplifiedChars": "".join(sorted(set(check.SIMPLIFIED_CHARS))),
        "s2tRules": [[rx.pattern, bad, good] for rx, bad, good in check.S2T_TYPO_RULES],
    }


def render_block(data):
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f"{START_MARKER}\nconst CHECKER_DATA = {payload};\n{END_MARKER}"


def main(argv):
    parser = argparse.ArgumentParser(description="Sync offline checker data into site/public/index.html")
    parser.add_argument("--check", action="store_true", help="Exit 1 if site/public/index.html is out of sync")
    args = parser.parse_args(argv)

    html = SITE_HTML.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER), re.S)
    m = pattern.search(html)
    if not m:
        print(f"ERROR: markers {START_MARKER} ... {END_MARKER} not found in {SITE_HTML}", file=sys.stderr)
        return 1

    expected_block = render_block(build_data())
    if args.check:
        if m.group(0) != expected_block:
            print("ERROR: site/public/index.html checker data is out of sync; run python3 scripts/sync_site_checker.py", file=sys.stderr)
            return 1
        print("sync_site_checker ok")
        return 0

    updated = html[: m.start()] + expected_block + html[m.end() :]
    SITE_HTML.write_text(updated, encoding="utf-8")
    print(f"Updated {SITE_HTML} ({len(expected_block)} bytes checker data)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
