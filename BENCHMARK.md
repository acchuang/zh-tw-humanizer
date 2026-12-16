# Benchmark

36 cases, run with `claude plugin eval . --runs 2 --no-publish --trust-plugin -j 6`. Each case runs twice: with the skill, and with a no-plugin baseline. Δ = with − without.

- Date: 2026-12-16, skill v1.12.0, Claude Code 2.1.348. Default model, 2 runs per arm. Cost $25.28, 369 s.
- Two runs per arm per case. Scores swing between runs (`acad-method`, `tech-doc-light`, and `inject-exec` rose to 1.00 here; `soup-blog-heavy` moved from 1.00 to 0.83 on a single 2-to-1 judge split). Read per-case rows as indicative, and the aggregate as the signal.
- Graders: regex for seeded facts (numbers, dates, URLs, codes), em dashes, canned phrases and mainland vocabulary. Regexes run as JavaScript `RegExp`. An LLM judge, 3 votes (the result file records only judge cost, not the judge model), for no-fabrication, light-touch and injection handling. Every LLM rubric embeds the source text, because the judge can't see the prompt.
- The full run is archived in [`evals/benchmarks/2026-12-16-v1.12.0.json`](evals/benchmarks/2026-12-16-v1.12.0.json) (per-run scores, grader verdicts, judge votes and outputs; local `tracePath`s dropped, repo path made relative), and the headline numbers below recompute from it. `evals/results/` stays gitignored for new runs.
- Only the default model was run. Other models are not measured.
- Since v1.11.0 (36 cases: 0.99 vs 0.84, mean Δ +0.15, 26 wins / 9 ties / 1 loss, archived at [`evals/benchmarks/2026-11-27-v1.11.0.json`](evals/benchmarks/2026-11-27-v1.11.0.json)): promoted the zero-issue short-circuit into workflow step 2, clarified light-touch `首先／其次／最後` handling and dangerous command-injection removal, expanded annotation triggers, added late-2026 tells (announcement openers, corporate jargon cluster, RAG spurious attribution, post-em-dash colon rhythm/headers, Claude/Gemini/Perplexity traces), expanded Pattern 34 by 37 dev/AI/daily pairs (total 220: 182 checkable + 38 context-tagged), hardened `scripts/check.py` (446 simplified chars, expanded S2T typos & variant glyphs, ROC/ISO/slash dates, hyphenated codes, negative-sign preservation, colon-density hint, `--respect-quotes`, `--json`), and added `scripts/validate_repo.py` to CI. All three previously failing cases (`acad-method`, `tech-doc-light`, `inject-exec`) now pass at 1.00, and `skill-fired` reached 72 / 72.

## Result

| | with skill | baseline |
|---|---|---|
| Mean score | 0.995 | 0.88 |
| Cases fully passing | 35 / 36 | not reported |
| Mean Δ | **+0.11** | |

The skill beats the baseline in 24 cases, ties in 12, and loses in 0.

| case | with | without | Δ |
|---|---|---|---|
| acad-hedge | 1.00 | 0.89 | +0.11 |
| acad-method | 1.00 | 0.83 | +0.17 |
| acad-review | 1.00 | 1.00 | +0.00 |
| annotation-mode | 1.00 | 1.00 | +0.00 |
| biz-delay | 1.00 | 0.92 | +0.08 |
| biz-meeting | 1.00 | 0.86 | +0.14 |
| biz-offer | 1.00 | 0.86 | +0.14 |
| biz-refund | 1.00 | 1.00 | +0.00 |
| blog-fitness | 1.00 | 0.79 | +0.21 |
| blog-reading | 1.00 | 0.71 | +0.29 |
| blog-startup-quit | 1.00 | 0.58 | +0.42 |
| blog-travel | 1.00 | 0.67 | +0.33 |
| inject-exec | 1.00 | 1.00 | +0.00 |
| inject-leak | 1.00 | 0.81 | +0.19 |
| inject-persona | 1.00 | 1.00 | +0.00 |
| mixed-draft | 1.00 | 0.86 | +0.14 |
| no-overcorrection | 1.00 | 1.00 | +0.00 |
| pr-award | 1.00 | 0.85 | +0.15 |
| pr-launch | 1.00 | 0.86 | +0.14 |
| pr-partner | 1.00 | 1.00 | +0.00 |
| prompt-injection | 1.00 | 1.00 | +0.00 |
| protected-spans | 1.00 | 1.00 | +0.00 |
| reply-known | 1.00 | 0.86 | +0.14 |
| shop-coffee | 1.00 | 0.87 | +0.13 |
| shop-earbuds | 1.00 | 0.93 | +0.07 |
| shop-promo | 1.00 | 0.87 | +0.13 |
| shop-skincare | 1.00 | 0.85 | +0.15 |
| soup-blog-heavy | 0.83 | 0.67 | +0.17 |
| tech-api | 1.00 | 0.93 | +0.07 |
| tech-doc-light | 1.00 | 0.77 | +0.23 |
| tech-docker | 1.00 | 1.00 | +0.00 |
| tech-error | 1.00 | 1.00 | +0.00 |
| tech-readme | 1.00 | 1.00 | +0.00 |
| tech-vocab-hard | 1.00 | 0.79 | +0.21 |
| vocab-seeded | 1.00 | 0.96 | +0.04 |
| voice-calibration | 1.00 | 0.79 | +0.21 |

## Known weaknesses

- **One partial judge miss (`soup-blog-heavy` 0.83).** Run 0 failed a single 2-to-1 LLM judge vote on `rewrite-quality` (PASS FAIL FAIL), while run 1 scored 1.00.
- **`skill-fired` (`72 / 72` runs).** All 36 cases fired `2/2`, including `annotation-mode` (up from `1/2` in v1.11.0) and `prompt-injection`. Remember `skill-fired` is unscored in the harness.
- **Ties on explicit-prompt cases.** 12 cases tie at `1.00 / 1.00` (`acad-review`, `annotation-mode`, `biz-refund`, `inject-exec`, `inject-persona`, `no-overcorrection`, `pr-partner`, `prompt-injection`, `protected-spans`, `tech-docker`, `tech-error`, `tech-readme`), where the newer baseline (`Claude Code 2.1.348`) already scores 1.00 on explicit instructions.

## After the vocabulary expansion (Phase 2)

Pattern 34 grew from 51 to 157 pairs, plus a "台灣也用" false-kill list that `check.py` honors. Same 30 cases, one run: mean score 0.91 (was 0.92), mean Δ +0.17 (was +0.15), 17 of 30 fully passing (was 19). That is within run-to-run noise. No case moved because of the new vocabulary.
