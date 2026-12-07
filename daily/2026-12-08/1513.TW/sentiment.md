# Sentiment — 1513.TW (中興電) as of 2026-12-08

## Analyst consensus
rec_summary（yf）: 8 家分析師，1 strong buy / 6 buy / 1 hold / 0 sell / 0 strong sell，即 7/8 為買進以上，0 家賣出。
近三個月（0m / -1m / -2m）分布完全相同，代表近期沒有可見的評等變動。
recommendations 工具回傳的是彙總期間分布，不是逐筆升降評等紀錄，因此無法列出具體 upgrade/downgrade 日期。
Investing.com 快照（未註明日期）: 7 buy / 1 hold / 0 sell，平均 12 個月目標價 185.5 TWD；Citi 買進、目標價 200 TWD。快照中的股價為 166 TWD，但日期不明，不可當作 12/08 價格。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）: 無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com"，兩個來源均失敗。另外，這兩個子版以英文為主，對台股個股的覆蓋本來就有限。
- StockTwits / X: 無法取得。api.stocktwits.com 無法解析（DNS 失敗，疑似不在本 session 允許網域內）。需由使用者於 session 網路設定中允許該網域後才能重試。
- 台灣散戶留言（Histock 等）: 有零星問答，例如「有機會挑戰前高65.9嗎？」與「現在適合進場嗎？」，觀點分歧，日期不明，樣本量太小，只能作為參考。PTT 股票版未取得資料。
- 聲量: 無法量化，無法與平時基準比較。
- 主要題材（來自新聞標題，非社群貼文）: (1) 重電超級循環、AI 基礎建設與美國電網升級；(2) 上半年獲利年增逾二成，EPS 4.5 元為同期新高；(3) 在手訂單逾 400 億元；(4) GIS 設備獲晶圓大廠認證，Q4 出貨成長。
- 估值參考: 2026/07/21 股價 162.5 TWD，本益比 19.74（玩股網）。
- 股價資料不一致: StatementDog 顯示 11/06 收盤 138.5 TWD；Investing.com 快照 166 TWD；Investing.com 52 週區間 142.5–201 TWD。三者日期不同，無法確定 12/08 的現價。

## Insider activity
Net 6mo: 無法確認。yf insider 回傳空陣列 []，這可能代表無申報、也可能是資料缺漏，不能直接解讀為零交易。
補充（Goodinfo，截至 2026/09）: 全體董監持有 53,212 張，持股比例 10.6%，當月增減為 0。質押 12,191 張，質押比例 22.9%。
質押比例 22.9% 是需要注意的風險點，但沒有找到 CEO/CFO 具體買賣的申報資料，因此無法列出 name / title / 交易。
2026/05 底至 07 初的董監持股比例維持 10.58%（HiStock）。

## Ownership shifts
- yf major_holders: 內部人持股 19.9%；機構持股 14.1%（流通股中占 17.7%）；機構家數 56。
- 只有單一時點快照，無時間序列，無法判斷機構集中度是上升還是下降。

## Net sentiment score
Composite: **偏多（analyst 端）/ 散戶端無法判定 / 內部人端無資料**。整體評為 bullish-leaning neutral，信心度低到中。
- 分析師: 強烈偏多。7/8 買進以上，0 賣出，目標價高於多數快照價格。但評等近三個月無變動，屬於穩定而非加速的共識。
- 散戶: 無可靠樣本，無法判斷。
- 內部人: 無資料。質押 22.9% 為結構性風險，需另行查核。

Divergence flag: **無法判定**。散戶端資料不足，無法確認 retail 與 analyst 是否反向。

## Data gaps（需補查）
1. Reddit: 來源封鎖，需另尋可用管道。
2. StockTwits: DNS 無法解析，需使用者允許網域。
3. PTT 股票版: 未取得。
4. 內部人申報: yf 回傳空值，應直接查公開資訊觀測站「董監事持股轉讓申報」以確認。
5. 股價與目標價日期: 需以 TWSE 或 Yahoo Finance Taiwan 核對 12/08 收盤價。
6. 營收數字單位（如 "7.53 billion"）未能驗證為 TWD，本報告未引用，避免單位錯誤。

SENTIMENT REPORT COMPLETE
