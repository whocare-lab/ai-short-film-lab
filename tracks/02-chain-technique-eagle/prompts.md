# 淡水老鷹：六段 prompt（整理版）

> ⚠️ **還原的整理版，不是逐字原稿**：原始 prompt 沒有完整留存；依製作紀錄與成片畫面整理。
> 唯一確定的逐字片段：每段都以 `Epic, cinematic, photorealistic.` 開頭；第 2 段重生成時加入了 "eagle slips out the bottom edge in the first 2 seconds, absolutely no birds after"。
> 工具中立；風格尾巴與模板見最後。

**起始圖（圖片生成，16:9）：**
```text
Epic, cinematic, photorealistic. A giant golden-brown eagle seen from above and behind, wings spread wide, soaring over the Tamsui River mouth in Taiwan at golden-hour sunset. Below: the white single-pylon cable-stayed Danjiang Bridge, ocean waves rolling toward the shore, the old town and fishing boats along the riverbank, Guanyin Mountain on the right. Warm orange sky, vast scale, sweeping aerial view.
```

**共同風格尾巴：**
```text
Aerial cinematic photography, warm sunset light, golden hour, natural colors, smooth stabilized camera, no text.
```

## 第 1 段　老鷹飛越淡江大橋
```text
Epic, cinematic, photorealistic. The giant eagle glides forward over Danjiang Bridge, wings slowly flapping, waves and sunset glow below; the camera follows from above and slightly behind, moving along the bridge. [tail]
```

## 第 2 段　空鏡：漁人碼頭與情人橋（無老鷹）
起始圖：`last1`
```text
Epic, cinematic, photorealistic. The camera dives past the eagle, which slips out of the bottom edge of the frame in the first 2 seconds; absolutely no birds after that. A pure aerial view of Fisherman's Wharf and Lover's Bridge with fishing boats on golden water, Danjiang Bridge in the background; slowly pan toward the riverbank and the hill. [tail]
```
> 第 1 版寫的是「老鷹飄出畫面，只留淡淡影子」→ 失敗，小老鷹一直留著。見 [lessons](02-lessons.md)。

## 第 3 段　空鏡：紅毛城與觀音山（無老鷹）
起始圖：`last2`
```text
Epic, cinematic, photorealistic. A smooth aerial glide upstream along the river past the red-brick Fort San Domingo with the Guanyin Mountain beyond, trees and walking paths below, pink-gold dusk sky; no birds; the camera slowly descends toward the old street rooftops at the end. [tail]
```

## 第 4 段　空鏡：老街、河岸、渡船碼頭（無老鷹）
起始圖：`last3`
```text
Epic, cinematic, photorealistic. Flying low over the tile rooftops of Tamsui Old Street, then forward along the riverside promenade where people walk, to the ferry pier strung with red lanterns; the river glows pink and purple at dusk; Danjiang Bridge and Guanyin Mountain in the distance; no birds. [tail]
```
> 已知問題：這一段結尾的橋出現兩座橋塔（真實的淡江大橋是單塔）。見 [lessons](02-lessons.md)。

## 第 5 段　老鷹往遠方飛去（第 3 版）
起始圖：`last4`
```text
Epic, cinematic, photorealistic. The giant eagle is already airborne over the open river, well above the ferry pier with clear sky between them the whole time. Seen only from behind, it flies away and grows smaller toward the setting sun and Guanyin Mountain. Natural brown and gold plumage. [tail]
```
> 前兩版的失敗：顏色過度飽和成橘色、像幽靈；老鷹停在渡船上／從渡船起飛。第 3 版加入 "already airborne"、"clear sky between them"、"seen only from behind"。

## 第 6 段　向上拉遠，藍調時刻
起始圖：`last5`（第 5 段重做後，這一段**一併重做**）
```text
Epic, cinematic, photorealistic. The camera rises and pulls back over the estuary; the eagle stays a small silhouette seen from behind, climbing away; the afterglow fades into blue hour, town lights come on, the river mouth and the ocean spread out; a calm wide ending. [tail]
```

---

## 通用模板（空景／風景接龍）
```text
Epic, cinematic, photorealistic. [CAMERA MOVE from where to where]. [SUBJECT/PLACE with 2–3 concrete landmarks]. [LIGHT: time of day, color]. [NEGATIVE as a positive instruction: "no birds after the first 2 seconds"]. [tail]
```
