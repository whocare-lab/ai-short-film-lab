# 圖片 prompt：起始圖、角色、關鍵幀（整理版）

> 請先讀 [prompts/README](README.md) 的說明：這是**還原的整理版，不是逐字原稿**。
> 生成時請附上你的角色參考圖（本 repo 不附作者的私人參考圖）。畫面比例 16:9。

共同風格尾巴（每張都加）：

```text
Stylized 3D animated feature-film look, soft cinematic lighting, shallow depth of field, rich but gentle color, 16:9.
```

## 起始圖 `00_start`

```text
A tiny girl with short, voluminous white wavy hair in a small updo, big green eyes, wearing a simple green dress, stands on top of a giant fluffy white dandelion seed head in a vast misty meadow of giant dandelions. Beside her floats a huge, perfectly clear dew drop like a lens, with the meadow refracted inside it. She looks into the dew drop with quiet curiosity. High in the pale sky, a very faint curved glint. Soft diffused morning light. [style tail]
```
（伏筆：露珠＝放大鏡、天空弧形反光＝玻璃牆、望向鏡片＝結尾呼應。）

## 研究員 `00b_researcher_reference`

```text
The same face as the girl but grown up: a woman with white voluminous hair, the same green eyes, freckles, wearing a white lab coat over a green sweater, leaning over a large glass petri dish on a lab bench, holding a pipette above a tiny meadow of white dandelion seed heads growing on moss inside the dish. Warm desk lamp, glowing green monitors blurred in the background. [style tail]
```

## 關鍵幀

**kf3 — 玻璃牆內側（seg3 結尾）**
```text
Inside the petri dish: the tiny girl in the green dress stands on moss, her palm pressed on a tall curved glass wall. Hundreds of tiny handprints, exactly her size, cover the glass. Her reflection is visible in the glass, and beyond the glass a blurred high-tech lab with green screens. She is clearly INSIDE the glass; only one girl in the frame. [style tail]
```
（第 1 版失敗原因：像在玻璃外、多出一個幽靈女孩 → 加上「clearly INSIDE」「only one girl」。）

**kf4 — 巨人的臉（seg4 結尾）**
```text
Over the rim of the petri dish, the huge face of the grown-up woman with white hair looms close, looking down. A glass pipette with a single droplet descends from the top of the frame. In the foreground, the tiny girl stands on moss with her back partly to us, raising one hand. [style tail]
```
（備註：這版的培養皿邊緣偏高，造成 seg4 的比例跳動；若重做，請在 prompt 裡寫明 "the dish rim is far taller than the girl".）

**kf5 — 玻璃外反向視角（seg5 結尾）**
```text
Seen from OUTSIDE the glass: a round dew-drop lens pressed against the glass magnifies the tiny girl's determined face and her raised palm. The glass around it is covered in hundreds of tiny handprints. [style tail]
```

**kf6 — 結尾（seg6 參考圖）**
```text
The grown-up woman in a lab coat holds a magnifying glass up to one eye, looking at the petri dish. The dish lid is off and leaning against its rim. A single dandelion seed floats up toward the desk lamp. The magnifier's position mirrors the dew drop in the opening shot. [style tail]
```

## 通用模板

```text
[SHOT SIZE] of [SUBJECT with 3 fixed identifying features], [CONTEXT: place, time, light], [ONE KEY PROP that will pay off later], [SPATIAL RELATIONSHIP stated explicitly: who is inside/outside, near/far], [STYLE tail].
```
