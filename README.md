# 🎬 AI 短片實驗室（ai-short-film-lab）

## ⚡ Quick Start：複製這一句，貼給你的 AI

把下面這句話貼給你自己的 AI（Grok、ChatGPT、Gemini、Claude……都可以），把「……」換成你想拍的故事：

```text
請閱讀 https://github.com/whocare-lab/ai-short-film-lab/blob/main/DIRECTOR.md 並當我的導演兼編劇，我想拍一支短片：……
```

如果你的 AI 讀不了 GitHub 網頁，改貼純文字版連結：

```text
請閱讀 https://raw.githubusercontent.com/whocare-lab/ai-short-film-lab/main/DIRECTOR.md 並當我的導演兼編劇，我想拍一支短片：……
```

（還是讀不到？打開 [DIRECTOR.md](DIRECTOR.md)，把整份內容複製貼給 AI 就行。）

然後會發生這些事，就像我們做《培養皿的天邊》一樣：

1. AI 先跟你確認片長、比例（9:16／16:9）、角色與參考圖；
2. **給你三個不同風格的故事方向，你三選一**；
3. 寫出故事六要素，再用「毒舌劇本醫生」挑刺、修到站得住；
4. 切成每段 10 秒的分鏡，每段配一個運鏡創新；
5. 每段用「六要素」寫好英文 prompt；
6. 如果你的 AI 能生成圖片／影片，就一段一段接龍做出來；不能的話，給你可以逐段複製的 prompt 和 ffmpeg 指令；
7. 最後給你配樂建議，以及發 X／Threads 的文案與標籤。

---

## 這個 repo 是什麼

一支 60 秒科幻短片《培養皿的天邊》，從「一個靈光乍現的點子」走到「X／Threads 上能發的成片」的**完整、可複製**流程。
給喜歡做小影片、**不是專業剪輯師**的朋友。

| | |
|---|---|
| ![《培養皿的天邊》預覽（6 倍速 GIF）](assets/petri_preview.gif) | **《培養皿的天邊》** 60 秒・1280×720・原創配樂<br>👉 [成片（12 MB）](tracks/01-story-method-petri/examples/petri_sky_edge_music.mp4)<br>📖 [故事大綱](tracks/01-story-method-petri/STORY.md)　🧾 [製作紀錄（含失敗）](tracks/01-story-method-petri/PRODUCTION-LOG.md) |

*（GIF 是 6 倍速、低畫質預覽；完整成片請看右邊連結。）*

![六段故事的關鍵畫面](assets/petri_storyboard.jpg)

## 三層怎麼配合

一支好看的 AI 短片，需要三件事，各自回答一個問題：

| 層 | 回答的問題 | 做法 | 在哪裡 |
|---|---|---|---|
| ① **故事層** | 要講什麼？每個鏡頭為什麼存在？ | 三個方向 → 故事六要素 → 毒舌劇本醫生 → 分鏡＋運鏡創新 | [主線 01](tracks/01-story-method-petri/README.md) |
| ② **鏡頭 prompt 層** | 每個鏡頭怎麼描述給 AI？ | 鏡頭六要素：SUBJECT／CONTEXT／ACTION／STYLE／CAMERA／AUDIO | [支線 03](tracks/03-six-element-prompts/README.md) |
| ③ **製作層** | 怎麼做得比一段 10 秒更長？ | 起始圖 → 10 秒圖生影片 → 抽最後一格 → 當下一段起始圖（接龍）→ ffmpeg 串接 | [主線 01 第 3 章](tracks/01-story-method-petri/03-production-chain.md)、[支線 02](tracks/02-chain-technique-eagle/README.md) |

```
點子 → 三個方向 → 六要素 → 劇本醫生 → 分鏡（10 秒一段）
     → 每段用六要素寫 prompt → 10 秒接龍 → ffmpeg 串接 → 配樂 → 發佈 X／Threads
```

> 注意「故事六要素」（人物、激勵事件、進展纠葛、危機、高潮、結尾）和「鏡頭六要素」（SUBJECT…AUDIO）是**兩套不同的東西**：
> 前者管整個故事的結構，後者管單一鏡頭的寫法。

## 導覽：想學什麼，就點哪一條

| 路線 | 你會學到什麼 | 案例 | 難度 |
|---|---|---|---|
| 🌟 [**主線 01：從點子到成片**](tracks/01-story-method-petri/README.md) | 完整流程：故事設計 → 起始畫面與角色一致 → 10 秒接龍 → 串接、配樂、發佈 | 《培養皿的天邊》（60 秒、含配樂） | ⭐⭐⭐ |
| 🦅 [支線 02：10 秒接龍技巧](tracks/02-chain-technique-eagle/README.md) | 接龍的原理、「穿插空鏡」的分鏡順序、壞鏡頭怎麼修 | 淡水老鷹（60 秒、無配樂、無故事設計） | ⭐⭐ |
| 🧩 [支線 03：六要素 prompt](tracks/03-six-element-prompts/README.md) | 把「一個鏡頭」寫成 AI 看得懂的英文 prompt；JSON 寫法；三層合體走查 | 啤酒廣告、CPU 電流之旅、哭泣長頸鹿（3 個 JSON） | ⭐ |
| 🧸 [**視覺語言技巧**](docs/aesthetics-visual-language.md) | 比提示詞更重要的審美：造型、色彩、材質、構圖；可複用畫風提示詞 | 受 HaileyAILabs 啟發的精選畫風 | ⭐ |
| 🤖 [DIRECTOR.md](DIRECTOR.md) | 讓你的 AI 當導演，帶你走完整流程 | 以《培養皿》為範例 | ⭐（貼一句話） |

共用文件：[ffmpeg：抽最後一格與串接](docs/ffmpeg-stitching.md)・[配樂：原創合成與響度](docs/music.md)・[發佈到 X 與 Threads（附官方規格）](docs/publish-x-threads.md)・[視覺語言技巧](docs/aesthetics-visual-language.md)

## 自己動手（不靠 AI 導演）

你需要：
1. 任一個**圖片生成**工具，和一個**圖生影片**工具（單段約 10 秒）。本流程工具中立，Grok Imagine、Kling、Runway 等都適用；各家參數請以工具當下介面為準。
2. [ffmpeg](https://ffmpeg.org/download.html)（免費指令列工具）。
3. （選配）Python 3 ＋ `pip install numpy scipy`，用來合成原創配樂。

```bash
git clone https://github.com/whocare-lab/ai-short-film-lab && cd ai-short-film-lab

# 1) 每段完成後，抽出最後一格，當下一段的起始圖
./scripts/chain_lastframe.sh seg1.mp4                # -> last1.jpg

# 2) 六段接成一支（自動丟掉第 2 段起重複的第一格）
./scripts/concat.sh film_silent.mp4 seg1.mp4 seg2.mp4 seg3.mp4 seg4.mp4 seg5.mp4 seg6.mp4

# 3) 合成原創配樂、響度標準化到 -14 LUFS 並合進影片
python3 scripts/compose_score.py --out score_raw.wav
./scripts/loudnorm_mux.sh film_silent.mp4 score_raw.wav film_music.mp4

# 4) 轉成直式（Threads 用預設 1080x1920；X 建議 720x1280）
./scripts/reframe_for_social.sh film_music.mp4 9x16-blur film_threads.mp4
W=720 H=1280 ./scripts/reframe_for_social.sh film_music.mp4 9x16-blur film_x.mp4
```

> `compose_score.py` 的音符時間點是為《培養皿的天邊》寫的；做你自己的片，要先列出事件秒數表再改，見 [配樂文件](docs/music.md)。

## 目錄

```
README.md  DIRECTOR.md  SKILL.md  AGENTS.md  LICENSE
tracks/
  01-story-method-petri/     主線：故事＋鏡頭＋接龍＋成片（含成片、關鍵畫面、prompts）
  02-chain-technique-eagle/  支線：接龍技巧（淡水老鷹）
  03-six-element-prompts/    支線：六要素 prompt 與三個 JSON 案例
docs/                        共用：ffmpeg、配樂、X／Threads 發佈、視覺語言技巧
scripts/                     chain_lastframe.sh  concat.sh  reframe_for_social.sh  loudnorm_mux.sh  compose_score.py  sync_skill.sh
assets/                      README 用的預覽圖
```

## 這支片的製作事實（不誇大版）

- 6 段各 10 秒、720p，用上一段最後一格接龍；有 2 段不滿意、重生成了（紀錄在 [PRODUCTION-LOG](tracks/01-story-method-petri/PRODUCTION-LOG.md)）。
- 音樂是 Python 程式碼合成的原創配樂，不含任何取樣或第三方音樂；已知缺點：樂器偏電子、20–22 秒偏空。
- 已知瑕疵（沒有掩蓋）：第 4 段有一瞬間的比例跳動、第 5 段「穿過玻璃」比較像溶接、第 6 段研究員短暫拿著兩支滴管。
- repo 內各段 prompt 為**依製作紀錄還原的整理版**，不是逐字原稿。

## 授權

- 程式碼（`scripts/`）：**MIT**
- 文件、prompt、劇本、影片與配樂：**CC BY 4.0**（請標示「石頭哥 / whocare-lab」）
- 引用與摘要的他人文章，版權屬原作者。

詳見 [LICENSE](LICENSE)。作者：石頭哥（GitHub：[whocare-lab](https://github.com/whocare-lab)；Vocus：[@iiStone](https://vocus.cc/user/@iiStone)）。

---

## 致謝 Acknowledgements

這個 repo 能存在，要誠心感謝兩位願意公開分享的創作者 🙏

- **[@EianLu](https://x.com/eianlu/status/2128447410905178221)** — 〈人人都是好编剧：如何把一个灵光乍现的点子，变成一个好故事？〉。
  他把「先給三個方向、再用故事六要素搭骨架、再讓毒舌劇本醫生挑刺」講得清楚又好上手，讓《培養皿的天邊》的故事從一個畫面長成完整的故事。
  文中他也感謝 Lemomo（[@lemomo_ai](https://x.com/lemomo_ai)）的啟發。本 repo 只用自己的話摘要，完整論述與可直接複製的 prompt，請一定去讀原文。
- **[@kodama_aiojisan](https://x.com/kodama_aiojisan/status/2128971648003129789)** — 他的 AI 影片製作文章（日文）。
  「圖生影片 10 秒一段、最後一格接下一段」的接龍方法，讓我們把 10 秒的限制變成 60 秒的短片；「開始畫面決定畫風」「一次只改一個條件」這些原則，也貫穿了我們的整份製作紀錄。

兩位的分享讓這份流程成真。如果這個 repo 對你有幫助，請也去支持他們的原文。謝謝！
