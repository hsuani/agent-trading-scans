# Sentiment — 2368.TW 金像電 (Gold Circuit Electronics) as of 2026-12-10

資料限制：Reddit、StockTwits、TWSE 無法存取，社群面以 WebSearch 結果代替；Yahoo 來源為 repo 快取（`yf` 回傳 `cache`）。WebSearch 結果多停在 2026 年 11 月，未找到 12 月資料。法人目標價各篇時點不一，以下標註時點。

## Analyst consensus

| 指標 | 數值 | 備註 |
|---|---|---|
| 評級分布（Yahoo rec_summary, 0m） | 9 家：1 Strong Buy / 8 Buy / 0 Hold / 0 Sell | 快取資料，時點未確認 |
| 近 4 個月評級分布 | 未變動（每期皆 1 SB / 8 B） | `recommendations` 回傳與 `rec_summary` 相同，無法看出個別升降評等事件 |
| 已知券商目標價（新聞引用） | 大和 買進 1,380 元（由 1,100 上調）；外資 加碼 1,310 元（2026-05）；美銀 買進 900 元（由 755 上調，約 2026 年初）；高盛 買進 725 元（由 700 上調，時點不明） | 各家時點不同，725 元低於 11 月約 1,035 元股價，判斷為較舊資料 |

Recent moves: 最近可見的調整方向為目標價上修，主要來自 AI ASIC PCB 需求與獲利預估上調。大和 2026–2027 EPS 預估上修至 36.2 元與 54.5 元，目標 P/E 30 倍。外資 2027 EPS 預估上看 65.39 元。未找到 12 月內的新評等變動。

## Retail social

- Reddit：DATA_UNAVAILABLE（封鎖，本次未取得）。
- StockTwits：DATA_UNAVAILABLE（台股標的覆蓋有限，未嘗試）。
- PTT 股板 / CMoney 股市社群（WebSearch 可見片段）：有轉貼 114 年全年財報（營收約 600 億元、EPS 19.47 元）與 8 月營收年增 76% 的文章，屬資訊轉貼。留言意見分歧，有人認為市場信心偏弱，也有人表示持續買進。留言日期不明、樣本少，代表性有限。
- 討論熱度（mention volume）：無法量化。WebSearch 找不到 PTT 或股吧的發文數或人氣排行，只能判斷為「有持續關注，但沒有可量化的異常升溫」。
- X / 新聞鏈：未找到 12 月的個股輿論報導。
- Retail tilt：mixed（偏多但分歧）。
- Themes：
  1. AI ASIC 與 Google TPU 供應鏈題材（高盛、大和等報告引述）
  2. 高階多層板與 AI 伺服器營收占比提升（AI 營收占比超過 50%，毛利率 38.7%）
  3. 四地擴產（泰國、蘇州、中壢）與資本支出上修至約 190 億元，同時擔心產能競爭與高估值
  4. 股價位階高，對追價意願的分歧

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`yf 2368.TW insider` 回傳空陣列，無法判定買賣方向與金額。WebSearch 找不到 2026 年的董監持股申報；鉅亨網的董監持股資料只到 2023 年 8 月，已過時。cnyes 來源受封鎖。

Notable: 無可驗證的 CEO / CFO 買賣紀錄。若需判斷內部人動向，應直接查 MOPS「董事、監察人持股轉讓事前申報」。

## Ownership shifts

- insidersPercentHeld：30.27%
- institutionsPercentHeld：40.10%
- institutionsFloatPercentHeld：57.51%
- institutionsCount：243

趨勢：只有單期快照，無法計算機構持股的季度變化，判定為「趨勢未知」。機構持股占流通股比例過半，屬於法人定位較集中的結構，但沒有時間序列可證實持續增減。

## Net sentiment score

Composite: **bullish（偏多），信心：低至中**

- Analyst 面：偏多（9/9 買進評等，目標價歷次上修），權重最高，但快取時點不一，且目標價分散。
- Retail 面：中性偏多（主題正向，但留言分歧，無量化熱度）。
- Insider 面：無資料，不計入。
- Ownership：機構持股高，無時間序列，不加分也不扣分。

Divergence flag: **no**。散戶傾向為 mixed，法人傾向為 bullish，兩者方向不相反，沒有觸發背離警示。

SENTIMENT REPORT COMPLETE
