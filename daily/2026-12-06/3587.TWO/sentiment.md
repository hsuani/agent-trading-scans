# Sentiment — 3587.TWO as of 2026-12-06

> 資料品質警示: 本次執行日為 2026-12-05, 報告日期 2026-12-06 為未來日期, 資料僅能反映 2026-12-05 當下可取得的內容。
> Yahoo Finance cookie/crumb 取得失敗 (ConnectionError), `recommendations`、`rec_summary`、`insider` 皆回傳空陣列, 無法判定是「無資料」或「抓取失敗」。
> Reddit 兩個 subreddit 的 JSON 端點與 StockTwits API 均無法連線 (StockTwits 網域解析失敗)。本報告僅有部分來源。

## Analyst consensus
無法取得。`rec_summary` 與 `recommendations` 皆為空 (疑似 Yahoo 連線失敗)。買進 / 持有 / 賣出分布: 未知。近期升降評等與目標價變動: 未知。
網路搜尋 (Stock Alarm) 的分析師頁面對 3587.TWO 也未顯示評等或目標價, 與空資料結果一致, 但無法確認是否真的無覆蓋。
補充: 外部頁面 (stockanalysis.com) 市值約 TWD 143.5 億 (即 TWD 14.35 billion), Beta 約 0.41, 該頁面日期早於 2026-12, 僅供參考, 未經交易所資料複核。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法抓取 (WebFetch 被拒絕)。無樣本貼文, 無法判斷語氣或討論量。
- StockTwits: API 網域無法解析, 無法取得。
- X / 新聞: 網路搜尋未找到 2026-12 當月的散戶意見或評論, 僅找到股票統計網站的舊快照。
- 討論量: 無法評估 (相對於一般水準未知)。
- 語氣傾向: 無資料, 無法判定 bullish / bearish / mixed。
- 主題: 無法提取。

## Insider activity
Net 6mo: 無法計算。`insider` 回傳空陣列, 無法區分「未申報」與「抓取失敗」。
Notable: 無。

## Ownership shifts
- 內部人持股比例 (insidersPercentHeld): 27.22%
- 機構持股比例 (institutionsPercentHeld): 8.49%
- 機構持股占浮動股比例 (institutionsFloatPercentHeld): 11.66%
- 機構家數 (institutionsCount): 16
- 解讀: 內部人持股高、機構持股低, 浮動股偏少, 股權集中於大股東 / 內部人。目前只有單一時點快照, 無法判斷持股趨勢 (增加或減少)。

## Net sentiment score
Composite: **neutral (信心: 低)**。
理由: 分析師與散戶兩大維度皆無有效資料, 無法形成方向性判斷。僅有的結構資訊 (內部人持股高、機構覆蓋少) 不構成情緒訊號。

Divergence flag: **無法判定 (否)** — 因分析師與散戶兩側皆缺資料, 無法比較是否背離。

## 待補資料 (建議下一輪重試)
1. Yahoo Finance 連線恢復後, 重跑 `pipeline/tools/yf 3587.TWO rec_summary`、`recommendations`、`insider`。
2. Reddit JSON 端點需允許網域, 或改用其他來源。
3. StockTwits (api.stocktwits.com) 需在 session 網路設定中允許, 才能取得訊息流。
4. 建議以臺灣證券櫃買中心 (TPEx) 公開資訊觀測站核對 3587 近六個月董監事持股申報 (內部人交易的權威來源)。

SENTIMENT REPORT COMPLETE
