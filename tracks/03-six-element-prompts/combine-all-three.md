# 三層合體：故事 → 鏡頭清單 → 每鏡六要素 → 接龍

這份走一遍「把三種方法接起來」。範例用《培養皿的天邊》（見 [track 01](../01-story-method-petri/README.md)）。

| 層 | 回答的問題 | 方法 |
|---|---|---|
| ① 故事層 | 要講什麼？每一鏡為什麼存在？ | 三方向 → 六要素 → 剧本医生 → 分鏡 |
| ② 鏡頭 prompt 層 | 每一鏡怎麼描述給 AI？ | SUBJECT / CONTEXT / ACTION / STYLE / CAMERA / AUDIO（本 track） |
| ③ 製作層 | 怎麼做得比一段 10 秒更長？ | 圖生影片＋最後一格接龍＋ffmpeg |

> 提醒：「故事六要素」（人物、激勵事件、進展纠葛、危機、高潮、結尾）和「鏡頭六要素」（SUBJECT…AUDIO）是**兩套不同的六要素**：
> 前者決定**故事結構**，後者決定**單一鏡頭的描述**。

## Step 1　用 EianLu 方法把故事想好（第一層）

照 [track 01 的故事設計](../01-story-method-petri/01-story-design.md) 走完四步，拿到一份定稿大綱。
《培養皿》的定稿大綱只有六行（人物、激勵事件、進展、危機、高潮、結尾），見 [STORY.md](../01-story-method-petri/STORY.md)。

## Step 2　切成鏡頭清單（段落）

把大綱按「每段約 10 秒」切成清單，**每段只放一個主要動作／一個情緒轉折**。

| 段 | 秒數 | 這段的任務（來自故事） | 關鍵運鏡想法 |
|---|---|---|---|
| 1 | 0–10 | 開場：女孩、露珠、被風帶走（激勵事件） | 推進露珠 |
| 2 | 10–20 | 乘種子飛向天邊 | 騎在種子上的 POV |
| 3 | 20–30 | 天邊是玻璃牆；牆上滿是手印 | 折射、倒影 |
| 4 | 30–40 | 看見玻璃外的巨人（是她自己的臉） | 焦點從倒影拉到實驗室 |
| 5 | 40–50 | 高潮：用露珠放大自己的臉 | 穿過玻璃的視角反轉 |
| 6 | 50–60 | 結尾：研究員掀蓋、種子飄出 | 連續拉遠 |

## Step 3　每一段用六要素寫成 prompt（第二層）

拿「第 3 段」示範（**整理版，非逐字原稿**；完整六段見 [track 01 的 video-prompts](../01-story-method-petri/prompts/video-prompts.md)）：

| 要素 | 內容 |
|---|---|
| SUBJECT | A tiny white-haired girl in a green dress (same character as the start image), seen from behind on a seed parachute |
| CONTEXT | Inside a giant glass petri dish, a dewy meadow with moss, tiny white seed heads, a faint curved glass wall ahead, soft daylight; a blurred lab visible beyond the glass |
| ACTION | The seed bumps into the invisible glass wall (rainbow refraction), she tumbles onto the moss, gets up and presses her palm on the glass; hundreds of tiny handprints appear on the wall |
| STYLE | Stylized 3D animated feature-film look, soft cinematic lighting, shallow depth of field |
| CAMERA | Start as a POV ride behind her head, then a low swing-around as she rises and touches the glass |
| AUDIO | （本片後製才配樂，所以這欄留空；若你的工具能同步生成聲音，可以寫環境音） |

再把六欄合成一段英文貼進工具，並**附上第 2 段的最後一格當起始圖**。

## Step 4　接龍（第三層）

1. 第 N 段生成完 → 用 [`chain_lastframe.sh`](../../scripts/chain_lastframe.sh) 抽最後一格。
2. 這一格就是第 N+1 段的起始圖，再貼第 N+1 段的六要素 prompt。
3. 檢查每一段接縫（第 10 / 20 / 30 / 40 / 50 秒）；壞掉就回頭只改一個要素重來。
4. 全部完成 → [`concat.sh`](../../scripts/concat.sh) → [配樂](../../docs/music.md) → [發佈](../../docs/publish-x-threads.md)。

接龍的細節與真實踩雷案例見 [track 02](../02-chain-technique-eagle/README.md)。

## 什麼時候只需要其中一層？

- 只想快速做**一個**漂亮鏡頭（廣告、產品）→ 只用第二層（本 track）。
- 想做**很長的風景／運鏡**，沒有劇情 → 第二層＋第三層（track 03 + track 02）。
- 想做**有角色有情緒弧線**的短片 → 三層全用（track 01 是完整示範）。
