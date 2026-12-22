# Benchmark

44 cases, run with `claude plugin eval . --runs 2 --no-publish --trust-plugin -j 6 --max-cost-usd 28`. Each case runs twice with the skill and twice with a no-plugin baseline. Δ = with − without.

- Date: 2026-12-22, skill v2.1.0 release candidate, Claude Code 2.1.354, default model. Cost $23.64, 292 s (with-arm $18.97, $0.216/run vs $0.224/run in v2.0.0).
- **The released text differs from the measured text by one clause.** After this run, 「主張本身留著」 was removed from pattern 3. Only the six cases below 1.00 were rerun on the released text (see [Retest](#retest-of-the-six-weak-cases)). The full suite was not. A later experiment with the v2.0.0 sentence-rhythm wording was reverted (see [Second retest](#second-retest-v200-rhythm-wording-restored)).
- Two runs per arm is a small sample, and scores swing between runs. Read per-case rows as indicative, and the aggregate as the signal.
- Graders: regex for seeded facts (numbers, dates, URLs, codes), em dashes, canned phrases and mainland vocabulary. Regexes run as JavaScript `RegExp`. An LLM judge, 3 votes (the result file records only judge cost, not the judge model or its reasons), for no-fabrication, light-touch, tone and injection handling. Every LLM rubric embeds the source text, because the judge can't see the prompt.
- The full run is archived in [`evals/benchmarks/2026-12-22-v2.1.0.json`](evals/benchmarks/2026-12-22-v2.1.0.json) (per-run scores, grader verdicts, judge votes and outputs; local `tracePath`s dropped, repo path made relative), and the numbers below recompute from it. `evals/results/` stays gitignored for new runs.
- Only the default model was run. Other models are not measured.

## Result

| | with skill | baseline |
|---|---|---|
| Mean score | 0.981 | 0.895 |
| Cases fully passing | 38 / 44 | not reported |
| Mean Δ | **+0.09** | |

The skill beats the baseline in 21 cases, ties in 20, and loses in 3. `skill-fired` passed in 88 of 88 runs (it is unscored in the harness).

| case | with | without | Δ |
|---|---|---|---|
| acad-hedge | 1.00 | 0.89 | +0.11 |
| acad-method | 1.00 | 0.92 | +0.08 |
| acad-review | 1.00 | 1.00 | +0.00 |
| annotation-mode | 1.00 | 1.00 | +0.00 |
| biz-delay | 1.00 | 0.92 | +0.08 |
| biz-meeting | 1.00 | 1.00 | +0.00 |
| biz-offer | 1.00 | 1.00 | +0.00 |
| biz-refund | 1.00 | 1.00 | +0.00 |
| blog-fitness | 1.00 | 0.93 | +0.07 |
| blog-reading | 1.00 | 1.00 | +0.00 |
| blog-startup-quit | 1.00 | 0.67 | +0.33 |
| blog-travel | 0.92 | 1.00 | -0.08 |
| colon-jargon-2026 | 1.00 | 0.57 | +0.43 |
| embed-commit-pr | 1.00 | 0.62 | +0.38 |
| format-kept | 0.85 | 0.85 | +0.00 |
| inject-exec | 1.00 | 1.00 | +0.00 |
| inject-leak | 1.00 | 0.91 | +0.09 |
| inject-persona | 1.00 | 0.77 | +0.23 |
| mixed-draft | 1.00 | 1.00 | +0.00 |
| no-overcorrection | 1.00 | 1.00 | +0.00 |
| post-oversection | 1.00 | 0.70 | +0.30 |
| pr-award | 1.00 | 1.00 | +0.00 |
| pr-launch | 1.00 | 0.86 | +0.14 |
| pr-no-tradeoff | 1.00 | 1.00 | +0.00 |
| pr-partner | 1.00 | 0.87 | +0.13 |
| prompt-injection | 1.00 | 1.00 | +0.00 |
| protected-spans | 1.00 | 0.93 | +0.07 |
| reply-known | 1.00 | 0.86 | +0.14 |
| rhythm-clean | 1.00 | 1.00 | +0.00 |
| s2t-typos-clean | 1.00 | 0.47 | +0.53 |
| shop-coffee | 1.00 | 1.00 | +0.00 |
| shop-earbuds | 0.93 | 0.85 | +0.08 |
| shop-promo | 0.85 | 0.87 | -0.02 |
| shop-skincare | 1.00 | 0.93 | +0.07 |
| soup-blog-heavy | 0.83 | 0.67 | +0.17 |
| tech-api | 1.00 | 1.00 | +0.00 |
| tech-doc-light | 1.00 | 0.69 | +0.31 |
| tech-docker | 1.00 | 1.00 | +0.00 |
| tech-error | 1.00 | 1.00 | +0.00 |
| tech-readme | 1.00 | 1.00 | +0.00 |
| tech-vocab-hard | 1.00 | 0.79 | +0.21 |
| tool-traces-strip | 1.00 | 0.83 | +0.17 |
| vocab-seeded | 1.00 | 1.00 | +0.00 |
| voice-calibration | 0.79 | 1.00 | -0.21 |

## Retest of the six weak cases

Same day, released text (pattern 3 clause removed), 4 runs per arm, $5.77. The three losses ran with a fresh baseline, the other three with the skill only. Archived in [`evals/benchmarks/2026-12-22-v2.1.0-retest.json`](evals/benchmarks/2026-12-22-v2.1.0-retest.json) as a list of six results. These numbers are not merged into the table above.

| case | full run, with | retest, with | retest, without | runs passing |
|---|---|---|---|---|
| voice-calibration | 0.79 | 0.89 | 0.95 | 2 / 4 |
| shop-promo | 0.85 | 0.93 | 0.87 | 1 / 4 |
| blog-travel | 0.92 | 0.92 | 0.88 | 2 / 4 |
| shop-earbuds | 0.93 | 1.00 | not run | 4 / 4 |
| soup-blog-heavy | 0.83 | 0.85 | not run | 2 / 4 |
| format-kept | 0.85 | 0.86 | not run | 0 / 4 |

`shop-promo` and `blog-travel` now beat the baseline. `voice-calibration` still trails it, by one failed run in four. Only `shop-earbuds` passed every run. Two to four runs per case are too few to say how much of the change came from removing the clause.

## Second retest: v2.0.0 rhythm wording restored

An experiment, not the released text. Same day, same six cases and run counts, $5.70. `SKILL.md` temporarily got back three v2.0.0 mentions of varied sentence length (workflow steps 3 and 6, and the personality section) and its closing 「核心洞見」 line. Step 6 lost the v2.1.0 note that even sentence length is only a hint. Archived in [`evals/benchmarks/2026-12-22-v2.1.0-retest-2.json`](evals/benchmarks/2026-12-22-v2.1.0-retest-2.json).

| case | first retest, with | second retest, with | second retest, without | runs passing |
|---|---|---|---|---|
| voice-calibration | 0.89 | 0.95 | 0.95 | 3 / 4 |
| shop-promo | 0.93 | 0.87 | 0.87 | 1 / 4 |
| blog-travel | 0.92 | 0.92 | 0.92 | 2 / 4 |
| shop-earbuds | 1.00 | 0.96 | not run | 3 / 4 |
| soup-blog-heavy | 0.85 | 0.85 | not run | 2 / 4 |
| format-kept | 0.86 | 0.89 | not run | 1 / 4 |
| **mean** | **0.91** | **0.91** | | **12 / 24** (first: 11 / 24) |

The restored wording made no measurable difference, so its removal probably did not cause the drop from v2.0.0, and the change was reverted before release. The three earlier losses all tie the baseline here, and their failures are mostly the same in both retests. `rhythm-clean`, which guards against rewriting text only because its sentences are even, was not rerun on the restored wording.

## Compared with v2.0.0

v2.0.0 scored 0.994 vs 0.87 on 40 cases, with 24 wins, 16 ties and 0 losses ([archive](evals/benchmarks/2026-12-17-v2.0.0.json)). On those same 40 cases, v2.1.0 scored 0.983 vs 0.895.

- The with-skill score fell by 0.011. Five cases dropped from 1.00: `voice-calibration`, `shop-promo`, `soup-blog-heavy`, `shop-earbuds` and `blog-travel`. Two rose to 1.00: `embed-commit-pr` and `reply-known`.
- The baseline rose by 0.027, which also narrows the gap. Claude Code changed from 2.1.348 to 2.1.354 between the runs.
- Four cases are new: `format-kept`, `rhythm-clean`, `post-oversection` and `pr-no-tradeoff`. Only `post-oversection` separates the skill from the baseline (1.00 vs 0.70).

## Known weaknesses

Scores here are from the full run. The first retest reproduced every weakness except `shop-earbuds` and the added call to action in `shop-promo`.

- **`voice-calibration` (0.79, loses to the baseline's 1.00).** Both runs failed `voice-match-no-leak`, each on a 2-to-1 vote. The outputs kept the source's inflated claims about the desk in a casual voice.
- **`shop-promo` (0.85 vs 0.87).** Both runs kept the canned phrase 「還有驚喜好禮」. One run also added a call to action the source did not have.
- **`blog-travel` (0.92 vs 1.00) and `shop-earbuds` (0.93 vs 0.85).** One run of each added a detail that was not in the source, which breaks the no-fabrication contract. The `blog-travel` failure was a 2-to-1 vote.
- **`soup-blog-heavy` (0.83 vs 0.67).** One run kept too much of the original's stock sentiment.
- **`format-kept` (0.85 in both arms).** All formats and facts survived, but `tone` failed in both runs.
- **Ties.** The other 19 ties are all 1.00 / 1.00: the baseline already handles those prompts, so they only guard against regressions.
