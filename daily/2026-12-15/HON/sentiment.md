# Sentiment — HON as of 2026-12-15

> 資料時效註記: 系統當日為 2026-12-14, 本報告 as-of 日 (2026-12-15) 晚於系統日一天。
> yf 基本面快取 (`prices/yf/HON.json`, refreshed 2026-12-14) 為 Yahoo 被擋時的 fallback, 分析師 / 內部人 / 機構數據以快取為準。
> 分析師評等 (rec_summary) 為當期計數, 無逐筆升降評事件; 近期目標價調整來自 2026-07 至 08 的第三方新聞, 2026-09 之後的評等變動未能驗證。

## Analyst consensus
24 家 (rec_summary) 中: 13 buy (strongBuy 3 + buy 10) / 10 hold / 1 sell (strongSell 1), 即 **%BUY = 54.2%**。
前一期 (-1m) 為 14 buy / 9 hold / 1 sell (%BUY 58.3%), 本期淨減 1 家買進評等 (buy 轉 hold), 共識略降溫。-2m、-3m 維持 58.3%。
recommendationMean 2.08 (1 = Strong Buy, 5 = Sell), 落在 Buy 區間偏上緣。
目標價 (info, 快取 2026-12-14): 均值 USD 256.26, 高 USD 290, 低 USD 186; 現價 USD 227.76, 均值隱含上行約 12.5%。
近期調整 (第三方新聞, 2026-07 至 08): BofA 7 月升評至 Buy 並把目標價由 205 調至 265; Morgan Stanley 7 月把目標價由高位砍至 245; JPMorgan 8 月中由 262 調至 255。
注意: 不同來源的分析師家數與評等分布不一致 (另一來源記為 11 Strong Buy / 1 Moderate Buy / 11 Hold / 1 Moderate Sell, 共 24 家), 以 yf rec_summary 為主。

## Retail social
- **Reddit**: 本次 WebSearch 未找到 r/wallstreetbets 或 r/stocks 的 HON 近期討論串 (搜尋 2 次皆無)。僅見一則第三方彙整的看多論述, 主軸是 Quantinuum 54% 股權的隱含價值 (約 USD 5B, 來源為二手摘要)。Reddit 樣本不足, 無法判定 tilt, 信心低。
- **StockTwits / X**: 最新可得的 StockTwits 情緒讀數為 2025-09 (偏空, "Retail Traders Remain Bearish" 類標題), 超過一年前, 不具時效性。2025 年 Elliott 入股後曾出現 "Retail Bulls Rejoice" 類極度看多的情緒峰值。第三方聚合 (AltIndex) 給出 98/100 看多分數, 但其為多平台 NLP 混合, 且頁面無日期, 不採計入分數。
- **Buzz 量級**: 無 2026-12 的提及數可驗證。第三方估計 2025-10 每日提及約 71 次, 2025-12 約 17 次, 屬低於 2025 年中事件高峰的水準, 定性判為 **低至中等**。
- **Themes**:
  1. Quantinuum 價值拆分與 IPO 效應: 2026-06 QNT 在 Nasdaq 掛牌 (IPO 價 USD 60), 之後約跌 15% 至 USD 51 附近, 市場開始檢視 HON 持股價值 (注意: 系統內 `SKILL.md` 仍寫 Quantinuum 無獨立 ticker, 與此新聞不一致, 需 Phase 5 或人工核實)。
  2. Aerospace spin-off (Honeywell Aerospace, HONA) 的拆分效應與分部估值。
  3. 「HON 本體 vs 量子概念股」的估值分歧: 散戶把 HON 當量子代理, 專業評論則多視 Quantinuum 為附加選擇權而非主要論點。
- **Representative quotes (摘要, 非原文照錄)**: 「Retail Exudes Confidence」 (StockTwits 分拆新聞標題, 發布日未能確認, 讀數偏多) 與 「Retail Traders Remain Bearish」 (2025-09, 讀數偏空) 方向相反, 反映時點不同, 無法據此判定持續趨勢。

## Insider activity
6 個月窗口 (2026-06-15 至 2026-12-15) 內:
- 公開市場買入 (open-market buy): **0 筆, USD 0 M**
- 公開市場賣出 (sale): **4 筆, 合計約 USD 6.31 M**
- 選擇權行權 (derivative conversion, 價值計入 USD 4.76 M, 多數隨後賣出)
- 淨額: **淨賣出, 無買進**

Notable:
- **Vimal M. Kapur (CEO)**: 2026-10-26 賣出 6,459 股 @ USD 220.99 (約 USD 1.43 M), 同日行權 8,684 股 (計價 USD 0.99 M)。
- **Su Ping Lu (General Counsel)**: 2026-10-26 賣出 2,943 股 @ USD 221.18 (約 USD 0.65 M), 同日行權 4,033 股。
- **Kenneth J. West (Officer)**: 2026-07-27 賣出 17,032 股 @ USD 243.77 (約 USD 4.15 M), 同日行權 17,032 股 (計價 USD 3.31 M); 2026-08-03 另賣 316 股。此為窗口內最大單筆賣出。
- 窗口內另有多筆無金額 (Value 空白) 的 Form 4 申報 (疑為 RSU 歸屬或稅務代扣), 未計入金額, 不視為買賣方向訊號。
- 上述賣出多集中在 2026-07 與 10 月, 價位落在 USD 220 至 245 區間。

## Institutional ownership
- institutionsPercentHeld: **82.47%** (institutionsCount 2,855), 機構持股比重高, 無明顯集中化跡象。
- Top 10 機構 (2026-09-30 13F 快照) 合計約 122.9 M 股, 佔已發行股數約 38.7%。
- 逐家相對前期淨變動: 上升 5 家、下降 5 家, 淨股數約 -0.73 M, 約 **-0.6%**, 流向 **大致持平、略偏淨減**。
- 單一異常: Vanguard Portfolio Management 增持 61% (疑為 Vanguard 內部帳戶重組, 非主動加碼), 不採計為買進訊號。
- BlackRock +10.2% 為最大增持者之一 (被動配置)。
- 注意: 只有單一季度快照, 無法確認連續多季趨勢。

## Net sentiment score
**Composite: neutral (信心: 中低)**

- 分析師: 偏多但降溫 (54% BUY, 較前期 -4 pp; 目標價隱含上行 12.5%)。
- 內部人: 偏空 (6 個月無買進, 約 USD 6.3 M 賣出, 含 CEO 10 月賣出)。
- 機構: 中性 (top-10 淨持平, 整體持股穩定)。
- 散戶: 無法可靠判定 (Reddit 樣本不足, StockTwits 最新讀數超過一年前), 信心低。

**Divergence flag: 部分分歧 (yes, 但屬內部人 vs 分析師)**。分析師 tilt 偏多、內部人 tilt 偏空, 方向相反。散戶 tilt 無可靠讀數, 無法確認是否與分析師相反。內部人賣出多伴隨選擇權行權, 部分可能為計畫性變現, 不能單獨解讀為看空。

## Metrics table

| 指標 | 數值 | 單位 / 說明 |
|---|---|---|
| Analyst consensus % BUY | **54.2%** (13 / 24) | 分析師家數 (strongBuy+buy) |
| 前期 % BUY (-1m) | 58.3% (14 / 24) | 分析師家數 |
| Hold / Sell 家數 | 10 / 1 | 分析師家數 |
| recommendationMean | 2.08 | 1 = Strong Buy, 5 = Sell |
| 目標價 均值 / 高 / 低 | 256.26 / 290 / 186 | USD |
| 現價 (快取 2026-12-14) | 227.76 | USD |
| 隱含上行 (至均值目標價) | +12.5% | % |
| 市值 | 72.3 | USD B (= 227.76 × 317.36 M 股, 交叉驗證通過) |
| Insider 6 個月公開市場買入 | 0 | USD M |
| Insider 6 個月公開市場賣出 | 6.31 | USD M (4 筆) |
| Insider 淨流向 | 淨賣出 | — |
| 機構持股比重 | 82.47% | % (institutionsCount 2,855) |
| **Institutional flow direction** | **大致持平、略偏淨減 (-0.6%)** | top-10 13F 快照, 2026-09-30 |
| Retail tilt | 無可靠讀數 (低信心) | Reddit 樣本不足; StockTwits 最新為 2025-09 |
| 綜合情緒 | neutral (中低信心) | — |
| 背離旗標 | 部分 (分析師 vs 內部人) | yes / no |

SENTIMENT REPORT COMPLETE
