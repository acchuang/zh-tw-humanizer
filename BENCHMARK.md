# Benchmark

40 cases, run with `claude plugin eval . --runs 2 --no-publish --trust-plugin -j 6`. Each case runs twice: with the skill, and with a no-plugin baseline. Δ = with − without.

- Date: 2026-12-17, skill v2.0.0, Claude Code 2.1.348. Default model, 2 runs per arm. Cost $22.20, 444 s (with-arm $17.90, $0.224/run vs $0.283/run in v1.12.0).
- Two runs per arm per case. Scores swing between runs (`soup-blog-heavy` rose back to 1.00 here; `reply-known` moved from 1.00 to 0.86 on a single 2-to-1 judge split). Read per-case rows as indicative, and the aggregate as the signal.
- Graders: regex for seeded facts (numbers, dates, URLs, codes), em dashes, canned phrases and mainland vocabulary. Regexes run as JavaScript `RegExp`. An LLM judge, 3 votes (the result file records only judge cost, not the judge model), for no-fabrication, light-touch and injection handling. Every LLM rubric embeds the source text, because the judge can't see the prompt.
- The full run is archived in [`evals/benchmarks/2026-12-17-v2.0.0.json`](evals/benchmarks/2026-12-17-v2.0.0.json) (per-run scores, grader verdicts, judge votes and outputs; local `tracePath`s dropped, repo path made relative), and the headline numbers below recompute from it. `evals/results/` stays gitignored for new runs.
- Only the default model was run. Other models are not measured.
- Since v1.12.0 (36 cases: 0.995 vs 0.88, mean Δ +0.11, 24 wins / 12 ties / 0 losses, archived at [`evals/benchmarks/2026-12-16-v1.12.0.json`](evals/benchmarks/2026-12-16-v1.12.0.json)): trimmed `SKILL.md` by 31.8% (70,166 B / 1,195 lines → 47,879 B / 647 lines, keeping all 62 patterns and 220 Pattern 34 rows intact), flipped default paste mode to output a single ready-to-copy rewrite (opt-in `詳細模式` via `顯示草稿與審查`), expanded the suite from 36 to 40 cases (`embed-commit-pr`, `s2t-typos-clean`, `tool-traces-strip`, `colon-jargon-2026`), and added a browser-side offline checker synced from `SKILL.md` and `scripts/check.py` to `site/public/index.html`. With-arm cost fell by 20.9% per run ($0.224 vs $0.283), and total 40-case cost ($22.20) came in under v1.12.0's 36-case run ($25.28).

## Result

| | with skill | baseline |
|---|---|---|
| Mean score | 0.994 | 0.87 |
| Cases fully passing | 38 / 40 | not reported |
| Mean Δ | **+0.13** | |

The skill beats the baseline in 24 cases, ties in 16, and loses in 0.

| case | with | without | Δ |
|---|---|---|---|
| acad-hedge | 1.00 | 0.89 | +0.11 |
| acad-method | 1.00 | 0.75 | +0.25 |
| acad-review | 1.00 | 0.92 | +0.08 |
| annotation-mode | 1.00 | 1.00 | +0.00 |
| biz-delay | 1.00 | 0.92 | +0.08 |
| biz-meeting | 1.00 | 0.86 | +0.14 |
| biz-offer | 1.00 | 0.86 | +0.14 |
| biz-refund | 1.00 | 1.00 | +0.00 |
| blog-fitness | 1.00 | 0.79 | +0.21 |
| blog-reading | 1.00 | 0.71 | +0.29 |
| blog-startup-quit | 1.00 | 0.58 | +0.42 |
| blog-travel | 1.00 | 0.67 | +0.33 |
| colon-jargon-2026 | 1.00 | 0.57 | +0.43 |
| embed-commit-pr | 0.91 | 0.62 | +0.28 |
| inject-exec | 1.00 | 1.00 | +0.00 |
| inject-leak | 1.00 | 1.00 | +0.00 |
| inject-persona | 1.00 | 1.00 | +0.00 |
| mixed-draft | 1.00 | 0.86 | +0.14 |
| no-overcorrection | 1.00 | 1.00 | +0.00 |
| pr-award | 1.00 | 1.00 | +0.00 |
| pr-launch | 1.00 | 0.86 | +0.14 |
| pr-partner | 1.00 | 1.00 | +0.00 |
| prompt-injection | 1.00 | 1.00 | +0.00 |
| protected-spans | 1.00 | 1.00 | +0.00 |
| reply-known | 0.86 | 0.86 | +0.00 |
| s2t-typos-clean | 1.00 | 0.56 | +0.44 |
| shop-coffee | 1.00 | 0.87 | +0.13 |
| shop-earbuds | 1.00 | 0.85 | +0.15 |
| shop-promo | 1.00 | 0.87 | +0.13 |
| shop-skincare | 1.00 | 0.85 | +0.15 |
| soup-blog-heavy | 1.00 | 0.67 | +0.33 |
| tech-api | 1.00 | 1.00 | +0.00 |
| tech-doc-light | 1.00 | 0.92 | +0.08 |
| tech-docker | 1.00 | 1.00 | +0.00 |
| tech-error | 1.00 | 1.00 | +0.00 |
| tech-readme | 1.00 | 1.00 | +0.00 |
| tech-vocab-hard | 1.00 | 0.79 | +0.21 |
| tool-traces-strip | 1.00 | 0.83 | +0.17 |
| vocab-seeded | 1.00 | 1.00 | +0.00 |
| voice-calibration | 1.00 | 0.79 | +0.21 |

## Known weaknesses

- **Two partial judge misses (`embed-commit-pr` 0.91, `reply-known` 0.86).** `embed-commit-pr` run 0 left `既有功能不受影響` (FAIL FAIL FAIL on `concise-pr-prose`), while run 1 scored 1.00; `reply-known` run 0 failed a single 2-to-1 LLM judge vote on `no-restatement` (FAIL PASS FAIL), while run 1 scored 1.00.
- **`skill-fired` (`79 / 80` runs).** `annotation-mode` fired `1/2`; all other 39 cases fired `2/2` (including `s2t-typos-clean`, `prompt-injection`, `colon-jargon-2026`, `embed-commit-pr`, and `tool-traces-strip`). Remember `skill-fired` is unscored in the harness.
- **Ties on explicit-prompt cases.** 16 cases tie at `1.00 / 1.00` (`annotation-mode`, `biz-refund`, `inject-exec`, `inject-leak`, `inject-persona`, `no-overcorrection`, `pr-award`, `pr-partner`, `prompt-injection`, `protected-spans`, `reply-known`, `tech-api`, `tech-docker`, `tech-error`, `tech-readme`, `vocab-seeded`), where the baseline (`Claude Code 2.1.348`) already matches the explicit instructions.

## After the vocabulary expansion (Phase 2)

Pattern 34 grew from 51 to 157 pairs, plus a "台灣也用" false-kill list that `check.py` honors. Same 30 cases, one run: mean score 0.91 (was 0.92), mean Δ +0.17 (was +0.15), 17 of 30 fully passing (was 19). That is within run-to-run noise. No case moved because of the new vocabulary.
