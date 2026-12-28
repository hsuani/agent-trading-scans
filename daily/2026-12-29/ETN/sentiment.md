# Sentiment — ETN as of 2026-12-29

> 資料註記：系統日期為 2026-12-28，本報告依指示標示為 2026-12-29。yf 快取與新聞快照多為 2026 年中至 12 月中資料，部分來源日期不明，已於各段標註。Reddit 與 StockTwits 無法連線，散戶面為 DATA_UNAVAILABLE。

## Analyst consensus

28 家分析師（yf rec_summary，期間 0m）：5 Strong Buy / 15 Buy / 8 Hold / 0 Sell / 0 Strong Sell。買方占比（Strong Buy + Buy）71%（20/28），Hold 占 29%，無賣出評等。

近四期評等分布（yf recommendations）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買方占比（SB+B）|
|---|---|---|---|---|---|---|
| -3m | 5 | 18 | 4 | 0 | 1 | 82%（23/28）|
| -2m | 5 | 18 | 4 | 0 | 1 | 82%（23/28）|
| -1m | 5 | 17 | 6 | 0 | 0 | 79%（22/28）|
| 0m | 5 | 15 | 8 | 0 | 0 | 71%（20/28）|

Recent moves:
- 買方占比三期下滑（82% → 71%），Hold 由 4 增至 8，屬於逐步轉保守，並非評等集體翻轉。
- JPMorgan 降評至 Hold，日期 2026-11-18（來源：Investing.com 共識頁，單一來源，未交叉驗證；與 yf 期間計數中 Buy 由 17 降至 15 方向一致）。
- 個別券商升降評明細：yf recommendations 只提供期間計數，未提供逐筆變動，列為 DATA_UNAVAILABLE。
- 目標價：Longbridge 週報（截至 2026-12-17，29 家機構）稱目標價區間約 USD 333 至 USD 556；共識目標價均值 DATA_UNAVAILABLE。
- 股價快照不一致：Investing.com 頁（約 2026-12 初）顯示股價約 USD 319.93、52 週區間約 USD 301 至 478；另一快照顯示 Q3 營收 USD 8.9B（+28% YoY）、盤前股價 USD 385.43。兩者日期不明，不可直接比較。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 回報無法連線 www.reddit.com，未再重試。無法取得樣本貼文、討論熱度與散戶傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 解析失敗，疑為 session 網路白名單未開放；需於 session 網路設定允許該主機後才能重試。
- X / 新聞：WebSearch 共執行兩次，結果以分析師共識與財經評論文章為主（Yahoo Finance、Barchart、Investing.com、Longbridge、Zacks），未找到可辨識的散戶貼文。
- 討論量（相對於常態）：DATA_UNAVAILABLE，無法估算提及次數。
- 散戶傾向：DATA_UNAVAILABLE，無法判定偏多或偏空。
- 主題（取自財經新聞，非散戶來源，僅供參考）：
  - 估值偏高是最常被提及的保留理由。Longbridge 週報指出股價相對大盤偏弱，反映對估值偏高工業股的謹慎。
  - 資料中心與電力基建需求帶動營收成長，Q3 營收 +28% YoY 為主要正面論點。
  - 2026 年中快照顯示股價 YTD 約 +41.8%，明顯優於 SPX 的 +13.7%（時點較早，可能與年底不符）。
  - 代表性標題（≤15 字）：「this week, most brokers rate it buy」（Longbridge 週報標題）。

## Insider activity

Net 6mo（2026-06-29 至 2026-12-29，僅計公開市場買賣，不含授予與行使衍生性證券）：USD M 買入 0.91 / 賣出 8.49 / 淨額 -7.58。

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額 USD M |
|---|---|---|---|---|---|
| 2026-11-25 | Trabacchin Andrea | Officer | 買入 @ USD 305.61 | 1,650 | 0.50 |
| 2026-11-20 | Foster David B | Officer | 買入 @ USD 323.60 | 150 | 0.05 |
| 2026-11-20 | Ruiz Sternadt Paulo | Officer and Director | 買入 @ USD 322.63 | 300 | 0.10 |
| 2026-11-16 | Foster David B | Officer | 買入 @ USD 346.24 | 200 | 0.07 |
| 2026-11-16 | Johnson Gerald | Director | 買入 @ USD 338.82 | 300 | 0.10 |
| 2026-08-13 | Johnson Gerald | Director | 買入 @ USD 455.90–469.93 | 200 | 0.09 |
| 2026-08-11 | Monesmith Heath B | Officer | 賣出 @ USD 458.04 | 18,036 | 8.26 |
| 2026-08-04 | Wadecki Adam A. | Officer | 賣出 @ USD 440.54 | 525 | 0.23 |

重點觀察：
- Monesmith Heath B（Officer）2026-08-11 賣出 18,036 股，約 USD 8.26M，為窗口內最大單筆。同日另有 20,041 股衍生性證券行使，未計入買賣總額。
- 2026-11-16 至 11-25 期間，4 位內部人（Trabacchin、Foster、Ruiz Sternadt、Johnson）以公開市場買入，5 筆合計約 USD 0.82M，買價約 USD 305 至 346。
- Johnson Gerald（Director）近 16 個月內多次買入（2025-08、2025-10、2025-11、2026-05、2026-08、2026-11，共 6 次），屬持續性買方，但單筆金額小。
- 價格落差：Aug 賣出價 USD 440 至 458，Nov 買入價 USD 305 至 346，相差約 25% 至 35%。此價格差來自 yf 交易紀錄，未與即時報價核對。
- 窗口內無 12 月交易紀錄。
- 職位標示：yf Position 欄位在窗口內僅標示 Officer 與 Director，未標示 CEO 或 CFO，故無法直接判定 C 級高管的交易方向。賣出方皆為 Officer；買入方含 Officer 與 Director。

Ownership shifts（yf major_holders）：insidersPercentHeld 0.14%；institutionsPercentHeld 88.6%；institutionsCount 3,595。僅有單一時點快照，機構持股增減趨勢 DATA_UNAVAILABLE。

## Net sentiment score

Composite: **中性偏多（neutral-to-bullish），信心中低**

- 分析師面（權重高）：偏多。71% 買方、無賣出評等；但買方占比三期下滑、Hold 增加、JPMorgan 降評，轉保守趨勢明確。
- 內部人面：偏中性（分歧）。6 個月淨賣 USD 7.58M，主要來自 2026-08 單一賣出；2026-11 的公開市場買入群聚屬偏多訊號，且買價低於前期賣價。
- 散戶面：DATA_UNAVAILABLE，未納入評分。
- 信心中低的原因：散戶來源全部缺失，股價快照日期不一致，升降評明細與目標價均值缺失。

Divergence flag: 否（無法判定）。分析師面偏多、內部人面中性，兩者方向未明顯相反；但散戶面缺失，無法評估散戶與分析師是否背離。

## 資料缺口
- Reddit、StockTwits：連線受限，DATA_UNAVAILABLE。
- 逐筆分析師升降評與共識目標價均值：DATA_UNAVAILABLE。
- 機構持股時間序列：DATA_UNAVAILABLE。
- 散戶討論量與傾向：DATA_UNAVAILABLE。

SENTIMENT REPORT COMPLETE
