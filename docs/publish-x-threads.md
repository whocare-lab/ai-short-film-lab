# 發佈到 X 與 Threads：規格、轉檔、文案

> 共用文件。**規格會變**，發之前請再看一次官方頁面。以下查證日期：**2026-12-07**。

## 官方規格一覽

### Threads（Meta 開發者文件）✅ 已直接讀過官方頁面

來源：[Threads API overview → Limitations and specifications](https://developers.facebook.com/docs/threads/overview)

| 項目 | 規格 |
|---|---|
| 容器 | MP4 或 MOV；moov atom 在檔案開頭（faststart）、不要有 edit list |
| 影像編碼 | H.264 或 HEVC；progressive、closed GOP、4:2:0 |
| 音訊 | AAC，最高 48 kHz，單聲道或立體聲；音訊碼率 128 kbps |
| 幀率 | 23–60 FPS |
| 寬度 | 最大 1920 像素 |
| 長寬比 | 0.01:1 – 10:1；**官方建議 9:16**（避免被裁切或出現空白） |
| 影片碼率 | VBR，最高 100 Mbps |
| 長度 | 最長 300 秒（5 分鐘） |
| 檔案大小 | 最大 1 GB |
| 文字貼文長度 | 500 字元 |

⚠️ 這是 **Threads API 的影片規格**（排程/第三方工具用的）。App 內直接上傳的限制，Meta 沒有在同一頁寫；通常相同，但請以 App 為準。
另有第三方整理（Buffer）寫到 Threads 目前不支援 GIF（未查證官方）——所以發影片請用 MP4，別用 GIF。

### X（官方 Help Center）⚠️ 官方頁面我這邊打不開，數字來自「逐字引用官方頁面」的第三方整理

我直接連 X 的說明頁（[How to share and watch videos on X](https://help.x.com/en/using-x/x-videos)）會被擋（403），所以下列數字是引用自兩個**逐字引用 X Help Center** 的第三方整理，檢查日為 2026-11-17：
[Clapr：X Media Studio vs Web Upload Specs](https://clapr.app/blog/x-media-studio-vs-web-upload-specs)、[ClipLint：X video size limits](https://cliplint.com/x-video-size)。**請發佈前自己點開官方頁確認。**

| 項目 | 規格（網頁版上傳） |
|---|---|
| 長度／大小（非 Premium） | 最長 140 秒、最大 512 MB |
| 長度／大小（Premium） | 1080p 可到 4 小時以內、最大 16 GB |
| 解析度 | 最小 32×32；最大 1920×1200（直式 1200×1900） |
| 長寬比 | 1:2.39 – 2.39:1（含） |
| 幀率 | 最大 40 fps |
| 碼率 | 最大 25 Mbps |
| （X API 的媒體最佳實務） | 長寬比 1:3–3:1；幀率 ≤ 60；建議尺寸 1280×720、720×1280、720×720 |

**對我們的影響：**

- 60 秒影片遠低於 X 的 140 秒（免費帳號）與 Threads 的 5 分鐘上限。
- 我們的 24 fps 低於 X 的 40 fps 上限、也高於 Threads 的 23 fps 下限 ✅。
- **直式 1080×1920 的高度 1920 超過 X 網頁版直式上限 1900**。所以發 X 的直式版本建議用 **720×1280**；發 Threads 用 1080×1920 沒問題。
- 兩邊都建議 H.264 + AAC、MP4、faststart、yuv420p——`scripts/` 的輸出預設就是。

## 轉檔：橫式 → 直式／方形

原片是 16:9（1280×720）。橫式本身兩個平台都能發；但手機動態裡**直式更吃螢幕**。

```bash
# Threads：直式 1080×1920（不裁切：上下用放大模糊版當背景）
./scripts/reframe_for_social.sh film_music.mp4 9x16-blur film_threads.mp4

# X：直式 720×1280
W=720 H=1280 ./scripts/reframe_for_social.sh film_music.mp4 9x16-blur film_x_vertical.mp4

# 方形 1080×1080（兩邊都可）
./scripts/reframe_for_social.sh film_music.mp4 1x1-blur film_square.mp4

# 保持橫式（最簡單）
./scripts/reframe_for_social.sh film_music.mp4 16x9 film_landscape.mp4
```

| 模式 | 說明 | 什麼時候用 |
|---|---|---|
| `9x16-blur` | 原片置中，上下用模糊放大版填滿，畫面完整不裁切 | 預設推薦 |
| `9x16-crop` | 置中裁切成直式 | 主體都在畫面中央時（會切掉兩側） |
| `1x1-blur` / `1x1` | 方形（模糊底／裁切） | 想要比橫式大、又不想裁太多 |
| `16x9` | 橫式、縮放到 1280×720 | 最安全 |

注意：720p 原片拉成 1080×1920 是**放大**，細節不會變多；畫質要求高就發橫式或方形。

## 文案與標籤建議（經驗談，不是平台規則）

**第一行就說這是什麼：** 例如「60 秒微縮世界科幻短片《培養皿的天邊》：一個關於『被看見』的故事」。

**講製作過程，比單純秀成品更吸引同好：**
- 一句話故事：「小女孩乘著蒲公英種子飛向天邊，卻撞上一面玻璃牆。」
- 一句話方法：「故事用 @EianLu 的六要素方法打磨，影片用 10 秒圖生影片接龍做出來。」（記得標示出處）
- 誠實標示「AI 生成」；也提一個已知缺點，反而更可信。

**結構（X、Threads 通用）：**
1. 影片（原生上傳，不要貼連結）。
2. 文字 3–5 行：鉤子 → 一句話故事 → 怎麼做的 → 連結到這個 repo。
3. 標籤 2–3 個就夠，例如 `#AI短片` `#AIvideo` `#微縮世界`。Threads 的標籤機制以 App 內顯示為準。
4. 第一則留言放完整教學連結與工具來源。

**發佈前檢查表：**
- [ ] 檔案是 MP4、H.264、yuv420p、faststart
- [ ] 檔案大小遠低於上限（X 免費 512 MB／Threads 1 GB；通常你的檔案不到 50 MB）
- [ ] 前 2 秒就有吸睛畫面（動態裡會自動靜音播放，別依賴聲音）
- [ ] 沒有用到有版權疑慮的音樂（見 [配樂文件](music.md)）
- [ ] 文案裡標示 AI 生成與使用的方法出處

> 「動態裡預設靜音播放」是一般使用經驗，我沒有找到官方文件逐字寫明，所以只當建議。
