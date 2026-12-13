# Music DNA Skills for Codex

繁體中文 · [English](locales/en/README.md) · [日本語](locales/ja/README.md) · [Français](locales/fr/README.md) · [Deutsch](locales/de/README.md) · [Español](locales/es/README.md)

三個繁體中文 Codex 技能，涵蓋單曲分析、詞格設計、華語填詞、多曲融合與短影音製作。分析會標出資料來源及可信程度，生成用提示詞以英文提供。

| 技能 | 適用情境 |
| --- | --- |
| [Song Analysis & Music DNA](skills/song-analysis-music-dna/SKILL.md) | 拆解指定版本的單首歌曲，整理曲風、情緒、節奏、和聲、人聲與編曲，並產出精簡及完整的原創音樂提示詞。 |
| [Music DNA Studio V4.2](skills/music-dna-studio/SKILL.md) | 從參考曲提取詞格、依指定韻位填詞、檢查重複段落與交稿內容。支援 2–5 首歌的元素融合和生成後修訂。 |
| [Music Short Video](skills/music-short-video/SKILL.md) | 選取歌曲副歌，使用霞鶩文楷 TC 製作獨立 Shorts、Reels、IG 封面與宣傳文案。 |

## Music DNA Studio V4.2 ｜ 先定詞格，再填詞

例如要寫一首關於末班車的歌，可以直接對 Codex 說

```text
用 $music-dna-studio 先分析〈知足〉的副歌，說明句數、每句字數與回韻位置，等我選好詞格再寫。
```

```text
用 $music-dna-studio 寫一首末班車主題的華語歌。兩段主歌各四句，每句五字，
只要求第二、四句押韻，第一段用 ang，第二段換 ai。副歌另定一格。
間奏用鋼琴、木吉他和大提琴輪奏。交付前執行完整驗收，附上結果和 Suno 提示詞。
```

| 用途 | 模式 | 交付內容 |
|---|---|---|
| 先理解參考歌 | analysis | 版本、資料來源、音樂特徵、詞格觀察與限制 |
| 只寫詞或改詞 | lyrics | 段落順序、字數、指定韻位、修訂與校驗結果 |
| 純音樂或生成提示 | prompt | 風格依據、創作方向、間奏、完整與精簡提示詞 |
| 完整華語創作 | full | 從資料、分析、詞格到編曲交稿的八個階段 |

### 詞格怎麼用

[華語詞格庫](skills/music-dna-studio/references/mandarin.jsonl) 收錄五月天〈倔強〉〈知足〉、林俊傑〈江南〉〈她說〉、周杰倫〈晴天〉〈青花瓷〉及豪享音樂 [〈我們停損吧〉](https://www.youtube.com/watch?v=OqVdomheXpk)，共 7 首、30 組文字段落。各筆附原始頁面、分句方法、句尾韻母與新作建議。歌詞文字可用來研究句式，實際旋律、重拍和延音須依可分析的音檔確認。

以第 5 筆為例，四句分別為 12、12、12、8 字。建議格 `AAXA` 指第 1、2、4 句同韻，第 3 句自由。同類段落沿用同一組字數與韻位，第二段可以更換整組韻部。[詞格指南](skills/music-dna-studio/references/meter.md)

### 依句法與情節選格

V4.2 為 30 筆詞格加上句法、建議押韻密度和每句的寫作功能。第 17–30 筆對應豪享音樂的 YouTube 版，依[公開轉錄](https://blog.longwin.com.tw/2026/11/video-taiwan-stock-crash-joke-song-2026/)分句，尾聲後的口白另計。六組副歌各有兩句五字、六句七字。可以保留句型，把密韻改為只押偶句。

```text
用 $music-dna-studio 套用第 20 筆副歌詞格，改寫成搬家的故事。第 3 句寫承諾，第 4 句用動作推翻承諾。只押偶句，附字數和尾韻檢查。
```

在技能目錄用 `python3 scripts/meter.py --query 我們停損吧 --syntax 復沓 --role 反轉 --density 密韻` 查詢，或用 `--id 20` 查看逐句設計。套用時將 `template_id` 寫在對應的 forms 項目。驗收會核對原格字數，改韻位需補 `rhyme_reason`，自訂的 `roles` 須逐句對齊。文字效果由創作者覆核。

### 如何確認有執行驗收

完整交稿時查看模式、版本摘要碼、已讀詞格、句數、指定韻位、累計退回次數和待確認項目。缺少必要資料或格式不合時，程式指出首個需要修正的階段。連續三版未通過時會提示檢視規格。相同輸入連續重跑只記一次。

使用 Python 3.9 以上標準函式庫即可測試。在專案根目錄執行以下指令，請將範例複製到獨立工作目錄再編輯，每首歌使用不同檔名。

```bash
cd skills/music-dna-studio
python3 scripts/meter.py --query 知足
mkdir -p "$HOME/MusicDNA"
cp -n templates/job.json "$HOME/MusicDNA/demo.json"
python3 -B scripts/workflow.py "$HOME/MusicDNA/demo.json"
```

[示範任務](skills/music-dna-studio/templates/job.json) 的兩段主歌共 8 句、4 處指定韻位。試著在第一句多加一字再跑一次，應看到第 7 階段退回。還原後可重新驗收。紀錄保存在任務檔旁的 `.sqlite3`，退出碼 0 表示通過，1 表示退回或輸入錯誤，3 表示連續三版以上未通過。[執行規格](skills/music-dna-studio/workflows/checks.md)

程式核對必要欄位、段落、逐句字數與填報韻母的歸組。多音字、實際讀音、資料可信度及可唱性由創作者另行核對。模型須實際呼叫程式才會產生紀錄。環境無法執行時，技能會要求標示人工核對及未驗項目。

## 作品範例｜那場只有十年的旅行

**A Journey of Only Ten Years · 原創奇幻民謠**

長生的森林妖精與人類旅伴走過山川與四季。多年後，她重返兩人曾刻字的木橋，才明白同行的十年對彼此有多不一樣。

![《那場只有十年的旅行》封面，黑膠唱盤上的森林妖精、旅伴與石橋](examples/ten-year-journey/cover.jpg)

[觀看 38 秒有聲 MV 預覽（MP4）](examples/ten-year-journey/mv-preview.mp4)

**只用一首歌也能開始。** 用 `$song-analysis-music-dna` 分析這段 MV，觀察前奏到首句人聲的情緒與編曲變化，並標出聽得見的線索。分析後，技能可把這些音樂特徵整理成英文提示詞，再交給你選用的音樂生成工具創作新歌。

想融合不同歌曲的元素時，可以帶入 2–5 首參考曲給 `$music-dna-studio`，分別指定民謠敘事、樂器音色或空間感的來源，整理成原創藍圖和英文提示詞。

作品為原創奇幻題材，非任何動畫、漫畫或遊戲的官方作品。封面與 MV 片段供作品展示，技能文件的 MIT 授權不包含這些素材。

## 安裝

在 Codex 對話輸入：

```text
使用 $skill-installer 從 Ricardo-svg001/music-dna-skills 安裝以下三個技能：
skills/song-analysis-music-dna
skills/music-dna-studio
skills/music-short-video
```

也可以把 `skills/` 下的三個技能資料夾各自複製到 `~/.codex/skills/`。如有設定 `CODEX_HOME`，請使用其下的 `skills/`。更新舊版時請保留完整技能目錄，包括 `scripts/`、`references/`、`templates/` 和 `workflows/`。

V4.2 適用於繁體中文主目錄。上方連結可選擇其他語言的既有音樂分析及融合技能版本；Music Short Video 目前提供繁體中文版。每個安裝位置只需安裝一種語言，因為各語言共用相同的技能名稱。生成用提示詞仍以英文提供。

## 使用範例

```text
使用 $song-analysis-music-dna 分析我附上的曲目，標示 BPM、調性與編曲判斷的證據，並給我精簡及完整英文提示詞。
```

```text
使用 $music-dna-studio 融合兩首參考歌。第一首占 60%，取木吉他的節奏感。第二首占 40%，取副歌的群唱和聲。請提供元素來源表、創作藍圖和英文提示詞。
```

```text
使用 $music-short-video 從我的歌曲選出副歌，製作 YouTube Shorts、Instagram Reels 與 IG 封面。
```

音檔量測取決於當前環境的音檔存取和分析工具。技能也可以依使用者提供的資料整理創作方向及提示詞。

## 授權

依 [MIT License](LICENSE) 開源，適用於本儲存庫內的技能文件。
