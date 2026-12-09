# Sentiment — 6669.TW (緯穎 Wiwynn) as of 2026-12-10

注意事項：工具回傳來自快取（yfinance 即時源被封鎖）。系統日期為 2026-12-09，任務指定 as-of 2026-12-10，本報告依任務指定日期標示。

## Analyst consensus

| 評級 | 0m（目前） | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 6 | 6 | 6 | 5 |
| Buy | 14 | 14 | 14 | 14 |
| Hold | 0 | 0 | 0 | 0 |
| Sell / Strong Sell | 0 | 0 | 0 | 0 |

目前共 20 位分析師：20 buy（含 6 strong buy）、0 hold、0 sell。
近期動態：過去 3 個月唯一變化是 Strong Buy 由 5 增為 6，沒有降評紀錄。tool 未提供目標價歷史，目標價變動為 DATA_UNAVAILABLE。

網路搜尋看到的目標價數字彼此矛盾（有 NT$1,800–4,000 與 NT$6,000–9,000 兩組區間），而且股價在 2026 年 9 月有除權，各來源的價位不可比。因此本報告不採用任何單一目標價數字。

## Retail social

- Reddit：DATA_UNAVAILABLE（sandbox 封鎖 reddit）。
- PTT / Dcard：搜尋未找到直接的 PTT 或 Dcard 串文，無法取樣。
- StockTwits：DATA_UNAVAILABLE（封鎖）。
- CMoney 股市爆料同學討論區（經 WebSearch 取得的 AI 摘要，只能作為粗略訊號）：整體偏多，主軸為 AI 伺服器需求與 ASIC 設計；有人提醒高價區有回檔風險。
- ETF 相關討論：00403A、00982A 等主動/主題型 ETF 的成交與波動被提及，顯示散戶與題材資金參與度高。
- 聲量：無法量化與歷史常態比較，定性判斷為偏高。

Tilt：偏多（摘要層級，樣本有限）。
Themes：
1. ASIC 與 AI 伺服器出貨持續放量。
2. CSP 資本支出週期（前三大客戶營收占比超過 90%，被視為主要風險）。
3. 除權後的籌碼與波動。
4. 本益比相對同業是否偏低（Simply Wall St 列 PE 17.7x，同業平均 32.4x，來源為網站摘要，日期不明）。

基本面參考（WebSearch，statementdog / 媒體報導）：2026 年前三季營收約 9,892.78 億元，年增約 50.3%；高盛預估 Q4 營收年增 60% 以上。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`insider` 回傳空陣列，無法區分「確實無申報交易」與「快取缺漏」，因此不推論為零交易。
Notable：無。

## Ownership shifts

- insidersPercentHeld：43.9%
- institutionsPercentHeld：30.1%（float 口徑 53.7%）
- institutionsCount：350
- 機構持股趨勢（季度時間序列）：DATA_UNAVAILABLE，tool 僅回傳單一快照，無法判斷增減。

## Net sentiment score

Composite：**偏多（bullish）**，信心中等偏低。
- 分析師面：強烈偏多（20 買 / 0 賣 / 0 持有，評級無降評）。
- 散戶面：偏多，但來源僅為 CMoney AI 摘要，Reddit、PTT、StockTwits 皆無可用樣本。
- 內部人面：DATA_UNAVAILABLE，無法納入評分。
- 機構面：持股比例高（30.1%），但無趨勢資料。

信心偏低的原因：散戶樣本來源單薄；內部人與機構趨勢缺漏；價格與目標價數字在來源間互相矛盾。

Divergence flag：**否**。散戶與分析師方向一致，皆偏多。摘要中的回檔風險提醒屬於估值與波動層面，不構成與分析師相反的散戶立場。

SENTIMENT REPORT COMPLETE
