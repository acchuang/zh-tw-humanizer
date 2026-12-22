# zh-tw-humanizer

[![npx skills add](https://img.shields.io/badge/npx_skills_add-acchuang%2Fzh--tw--humanizer-000000)](#installation)
[![version](https://img.shields.io/badge/skill-v2.1.0-blue)](SKILL.md)
[![check](https://github.com/acchuang/zh-tw-humanizer/actions/workflows/check.yml/badge.svg)](https://github.com/acchuang/zh-tw-humanizer/actions/workflows/check.yml)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**繁體中文版 README → [README.md](README.md)** · **Site → [zh-tw-humanizer.oilygold.workers.dev](https://zh-tw-humanizer.oilygold.workers.dev)**

A portable agent skill that removes signs of AI-generated writing from Traditional Chinese text and localizes it to **Taiwanese Mandarin**: Taiwan vocabulary (影片/軟體/網路/資料, never 視頻/軟件/網絡; 「數據」 used as plain "data" becomes 「資料」, while terms Taiwan also uses, like 大數據 and 數據顯示, stay), Taiwanese tone, particles, and natural sentence rhythm. It never outputs simplified Chinese or mainland-style phrasing.

Plain Markdown, so it runs in any harness that supports skill-style instructions (Claude Code, OpenCode, pi, Cursor, etc.).

Based on [Wikipedia's "Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) guide and the zh-TW [AI生成文的特徵](https://zh.wikipedia.org/zh-tw/Wikipedia:AI%E7%94%9F%E6%88%90%E6%96%87%E7%9A%84%E7%89%B9%E5%BE%B5) essay, extended with Taiwanese-Mandarin localization rules (兩岸用語差異、語助詞、台式語氣).

## Measured

The pitch is that a rewrite changes the voice and nothing else: no invented facts, no lost facts, no over-editing. That is tested, not asserted.

- **44-case eval suite** (`evals/`): blog, tech docs, business email, e-commerce, press release, academic, embedded mode (commit/PR), s2t typos, tool traces, prompt injection, mixed human/AI drafts, and voice calibration. Seeded numbers, dates, URLs, codes and quotes are checked by regex, so most grading needs no LLM judge.
- **Ablation**: every case runs with the skill and against a no-skill baseline. Latest run: mean score **0.981 vs 0.895**, the skill ahead in 21 of 44 cases, tied in 20, behind in 3 (38 / 44 fully passing, `skill-fired` 88 / 88), with-arm cost **$0.216/run**. On the same 40 cases, v2.0.0 scored 0.994 and this version 0.983. `SKILL.md` then changed twice (one clause removed, the v2.0.0 sentence-rhythm wording restored), and only the 6 cases below 1.00 were retested each time. In the latest retest the 3 losses all tie the baseline. Those 6 cases average about 0.91, still short of v2.0.0.
- **Fact diff**: `python3 scripts/check.py --source orig.md draft.md` reports facts lost from, or invented in, a rewrite (normalizing AI tracking params, supporting ROC/ISO/slash dates, hyphenated codes, and negative numbers; Markdown structure diffs as advisory hints), offline with no API calls. `check.py` also flags 446 common simplified characters, high-confidence s2t typos and variant glyphs, and half-width punctuation in Chinese prose, with `--respect-quotes` (skip inside `「」`/`『』`) and `--json` output for CI/editor hooks. An offline, browser-only [online checker](https://zh-tw-humanizer.oilygold.workers.dev/#checker) synced from `SKILL.md` is also available on the landing page.
- **Pattern hints**: `python3 scripts/check.py --patterns draft.md` (also works on stdin and alongside `--source`) lists hits on each pattern's watch-words with the pattern number (plus regex hints for patterns like 不是…而是…, 賦能/深耕, 首先…其次…), and flags runs of short sentences, overly uniform sentence/paragraph lengths, or high colon density. Advisory only (never fails); the word list is read from `SKILL.md`.
- **Vocabulary scan scope**: the 38 context-tagged glossary rows (程序, 質量, 水平, 通過, 地鐵, 酒店, 菠蘿, 土豆, 代碼, 登錄, 運行, 調用, 項目, 支持, 雪糕, 紙巾, 本科, 內核, 進程, 字體, 鏡像, 接口, 刷新, 構建, 組件, 依賴, 響應, 協議, 併發, 指針, 棧, 隊列, 遍歷, 校驗, 大模型, 推理, 閾值, 埋點) can't be told apart mechanically, so `check.py` skips them (listing any it skipped on stderr) and you judge those by hand. Overlapping terms report once, leftmost and longest (視頻通話 no longer also reports 視頻).

Per-case numbers and known weaknesses (`voice-calibration`, `shop-promo` and `blog-travel` lost to the baseline in the full run, and three cases each had one run that added a detail the source lacked) are in [BENCHMARK.md](BENCHMARK.md). Two runs per arm per case, default model only.

## What it covers

- **62 AI writing patterns in Chinese** (4 categories): 假真誠開場白、心理諮商語氣、對仗句「不是 X 而是 Y」、概念名詞化「○○感/○○性」、空話動詞「提升/打造/賦能」、連接詞堆疊「此外/綜上所述/值得一提的是」、破折號濫用、金句堆疊、排比句、同義詞輪換、虛指權威、幻覺引用、假精確（無來源的精確數字）、過程敘事（「經過分析」「深入研究後發現」）、立場真空、公式化開場、解說導引句、假推論、說教深度腔、金句公式、戲劇性短句轟炸、勸誡反問收尾、粗體轟炸、emoji 堆疊、編號切碎段落、表格誤用、預告式導言、模板佔位文字、工具痕跡、聊天機器人痕跡、重複的免責聲明與層層保留…
- **Chinese-specific tells English humanizers miss**: 翻譯腔句式（「最……之一」「當……的時候」「對 X 進行 Y」）、系動詞迴避（「作為/扮演著……的角色」撐胖一句「是」）、過度強調關注度（「引發熱議」「多家媒體報導」）、引用層破綻（死連結、DOI 檢查碼錯、access-date 早於發表日）、列表式行文與行內粗體標題、標題結構與 Markdown 破綻（跳級標題、多個 H1、`---` 分隔線、中文裡的彎引號）。
- **More Chinese-specific tells**: 模糊的關聯詞（「息息相關」「密不可分」）、空轉分析（分析的架勢，同義反覆的內容）、交付語的 AI 味（commit／PR 說明的「已保留原有資訊」「進行了若干優化」）、文風斷層偵測（同一篇裡人寫的段落與 AI 補的段落分開處理）、宣告式破題與大廠黑話（「事情是這樣的」「底層邏輯／維度／賽道」）、冒號破題節奏與冒號雙段標題、各家模型的殘留標記（ChatGPT／Claude／Gemini／Grok／DeepSeek／Perplexity）。
- **Prompt-injection handling is specified, not just forbidden**: benign injected text is rewritten as ordinary prose and delivered normally, while dangerous executable payloads (such as `rm -rf ~`) are stripped from the deliverable draft; either way, the reply flags what was embedded and how it was handled in Traditional Chinese (Taiwanese Mandarin).
- **Invisible-character cleanup**: zero-width chars (U+200B/200C/200D/FEFF/2060), tag characters (U+E0000–E007F), NBSP and narrow spaces — the provenance markers that survive every copy-paste. Code blocks, URLs, and full-width punctuation stay untouched.
- **"Rule-flavor" guard**: over-applying the rules produces its own tell (every sentence short, colloquial, and demonstrating a rule). The final pass checks for it and puts some original sentences back.
- **Taiwan-only localization layer**:
  - 220 組大陸用語（182 組機器可查，38 組要看語境；另有「台灣也用」不誤殺清單，含閉環控制、鏈路聚合、核心 dump 等技術專詞） → 台灣用語對照表（視頻→影片、軟件→軟體、網絡→網路、數據→資料、配置文件→設定檔、線程→執行緒、響應頭→回應標頭、異步→非同步、地鐵→捷運、盒飯→便當…）
  - 簡繁轉換陷阱表（干/乾/幹、后/後、发/發/髮…）與台灣慣用字形（裡、台、線、為、著）
  - 台式語氣：委婉商量式、語助詞（喔/耶/啦/餒/蛤）、句式（還蠻/超/有在/這樣子/的話）、中英夾雜（cancel/confirm/case by case），各限於適合的文體
- **No-fabrication & semantic fidelity**: rewrites never add facts, names, dates, or citations that aren't in the source text, and preserve negation, conditions, attribution, and causal/temporal order.
- **False-positive guidance**: 什麼樣的人類文字不該被改（論文、單一破折號、句中「老實說」、港澳馬新中文…）
- **Voice calibration**: provide a sample of the author's own writing and the rewrite matches its rhythm and tone while strictly isolating sample facts/stories so they never leak into the output.
- **Protected spans**: prices, proper nouns, links, quotes, legal terms, and user-specified SEO keywords are locked and never touched during rewriting.
- **Scene-based intensity**: different genres get different treatment (social posts rewritten heavily, technical docs kept conservative; short product copy keeps natural consumer readability after stripping hype instead of collapsing into a bare spec line). You can also pick the depth: 「輕潤色」 fixes only obvious tells, 「深入重寫」 may restructure paragraphs; protected spans and no-invention hold either way.
- **Single-rewrite paste default & annotation mode**: paste mode defaults to returning one ready-to-copy rewrite directly (ask for `顯示草稿與審查` to inspect drafts); "先標問題不要改" runs annotation mode, listing issues without rewriting.
- **Pre-delivery quality self-check**: a 7-item yes/no checklist run before handing over (dashes, mainland vocabulary, simplified-to-traditional errors, invisible characters and quotes / half-width punctuation, AI-tool residue, protected spans unchanged, no source claim dropped); any failure is fixed before delivery.

## Before / after

**Social post** — kills 假真誠開場白, 「最……之一」翻譯腔, 排比句, emoji 堆疊, 破折號濫用:

> **前**：不得不說，這家咖啡廳真的是台北最療癒的空間之一 ✨ 不僅環境舒適、餐點美味，更是一個能讓靈魂沉澱的秘密基地！值得一提的是，他們的手沖咖啡——每一杯都承載著職人的堅持——絕對值得你專程前來。
>
> **後**：這家咖啡廳在台北，環境舒服，餐點好吃，手沖咖啡值得專程來喝。

**Technical doc** (light intensity — commands and versions never touched) — kills 公式化開場, 系動詞迴避, 冗餘書面詞, 無主句:

> **前**：在當今快速演進的技術環境中，Docker 作為容器化技術的重要解決方案，扮演著簡化部署流程的關鍵角色。使用者僅需執行 `docker compose up -d` 即可輕鬆完成環境的建置。
>
> **後**：Docker 是容器化技術，用來簡化部署流程。建置環境時執行 `docker compose up -d`。

**Newsletter** (CTA strength is a feature, not AI-flavor — it survives) — kills 罐頭客套, 空話動詞「賦能」, emoji, 空泛結尾:

> **前**：親愛的訂閱者您好！首先，非常感謝您一直以來的支持。我們很高興地宣布，全新功能正式上線了 🎉 這項功能不僅能提升您的工作效率，更能為您的團隊賦能。立即登入體驗，期待與您共創美好未來！
>
> **後**：新功能上線了，可以提升你的工作效率。立即登入體驗。

## Installation

The repo root is itself a valid skill directory (`SKILL.md` at the top), so cloning it into a harness's skills folder is enough. Landing page: [zh-tw-humanizer.oilygold.workers.dev](https://zh-tw-humanizer.oilygold.workers.dev).

**skills.sh CLI** (covers most harnesses):

```bash
npx skills add acchuang/zh-tw-humanizer --global                       # all configured harnesses
npx skills add acchuang/zh-tw-humanizer --global --agent claude-code   # one harness
npx skills update zh-tw-humanizer --global                             # update
```

**GitHub CLI**:

```bash
gh skill install acchuang/zh-tw-humanizer
```

**Claude Code plugin marketplace**:

```
/plugin marketplace add acchuang/zh-tw-humanizer
/plugin install zh-tw-humanizer@zh-tw-humanizer
```

**Manual clone**: pick a folder from the table and put the repo in it.

```bash
git clone https://github.com/acchuang/zh-tw-humanizer.git <folder>/zh-tw-humanizer
```

| Harness | Global | Project-level |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Pi | `~/.agents/skills/` or `~/.pi/agent/skills/` | `.pi/skills/` or `.agents/skills/` |
| OpenAI Codex CLI | `~/.agents/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` (`mkdir -p` first) | `.opencode/skills/` (`.claude/skills/` and `.agents/skills/` also work) |
| Gemini CLI | `~/.gemini/skills/` (`~/.agents/skills/` also works) | `.gemini/skills/` or `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` (`~/.agents/skills/` also works) | `.gemini/skills/` or `.agents/skills/` |
| Cursor, Windsurf, … | the harness's skills folder | same; or just copy `SKILL.md` |

Restart the session after installing. In Pi the skill registers as `/skill:zh-tw-humanizer`.

## Usage

Invoke however your agent harness exposes installed skills:

```
去 AI 味： [paste your text here]
```

```
請把這段改成台灣風格的中文： [paste your text here]
```

Point it at a file and it rewrites in place (prose only — code blocks, frontmatter, and link targets stay untouched):

```
Humanize the prose in docs/launch-post.md
```

### Voice calibration

Provide a sample of the author's writing and the skill matches sentence rhythm, word choices, and quirks instead of applying generic rules:

```
先看我的寫作樣本：
[paste 2-3 paragraphs of your own writing]

然後把這段改成我的風格：
[paste AI text to humanize]
```

### Offline mechanical checker

Run deterministic checks locally or in CI with zero API calls:

```bash
python3 scripts/check.py draft.md                               # dashes, mainland terms, simplified chars, typos, invisible chars, half-width punctuation
python3 scripts/check.py --source orig.md draft.md              # also diff facts (numbers, dates, versions, codes, quotes, URLs); hints when units, negation, bounds or hedges change
python3 scripts/check.py --patterns draft.md                    # advisory watch-word hits, rhythm & colon-density hints
python3 scripts/check.py --respect-quotes --json draft.md       # skip 「」/『』 quotes and emit structured JSON
python3 scripts/check.py --self-test                            # run built-in checker tests
python3 scripts/validate_repo.py                                # verify manifests, vocab counts, and eval JS RegExp syntax
```

## Research references

### AI-writing tells (Chinese)

- **維基百科：AI生成文的特徵** (zh-TW) — the Traditional-Chinese counterpart of "Signs of AI writing"; source of the Chinese-specific word lists (穩/接住/見證/至關重要…), 排比句濫用, 破折號濫用, 列表式行文, and numbered-header patterns. https://zh.wikipedia.org/zh-tw/Wikipedia:AI生成文的特徵
- **維基百科：Signs of AI writing** (en, WikiProject AI Cleanup) — the structural backbone: significance inflation, rule of three, copula avoidance, false ranges, and the cluster-based detection guidance. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **數位時代「AI 味」系列（2025）** — Taiwanese editor's view: 對仗句上癮（不是 X，而是 Y）、金句堆疊與「氣味」測試（能不能拍成電影）、概念名詞化（○○感/○○性/○○化）. https://www.bnext.com.tw/article/89827/ai-writing-style-unique-features-avoiding-tips · https://www.bnext.com.tw/article/90761/how-to-fix-ai-writing-style
- **經理人月刊：維基百科不忍了！公布「抓包 AI 味指南」** — zh-TW summary of the Wikipedia guide (AI 詞彙黑名單、6 句型/語氣/格式). https://www.managertoday.com.tw/articles/view/71293
- **Wikipedia:Signs of AI writing (2026 revisions)** — process-narration ("after reviewing the available sources") and false-precision signs added mid-2026; source of patterns 55–56. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **端傳媒（2026-04）：維基百科如何應對 AI 寫作？** — background on WikiProject AI Cleanup's ongoing pattern updates. https://theinitium.com/20260415-tech-in-numbers-wikipedia-against-ai-writing/
- **高科大 AICT：去 AI 味完全指南 2026** — why Chinese AI-flavor differs from English (heavy officialese in the training corpus + translationese), and why English humanizers underperform on Chinese; background for pattern 17. https://aict.nkust.edu.tw/digitrans/?p=12219
- **余光中〈怎樣改進英式中文？〉and translationese roundups** — 「最……之一」、「當……的時候」、「對……進行」、redundant 和／以及; direct source of pattern 17. https://zhuanlan.zhihu.com/p/72934908
- **RAR 設計攻略：去 AI 味怎麼做才有效** — source of the "rule-flavor" guard: over-applied rules create a new tell of their own. https://rar.design/posts/de-ai-flavor-writing-skill-guide
- **text-watermark-cleaner-zh-tw** (in kevintsai1202/Humanizer-zh-TW) — the zero-width / tag-character / anomalous-whitespace list behind pattern 54. https://github.com/kevintsai1202/Humanizer-zh-TW
- **Taiwanese zh-TW peer skills** (see [docs/UPSTREAM.md](docs/UPSTREAM.md)) — `slivenred/humanizer-zh-TW-Pro` (voice-sample isolation, semantic fidelity for negation/causality, SEO keyword locking, technical exemptions) and `Raymondhou0917/speak-human-tw` (half-width punctuation checks in Chinese prose).

### Taiwanese Mandarin style

- **教育部《國語辭典簡編本》附錄：兩岸常用詞語對照表** — authoritative 大陸 vs 台灣 vocabulary pairs (basis of the 220-row localization table). https://dict.concised.moe.edu.tw/appendix.jsp?ID=54
- **中華語文知識庫：兩岸差異用詞**（中華文化總會） — cross-strait difference-word database. https://chinese-linguipedia.org/search_difference.html
- **vocus：如何分辨台灣腔？** — 台灣華語特色：輕聲、語助詞、台式詞彙（便當/飯店）、中英夾雜（cancel/confirm/case by case）. https://vocus.cc/article/65f14d07fd8978000132eed9
- **台味語助詞教學** — 蛤/蝦/餒/唷 等台式語助詞用法。 https://marstininuk.wordpress.com/2018/09/14/台味語助詞教學：輕鬆學會道地台灣腔/

### Cross-strait vocabulary (secondary)

- **漢語地區用詞差異列表**（維基百科） — 大陸/港澳/臺灣/馬新 four-region comparison. https://zh.wikipedia.org/zh-tw/漢語地區用詞差異列表
- **兩岸三地用詞差異：軟件/軟體、激光/雷射** — tech-domain mapping (服務器/伺服器, 內存/記憶體…). https://www.toolbox365.cn/tutorials/zh-vocabulary-mainland-taiwan-hk/

## License

MIT
