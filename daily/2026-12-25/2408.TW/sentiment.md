# Sentiment — 2408.TW (南亞科) as of 2026-12-25

## Analyst consensus
目前 rec_summary：Strong Buy 4 / Buy 8 / Hold 2 / Sell 1 / Strong Sell 0（合計 15 家）。即 Buy 系 12 家、Hold 2 家、Sell 1 家。

近期變化（對比 -1m 快照）：Hold 由 1 增為 2，Buy 與 Strong Buy 不變，Sell 不變。過去 -3m 為 Buy 7 / Hold 0 / Sell 1，Strong Buy 4 不變。整體看，共識仍偏多，但分歧數量略增。工具未提供券商名稱與目標價變動，因此無法確認是哪家改評、或目標價方向。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：未直接抓取（依任務限制不 WebFetch 財經頁面），DATA_UNAVAILABLE。
- StockTwits：未抓取，DATA_UNAVAILABLE（同上）。
- PTT / CMoney / 新聞轉載（WebSearch 取得）：
  - 12 月 PTT 或 Dcard 原文未能直接取得，只看到新聞與股市討論彙整。
  - CMoney 股市社群 AI 情緒彙整顯示多空並存，偏向觀望與風險控管。這是平台自動摘要，不代表留言比例。
  - 較早的 PTT 多方文章（6、7 月）強調 DRAM 缺貨與 AI 伺服器需求，屬於較舊資料，權重低。
  - 8 月一篇報導指出市場最大分歧在於股價是否跑在基本面之前。
- 聲量：無法量化，僅能定性判斷。12 月有明顯討論集中於股價單日大跌與資本支出公告，屬於事件驅動聲量，非持續性高熱度。
- 語氣：混合偏保留（mixed-to-cautious）。
- 代表性觀點（≤15 字引述）：
  - 「營收走高、股價拉回，兩件事可以同時成立」（新聞分析語氣）
  - 「提早投資也有風險」（新聞分析語氣）
- 主要主題：
  1. 3,028 億元明年資本支出上限（相較今年 697 億元，約 4.34 倍）是否過度擴張
  2. 美光提及消費需求降溫，對記憶體報價的風險
  3. 估值偏低（本益比約 5.49 倍）與股價拉回的對比
  4. 第三季毛利率約 85.7%、11 月營收約 473.28 億元（年增約 365%）的基本面亮點
  5. 2027/01/13 法說會為下一個催化事件

## Insider activity
Net 6mo: 資料不可得（insider 工具回傳空陣列，無交易明細）。TWSE 公開資料因代理網路限制無法查詢，DATA_UNAVAILABLE。因此無法判斷 CEO / CFO 或其他董監事的買賣方向與金額。

## Ownership shifts
- insidersPercentHeld：51.66%（Yahoo 分類，通常包含大股東與關係人持股，數值偏高）
- institutionsPercentHeld：15.21%；institutionsFloatPercentHeld：31.46%
- institutionsCount：250
- 趨勢：工具只提供單一快照，無歷史序列，無法判斷機構集中度是增加或減少。標記為趨勢 DATA_UNAVAILABLE。

## Data quality notes
- 股價資料不一致：來源一提到 12/15 收盤 278.50 元；12/18 收盤下跌 8.98% 收在 289 元。若 12/18 跌 8.98% 且收在 289 元，前一日收盤應約 317.5 元，與 278.50 元矛盾。此處不採用任何單一股價作為確定值，應以交易所資料核對。
- 估值數字來源：本益比 5.49 倍來自媒體引述證交所數據；2027 EPS 119.26 元為單一券商（台新投顧）假設，不是公司財測。
- 搜尋結果中有部分舊文章（2026 年初、6 至 8 月）參考價值較低。

## Net sentiment score
Composite: 偏多但信心中低（bullish-leaning, medium-low confidence）。
- 分析師面：偏多（Buy 系 12 / 15）。
- 散戶面：混合偏保留，且聲量集中於 12 月的股價大跌與資本支出事件。
- 內部人與 Reddit / StockTwits 缺資料，降低整體信心。

Divergence flag: 部分（mild）— 分析師偏多，但散戶與新聞評論偏保留，焦點在資本支出風險與股價拉回。方向上並非完全相反，屬於「基本面強、風險敘事分歧」的型態。

SENTIMENT REPORT COMPLETE
