# Sentiment — 2449.TW (京元電) as of 2026-12-26

資料說明：本次僅使用 `pipeline/tools/yf` 與 WebSearch。Yahoo 端點經 agent proxy 回傳 403，`recommendations`/`rec_summary` 有回傳，但 `insider` 回傳空陣列，視為 DATA_UNAVAILABLE。Reddit、StockTwits 依本次範圍未查詢，標示 DATA_UNAVAILABLE。

## Analyst consensus
目前 17 家：5 strongBuy + 12 buy，0 hold，0 sell（rec_summary 0m 期間）。

近三個月家數變化（單位：家）：

| 期間 | strongBuy | buy | hold | sell | 合計 |
|---|---|---|---|---|---|
| -3m | 4 | 11 | 0 | 0 | 15 |
| -2m | 5 | 11 | 0 | 0 | 16 |
| -1m | 5 | 11 | 0 | 0 | 16 |
| 0m | 5 | 12 | 0 | 0 | 17 |

Recent moves: 近三個月淨增 2 家買進評等，未見降評或 hold/sell 出現。逐筆升降評紀錄與目標價：DATA_UNAVAILABLE（yf `recommendations` 僅回傳月度彙總）。

## Retail social
- Reddit: DATA_UNAVAILABLE（本次未查詢）
- StockTwits / X: DATA_UNAVAILABLE（StockTwits 未查詢；X 無直接結果，僅有下列新聞與研究報告類文章）
- 替代來源（WebSearch，Taiwanese financial sites）：偏保守。12 月 17 日一篇研究報告指出公司規劃新台幣 234 億元現金增資，流通股數約增 11.7%、EPS 約稀釋 10.5%，短期壓抑股價；但仍認為中長期 AI 測試成長趨勢不變。
- 聲量：無可比基準，無法量化。
- Themes（來自上述文章，非社群原文）：
  - 增資稀釋與承銷供給壓力（主要負面）
  - 營收動能強：11 月營收約 44.7 億元，年增約 35.8%；1–11 月累計年增約 33.8%
  - 3Q26 毛利率 37.55%，基本 EPS 2.06 元
  - AI 與高效能運算測試需求（正面，長期敘事）
  - 12 月 21 日起自臺灣 50 指數剔除，同批納入中型 100 指數（指數調整壓力）
- 價格與估值（次級來源，日期不完全一致）：2026-12-18 收盤 171.00 元，P/E 約 22.71x，P/B 約 3.34x。

## Insider activity
Net 6mo: DATA_UNAVAILABLE（yf `insider` 回傳空陣列，無法區分「無交易」與「抓取失敗」，不宜解讀為零交易）。
Notable: 無可驗證資料。

Ownership snapshot（yf `major_holders`，單一時點，無趨勢）：
- 內部人持股 8.83%
- 機構持股 35.83%（佔流通股 39.31%）
- 機構家數 227
- 機構持股趨勢：DATA_UNAVAILABLE（僅單一快照）

## Net sentiment score
Composite: **neutral**（信心：低）

- 分析師面：偏多（17 買 / 0 持有 / 0 賣，近三月淨增）。
- 媒體與研究面：短期偏空，主因增資稀釋與指數調整；中長期維持 AI 測試成長敘事。
- 散戶與內部人面：無資料，無法納入評分。
- 因缺少社群與內部人資料，綜合判斷以分析師與新聞為主，信心降為低。

Divergence flag: **yes**（有條件）。分析師評等全面買進，與研究報告/新聞所指的短期負面（增資稀釋）方向不同。注意：此處「散戶傾向」的替代來源為新聞與研究報告，並非社群原始聲量，僅能作為方向性參考。

SENTIMENT REPORT COMPLETE
