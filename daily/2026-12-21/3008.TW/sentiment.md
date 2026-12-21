# Sentiment — 3008.TW (大立光) as of 2026-12-21

資料來源狀態：Yahoo 即時呼叫因 proxy 403 失敗，analyst / holder 數據取自 `prices/yf/3008.TW.json`（快取刷新於 2026-12-21 14:53 UTC）。Reddit、StockTwits 無法存取，PTT / Dcard 搜尋無結果。以下散戶面向以新聞與券商評論代理，信心較低。

## Analyst consensus

快取 rec_summary（0m 快照）：15 buy（6 strongBuy + 9 buy）/ 3 hold / 2 sell / 0 strongSell，合計 20 家。

| 評等 | 家數 | 比例 | 3 個月前（-3m） |
|---|---|---|---|
| Buy（含 strongBuy） | 15 | 75% | 13（65%） |
| Hold | 3 | 15% | 4（20%） |
| Sell（含 strongSell） | 2 | 10% | 3（15%） |

- 快取 info 顯示 numberOfAnalystOpinions = 19，與 rec_summary 合計 20 略有差異，以 rec_summary 為準。
- 目標價（快取 info，幣別 TWD）：平均 7,050、最高 11,830、最低 3,250。平均目標較現價 4,225 高約 67%。
- 近 3 個月評等趨勢：Buy 比例上升 10 個百分點，Sell 比例由 15% 降至 10%，strongSell 由 1 家降為 0。
- 個別券商（WebSearch，日期多不確定，DATA_UNAVAILABLE 驗證）：
  - 高盛：Buy，目標 11,000（報導認為 CPO 精密對位可延伸）。
  - 瑞銀（UBS）：由 Buy 降為 Sell，目標 5,000（理由：預估 2027 EPS 本益比約 35 倍，高於歷史 13 至 18 倍；CPO 營收貢獻最快 2028 至 2029 年）。
  - 野村：基本情境目標 8,000。
  - 摩根大通：Buy，目標 3,200（2026-01-09 紀錄，已過時）。
  - Macquarie：Sell，目標 3,261（2026-07-13 紀錄，已過時）。
  - CLSA：Buy，目標 4,000（2026-07-13 紀錄，已過時）。
- 注意：2026 年中以前的舊目標價（3,200 至 4,000）多數低於現價，與快取平均 7,050 明顯不一致，屬於 CPO 題材前的舊紀錄，不宜直接當作現行共識。
- 盈餘：Q3-2026（2026-11-04）EPS 實際 39.62 vs 預估 43.41，未達 8.7%；Q2 未達 3.8%；Q1 優於 13.7%；Q4-2025 優於 6.5%。下次財報 2027-01-27，EPS 預估 45.68。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（WebFetch 無法存取 reddit.com）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需 session 網路白名單）。
- PTT / Dcard：DATA_UNAVAILABLE（搜尋無相關討論串）。
- X / 新聞代理：
  - 聲量：媒體報導密度高，集中於 CPO / FAU（光纖陣列）題材，但缺乏與歷史基準的量化比較，聲量相對水準 DATA_UNAVAILABLE。
  - 語氣：偏分歧。多方引用高盛 11,000 目標與 FAU 量產時程；空方引用瑞銀的估值與 CPO 認證時程論點。
  - 價格波動：有報導描述股價大起大落、單日重挫，但報導日期難以確認，且價位（如 5,995）與快取現價 4,225 不一致，未採用。
- 代表性觀點（節錄，少於 15 字）：
  - 「CPO 利多可能已被股價提前反映」（瑞銀論點，媒體轉述）。
  - 「明年下半年，FAU 就可以量產了」（董事長發言，媒體引用）。
- 分析師層面的提醒（媒體轉述）：CPO 題材短期難兌現，股價不易 V 型反彈，需等浮額洗清。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。快取 insider 為空陣列，即時呼叫亦失敗，無法判定買賣淨額與人員身分（CEO、CFO 或其他）。

## Ownership shifts

- 快取 major_holders：內部人持股 28.97%、機構持股 28.56%（占流通股數）、機構占浮動股比例 40.21%、機構家數 245。
- 內部人持股比例偏高，Yahoo 分類口徑可能包含大股東家族，本報告未另行拆解。
- inst_holders 為空，機構持股的季度增減方向 DATA_UNAVAILABLE，無法判斷機構淨流入或流出。
- 2026-12 公司曾宣布庫藏股計畫（媒體報導，買回 2,670 張，區間 1,600 至 3,200 元）。此區間與現價差距大，可信度低，DATA_UNAVAILABLE 驗證。

## 基本面參照（快取 info，幣別 TWD）

- 市值：約 5,526 億 TWD（552.6B TWD，流通股 130.8M 股 × 現價 4,225）。
- 52 週區間：2,135 至 7,995 TWD。
- 單位換算核對：Q3 EPS 39.62 × 130.8M 股 ≈ 51.8 億 TWD 季度淨利，與公司規模量級相符。

## Net sentiment score

- 分析師面：偏多（中高信心）。Buy 比例 75%，平均目標高於現價，近 3 個月評等趨勢改善。但舊目標價分散（3,200 至 11,000），部分紀錄過時，信心需打折。
- 散戶 / 媒體面：中性偏分歧（低信心）。資料缺口大，僅能以新聞語氣代理，多空論點對立（CPO 題材 vs 估值與 CPO 認證時程）。
- 綜合：中性偏多（信心：中低）。主要風險在於分析師目標價分歧與資料缺口，而非方向性共識。

Divergence flag: 是（間接判定，信心低）。分析師面偏多，媒體與估值論點偏空（瑞銀 Sell、估值警示）。散戶原始資料缺失，此判定僅以新聞語氣代理，不能視為散戶實際立場。

## 資料缺口（DATA_UNAVAILABLE 彙整）

- Reddit、StockTwits、PTT、Dcard：全部無法取得。
- Insider 交易：快取為空，即時失敗。
- 機構持股增減：inst_holders 為空。
- 個別券商目標價與評等日期：多數無法確認，舊紀錄需驗證。
- 散戶聲量基準：無量化數據。
- 股價與媒體報導的價位不一致（4,225 vs 5,995），需以交易所資料驗證。

SENTIMENT REPORT COMPLETE
