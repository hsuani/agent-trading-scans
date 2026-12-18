# Sentiment — IRM as of 2026-12-19

資料說明: yf 工具的 Yahoo cookie/crumb 取得失敗 (proxy 對 fc.yahoo.com、query2.finance.yahoo.com 回 403), 分析師與內部人資料為快取值, 無法確認抓取時間。Reddit 與 StockTwits 未直接 WebFetch (依規則改用 WebSearch), 搜尋結果多為非同日期快照。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|------|-----------|-----|------|------|-------------|------|
| 0m (當期) | 4 | 8 | 1 | 1 | 0 | 14 |
| -1m | 4 | 7 | 0 | 1 | 0 | 12 |
| -2m | 4 | 7 | 0 | 1 | 0 | 12 |
| -3m | 4 | 7 | 0 | 1 | 0 | 12 |

現況: 12 buy / 1 hold / 1 sell (Strong Buy 計入 buy 側, 共 12 家偏多, 佔 86%)。

近期變化:
- 相較 -1m, 買進側由 11 家增為 12 家 (Strong Buy + Buy), 持有由 0 增為 1, 覆蓋家數由 12 增為 14。yf 只提供分布計數, 無法辨識是哪一家機構升評、降評或新增覆蓋。
- 個別升降評歷史: DATA_UNAVAILABLE (yf `recommendations` 只回傳計數表)。
- 目標價 (price target) 彙總與近期調整: DATA_UNAVAILABLE (本次未取得 yf 目標價欄位)。
- 網路搜尋可見的個別評等 (日期不一, 僅供參考): RBC Capital Jonathan Atkin 維持 Buy, 目標價 $147 (Barchart 報導, 約 2026 年中); Truist Tobey Sommer 維持 Buy, 目標價 $110 (2026-01)。
- 2026-12 之內未找到新的評等變動報導。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: 直接 WebFetch 未執行 (依規則改用搜尋)。WebSearch 只找到 2024-08 的 WSB 熱門貼文 "Iron Mountain isn't worth $30 Billion Dollars", 立場偏空 (質疑資料中心競爭力與槓桿), 屬於舊資料, 不代表目前情緒。2026 年的 r/stocks 或 WSB 討論: DATA_UNAVAILABLE。
- **StockTwits**: 未取得可確認日期的讀數。頁面顯示 "Bullish Sentiment" 投票, 但無明確百分比與日期, 快照顯示股價 $128.31 (日期不明, 與 2026-12 的 $105 左右價位不符, 不採信)。
- **X / 第三方情緒指標**: AltIndex 顯示 X 情緒分數 86/100 (偏多), 提及量約每日 2 次且高於近期均值 (快照無明確日期)。SentiSense 2026-09-23 的 30 日分數為 12 (略偏多)。TipRanks 描述投資人情緒為 Positive (季度樣本)。
- **論壇 (Getquin)**: 一則 2026 年論壇貼文指出已獲利了結, 並主張公司股東權益為負、負債/總資產超過 100%, 並質疑在負權益下調升股息。屬個別意見, 樣本量不足以代表整體。
- **聲量相對一般水準**: 無可靠的提及次數基準, 整體屬低至中等 (定性判斷, 信心低)。

- **主要主題 (Themes)**:
  - 多方: 資料中心 (data center) 與儲存/ALM 業務成長; 2025 Q4 營收 USD 1.843B, 年增 17% (有機成長 14%)。
  - 空方: 估值偏高 (快照顯示 trailing P/E 約 179.8、forward P/E 約 51.6, 2026-09); 槓桿與自由現金流品質; 負股東權益。
  - 空方外部論點: 一份空頭報告估算合理價 $22–40, 分析師回應稱未提供新資訊 (報告日期不明)。
- **代表性意見 (節錄, 不逐字重製)**: 空方貼文以 "isn't worth" 式質疑估值; 多方側以覆蓋家數與 Buy 比例為主要論據。

## Insider activity

查詢區間: 2026-06-19 至 2026-12-19 (6 個月)。統計口徑: 公開市場賣出 ("Sale at price"); 不計選擇權行權配對 (Conversion of Exercise)、股票贈與、獎勵授予 (Stock Award/Grant)。

Net 6mo: **$0 buys, 約 $33.2M sells** (USD, 公開市場賣出)

| 內部人 | 職稱 | 6mo 賣出 (USD M) | 交易次數 | 備註 |
|--------|------|-----------------|---------|------|
| MEANEY WILLIAM L | CEO | 約 26.2 | 6 次 (每月 1 日左右, 皆為 38,474 股) | 同時行權 38,474 股 @ $37.00 (金額約 $1.42M/次), 規律性強 |
| KIDD MARK | Officer | 約 3.2 | 4 次 (每月, 約 6,000 股) | 2026-12-01 賣 10,000 股 @ $106.21 |
| MCINTOSH GREG W | Officer | 約 3.8 | 5 次 | 2026-08-06 單次賣出約 $1.5M |
| 其他 | — | 0 | — | Director 僅有股票贈與與獎勵 (無買入) |

- 2026-12-01 CEO 賣出價區間 $104.71–106.56。
- 2026-06 至 2026-12 股價區間於 Form 4 賣出價中約為 $102–$130; 近月 (2026-11/12) 約 $104–117。
- 唯一買入紀錄: 2025-11-19 Director Kelly 買入 33 股 @ $89.52 (約 $3K, 在 6mo 區間外)。
- 2026-02-27 與 2025-02-28 有大量 Form 4 (無價格, 多為歸屬 / 扣繳性質), 不計入。
- 2026-03 CEO 大額賣出 (約 $47M 合計 2026-03-02 至 03-05) 在 6mo 區間外。

解讀 (中性陳述): 6 個月內無任何公開市場買入, 且 CEO 賣出具規律性, 一般可能為既定交易計畫 (10b5-1 類) 所致, 但 Form 4 本身無法確認是否屬於計畫交易。

## Ownership shifts

- insidersPercentHeld: 0.87%
- institutionsPercentHeld: 88.1%
- institutionsFloatPercentHeld: 88.9%
- institutionsCount: 1,599
- 時間趨勢 (季度變化): DATA_UNAVAILABLE (本次僅取得單一快照, 快照日期不明)。

## Net sentiment score

**Composite: 偏多 (Bullish-leaning) 但估值與內部人賣出抵銷部分信心 (信心: 中低)**

- 分析師: 偏多 (12/14 買進側, 目標價資料不完整)。
- 散戶/社群: 混合偏多 (X 與第三方指標偏多, StockTwits 無可靠日期讀數, Reddit 僅見 2024 舊貼文偏空)。
- 內部人: 偏空 (6 個月約 $33.2M 公開市場賣出, 0 買入, CEO 規律性賣出)。

**Divergence flag: 是 (部分)**。
- 分析師 (偏多) 與第三方散戶指標 (偏多) 方向一致, 與內部人 (偏空) 相反。
- 若只比較分析師與散戶社群, 無分歧。內部人賣出與分析師偏多的對照本身即是值得追蹤的訊號 (不構成交易建議)。

資料缺口與不一致:
1. Barchart 稱 IRM 2026 年漲幅約 49.9%, 但 2026-01 內部人賣出價約 $83, 2026-12 約 $105, 兩者並不吻合 (約 +26%); 其他報導 (Fox Business 2026-11-06 收盤 105.02) 也與此不一致。此數字未採用。
2. Stocktwits 快照 $128.31 日期不明, 未採用。
3. 目標價、個別升降評歷史、Reddit/StockTwits 2026 年讀數、股東結構季度趨勢均為 DATA_UNAVAILABLE。

SENTIMENT REPORT COMPLETE
