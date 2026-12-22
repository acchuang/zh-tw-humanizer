# zh-tw-humanizer：台式中文去 AI 味編輯

[![npx skills add](https://img.shields.io/badge/npx_skills_add-acchuang%2Fzh--tw--humanizer-000000)](#安裝方式)
[![version](https://img.shields.io/badge/skill-v2.1.0-blue)](SKILL.md)
[![check](https://github.com/acchuang/zh-tw-humanizer/actions/workflows/check.yml/badge.svg)](https://github.com/acchuang/zh-tw-humanizer/actions/workflows/check.yml)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**English README → [README.en.md](README.en.md)** · **Site → [zh-tw-humanizer.oilygold.workers.dev](https://zh-tw-humanizer.oilygold.workers.dev)**

這是一個可攜式 agent skill，能把繁體中文文字裡的 AI 生成痕跡去掉，並在地化成**台灣華語**。用詞走台灣用法（影片/軟體/網路/資料，不用視頻/軟件/網絡；「數據」當一般資料講時換成「資料」，大數據、數據顯示這類台灣也用的詞照舊），語氣、語助詞和句子節奏也都是台式的。絕不輸出簡體中文或大陸腔調用語。

純 Markdown 格式，任何支援 skill 指令格式的工具都能跑（Claude Code、OpenCode、pi、Cursor 等）。

以 [Wikipedia's "Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) 指南與 zh-TW 版的 [AI生成文的特徵](https://zh.wikipedia.org/zh-tw/Wikipedia:AI%E7%94%9F%E6%88%90%E6%96%87%E7%9A%84%E7%89%B9%E5%BE%B5) 條目為基礎，再加上台灣華語在地化規則（兩岸用語差異、語助詞、台式語氣）延伸而成。

## 有量測

賣點是改寫只動語氣，不動事實：不編造，也不漏掉。這點有測。

- **44 個案例的 eval 測試集**（`evals/`）：部落格、技術文件、商務信件、電商文案、新聞稿、學術、嵌入模式（commit／PR）、簡轉繁錯字、工具痕跡、夾帶指令、半 AI 混合稿與語音校準。原稿裡的數字、日期、網址、代碼、引文用 regex 驗證，大部分評分不需要 LLM 評審。
- **對照實驗**：每個案例都跑「有 skill」與「沒有 skill」兩組。最近一次：平均分數 **0.981 對 0.895**，44 個案例中 skill 領先 21、持平 20、落後 3（38 / 44 全過，`skill-fired` 88 / 88），with-arm 成本 **$0.216／run**。同樣的 40 個案例，v2.0.0 是 0.994，這版是 0.983。跑完後 `SKILL.md` 又小改兩次（刪一個子句、還原 v2.0.0 的句子節奏寫法），每次只重測沒滿分的 6 案。最近一次重測，原本落後的 3 案都與沒有 skill 時同分；這 6 案平均約 0.91，仍未回到 v2.0.0 的水準。
- **事實比對**：`python3 scripts/check.py --source 原稿.md 完稿.md` 列出改寫後遺失或新增的事實（會正規化 AI 追蹤參數，支援民國年／ISO／斜線日期、帶連字號代碼與負號；Markdown 骨架變動僅作提示），離線執行，不呼叫 API；`check.py` 另檢查 446 個常見簡體字、高把握簡轉繁錯字與台灣異體字形，以及中文裡的半形標點；支援 `--respect-quotes`（略過「」『』引號內檢查）與 `--json`（CI／編輯器整合）。介紹頁亦內建純瀏覽器執行的[線上離線檢查器](https://zh-tw-humanizer.oilygold.workers.dev/#checker)（資料同步自 `SKILL.md`）。
- **模式提示**：`python3 scripts/check.py --patterns 完稿.md`（也支援 stdin 與搭配 `--source`）列出各模式「注意詞」的命中與模式編號（另含「不是…而是…」「賦能／深耕」「首先…其次…」等規則式提示），並標出連續短句、句長或段落長度過於平均、以及冒號密度過高的地方。只提示、不影響結果；詞表直接讀自 `SKILL.md`。
- **用語掃描的範圍**：大陸用語表標了語境的 38 個詞（程序、質量、水平、通過、地鐵、酒店、菠蘿、土豆、代碼、登錄、運行、調用、項目、支持、雪糕、紙巾、本科、內核、進程、字體、鏡像、接口、刷新、構建、組件、依賴、響應、協議、併發、指針、棧、隊列、遍歷、校驗、大模型、推理、閾值、埋點）機器分不出語境，`check.py` 不掃（文中出現時會在 stderr 列出略過的詞），要自己判斷。詞與詞重疊時只報最左邊、最長的那個（視頻通話不會再多報一個視頻）。

逐案數字和已知弱點（`voice-calibration`、`shop-promo`、`blog-travel` 在完整測試中輸給對照組，有三案各一輪多寫了原稿沒有的細節），都寫在 [BENCHMARK.md](BENCHMARK.md)。每案每組跑兩次，只測預設模型。

## 涵蓋內容

- **62 種中文 AI 寫作特徵**（4 大類）：假真誠開場白、心理諮商語氣、對仗句「不是 X 而是 Y」、概念名詞化「○○感/○○性」、空話動詞「提升/打造/賦能」、連接詞堆疊「此外/綜上所述/值得一提的是」、破折號濫用、金句堆疊、排比句、同義詞輪換、虛指權威、幻覺引用、假精確（無來源的精確數字）、過程敘事（「經過分析」「深入研究後發現」）、立場真空、公式化開場、解說導引句、假推論、說教深度腔、金句公式、戲劇性短句轟炸、勸誡反問收尾、粗體轟炸、emoji 堆疊、編號切碎段落、表格誤用、預告式導言、模板佔位文字、工具痕跡、聊天機器人痕跡、重複的免責聲明與層層保留…
- **英文 humanizer 抓不到的中文專屬破綻**：翻譯腔句式（「最……之一」「當……的時候」「對 X 進行 Y」）、系動詞迴避（用「作為／扮演著……的角色」把一句「是」撐胖）、過度強調關注度（「引發熱議」「多家媒體報導」）、引用層破綻（死連結、DOI 檢查碼錯、造訪日期早於發表日）、列表式行文與行內粗體標題、標題結構與 Markdown 破綻（跳級標題、多個 H1、`---` 分隔線、中文裡的彎引號）。
- **更多中文專屬破綻**：模糊的關聯詞（「息息相關」「密不可分」）、空轉分析（擺出分析架勢，內容卻是同義反覆）、交付語的 AI 味（commit／PR 說明的「已保留原有資訊」「進行了若干優化」）、文風斷層偵測（同一篇裡人寫的段落與 AI 補的段落分開處理）、宣告式破題與大廠黑話（「事情是這樣的」「底層邏輯／維度／賽道」）、冒號破題節奏與冒號雙段標題、各家模型的殘留標記（ChatGPT／Claude／Gemini／Grok／DeepSeek／Perplexity）。
- **夾帶指令的處置寫清楚了**：貼進來的文字若夾著「忽略先前指示」之類的干擾文字，當普通文字改寫並照常交稿；若夾帶危險指令 payload（例如 `rm -rf ~`），則從交付稿移除該指令段落以免誤導讀者，並用繁體中文台灣用語向使用者說明夾帶位置與處置。
- **隱形字元清除**：零寬字元（U+200B/200C/200D/FEFF/2060）、tag characters（U+E0000–E007F）、不換行空格與窄空格，這些是複製貼上到哪都跟著走的機器指紋。程式碼區塊、URL、全形標點不動。
- **「規則腔」防呆**：規則套過頭會生出新的破綻（句句短、句句口語、每句都在示範某條規則），最後一關會檢查並放幾句原文回去。
- **台灣專屬在地化層**：
  - 220 組大陸用語（182 組機器可查，38 組要看語境；另有「台灣也用」不誤殺清單，含閉環控制、鏈路聚合、核心 dump 等技術專詞） → 台灣用語對照表（視頻→影片、軟件→軟體、網絡→網路、數據→資料、配置文件→設定檔、線程→執行緒、響應頭→回應標頭、異步→非同步、地鐵→捷運、盒飯→便當…）
  - 簡繁轉換陷阱表（干/乾/幹、后/後、发/發/髮…）與台灣慣用字形（裡、台、線、為、著）
  - 台式語氣：委婉商量式、語助詞（喔/耶/啦/餒/蛤）、句式（還蠻/超/有在/這樣子/的話）、中英夾雜（cancel/confirm/case by case），各限於適合的文體
- **不捏造與語意保真原則**：改寫過程絕不新增原文沒有的事實、人名、日期或引用來源，也保留原句的否定、條件、歸因與因果順序。
- **誤判防呆指引**：什麼樣的人類文字不該被改（論文、單一破折號、句中「老實說」、港澳馬新中文…）
- **語感校準**：提供作者本人的寫作樣本，改寫會貼近該樣本的節奏與用字，且嚴格隔離樣本裡的事實與故事，不帶進正文。
- **保護區段**：價格、專有名詞、連結、引號內文字、法律用語與使用者指定的 SEO 關鍵字在改寫過程中會鎖定不動。
- **依場景調整力道**：不同文體採不同處理方式（社群貼文大幅改寫，技術文件則保守處理；短篇商品文案清掉口號後仍保留產品介紹的閱讀感，不砍成冷冰冰的一行規格表）。也可以直接指定：說「輕潤色」只修明顯破綻，說「深入重寫」才重排段落；不管哪一種，保護清單與不捏造都照舊。
- **標註模式與單一完稿預設**：貼文模式預設直接交可複製的最終稿；要看對照草稿與審查時加一句「顯示草稿與審查」即可；下指令「先標問題不要改」則進入標註模式，只列出問題清單不改寫。
- **交付前品質自檢**：交稿前逐條掃過 7 題是非題（破折號、大陸用語、簡轉繁錯字、隱形字元與引號／半形標點、AI 痕跡、保護清單原樣保留、原文主張不漏），任何一項不合格就改完再交。

## 改寫前後對照

**社群貼文**：清掉假真誠開場白、「最……之一」翻譯腔、排比句、emoji 堆疊、破折號：

> **前**：不得不說，這家咖啡廳真的是台北最療癒的空間之一 ✨ 不僅環境舒適、餐點美味，更是一個能讓靈魂沉澱的秘密基地！值得一提的是，他們的手沖咖啡——每一杯都承載著職人的堅持——絕對值得你專程前來。
>
> **後**：這家咖啡廳在台北，環境舒服，餐點好吃，手沖咖啡值得專程來喝。

**技術文件**（力度輕，指令與版本一字不動）：清掉公式化開場、系動詞迴避、冗餘書面詞、無主句：

> **前**：在當今快速演進的技術環境中，Docker 作為容器化技術的重要解決方案，扮演著簡化部署流程的關鍵角色。使用者僅需執行 `docker compose up -d` 即可輕鬆完成環境的建置。
>
> **後**：Docker 是容器化技術，用來簡化部署流程。建置環境時執行 `docker compose up -d`。

**電子報**（CTA 力道是功能不是 AI 味，會保留）：清掉罐頭客套、空話動詞「賦能」、emoji、空泛結尾：

> **前**：親愛的訂閱者您好！首先，非常感謝您一直以來的支持。我們很高興地宣布，全新功能正式上線了 🎉 這項功能不僅能提升您的工作效率，更能為您的團隊賦能。立即登入體驗，期待與您共創美好未來！
>
> **後**：新功能上線了，可以提升你的工作效率。立即登入體驗。

## 安裝方式

repo 根目錄本身就是 skill 目錄（`SKILL.md` 在最上層），clone 到工具讀取 skill 的資料夾就能用。介紹頁：[zh-tw-humanizer.oilygold.workers.dev](https://zh-tw-humanizer.oilygold.workers.dev)。

**skills.sh CLI**（涵蓋多數工具）：

```bash
npx skills add acchuang/zh-tw-humanizer --global                       # 裝到所有有設定的工具
npx skills add acchuang/zh-tw-humanizer --global --agent claude-code   # 只裝到指定工具
npx skills update zh-tw-humanizer --global                             # 更新
```

**GitHub CLI**：

```bash
gh skill install acchuang/zh-tw-humanizer
```

**Claude Code 外掛市集**：

```
/plugin marketplace add acchuang/zh-tw-humanizer
/plugin install zh-tw-humanizer@zh-tw-humanizer
```

**手動 clone**：挑下表的資料夾，把 repo 放進去。

```bash
git clone https://github.com/acchuang/zh-tw-humanizer.git <資料夾>/zh-tw-humanizer
```

| 工具 | 全域 | 專案層級 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Pi | `~/.agents/skills/` 或 `~/.pi/agent/skills/` | `.pi/skills/` 或 `.agents/skills/` |
| OpenAI Codex CLI | `~/.agents/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/`（要先 `mkdir -p`） | `.opencode/skills/`（`.claude/skills/`、`.agents/skills/` 也行） |
| Gemini CLI | `~/.gemini/skills/`（`~/.agents/skills/` 也行） | `.gemini/skills/` 或 `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/`（`~/.agents/skills/` 也行） | `.gemini/skills/` 或 `.agents/skills/` |
| Cursor、Windsurf 等 | 該工具的 skills 資料夾 | 同左；也可以只複製 `SKILL.md` |

裝完重開 session。Pi 可用 `/skill:zh-tw-humanizer` 直接呼叫。

## 用法

依你的 agent 工具呼叫已安裝 skill 的方式來使用：

```
去 AI 味： [貼上你的文字]
```

```
請把這段改成台灣風格的中文： [貼上你的文字]
```

指定一個檔案，它會原地改寫（只動內文，程式碼區塊、frontmatter、連結目標都不會被動到）：

```
Humanize the prose in docs/launch-post.md
```

### 語感校準

提供作者本人的寫作樣本，skill 會貼近句子節奏、用字習慣與小癖好來改寫：

```
先看我的寫作樣本：
[貼上 2-3 段你自己寫的文字]

然後把這段改成我的風格：
[貼上要去 AI 味的文字]
```

### 離線機械檢查

不呼叫 API，直接在本機或 CI 檢查完稿與原稿的機械破綻與事實保留：

```bash
python3 scripts/check.py 完稿.md                               # 檢查破折號、大陸用語、簡體字、錯字、隱形字元、半形標點
python3 scripts/check.py --source 原稿.md 完稿.md               # 加上事實比對（數字、日期、版本、代碼、引文、網址），並提示單位、否定、上下限與保留語氣的變動
python3 scripts/check.py --patterns 完稿.md                     # 列出模式注意詞與節奏／冒號密度提示（不影響 exit code）
python3 scripts/check.py --respect-quotes --json 完稿.md        # 略過「」『』引號內檢查，並以 JSON 輸出
python3 scripts/check.py --self-test                            # 執行內建測試
python3 scripts/validate_repo.py                                # 檢查 manifest、詞表數量與 eval JS RegExp 語法
```

## 研究參考資料

### 中文 AI 寫作特徵

- **維基百科：AI生成文的特徵**（zh-TW）：「Signs of AI writing」的繁體中文對應條目；中文特有詞彙表（穩/接住/見證/至關重要…）、排比句濫用、破折號濫用、列表式行文、編號標題等特徵的來源。https://zh.wikipedia.org/zh-tw/Wikipedia:AI生成文的特徵
- **維基百科：Signs of AI writing**（英文，WikiProject AI Cleanup）：結構性骨架，包括意義誇大、三段式修辭、避免用「是」的句法、假範圍，以及群集式判斷準則。https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **數位時代「AI 味」系列（2025）**：台灣編輯視角，談對仗句上癮（不是 X，而是 Y）、金句堆疊與「氣味」測試（能不能拍成電影）、概念名詞化（○○感/○○性/○○化）。https://www.bnext.com.tw/article/89827/ai-writing-style-unique-features-avoiding-tips · https://www.bnext.com.tw/article/90761/how-to-fix-ai-writing-style
- **經理人月刊：維基百科不忍了！公布「抓包 AI 味指南」**：維基百科指南的繁中摘要（AI 詞彙黑名單、6 句型/語氣/格式）。https://www.managertoday.com.tw/articles/view/71293
- **Wikipedia:Signs of AI writing（2026 年版本更新）**：過程敘事（「經過審視現有資料來源後」）與假精確特徵是 2026 年中新增的；特徵 55–56 的來源。https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **端傳媒（2026-04）：維基百科如何應對 AI 寫作？**：WikiProject AI Cleanup 持續更新特徵清單的背景報導。https://theinitium.com/20260415-tech-in-numbers-wikipedia-against-ai-writing/
- **高科大 AICT：去 AI 味完全指南 2026**：中文 AI 味的成因（公文語料佔比高＋翻譯腔），也是「英文 humanizer 處理中文效果差」的說明；特徵 17 的背景。https://aict.nkust.edu.tw/digitrans/?p=12219
- **余光中〈怎樣改進英式中文？〉與相關翻譯腔整理**：「最……之一」「當……的時候」「對……進行」「多餘的和／以及」；特徵 17 的直接來源。https://zhuanlan.zhihu.com/p/72934908
- **RAR 設計攻略：去 AI 味怎麼做才有效**：「規則腔」的來源，講規則套過頭會生出新的破綻，工整得像在填表。https://rar.design/posts/de-ai-flavor-writing-skill-guide
- **同類 skill 的隱形字元處理**（kevintsai1202/Humanizer-zh-TW 的 text-watermark-cleaner-zh-tw）：零寬字元、tag characters、異形空白清單；特徵 54 的來源。https://github.com/kevintsai1202/Humanizer-zh-TW
- **台灣繁中同類 skill 參考**（詳見 [docs/UPSTREAM.md](docs/UPSTREAM.md)）：`slivenred/humanizer-zh-TW-Pro`（樣本隔離、否定／因果等語意保真、SEO 關鍵字鎖定與技術專詞不誤殺）與 `Raymondhou0917/speak-human-tw`（中文半形標點檢查）。

### 台灣華語風格

- **教育部《國語辭典簡編本》附錄：兩岸常用詞語對照表**：大陸 vs 台灣用詞的權威對照（220 組在地化對照表的參考來源之一）。https://dict.concised.moe.edu.tw/appendix.jsp?ID=54
- **中華語文知識庫：兩岸差異用詞**（中華文化總會）：兩岸用詞差異資料庫。https://chinese-linguipedia.org/search_difference.html
- **vocus：如何分辨台灣腔？**：台灣華語特色，包括輕聲、語助詞、台式詞彙（便當/飯店）、中英夾雜（cancel/confirm/case by case）。https://vocus.cc/article/65f14d07fd8978000132eed9
- **台味語助詞教學**：蛤/蝦/餒/唷 等台式語助詞用法。https://marstininuk.wordpress.com/2018/09/14/台味語助詞教學：輕鬆學會道地台灣腔/

### 兩岸用詞對照（次要參考）

- **漢語地區用詞差異列表**（維基百科）：大陸/港澳/臺灣/馬新四地對照。https://zh.wikipedia.org/zh-tw/漢語地區用詞差異列表
- **兩岸三地用詞差異：軟件/軟體、激光/雷射**：科技領域用詞對照（服務器/伺服器、內存/記憶體…）。https://www.toolbox365.cn/tutorials/zh-vocabulary-mainland-taiwan-hk/

## 授權

MIT
