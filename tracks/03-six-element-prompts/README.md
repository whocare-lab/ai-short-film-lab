# 🧩 支線 03：六要素文字生影片提示詞（SUBJECT / CONTEXT / ACTION / STYLE / CAMERA / AUDIO）

**你會學到什麼：** 怎麼把「一個鏡頭」寫成 AI 影片工具看得懂的英文提示詞，並看三個真實 JSON 案例怎麼把同樣的要素寫成結構化欄位。
**案例：** 啤酒廣告、CPU 電流之旅、哭泣長頸鹿童話（三個 JSON，見 [`cases/`](cases)）。
**難度：** ⭐ 入門（不需要接龍、不需要寫故事；只寫「一個鏡頭」）。
**出處：** 石頭哥收藏並使用的提示詞模板與案例（見文末「出處說明」）。

> 這條支線只處理第二層：**每個鏡頭怎麼描述**（單一鏡頭，不寫故事、不接龍）。
> 想看三層怎麼合在一起，讀 [`combine-all-three.md`](combine-all-three.md)。

## 內容

| 檔案 | 說明 |
|---|---|
| [`role-prompt.md`](role-prompt.md) | 先貼給 AI 的角色提示詞（zh-TW，原文） |
| [`six-elements.md`](six-elements.md) | 六要素＋關鍵幀，每個要素附原作範例 |
| [`cases/sunmai-beer.json`](cases/sunmai-beer.json) | 案例 1：啤酒廣告（約 1000 人點閱，依作者所述） |
| [`cases/cpu-electric-current.json`](cases/cpu-electric-current.json) | 案例 2：〈The Journey of Electric Current〉CPU 電流之旅（約 5000 人點閱，依作者所述） |
| [`cases/fairytale-crying-giraffe.json`](cases/fairytale-crying-giraffe.json) | 案例 3：哭泣的長頸鹿童話（約 5000 人點閱，依作者所述） |
| [`compare-structures.md`](compare-structures.md) | JSON 欄位怎麼對應到六要素；什麼時候用哪一種 |
| [`combine-all-three.md`](combine-all-three.md) | 三層合體：故事 → 鏡頭清單 → 每鏡六要素 → 接龍 |

## 30 秒上手

1. 貼 [角色提示詞](role-prompt.md) 給 AI。
2. 用中文描述一個鏡頭：「誰、在哪、做什麼、什麼風格、怎麼拍、聽到什麼」。
3. 拿英文提示詞去生成。不滿意，**只改一個要素**再試。

## 出處說明（誠實版）

- 提示詞模板與三個 JSON 案例是石頭哥提供的收藏；點閱數是他提供時所說的數字，本 repo **沒有**獨立查證，也不對任何平台或模型能力做額外宣稱。
- 提示詞文字提到的 "Veo 3.1"、"Gemini Ver 3.1"、"Grok bot" 是原作使用的名稱；各模型實際支援哪些參數，本 repo **沒有**驗證。
- 如果你知道這份六要素模板或某個 JSON 案例的原始作者，歡迎開 issue，我會補上署名。
