# Sentiment — 2344.TW (華邦電 Winbond) as of 2026-12-10

資料限制：本次 Yahoo 即時來源被封鎖，analyst 與 holder 數據來自 repo cache（prices/yf/），insider 為空快取。散戶與新聞資料只能靠 WebSearch 取得，最新可查到的報價與討論停在 2026 年 11 月中，無法確認 12 月 10 日的股價與情緒。

## Analyst consensus
8 家分析師：3 strongBuy / 4 buy / 1 hold / 0 sell（`rec_summary` 當期 0m）。近 3 個月的 cache 序列顯示 strongBuy 由 4 降為 3，hold 由 0 升為 1，屬於小幅降溫，但仍無賣出評等。

目標價（資料來源彼此衝突，未能確認）：
| 來源（WebSearch 聚合頁） | 家數 | 平均目標價 | 區間 | 備註 |
|---|---|---|---|---|
| 聚合頁 A | 6 | 234 元 | 121–360 元 | 日期不一 |
| 聚合頁 B | 未註明 | 245.38 元 | 200–360 元 | 日期不一 |

個別券商動作（WebSearch，皆為 2026 年 7 月以前）：
- JPMorgan：買入，目標價 360 元（2026/07/15，由 173 → 255 → 360 逐次上調）。
- 本土券商：買進，目標價上調至 218 元（股價參考 176.5 元）。
- 官股投顧：強力買進，目標價由 200 元調至 285 元（2026 年 7 月下旬）。
- Morgan Stanley：2026/03/19 由買進降為持有，目標價 155 元（cache 序列的 hold 可能對應此筆，但時間點不一致，未能確認）。

Recent moves：目標價在 2026 年上半年大幅上調，之後沒有查到 8 月後的評等變動，無法判斷 12 月的最新共識。

## Retail social
- Reddit / StockTwits：DATA_UNAVAILABLE（沙箱封鎖）。
- PTT / 新聞討論（WebSearch 代理）：多數可查資料停在 2026 年 7 月底。6 月有看多文章，認為記憶體漲價下股價不會回到 20 元舊水準；7 月下旬則有投資人信心動搖、陸續調節的報導。整體由偏多轉為分歧。
- 聚合型價格預測板（WebSearch）：2026 年 8 月至 11 月的散戶目標多低於先前的 160–220 元區間，最近一筆為 11/16 的 116 元，傾向偏空，但樣本數與日期不完整，信心低。
- Themes：
  1. AI 驅動利基型 DRAM / SLC NAND 供需吃緊，2027 年被管理層評估比 2026 年更緊。
  2. 股價漲幅已大，「是否已反映利多」的估值疑慮。
  3. 「華崩電」的歷史標籤，對景氣反轉的保留態度。
  4. 外資連續賣超與股價回檔（7 月下旬跌破 161 元）。
- 引述（≤15 字，代表性）：「股價不會回到 20 元」（PTT 看多派，6 月）；「華崩電」（PTT 保留派，6 月底）。

Retail tilt：分歧，近期偏空，信心低。

## Insider activity
DATA_UNAVAILABLE：`insider` 工具回傳空陣列（cache 無交易紀錄）。這不代表沒有內部人交易，本報告不推定為零，無法判斷 6 個月的淨買賣與 CEO/CFO 動向。

## Ownership shifts
- insidersPercentHeld：28.85%（內部人持股比例，偏高）
- institutionsPercentHeld：23.96%（占已發行股數）
- institutionsFloatPercentHeld：33.67%（占流通股數）
- institutionsCount：223 家
- 趨勢：cache 只有當期快照，無歷史序列，無法判斷機構集中度的增減方向，標為 DATA_UNAVAILABLE（趨勢部分）。

## Net sentiment score
Composite：**偏多但降溫（neutral-to-bullish），信心：低-中**

- 分析師面：偏多（7/8 為買進以上，0 賣出；但 strongBuy 略降、出現 1 家持有，目標價區間極寬）。
- 散戶面：分歧偏空（近期資料稀少，且多停在 7 月；聚合板 11 月偏低）。
- 價格面：以 WebSearch 最近可查的報價 108 元（11/18）對比 7 月的 160–180 元，股價在 2026 年下半年明顯回落。不同頁面報價差異大，無法確認 12/10 價位。
- 內部人面：DATA_UNAVAILABLE，不計入分數。

Divergence flag：**是（低信心）**。分析師傾向偏多，散戶近期偏空。但散戶端資料缺口大、日期不一致，分歧可能只是資料時間差造成，不宜單獨作為訊號。

信心說明：分析師資料來自 cache（有日期但無 12 月快照）；散戶與價格來自 WebSearch 聚合頁，彼此衝突；內部人與機構趨勢缺資料。整體信心低-中。

SENTIMENT REPORT COMPLETE
