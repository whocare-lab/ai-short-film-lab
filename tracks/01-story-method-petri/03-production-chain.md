# 03 製作：10 秒接龍，把故事一段一段拍出來

> 故事（01）、起始畫面（02）都就緒後，這一章把分鏡表變成影片。這是整個流程的製作階段：故事 → 分鏡 → 每段六要素 prompt → **10 秒接龍** → 串接 → 配樂 → 發佈。
> 接龍的完整技巧說明與另一個案例（淡水老鷹）在 [track 02](../02-chain-technique-eagle/README.md)。

## 為什麼要接龍

圖生影片單段大約只有 10 秒。要做 60 秒，就把故事切成 6 段，每一段都**拿上一段的最後一格當起始圖**，畫面就能連續下去。

## 《培養皿》的實際流程

1. 起始圖 → 第 1 段（10 秒、720p）。
2. `chain_lastframe.sh seg1.mp4` 抽出 `last1.jpg`。
3. `last1.jpg`＋第 2 段 prompt → 第 2 段。
4. 同樣往下。**但**第 3–5 段結尾用「關鍵幀」指定（見 [02](02-start-frame-and-consistency.md)），因為那幾個畫面很難自然接出來。
5. 每段生成完就**看一遍**：臉、場景、動作是否符合；壞掉就只改一個條件重生成。
6. 六段完成 → [`concat.sh`](../../scripts/concat.sh)（第 2 段起丟掉重複的第一格）→ [配樂](../../docs/music.md) → [發佈](../../docs/publish-x-threads.md)。

```bash
for i in 1 2 3 4 5 6; do ./scripts/chain_lastframe.sh seg$i.mp4; done   # 每段完成後即時做
./scripts/concat.sh petri_silent.mp4 seg1.mp4 seg2.mp4 seg3.mp4 seg4.mp4 seg5.mp4 seg6.mp4
```

## 每段 prompt 的結構（兩層合作）

- **第一層（故事）決定這一段要做什麼**：來自 [01 的分鏡表](01-story-design.md)。
- **第二層（鏡頭描述）決定怎麼寫**：用 [track 03 的六要素](../03-six-element-prompts/six-elements.md)——主體、場景、動作、風格、鏡頭、（聲音）。
- 加上一句**連續性指示**：「Continue seamlessly from the start image」，並重複最關鍵的角色特徵。

實際六段 prompt（整理版）見 [prompts/video-prompts.md](prompts/video-prompts.md)。

## 本片段落一覽

| 段 | 起始圖 | 結尾 | 採用版本 |
|---|---|---|---|
| 1 | `start` | 自然結尾 → `last1` | 第 1 版 |
| 2 | `last1`（＋角色參考圖） | 自然結尾 → `last2` | **第 2 版**（第 1 版頭髮跑掉） |
| 3 | `last2` | 指定 `kf3` | 第 1 版 |
| 4 | `last3`（≈`kf3`） | 指定 `kf4` | 第 1 版 |
| 5 | `last4`（≈`kf4`） | 指定 `kf5` | 第 1 版 |
| 6 | `last5`（≈`kf5`；`kf6` 只當參考） | 不指定 | **第 2 版**（第 1 版有硬切） |

失敗與修法：[04 經驗與缺點](04-lessons-petri.md)。
