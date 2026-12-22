# Upstream watch

Projects this skill tracks for ideas. Review monthly by hand, record each decision here, and bump `metadata.upstream-reviewed` in `SKILL.md`. Last review: 2026-12-22.

## Watched

| Project | Looked at | Notes |
|---|---|---|
| `humanizer-zh-next` 2.1.0 | Full `SKILL.md` | Source of most items below (no new release since 2026-10-15) |
| `blader/humanizer` 5.0.2 | Release notes & README | Dec 2026: restored strict protection hierarchy at top; flipped default paste mode to single finished rewrite |
| `Aboudjem/humanizer-skill` | README only | Local score, voice presets, sentence-rhythm signals |
| `conorbronsdon/avoid-ai-writing` 3.42 | README & release notes | Tiered tables, 74 patterns, pre-commit gates, Liang 2023 citation |
| `slivenred/humanizer-zh-TW-Pro` | README & summary | Semantic fidelity, voice-sample isolation, SEO keywords, tech exemptions |
| `Raymondhou0917/speak-human-tw` | README & summary | 38 patterns, half-width punctuation, literary personification |
| `larashero3-dotcom/lieflat-less-ai-tone` | README & parts of `SKILL.md` | CC BY-NC 4.0: findings only, no text copied. Its numbers are self-reported, from long-form Simplified Chinese |
| `stantheman0128/humanizer-zh-tw-stan` | File list & `SKILL.md` headings | CC BY-SA 4.0: ideas only, no text copied |
| `baibanbao/qu-ai-wei` | README | zh peer |
| Wikipedia "Signs of AI writing" (en, and zh oldid 96170373) | Recent revisions | Reference list of tells |
| `kevintsai1202/Humanizer-zh-TW` (commit `51d4c48`), `yelban/humanizer.TW`, `ZeddYu/humanizer_zh` | READMEs | Tracked zh-TW / zh peers |

## Adopted (1.9.0)

| Idea | Where it landed |
|---|---|
| Per-pattern "不用改" line (when not to fire) | Seven false-positive-prone patterns |
| Structure diff before/after (code fences, links, headings, tables, lists) | `scripts/check.py` |
| Review date for upstream | `metadata.upstream-reviewed` and this file |
| Reply re-explaining background the reader already confirmed | Pattern 61 |
| Casual 不是X而是Y and first-person send-offs | Watch lists in patterns 6, 15, 51 |

## Adopted (1.10.0)

| Idea | Where it landed |
|---|---|
| Academic over-hedging (repeated disclaimers, stacked qualifiers) | Pattern 62 |
| Edit depth chosen by the request (輕潤色 / 深入重寫) | One level down or up from the 場景力度 table; no separate mode |
| Final-text-only output | Kept 草稿 → 審查 → 最終稿 as the default; final text only when the user asks (already in 貼文模式) |

## Adopted (1.11.0)

| Idea | Where it landed |
|---|---|
| Voice-matching isolation (never copy sample facts/opinions into rewrite) | §語音校準 |
| Semantic fidelity (negation, conditions, attribution, causal/temporal order) | §你的任務 #3 |
| User-specified SEO keywords / terms locked | §保護清單 |
| Anti-overstripping guard for short product copy & travel posts | §場景力度 |
| Technical false-positive exemptions (閉環控制, 鏈路聚合, 核心 dump) & 26 tech/dev/corporate vocab rows | Pattern 34 |
| Pre-emptive defensive hedging watchwords & over-literary personification note | Patterns 62, 3 |
| Half-width punctuation check & expanded `--patterns` advisory patterns | Pattern 40, §流程第 6 步, `scripts/check.py` |
| Annotation/review trigger words in frontmatter | `SKILL.md` frontmatter `description` |

## Adopted (1.12.0)

| Idea | Where it landed |
|---|---|
| Promote zero-issue short-circuit into workflow step 2 | `SKILL.md` §流程 |
| Dangerous payload removal vs benign text handling in safety boundary | `SKILL.md` §你的任務 #6 |
| Light-touch guard against turning `首先／其次／最後` prose into numbered lists | `SKILL.md` §場景力度, Pattern 44 |
| Late-2026 tells: announcement openers, DeepSeek/corporate jargon cluster, RAG spurious attribution, post-em-dash colon rhythm/headers, Claude/Gemini/Perplexity traces | Patterns 4, 9, 10, 27, 46, 54 |
| 37 new dev/AI/daily cross-strait terms (23 checkable + 14 context-tagged) | Pattern 34 (total 220 rows) |
| Annotation trigger expansion (`不要改寫`, `抓問題`, `幫我看這段`) | `SKILL.md` frontmatter `description` |
| Expanded `SIMPLIFIED_CHARS` (446 chars), `S2T_TYPO_RULES`, `TOOL_TRACES`, ROC/ISO dates, hyphenated codes, negative sign preservation, colon-density hint, `--respect-quotes`, `--json` | `scripts/check.py` |
| JS `RegExp` grader validation, Big5 safety & metadata parity validator in CI | `scripts/validate_repo.py`, `.github/workflows/check.yml` |

## Adopted (2.0.0)

| Idea | Where it landed |
|---|---|
| Single-rewrite paste default (`blader/humanizer` 5.0.0); opt-in detailed mode (`顯示草稿與審查`) | `SKILL.md` §調用模式, §流程 |
| 31.8% token/byte diet (~70.2 KB → ~47.8 KB, 1,195 → 647 lines) keeping all 62 patterns & 220 Pattern 34 rows | `SKILL.md` |
| 4 new discriminating eval cases (`embed-commit-pr`, `s2t-typos-clean`, `tool-traces-strip`, `colon-jargon-2026`; total 40) | `evals/` |
| Offline browser mechanical checker on landing page synced from `SKILL.md` & `scripts/check.py` | `site/public/index.html`, `scripts/sync_site_checker.py`, `scripts/validate_repo.py` |

## Adopted (2.1.0)

| Idea | Where it landed |
|---|---|
| Even sentence length is a hint, never a reason to edit by itself | eval `rhythm-clean`; the `SKILL.md` wording was reverted to v2.0.0 before release (see `BENCHMARK.md`, second retest) |
| Trade-off-free promises, connectives in every sentence, three sentences on one template, colon reveals, a subheading per paragraph in short posts, false familiarity, pre-emptive "not equivalent to" | Patterns 3, 18, 25, 27, 42, 49, 62; evals `post-oversection`, `pr-no-tradeoff` |
| Re-read the skill when context compaction has dropped its rules | `SKILL.md` (top) |
| Hints when units, quantities, bounds, approximations, negation or hedges change between source and draft | `scripts/check.py --source` |
| CI fails when the site checker drifts from `SKILL.md` | `.github/workflows/check.yml` |

## Rejected

| Idea | Why |
|---|---|
| `references/` split (also in `avoid-ai-writing`, `humanizer-zh-TW-Pro`) | `SKILL.md` stays one file |
| Grant and commercial branches, watermark skill | Out of scope |
| Simplified-Chinese idioms | Breaks the Taiwanese-Mandarin-only contract |
| blader/humanizer 4.0.0: allow adding facts | Breaks our no-invention rule (保護清單 > 不捏造) |
| Single 0–100 "AI-tell" score (Aboudjem/humanizer-skill) | Invites gaming the number instead of reading the hits; `check.py` stays per-hit and advisory |
| Blanket bans on 賦能, 閉環 or 首先／其次 | Legitimate uses exist; the current entries already carry context rules |
| Voice presets (Aboudjem/humanizer-skill) | Overlaps 語音校準 |
| Interactive list-before-edit as default (`speak-human-tw`) | Keep one-shot rewrite default; annotation mode covers list-only review |

## Open

None.
