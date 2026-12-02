# Music DNA Skills for Codex

繁體中文 · [English](locales/en/README.md) · [日本語](locales/ja/README.md) · [Français](locales/fr/README.md) · [Deutsch](locales/de/README.md) · [Español](locales/es/README.md)

三個繁體中文 Codex 技能，涵蓋單曲音樂分析、多首參考歌元素融合與短影音製作。分析會標出資料來源及可信程度，生成用提示詞以英文提供。

| 技能 | 適用情境 |
| --- | --- |
| [Song Analysis & Music DNA](skills/song-analysis-music-dna/SKILL.md) | 拆解指定版本的單首歌曲，整理曲風、情緒、節奏、和聲、人聲與編曲，並產出精簡及完整的原創音樂提示詞。 |
| [Music DNA Studio](skills/music-dna-studio/SKILL.md) | 融合 2–5 首參考歌的不同元素，整理權重、來源與創作藍圖，並依生成結果迭代。建議和單曲分析技能一起安裝。 |
| [Music Short Video](skills/music-short-video/SKILL.md) | 選取歌曲副歌，使用霞鶩文楷 TC 製作獨立 Shorts、Reels、IG 封面與宣傳文案。 |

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

也可以把 `skills/` 下的三個技能資料夾各自複製到 `~/.codex/skills/`。如有設定 `CODEX_HOME`，請使用其下的 `skills/`。每個技能的 `SKILL.md` 和 `agents/` 保持在同一個資料夾內。

上方連結可選擇其他語言的既有音樂分析及融合技能版本；Music Short Video 目前提供繁體中文版。每個安裝位置只需安裝一種語言，因為各語言共用相同的技能名稱。生成用提示詞仍以英文提供。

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
