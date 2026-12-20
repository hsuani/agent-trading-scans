# Sentiment — 6515.TW (穎崴) as of 2026-12-20

注意：本次未能寫入 daily/2026-12-20/6515.TW/sentiment.md（原始子代理回報寫入失敗，由上游補存）。Reddit、StockTwits 無法取得，零售情緒僅有間接來源，置信度低。

## Analyst consensus
yfinance rec_summary（0m）：12 家（4 strongBuy / 8 buy / 0 hold / 0 sell），即 100% 買進。WebSearch 摘要則提到 10 家買進，家數來源不一致，以 yfinance 為準。
- 歷史評級（recommendations）：近 0 至 -2 個月皆為 4 strongBuy + 8 buy；-3 個月為 4 + 7，即近期多一家由非買進轉為買進。yfinance 回傳未附日期，無法確認實際轉換日期。
- 目標價：WebSearch 來源顯示平均目標價約 12,112 TWD（9 至 10 家）或 12,534 TWD，數字來源不一，且未標明更新時間。
- 近期動向：一則報導指美系券商上修 2025-2027 EPS 並調升目標價（日期不明）。12 月內無可確認的新評級變動。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：抓取被擋（連線遭拒），無法取得樣本與情緒比例。
- StockTwits：DNS 解析失敗，api.stocktwits.com 需在 session 網路設定中放行後才能重試。
- X / 新聞輿情：WebSearch 僅找到股價與評級彙整頁（investing.com、stockanalysis、goodinfo、udn、uanalyze），沒有可辨識的零售貼文。
- 媒體與法人敘事（偏正面）：法說會對測試介面中長期展望樂觀；仁武新廠預計 2027 Q1 完工；自製探針月產能 2027 年底增逾 2 倍。
- 營收：2025 年 12 月營收 9.28 億 TWD（年增 103.79%），2025 全年 78.57 億 TWD（年增 35.51%）。uanalyze 報導指測試介面族群第四季營收開始分化，穎崴低於前季，受產品組合與客戶專案時程影響。
- 聲量：無法量化與常態比較（來源缺失）。
- 主要主題（由媒體與法人文章歸納，非零售貼文）：AI / HPC 需求、探針卡與測試介面產能擴張、月營收波動、高檔震盪。

## Insider activity
yfinance insider 回傳空陣列。這代表資料缺漏或無申報紀錄，無法區分，故不計為淨買賣為零。
- 淨額（6 個月）：資料不可得。
- major_holders：內部人持股約 29.3%（insidersPercentHeld），機構持股約 24.4%，機構家數 123。持股比例可用，但內部人是否有近期增減持無法判斷。

## Ownership shifts
- 機構持股占比 24.4%（占浮動股數約 34.6%），機構家數 123。
- 無時間序列，無法判斷集中度趨勢。
- 一份 goodinfo 舊快照（約 11/30）：外資連賣 5 日、投信買超 42 張、自營商由賣轉買。此為過期資料，僅供參考。

## Price data conflict（重要）
- investing.com 頁面顯示 3,175 TWD（標示 12.12.2026，前收 3,525 TWD，單日跌幅明顯）。
- 另一頁面提及 2026 年中約 6,250 TWD。
- 兩者差距約一半，來源日期不一致，無法確認 12 月股價走勢。下游若使用價格、目標價上行空間或市值，需先核對。
- 技術訊號互相矛盾：一頁為 Buy，一頁為 Strong Sell，另一頁為 Neutral（6 買 / 6 賣）。
- 下次財報日：2027-03-03（依 investing.com）。

## Net sentiment score
Composite：**偏正面（bullish lean）**，置信度 **低**。
- 分析師面：強正面（100% 買進，目標價大幅高於 3,175 TWD 的報價）。
- 零售面：無可用資料，不能判定。
- 內部人面：無資料。
- 唯一可用的情緒來源是分析師評級，且其價格基準與股價資料互相矛盾，因此 composite 置信度低。

Divergence flag：**無法判定**。缺乏可用的零售資料，無法確認零售與分析師是否背離。待 Reddit 或 StockTwits 可用後應重新檢查。

## 資料缺口與後續
1. Reddit 與 StockTwits 無法存取（StockTwits 需放行 api.stocktwits.com）。
2. yfinance insider 為空，需確認是否為資料缺漏。
3. 股價來源衝突（3,175 vs 約 6,250 TWD），需以交易所或可靠行情確認。
4. 評級家數與目標價來源不一致，需以原始券商報告核對。
5. Yahoo 與 TWSE 部分端點被 proxy 拒絕，yfinance 部分資料可能來自快取。

## Sources
- goodinfo 6515 個股頁
- investing.com 6515 consensus
- udn 法說會報導
- uanalyze 測試介面族群第四季
- stockanalysis 6515 forecast

SENTIMENT REPORT COMPLETE
