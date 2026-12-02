# Music DNA Skills for Codex

兩個繁體中文 Codex 技能，從單曲的音樂分析走到多首參考歌的元素融合。分析會標出資料來源及可信程度，生成用提示詞以英文提供。

| 技能 | 適用情境 |
| --- | --- |
| [Song Analysis & Music DNA](skills/song-analysis-music-dna/SKILL.md) | 拆解指定版本的單首歌曲，整理曲風、情緒、節奏、和聲、人聲與編曲，並產出精簡及完整的原創音樂提示詞。 |
| [Music DNA Studio](skills/music-dna-studio/SKILL.md) | 融合 2–5 首參考歌的不同元素，整理權重、來源與創作藍圖，並依生成結果迭代。建議和單曲分析技能一起安裝。 |

## 安裝

在 Codex 對話輸入：

```text
使用 $skill-installer 從 Ricardo-svg001/music-dna-skills 安裝以下兩個技能：
skills/song-analysis-music-dna
skills/music-dna-studio
```

也可以把 `skills/` 下的兩個技能資料夾各自複製到 `~/.codex/skills/`。如有設定 `CODEX_HOME`，請使用其下的 `skills/`。每個技能的 `SKILL.md` 和 `agents/` 保持在同一個資料夾內。

## 使用範例

```text
使用 $song-analysis-music-dna 分析我附上的曲目，標示 BPM、調性與編曲判斷的證據，並給我精簡及完整英文提示詞。
```

```text
使用 $music-dna-studio 融合兩首參考歌。第一首占 60%，取木吉他的節奏感。第二首占 40%，取副歌的群唱和聲。請提供元素來源表、創作藍圖和英文提示詞。
```

音檔量測取決於當前環境的音檔存取和分析工具。技能也可以依使用者提供的資料整理創作方向及提示詞。

## 授權

依 [MIT License](LICENSE) 開源，適用於本儲存庫內的技能文件。
