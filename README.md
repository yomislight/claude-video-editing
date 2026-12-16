# Yomi 影片剪輯流程

用 Codex 或 Claude Code 整理口播、錄屏和字幕，在 HyperFrames 編排時間線。這次新增 Blender 3D 動畫實作，讓你可以從現成的鏡頭開始剪。

## 本期更新 · GPT-6.3 Astra × Codex × Blender × HyperFrames

**[下載完整資料包（ZIP）](https://github.com/yomislight/claude-video-editing/releases/download/astra-hyperframes-v1/Yomi-Codex-Blender.zip)**　·　[操作步驟與可直接用的提示詞](episodes/astra/README.md)

解壓後用 Codex 打開整個資料夾。第一次練習可以直接貼這句話。

> 請先讀 skills/yomi-hyperframes/SKILL.md，在 HyperFrames 目錄啟動本機預覽。把時間線拉到第 8 秒，帶我調整鏡頭在 Codex 卡片前停留的位置。再看第 45 秒的進站鏡頭，只換這十秒，讓後面的開門時間保持不變。

- [口播剪輯 Skill](skills/yomi-hyperframes/SKILL.md)　先對稿、保留操作結果，再接圖文和音效。104 秒的練習時間線可以直接打開編輯。
- [Blender 動畫 Skill](skills/yomi-blender/SKILL.md)　六個工程含貼圖。第 40 秒可看到攝影機從車頭繞到側面再升高。試著讓列車晚兩秒停穩，行人的動作保持原來的時間。
- [延後列車腳本](episodes/astra/Blender/delay_train.py)　從 train-A 建立練習副本，再用 train-B 對照。資料包還附有不必重新渲染的鏡頭和獨立聲軌。

請用上面的完整資料包跟做。GitHub 綠色 Code 按鈕下載的原始碼不含大型素材。軟體、AI 訂閱及硬體需求依你使用的環境而定。

## 原有 Claude Code 教程

![Claude Code](https://img.shields.io/badge/Claude_Code-workflow-5EEAD4) ![HyperFrames](https://img.shields.io/badge/HyperFrames-composition-6366F1) ![FFmpeg](https://img.shields.io/badge/FFmpeg-render-007808) ![License: MIT](https://img.shields.io/badge/License-MIT-blue)

原有教學記錄了這兩支影片的製作過程：

- **Claude 剪輯教程**：7 分鐘的教學影片。12:53 的原始口播粗剪成 7:02，共 182 刀，再加上字幕、動畫、截圖、配樂與音效。
- **幣安 63 億被盜拆解**：16:40 的新聞事件長片，有精彩預告、片頭、新聞錄屏、X 推文證據和攻擊鏈圖，並寫好詳情頁、章節和封面。

## 內容

```text
.
├── episodes/astra/            本期教學、HyperFrames 時間線和列車調整腳本
├── skills/yomi-hyperframes/   口播、錄屏和動畫剪輯
├── skills/yomi-blender/       3D 鏡頭製作和替換
├── skills/video-edit-rules/   可直接交給 Claude 的剪輯規範（Skill）
│   ├── SKILL.md               規範與完整流程（版本 A 新聞片、版本 B 教程片）
│   ├── assets/style.css       視覺樣式
│   └── scripts/               粗剪、逐字檢查、匯出、人臉定位、網頁與 K 線截圖、繁體化腳本
├── skills/news-event-longform/  新聞事件長片流程（Skill）
│   ├── SKILL.md               預告結構、真實素材、渲染、詳情頁、章節、封面
│   ├── scripts/               新聞錄屏、推文截圖、串流渲染、章節檢查、封面抽圖
│   └── templates/             詳情頁模板、封面提示詞模板（中文）
├── episodes/binance-hack/     幣安被盜那一集：B-roll 與成片建置腳本、腳本、剪輯單、詳情頁
├── episode/                   Claude 剪輯教程那一集的成片工程來源
│   ├── build_full.py          產生 HyperFrames 時間線
│   ├── final.css              成片樣式
│   ├── caps.json              校正後的字幕
│   ├── edl.txt                粗剪剪輯單
│   └── targets.json           截圖網址清單
└── docs/                      腳本、拍攝清單、B-roll 清單、剪輯單
```

## Claude Code 快速開始

1. 安裝 [Claude Code](https://claude.com/product/claude-code)、[FFmpeg](https://ffmpeg.org/)、[whisper.cpp](https://github.com/ggml-org/whisper.cpp) 與 [HyperFrames](https://github.com/heygen-com/hyperframes)。
2. 把 `skills/video-edit-rules`（和要做新聞事件長片時的 `skills/news-event-longform`）複製到 `~/.claude/skills/`。
3. 把素材和腳本放進同一個資料夾，對 Claude 說：

   ```text
   照著剪輯規範，幫我把這條素材粗剪出來。
   ```

4. 帶著時間碼給意見，最後說「把你剛剛學到的記進剪輯規範」。

自己的頻道名、本機路徑、推廣連結放在 `skills/video-edit-rules/LOCAL.md`（已寫進 `.gitignore`），Claude 開剪前會先讀它，不會跟著規範一起上傳。

## 工作流程

```mermaid
flowchart LR
  A[腳本] --> B[拍攝]
  B --> C[轉寫]
  C --> D[粗剪]
  D --> E[B-roll 清單]
  E --> F[風格樣片]
  F --> G[全片動畫]
  G --> H[渲染與質檢]
  H --> I[不公開上傳]
```

每一步都由人確認後才往下走。詳細規則見 [SKILL.md](skills/video-edit-rules/SKILL.md)。

## 七個角色

| 角色 | 工具 | 費用 |
|---|---|---|
| 剪輯師 | [Claude Code](https://claude.com/product/claude-code) | Claude Pro（價格依地區，見[官網](https://claude.com/pricing)） |
| 聽寫員 | [Whisper](https://github.com/openai/whisper) | 免費 |
| 動畫師 | [HyperFrames](https://github.com/heygen-com/hyperframes) | 免費 |
| 資料員 | 瀏覽器（真實網頁截圖） | 免費 |
| 錄屏 | [Openscreen](https://github.com/siddharthvaddem/openscreen)（倉庫已於 2026-10-17 封存，不再更新） | 免費 |
| 音效師 | YouTube 音樂庫、[Mixkit](https://mixkit.co/free-sound-effects/) | 免費 |
| 質檢員 | [FFmpeg](https://ffmpeg.org/) | 免費 |

## 重建這一集

`episode/build_full.py` 需要原始素材才能執行。素材不在此倉庫，請換成你自己的影片、字幕、Logo 與字型。它是可參考的範例，不是開箱即用的工具。

`skills/video-edit-rules/scripts/` 依賴本機環境，部分腳本的參數尚未在其他專案上實測，首次使用可能需要小幅調整。

## 新聞事件長片

```mermaid
flowchart LR
  A[定剪] --> B[B-roll 提示表]
  B --> C[新聞錄屏與推文證據]
  C --> D[預告＋片頭＋正文]
  D --> E[串流渲染]
  E --> F[詳情頁與章節]
  F --> G[封面]
```

詳見 [news-event-longform/SKILL.md](skills/news-event-longform/SKILL.md)。新聞片段僅作評論引用，上傳時可能觸發 Content ID。

## 未收錄的內容

下列內容未納入 Git 原始碼。本期自製動畫及練習素材另見完整資料包：

- 原始影片、錄屏、新聞片段與成片
- 字型（汉仪节奏黑等商業字型請自行取得授權）
- 音樂、音效、Logo 與網頁截圖

## 致謝

流程架構受 Christian Peverelli 的影片 [I Fully Automated My Video Editing Using Claude Code](https://youtu.be/HzXD4GVqXwM) 啟發。

## 授權

本倉庫的程式碼與文件採用 [MIT License](LICENSE)。第三方工具與品牌名稱歸各自所有者。
