# 六段圖生影片 prompt（整理版，六要素格式）

> 請先讀 [prompts/README](README.md)：這是**還原的整理版，不是逐字原稿**。
> 每段 10 秒、720p。**起始圖**＝上一段最後一格（第 1 段用起始圖）。格式是 [六要素](../../03-six-element-prompts/six-elements.md)：SUBJECT / CONTEXT / ACTION / STYLE / CAMERA / AUDIO。
> 每段開頭都有同一句連續性指示，每段結尾都有同一句「風格尾巴」。

**連續性指示（每段開頭）：**
```text
Continue seamlessly from the start image. Keep the girl's identity exactly: short voluminous white wavy hair in a small updo, big green eyes, simple green dress.
```

**風格尾巴（每段結尾）：**
```text
Stylized 3D animated feature-film look, soft cinematic lighting, shallow depth of field, smooth natural motion, no cuts, no text.
```

---

## 第 1 段（0–10 秒）— 推進露珠、陣風、升空
起始圖：`00_start`　｜　故事任務：開場＋激勵事件（陣風，回不去）

```text
SUBJECT: The tiny white-haired girl in the green dress standing on a giant fluffy dandelion seed head, and a huge clear dew drop beside her acting like a lens.
CONTEXT: A vast misty meadow of giant dandelions, soft morning light, a faint curved glint high in the sky.
ACTION: She looks into the dew drop; a sudden gust shakes the seed head and scatters seeds; she grabs a parachute-like seed and lifts off into the sky.
STYLE: [style tail]
CAMERA: Slow push-in toward the dew drop until the refracted meadow fills the frame, then pull away as the gust hits; end on a wide low-angle shot of her hanging under the seed against the clouds.
AUDIO: (added in post — see docs/music.md)
```

## 第 2 段（10–20 秒）— 騎在種子上的 POV
起始圖：`last1`＋**角色參考圖**　｜　故事任務：因此飛向天邊

```text
SUBJECT: The girl seen from directly behind, hanging under a seed parachute; only her white updo and green dress collar are visible; thin parachute strands radiate above.
CONTEXT: Flying low over an endless meadow of white dandelion heads under a pale sky, a faint band of rainbow-tinted glass far ahead on the horizon.
ACTION: She glides forward over the meadow, the meadow rushing below, the shimmering band growing closer.
STYLE: [style tail]
CAMERA: True POV ride: the camera is mounted on the seed just behind her head, steady forward motion, gentle sway.
AUDIO: (post)
```
> 第 1 版這段女孩頭髮變成長波浪散髮；第 2 版的唯一改動是**加上角色參考圖**＋強調 "small updo"。見 [lessons](../04-lessons-petri.md)。

## 第 3 段（20–30 秒）— 撞上玻璃牆、滿牆手印
起始圖：`last2`　結尾：指定 `kf3`　｜　故事任務：但是天邊是玻璃牆

```text
SUBJECT: The girl on her seed, then on the ground; later a close-up of her palm on a glass wall covered with hundreds of tiny handprints exactly her size.
CONTEXT: Inside a giant glass petri dish; an invisible curved glass wall appears ahead with rainbow refraction; moss ground, white petals; beyond the glass a blurred lab with green screens.
ACTION: The seed bumps into the glass wall (rainbow flare) and she tumbles onto the moss; she gets up and presses her palm to the glass; handprints and her reflection become visible.
STYLE: [style tail]
CAMERA: Start as the same POV ride, impact, then a low swing-around her as she rises, ending on the kf3 composition (she is clearly INSIDE the glass; only one girl).
AUDIO: (post — the impact is at about 22.5 s)
```

## 第 4 段（30–40 秒）— 巨人的臉、焦點從倒影拉到實驗室
起始圖：`last3`（≈kf3）　結尾：指定 `kf4`　｜　故事任務：但是巨人是自己的臉

```text
SUBJECT: The girl's reflection in the glass, then the lab behind it; a researcher who is the grown-up version of the girl (same face, white hair, lab coat); a pipette with a droplet.
CONTEXT: The lab beyond the glass, warm lamp, green monitors; the petri dish rim in the foreground.
ACTION: Focus shifts from her reflection to the lab; the researcher walks up from the background and leans in until her huge face fills the frame; the pipette descends with a droplet; the girl raises her hand.
STYLE: [style tail]
CAMERA: Rack focus from the reflection to the background, then a slow push toward the looming face; end on the kf4 composition.
AUDIO: (post)
```

## 第 5 段（40–50 秒）— 露珠貼上玻璃，視角反轉到牆外
起始圖：`last4`（≈kf4）　結尾：指定 `kf5`　｜　故事任務：高潮（主角親自完成）

```text
SUBJECT: The girl and a dew drop she plucks from the seed fluff; then, from outside, the dew drop pressed on the glass magnifying her determined face and raised palm.
CONTEXT: At the glass wall, hundreds of handprints around her; the giant face and falling pipette droplet behind.
ACTION: She picks a dew drop from the seed fluff, carries it to the glass and presses it against the wall; the view moves to the outside of the glass, where the drop magnifies her face.
STYLE: [style tail]
CAMERA: Close tracking of her walk to the glass, then a move through the glass to the reverse (outside) view; end on the kf5 composition.
AUDIO: (post)
```

## 第 6 段（50–60 秒）— 連續拉遠、掀蓋、種子飄出
起始圖：`last5`（≈kf5），**`kf6` 只當參考圖，不指定結尾**　｜　故事任務：結尾（首尾呼應）

```text
SUBJECT: The dew-drop lens, the petri dish, and the grown-up researcher with a magnifying glass.
CONTEXT: The lab bench under a warm desk lamp, the dish with moss and dandelion seed heads, green monitors blurred behind.
ACTION: The researcher sets the pipette down and lifts the dish lid; one dandelion seed floats up toward the lamp; she raises a magnifying glass to her eye, mirroring the opening dew-drop shot.
STYLE: [style tail]
CAMERA: One continuous pull-back with no cuts: from the dew-drop lens to the whole dish to the researcher; the lens gently becomes the dish lid as the camera retreats.
AUDIO: (post)
```
> 第 1 版把 `kf6` 設為結尾畫面，結果在約 2.2 秒出現**硬切**；第 2 版的唯一改動是**不指定結尾，只把 kf6 當參考**，並強調 "one continuous pull-back with no cuts"。

---

## 通用模板（換成你自己的題材）

```text
Continue seamlessly from the start image. Keep [CHARACTER: 3 identifying features] exactly.
SUBJECT: [who/what]
CONTEXT: [where, when, light, weather]
ACTION: [ONE main action, moment by moment]
STYLE: [look + the same style tail every segment]
CAMERA: [ONE camera move; how it starts and how it ends]
AUDIO: [ambient or leave for post]
```
再加一個決定：這一段**結尾要自然結尾**，還是**用關鍵幀指定結尾畫面**？（連續運鏡 → 不指定；一定要得到某個畫面 → 指定。）
