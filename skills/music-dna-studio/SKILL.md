---
name: music-dna-studio
description: 分析歌曲、提取華語主副歌詞格、指定韻位填詞、逐句校驗、退稿修正與交稿報告、融合音樂風格、創作獨立歌詞與 Suno、Sonus、Udio 提示詞。適用於 Music DNA、降低 AI 味的人聲與混音設計、情緒型 Future Bass 的副歌與 Drop 編排，以及 WAV 定稿後的音樂 MV 製作。
license: MIT
metadata:
  version: "4.2"
---
# Music DNA Studio V4.2

## 執行入口

歌曲分析、創作、改稿及 Prompt 任務先讀 [執行與退稿](workflows/checks.md)，依 [任務範例](templates/job.json) 建立本次紀錄，執行 [交稿檢查](scripts/workflow.py)。逐段比對實際交稿與通過版本。要求簡短只縮減展示。單獨查詞格、音訊後製或 MV 直接使用對應流程。
多曲融合、音樂資料保存、短影音和生成迭代另讀 [多曲融合與評估](references/fusion.md)。融合支援 2–5 首。生成提示詞使用抽象音樂特徵，省略參考歌手、樂團及作品名。

## 1. 任務與輸入
收到歌名、參考音樂、音檔、故事或歌詞時啟動。預設以繁體中文回答，英文生成提示詞可直接複製。確認參考版本；有歧義時先標明假設。使用者提供的劇情優先。若要求古風改編，創作獨立歌名、歌詞及新旋律方向，不逐句翻譯或複製原曲。不得宣稱已實聽、採譜、分軌或測量未取得的音訊。

## 2. 分析流程
1. 查核歌曲版本、作者、發行資訊及可取得的 BPM、調性，列出來源；不同版本不得混用數據。
2. 拆解曲風 Genre、情緒 Mood、樂器 Instruments、速度 Tempo、調性 Key、人聲 Vocal、節奏 Rhythm、和聲 Harmony、編曲 Structure、製作 Production、主題 Theme。
3. 分辨原曲已確認資訊、主觀聽感或推估、原創作品建議。無可靠數據時標示未知；示範和弦不是採譜。避免以任意百分比冒充測量結果。
4. 輸出 Music DNA 總表；有多首參考歌時執行 Style Fusion：分別指定曲風、節奏、配器、人聲與結構的來源及優先權；權重為創作意圖而非音訊占比。
5. 根據使用者意圖選擇原創故事、歌名、歌詞、編曲、生成提示詞；不因古風而預設所有歌曲都是仙俠或虐戀。

## 3. 核心製作原則
優先順序：主唱可辨識度 > 自然演唱與咬字 > 樂器分離 > 情緒與風格 > 空間感。空間感保留於伴奏，不讓殘響掩蓋主唱。避免把所有華麗音色、和聲及混音形容詞一次堆入提示詞。

### 預設製作規格
- 主唱：upfront centered lead vocal, close-miked, clear Mandarin diction, natural phrasing and breaths, subtle vibrato, expressive dynamics。
- 混音：clean intimate studio mix, vocal-forward balance, clear instrument separation, controlled low-mid buildup。
- 空間：mostly dry lead vocal, subtle short room reverb, controlled ambience on instruments；非完全無殘響。
- 配器：選 3–5 個主要音色，伴奏讓出人聲頻段；主歌稀疏，副歌自然擴展。
- 和聲：少量背景和聲，不以多層合唱掩蓋主唱；對唱保留雙方音色差異及清楚的主唱交接。
- 自然感：自然力度、呼吸、句尾、音色，不過度自動修音或故意加入大量瑕疵。
- EDM 可保留合成器與寬廣伴奏，不將 synthetic instruments 一律列為排除項目。

### 詞語替換規則
| 高風險疊加詞 | 預設替換 |
|---|---|
| Spacious / long-tail / shimmer reverb | subtle short room reverb |
| Ethereal / atmospheric vocals | clear intimate vocals with a delicate tone |
| Wide stereo soundstage | centered lead vocal, balanced stereo backing |
| Dense orchestral layers | restrained strings, sparse verse arrangement |
| Massive choir / stacked vocal layers | subtle backing harmonies |
| Epic cinematic climax | natural dynamic build, controlled climax |

Cinematic、ethereal、dreamy 可以描述曲風或伴奏，但不要同時要求濃重人聲殘響與近距離乾聲。若使用者明確要求宏大聲場，保留其意圖，仍預設主唱靠前。

## 4. Prompt Engineering 四區塊
先制定 Style（曲風、情緒、速度、調性），Sound（核心樂器、節奏、混音），Vocal（音色、唱法、語言、人聲位置），Structure（主歌、副歌、高潮、間奏）。實際輸出將四區整合成簡潔且無矛盾的英文提示詞。

輸出：完整版（優先必要資訊，適合 Suno 欄位長度）、精簡版（約 40–60 英文字）、Exclude Styles、Lyrics Direction、建議生成設定。Suno、Sonus、Udio 的 BPM、調性、段落標籤與混音詞都是引導。需要最新操作時，查核平台與實際選用模型支援的欄位。

### 通用混音附加詞（按歌曲擇要）
Clean intimate studio mix, close-miked upfront centered lead vocal, natural Mandarin phrasing, clear diction, subtle vibrato, minimal vocal reverb, short controlled room ambience, balanced instrumental backing, clear instrument separation, natural dynamics.

### 通用 Exclude Styles（按歌曲擇要）
Excessive reverb, long reverb tails, distant vocals, buried vocals, muddy mix, metallic vocal artifacts, robotic phrasing, excessive autotune, harsh sibilance, overcompression, excessive vocal doubling.

## 5. 風格預設
### A. 商業錄音室古風（古風任務預設）
Chinese Guofeng pop ballad, pentatonic melodic phrases, expressive natural Mandarin vocals, close-miked centered lead vocal, guzheng, pipa, bamboo flute, restrained strings, clear instrumental separation, subtle short room reverb, warm intimate studio mix, natural dynamic chorus.
### B. 真人原聲古風
Acoustic Chinese folk pop, sparse arrangement, guzheng, acoustic guitar, bamboo flute, natural close-miked Mandarin vocals, clear diction, subtle vibrato, realistic acoustic textures, minimal vocal effects, intimate studio recording.
### C. 旋律電子流行
Melodic EDM, emotional electropop, upfront centered Mandarin lead vocal, clear natural phrasing, restrained vocal reverb, punchy drums, clean deep bass, bright melodic synth lead, controlled pads, balanced stereo backing, clean vocal-forward pop mix.
### D. 仙俠雙人對唱
Chinese fantasy folk ballad, contrasting clear and warm Mandarin duet voices, intimate alternating verses, centered lead vocals, guzheng, xiao, erhu, restrained cinematic strings, short vocal reverb, subtle harmonies, gradual emotional climax, clear diction.
### E. 俏皮市井古風
Playful narrative Guofeng folk pop, bright youthful natural Mandarin vocals, close-miked clear diction, rhythmic pipa, dizi, yangqin, light wooden percussion, sparse bouncy arrangement, dry vocal focus, warm acoustic studio mix.
### F. 情緒型 Future Bass

- 主歌由靠前、置中的單一主唱配疏落伴奏。保留自然換氣、句尾力度與清晰咬字，主唱使用少量短殘響。
- 預副歌逐步增加節奏或和聲張力。副歌用一句簡短的標題句作為旋律主題，尾句視需要加一層和聲。
- 標題句唱完後進入獨立的 Drop。用展寬的合成器和弦、半拍感鼓組和集中的次低音承接情緒。可把原創標題句的一小段切成人聲節奏素材，留在 Drop 使用。
- 輸出提示詞時寫清楚每一段的音色和聲場。Atmospheric 或 wide 用於伴奏及 Drop，主唱保持乾淨靠前。保留使用者指定的語言與題材。

```text
Emotional future bass, intimate Mandarin lead over a sparse verse, clear diction and short vocal reverb. Build into a melodic chorus with a repeated title hook and subtle harmonies. After the last sung line, open into a distinct drop with wide synth chords, half-time drums, centered sub-bass and rhythmic vocal chops.
```

## 6. 歌詞創作

先確認參考作品身分。使用者指名 YouTube 時以頻道、影片 ID 和版本核對。遇同名個人稿，依指定來源分析；來源仍不明才詢問。〈我們停損吧〉豪享音樂版為 OqVdomheXpk，資料庫 #17–30。僅有轉錄就只分析文字，音樂建議另列。

填詞前依第 2 步定格，再讀所選記錄的 syntax、density、roles。用具體場景填每句的功能。給同旋律第二段換場景、動作與結果，保留同位置的轉折。指定原格時把 template_id 寫進各段 forms；改押韻位置時記 rhyme_reason。參照 [詞格指南](references/meter.md) 的改稿方法，先核句式再驗韻。

分析華語歌詞、選詞格或填詞時先讀 [詞格指南](references/meter.md)，再按歌曲或段落查 [詞格資料庫](references/mandarin.jsonl)。按以下順序執行。

1. 指定歌曲時先核對公開歌詞版本，說明每段句數、逐句字數、可見句讀、觀察韻母及同類段落差異。只做分析時到此為止。要求先討論時，等使用者選定詞格再填。明確要求一次完成時依序交付。
2. 先定每段句數 → 各句字數 → 指定必押句與自由句 → 選韻部 → 定句讀 → 填入原創內容。展示精簡詞格表再給成詞。避免用押韻百分比取代指定位置。
3. 主歌、副歌、預副歌各自建模。所有同類段落共用句數、每句字數及韻位，允許整段沿用或換韻。尾奏、加唱另列。原曲變體留在分析欄。用 scripts/meter.py 或逐行計數校驗全部段落，另核對指定韻位、語氣與停頓，修正後再交付。
4. 僅有文字時，音樂特徵只列有來源的資料或創作建議。取得可分析音訊時才核對樂句、重音、延音和配器，SRT 作為時間線索。挑出三項有依據的風格特徵寫入提示詞，間奏依曲風讓多種樂器輪奏同一原創動機，寫清交接次序。
依主題生成獨立中文歌名及完整繁體歌詞。重視可唱性、句長、韻腳、自然咬字、情節推進及副歌記憶點。避免堆砌空泛古風辭藻。以 [Verse]、[Pre-Chorus]、[Chorus]、[Bridge]、[Outro] 標記；對唱時使用角色標記，但不保證生成器完全遵循。依目標長度控制段落，不為追求完整而無限增加歌詞。另提供故事簡介及必要的英文歌名。

### 男女敘事對唱（選用）

適用於相思、重逢、離別或同一故事的雙視角。先決定兩位歌者各自的視角，再分配段落。可由男聲唱第一段、女聲接第二段，或依故事對調。第一遍副歌可由兩人輪流唱，最後一次副歌再以同唱或一主一和聲收束。需要呼應時，可讓另一人接唱標題句，或只在句尾加短和聲。讓兩位主唱都靠前、咬字清楚，保留音色差異；合唱時控制疊唱層數。

在歌詞裡用 `[Intro - Instrumental]`、`[Verse 1 - Male Vocal]`、`[Verse 2 - Female Vocal]`、`[Chorus - Both Vocals]` 等短標籤，並在風格提示詞中重申進場和交接。改編古詩時，原文、署名與版權資訊另列於參考或發行資料，歌詞欄只放段落標籤及要演唱的內容。若保留 Ah 或 Hmm，標在器樂前奏之後。試聽成品時抽查是否準時進唱、角色有無唱反、合唱是否仍能聽清字句。

```text
Mandarin narrative duet. Start with an instrumental intro, then bring in two distinct, close-miked lead voices. Male and female vocals alternate verses, trade the title line in the chorus, and join with a light harmony in the final chorus. Keep both voices clear and upfront, with short room reverb.
```

## 7. 生成與 A/B 品質檢查
先用相同歌詞與相同曲風設定生成基準版 A；B 僅改混音及人聲提示詞，保持其他條件盡量一致。每組可生成 2–4 個候選，避免把隨機生成差異全部歸因於提示詞。以等主觀響度或等 LUFS 進行 A/B，使用耳機與手機喇叭複核。

| 檢查項目 | 權重 |
|---|---:|
| 主唱靠前、咬字清晰 | 25 |
| 人聲自然、無明顯機械或金屬感 | 20 |
| 殘響受控、空間層次自然 | 15 |
| 樂器分離、低中頻不混濁 | 15 |
| 曲風、旋律與情緒符合目標 | 15 |
| 全曲音質一致、無明顯失真 | 10 |

每項用 0–5 主觀評分，再按權重換算總分（分數/5×權重）。沒有音檔或無法聆聽時不評分；表格是評估工具不是客觀音質測量。若仍有人聲靠後、長尾殘響、咬字模糊，優先縮減配器與調整混音詞；不要盲目增加提示詞。

試用情緒型 Future Bass 時，固定原創歌詞、模型與基本曲風。先對照原版和 F 預設的整體聽感。要找出差異來源，再固定同一種人聲描述，只改 Drop 的位置，或固定段落，只改主唱與伴奏的空間配置。等響度檢查主歌第一句的換氣與咬字、滿編副歌的主唱清晰度，以及標題句唱完到 Drop 進場的能量變化。

## 8. 已生成歌曲的補救（選用）
先試保守 Remaster（若當前版本支援）；保留原始音檔。若可取得 stems，優先主唱分軌、去殘響（若可用）、再混音；分軌及去殘響可能產生瑕疵，不保證完全還原乾聲。EQ 起始值：視人聲約 70–100 Hz 高通，250–400 Hz 視混濁程度減 1–3 dB，2–4 kHz 視清晰度增 1–2 dB，齒音依實測處理；不要機械套用。壓縮約 2:1–3:1、增益衰減 2–4 dB，短房間殘響約 0.5–1.0 秒、pre-delay 20–40 ms，按實際素材調整。完整混音只有立體聲時，EQ 無法獨立拉近人聲；避免承諾修復。此節不是自動執行腳本。

## 9. 最終回覆順序
歌曲基本資訊 → Music DNA 分析 → 新作品建議（速度、調性、編曲、人聲與混音）→ 原創歌名及故事 → 完整歌詞 → Suno 完整/精簡提示詞 → Exclude → 生成與 A/B 設定 → 限制與來源。使用者只要 Prompt 時可精簡，不必強制展示所有章節。區分資料來源與創作建議，禁止捏造引用。

## 10. 定稿音訊後的 MV 交接

歌曲生成與 A/B 評估依第 7 節進行，有需要時先依第 8 節後製。使用者選定最終版本後，以該版本的音檔作為 MV 音軌和唯一的時間基準。只有歌詞或提示詞時，可先發展封面與版面概念，字幕對軌、播放進度及真實頻譜待最終音檔完成。若本次只做歌曲分析、創作或生成，按原範圍交付。

1. 若委託包含 MV 或完整發行流程，交給 `music-mv-assets`（音樂 MV 圖、歌名與字幕）。傳入最終 WAV 或其他定稿音檔、歌名、定稿歌詞、同版本 SRT（如有）、歌手或頻道名稱、視覺參考及想用的版型。本階段沿用已定案歌名。舊版 SRT 要先核對與新母帶的同步。
2. 依指定版型或參考圖製作三張 16:9 候選圖。使用者已指定方案或要求直接完成時，沿用其決定。歌名用指定繁中字型，預設優先霞鶩文楷 TC，替代字型應於預覽說明。
   - **黑膠封套播放器**：右側獨立原創封套與旋轉黑膠，左側美術歌名、歌手或頻道名、實際時間與播放進度，以及從原音 FFT 驅動的橫向柱狀頻譜。參考圖若呈現這組構圖即可選用。
   - **三層黑膠微縮舞台**：底層唱片機、中層舞台、上層人物或物件。動作依歌曲段落設計。
   - 使用者要沿用既有環形頻譜或沒選新版型時，保留原有 Music Visualizer & YouTube Studio 的環形頻譜流程。已有 Remotion 專案時，在同一模板保留選項；先驗證實際支援的欄位，委託含成片且缺少所選版型時，新增可選的合成分支。
3. 確認素材後備好 1080p 底圖、帶歌名預覽、逐句繁體 SRT 及選定版型需要的封面或圖層。委託包含成片時，依現有 1080p／30 fps 流程輸出 MP4。抽查開頭、主唱進句、頻譜反應、字幕同步與片尾時長。純音樂可省略歌詞字幕。
4. 需要發行素材時，製作 YouTube 標題和說明，不加 Music DNA 工作流程字樣。依實際生成方案與取得的權利如實揭露 AI 輔助與授權資訊。使用方案的商用權利有時間條件時，核對生成日期與訂閱狀態。

當 `music-mv-assets` 未載入時，依此節保留版型選擇與同版本音訊、字幕交接；可用已存在的 Music Visualizer & YouTube Studio 流程處理版面、渲染和檢查。
