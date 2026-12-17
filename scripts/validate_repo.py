#!/usr/bin/env python3
"""Repository integrity checks for CI and release validation.

Checks:
1. JSON validity and version parity across SKILL.md, plugin.json, marketplace.json,
   README.md, README.en.md, and site/public/index.html.
2. Pattern 34 table hygiene (no duplicate left-hand entries) and advertised counts
   in READMEs / landing page.
3. SIMPLIFIED_CHARS safety (no unexpected Big5-encodable chars, zero accidental hits
   in repo docs or eval prompts).
4. Eval suite structural checks (prompt.md YAML frontmatter, skill-fired.md present,
   every type: regex grader compiles cleanly in Node.js RegExp).
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check  # noqa: E402
import sync_site_checker  # noqa: E402

# Legacy Big5-encodable variant characters already present in v1.11.0 SIMPLIFIED_CHARS
LEGACY_BIG5_VARIANTS = set("与体听复机构确种网")


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _extract_frontmatter(text):
    m = re.match(r"\A---\r?\n(.*?)\r?\n---(?=\r?\n|\Z)", text, re.S)
    return m.group(1) if m else None


def _parse_regex_grader(text):
    fm = _extract_frontmatter(text)
    if fm is None:
        return None
    if not re.search(r"^type:\s*regex\b", fm, re.M):
        return None
    pm = re.search(r'^pattern:\s*"((?:[^"\\]|\\.)*)"\s*$', fm, re.M)
    if pm:
        pattern = json.loads('"' + pm.group(1) + '"')
    else:
        pm2 = re.search(r"^pattern:\s*'([^']*)'\s*$", fm, re.M)
        if not pm2:
            raise ValueError("type: regex missing quoted pattern")
        pattern = pm2.group(1)
    fm_flags = re.search(r'^flags:\s*["\']?([gimsuvy]+)["\']?\s*$', fm, re.M)
    flags = fm_flags.group(1) if fm_flags else ""
    return pattern, flags


def validate(pre_release=False):
    errors = []

    # 1. SKILL.md metadata & Pattern 34 counts
    skill = _read("SKILL.md")
    vm = re.search(r'^\s*version:\s*"([^"]+)"', skill, re.M)
    if not vm:
        errors.append("SKILL.md missing metadata.version")
        skill_ver = None
    else:
        skill_ver = vm.group(1)

    rows = check._vocab_rows(ROOT / "SKILL.md")
    lefts = [l for l, _ in rows]
    dups = sorted({x for x in lefts if lefts.count(x) > 1})
    if dups:
        errors.append(f"Pattern 34 duplicate entries: {dups}")

    checkable = check.load_vocab(ROOT / "SKILL.md")
    ctx = check.load_context_terms(ROOT / "SKILL.md")
    total_rows = len(rows)
    if len(checkable) + len(ctx) != total_rows:
        # Note: a row with '/' in left produces >1 variant in checkable
        pass

    # 2. Plugin manifests
    for rel, getter in (
        (".claude-plugin/plugin.json", lambda d: d.get("version")),
        (".claude-plugin/marketplace.json", lambda d: (d.get("plugins") or [{}])[0].get("version")),
    ):
        try:
            data = json.loads(_read(rel))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel} invalid JSON: {exc}")
            continue
        ver = getter(data)
        if skill_ver and ver != skill_ver:
            errors.append(f"{rel} version {ver!r} != SKILL.md {skill_ver!r}")

    # 3. Docs & site parity (skipped in --pre-release mode before benchmark updates)
    if not pre_release and skill_ver:
        readme = _read("README.md")
        readme_en = _read("README.en.md")
        site = _read("site/public/index.html")
        for rel, txt, pat in (
            ("README.md", readme, f"skill-v{skill_ver}-blue"),
            ("README.en.md", readme_en, f"skill-v{skill_ver}-blue"),
            ("site/public/index.html", site, f"zh-tw-humanizer v{skill_ver}"),
        ):
            if pat not in txt:
                errors.append(f"{rel} missing version marker {pat!r}")

        for rel, txt in (("README.md", readme), ("README.en.md", readme_en)):
            expected = f"{total_rows} 組大陸用語（{len(checkable)} 組機器可查，{len(ctx)} 組要看語境"
            if expected not in txt:
                errors.append(f"{rel} missing vocab summary {expected!r}")
        if f"<b>{total_rows}</b><span>組大陸用語" not in site:
            errors.append(f"site/public/index.html missing vocab count <b>{total_rows}</b>")

    # 4. SIMPLIFIED_CHARS safety
    for ch in set(check.SIMPLIFIED_CHARS):
        if ch in LEGACY_BIG5_VARIANTS:
            continue
        try:
            ch.encode("big5")
            errors.append(f"SIMPLIFIED_CHARS contains Big5-encodable char {ch!r}")
        except UnicodeEncodeError:
            pass

    doc_targets = [
        ("BENCHMARK.md", _read("BENCHMARK.md")),
        ("docs/UPSTREAM.md", _read("docs/UPSTREAM.md")),
        ("site/public/index.html", re.sub(r"<script>.*?</script>", "", _read("site/public/index.html"), flags=re.S)),
        ("README.md", _read("README.md").replace("（干/乾/幹、后/後、发/發/髮…）", "")),
    ]
    for rel, txt in doc_targets:
        hits = sorted({c for c in check.SIMPLIFIED_CHARS if c in txt})
        if hits:
            errors.append(f"{rel} contains SIMPLIFIED_CHARS hits: {hits}")

    # 4b. Landing page offline checker data parity
    site_html = _read("site/public/index.html")
    m_data = re.search(
        re.escape(sync_site_checker.START_MARKER) + r".*?" + re.escape(sync_site_checker.END_MARKER),
        site_html,
        re.S,
    )
    if not m_data:
        errors.append("site/public/index.html missing CHECKER_DATA markers")
    elif m_data.group(0) != sync_site_checker.render_block(sync_site_checker.build_data()):
        errors.append("site/public/index.html CHECKER_DATA out of sync with SKILL.md / check.py")
    # 5. Eval structural checks + JS RegExp compilation
    eval_dir = ROOT / "evals"
    cases = sorted(
        d for d in eval_dir.iterdir() if d.is_dir() and d.name not in ("benchmarks", "results")
    )
    regex_items = []
    for case in cases:
        prompt_path = case / "prompt.md"
        if not prompt_path.exists() or _extract_frontmatter(prompt_path.read_text(encoding="utf-8")) is None:
            errors.append(f"evals/{case.name}/prompt.md missing or invalid frontmatter")
        if not (case / "graders" / "skill-fired.md").exists():
            errors.append(f"evals/{case.name}/graders/skill-fired.md missing")
        for gpath in sorted((case / "graders").glob("*.md")):
            try:
                parsed = _parse_regex_grader(gpath.read_text(encoding="utf-8"))
            except ValueError as exc:
                errors.append(f"{gpath.relative_to(ROOT)}: {exc}")
                continue
            if parsed:
                regex_items.append((str(gpath.relative_to(ROOT)), parsed[0], parsed[1]))

    node = shutil.which("node")
    if not node:
        errors.append("node not found in PATH; cannot validate JS RegExp graders")
    else:
        script = (
            "const items = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
            "const bad = [];"
            "for (const [file, pat, flags] of items) {"
            "  try { new RegExp(pat, flags); } catch (e) { bad.push(file + ': ' + e.message); }"
            "}"
            "if (bad.length) { console.error(bad.join('\\n')); process.exit(1); }"
        )
        proc = subprocess.run(
            [node, "-e", script],
            input=json.dumps(regex_items, ensure_ascii=False),
            text=True,
            capture_output=True,
        )
        if proc.returncode != 0:
            errors.append(f"JS RegExp validation failed:\n{proc.stderr.strip()}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(
        f"validate_repo ok (version={skill_ver}, vocab={total_rows} [{len(checkable)}+{len(ctx)}], "
        f"cases={len(cases)}, js_regexes={len(regex_items)})"
    )
    return 0


def main():
    parser = argparse.ArgumentParser(description="Validate zh-tw-humanizer repo metadata and graders")
    parser.add_argument("--pre-release", action="store_true", help="Skip README/site version & vocab parity checks")
    args = parser.parse_args()
    return validate(pre_release=args.pre_release)


if __name__ == "__main__":
    sys.exit(main())
