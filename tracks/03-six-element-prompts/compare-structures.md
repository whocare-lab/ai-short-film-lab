# 結構比較：六要素 vs. JSON 欄位 vs. 《培養皿的天邊》的分段 prompt

三種寫法看起來不同，其實都在回答同一組問題：**誰、在哪、做什麼、什麼風格、怎麼拍、聽到什麼。**
差別只是「寫成一段英文」還是「拆成欄位」。

## 一、JSON 欄位 → 六要素對照表

| 六要素 | 在 JSON 案例裡通常對應的欄位 | 長頸鹿案例的內容（節錄） |
|---|---|---|
| **SUBJECT** 主體 | `elements`（主體清單）、`description` 裡介紹角色的句子 | tearful giraffe …、young girl in yellow coat … |
| **CONTEXT** 場景 | `environment`、`lighting`（時間／光線） | enchanted grassy meadow …；soft, glowing afternoon … |
| **ACTION** 動作 | `motion`、`description`（事件順序）、`ending`（最後的畫面） | slow walk-in for the hug, subtle neck movement … |
| **STYLE** 風格 | `style`、`keywords`、`camera_details.color_grade`（CPU 案例） | storybook, emotional, magical realism |
| **CAMERA** 鏡頭 | `camera`、`camera_details`（CPU 案例有鏡頭類型、焦段、光圈等欄位） | starts at eye-level close to the giraffe's face … pulls back and rises |
| **AUDIO** 聲音 | `ending_sequence.audio_cue`（CPU 案例才有） | 長頸鹿案例沒有聲音欄位 |
| **KEYFRAMES**（選配） | `description` 裡的「轉場／變形」句子、`ending` | 啤酒案例：瓶子在三種口味間瞬間變形；最後 zoom 到主角瓶 |

額外欄位（六要素裡沒有的）：

- `aspect_ratio`（CPU 案例：`16:9`）→ 屬於「輸出規格」，不是描述畫面。
- `text` / `ending_sequence.text`（畫面上出現的字）→ 啤酒案例的 "Live SUNMAI"、CPU 案例的 "Unlocking the Power of Circuits"。
- `prompts.photo_prompt`（CPU 案例）→ 同一個畫面的**靜態圖**版本，可拿去當起始畫面；這跟 [track 01 的起始畫面](../01-story-method-petri/02-start-frame-and-consistency.md) 是同一個思路。

## 二、三種寫法並排

| | 六要素散文 | JSON 結構化 | 《培養皿》分段 prompt（track 01） |
|---|---|---|---|
| 形式 | 一段英文 | 一份 JSON | 一段英文 + 一張起始圖 |
| 強項 | 簡單、直接貼進工具 | 欄位固定、容易批量改、不會漏項 | 跟著上一段接下去，角色/場景連貫 |
| 弱點 | 容易漏掉某個要素 | 工具不一定吃 JSON，常常還是整份當文字貼 | 要先有故事與鏡頭清單 |
| 適合 | 單一鏡頭、快速試 | 要做一系列相似的片（廣告、教學） | 要超過 10 秒、有角色有劇情的短片 |

> 「工具是否原生接受 JSON」本 repo 沒有驗證；最保險的作法是把 JSON 當作**自己的檢查表**，最後轉成一段散文貼進去。

## 三、同一個內容，兩種寫法（示範）

下面是我（本 repo）用長頸鹿案例改寫的「六要素散文版」，**不是原作者的版本**，只是示範欄位怎麼折回一段話：

```text
[SUBJECT] A tall, sad giraffe with big expressive eyes and a long neck, gentle tears on its face, and a kind young girl in a yellow coat with short hair and a striped shirt.
[CONTEXT] An enchanted grassy meadow with whimsical candy-colored trees with colorful swirls, warm soft afternoon light with dappled sunbeams, flower petals drifting in a gentle breeze.
[ACTION] The girl notices the giraffe, walks softly toward it and wraps her arms around its leg; the giraffe bends its long neck and nestles close, its tears fading.
[STYLE] Storybook, emotional, magical realism, warm pastel colors.
[CAMERA] Start at eye level close to the giraffe's face, follow the girl as she walks forward, hold the embrace, then pull back and rise gently to a wide overhead view of the whole meadow.
[AUDIO] (not specified in the original)
```

## 四、三條共通守則

1. **六件事都交代了嗎？** 最常漏的是 CAMERA（只寫了畫面沒寫怎麼動）和 ACTION（只寫狀態沒寫瞬間）。
2. **一次只改一個要素。** 不滿意時，只動一個要素重新生成，才知道是哪個改動有效。
3. **每個鏡頭一個動作。** 這三個案例裡，動作多的（啤酒的連續變形與轉場）靠的是「一條連續運鏡串起來」；你自己試的時候，先從單一動作開始。
   接龍時也一樣：先用 6 秒、單一動作做測試（見 [track 02](../02-chain-technique-eagle/README.md)）。
