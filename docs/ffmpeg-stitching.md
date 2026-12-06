# ffmpeg：抽最後一格、接起來、壓縮

> 共用文件。track 01、track 02 都會用到。需要 [ffmpeg](https://ffmpeg.org/download.html)（免費指令列工具）。
> 這裡的腳本都在 [`scripts/`](../scripts)，已用《培養皿的天邊》的 6 段實際跑過：串接結果 60.00 秒、1441 格、1280×720、H.264 / yuv420p。

## 1. 抽出一段影片的最後一格

```bash
./scripts/chain_lastframe.sh seg1.mp4          # -> last1.jpg
# 等同於：
ffmpeg -sseof -0.1 -i seg1.mp4 -update 1 -frames:v 1 -q:v 2 last1.jpg
```

- `-sseof -0.1`：從結尾前 0.1 秒開始讀。
- `-update 1`：持續覆蓋同一張圖，最後留下的就是最後一格。
- 抽出來的圖，**先用眼睛檢查**再拿去當下一段起始圖：臉有沒有變形、背景有沒有怪東西。
  壞掉的一格會一路傳染到後面所有段落（見 track 02 的「雙塔橋」案例）。

## 2. 把所有段落接成一支

```bash
./scripts/concat.sh film_silent.mp4 seg1.mp4 seg2.mp4 seg3.mp4 seg4.mp4 seg5.mp4 seg6.mp4
```

做了三件事：

1. **第 2 段起，各丟掉第一格。** 因為「第 N+1 段第一格 ≈ 第 N 段最後一格」，直接接會停頓一格（約 1/24 秒，肉眼會覺得卡）。
2. 重新編碼成 H.264、`yuv420p`（各平台都吃得下的像素格式）、`-movflags +faststart`（網頁邊下載邊播）。
3. `CRF=17`（預設）：數字越小畫質越好、檔案越大。想要小檔就 `CRF=23`。

要點：所有片段必須**同解析度、同幀率**（同一個工具生成的通常沒問題）。

## 3. 壓縮成 GitHub / 社群好上傳的大小

```bash
# 目標 ≤ 15 MB 的 60 秒 720p：限制平均碼率約 1.7 Mbps
ffmpeg -i film.mp4 -c:v libx264 -preset slow -crf 25 -maxrate 1700k -bufsize 3400k \
       -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart film_small.mp4
```

本 repo 的兩支範例成片就是這樣壓的（各約 12 MB）。

## 4. 做 README 用的小 GIF 預覽

```bash
ffmpeg -i film.mp4 -vf "setpts=PTS/6,fps=8,scale=400:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=bayer:bayer_scale=5" -an preview.gif
```

6 倍速、400 px 寬，60 秒影片可以壓到約 3 MB。GIF 只適合放在 README，**不要**拿去發社群（見 [發佈文件](publish-x-threads.md)）。

## 5. 常見問題

| 問題 | 解法 |
|---|---|
| 接起來有一格停頓 | 確認有丟掉第 2 段之後的第一格（`concat.sh` 預設會丟） |
| 接縫處顏色/亮度跳 | 通常是生成時的差異，不是 ffmpeg 的問題；回頭重生成那一段（只改一個要素） |
| 有些片段有聲音、有些沒有 | `concat.sh` 只處理影像（`-an`），聲音另外在 [配樂](music.md) 步驟加 |
| 檔案太大 | 調高 `CRF`、或加 `-maxrate` |
