# Sentiment — 3711.TW 日月光投控 as of 2026-12-22

資料狀態: 分析師評級可用 (yf cache, 與 live 結果一致); 內部人交易 yf 回傳空陣列; Reddit 與 StockTwits 被網路限制擋下 (DATA_UNAVAILABLE); X/新聞僅 WebSearch 片段, 可信度低。

## Analyst consensus

19 家 (strongBuy 6 + buy 13), 0 hold / 0 sell / 0 strongSell。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 6 | 13 | 0 | 0 | 0 | 19 |
| -1m | 6 | 12 | 0 | 0 | 0 | 18 |
| -2m | 6 | 12 | 0 | 0 | 0 | 18 |
| -3m | 6 | 12 | 0 | 0 | 0 | 18 |

Recent moves: 過去四個月評級分布沒有變化, 只有當期 Buy 淨增 1 家 (12→13)。yf 只提供彙總計數, 沒有個別券商的升降評與目標價變動明細, 因此無法列出具體 upgrade / downgrade 事件。

目標價 (低可信度): stockanalysis.com 頁面 (日期 2026-06-23, 來源為 S&P Global 彙整 17 家) 顯示平均 $575.75, 最低 $350, 最高 $682。這是 6 個月前的 USD 數字, 且 TPE:3711 的計價基礎不明, 不作為評分依據。

## Retail social

- Reddit: DATA_UNAVAILABLE。r/stocks 搜尋被網路限制擋下, 無法取得討論串與情緒方向。
- StockTwits / X: StockTwits DATA_UNAVAILABLE (api.stocktwits.com 無法解析, 需於 session 網路設定中允許)。X 無獨立可靠樣本, 本次 WebSearch 未找到 2026-12 的散戶貼文。
- 聲量 (buzz volume): 無法量化, 不估計 mention count。
- 新聞面: WebSearch 找到的最近一則公司事件為 2026-12-09 發布的 11 月未經會計師查核營收公告, 但文中未取得數字, 不能據此判斷營收方向。
- 動能面 (非散戶情緒, 日期不明): TradingView 頁面顯示近一月約 +42%、近一年約 +299%, beta 約 1.74。這些數字沒有可靠日期, 只能當作背景參考。
- 價格基準互相矛盾: 不同來源顯示約 NT$304.5、NT$555、NT$662, 本報告不採用任何單一價格。
- Themes: 無可靠的散戶主題樣本。從新聞與分析師端可見的主軸是 AI / HPC 先進封裝需求 (與 yf 公司簡介一致), 但這是分析來源的敘述, 不是散戶原話。

## Insider activity

Net 6mo: 無法確認。yf insider 回傳空陣列, 這可能代表近六個月沒有交易, 也可能是台灣董監申報資料未納入 Yahoo 來源。台灣董監持股申報屬 MOPS 公開資訊, 本次無法存取。因此 "無資料" 不等於 "零交易"。

Notable: 無可判定的 CEO / CFO 或其他人員買賣紀錄。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 24.5%
- 機構持股 (institutionsPercentHeld): 34.2%; 占流通股比例 (float) 45.3%
- 機構家數: 451
- 注意: yf major_holders 只有單一快照, 沒有時間序列, 無法判斷機構集中度的增減趨勢。

## Net sentiment score

Composite: **偏多 (bullish), 信心低**。
- 分析師端: 偏多, 信心中等 (方向一致, 但目標價數據過時且計價不明)。
- 散戶端: 無資料 (Reddit / StockTwits 被擋, X 無可靠樣本), 不計入評分。
- 內部人端: 無資料, 不計入評分。
- 綜合信心低, 因為只有一條腿 (分析師) 有可用資料。

Divergence flag: **無法判定**。散戶端沒有資料, 所以無法確認散戶傾向是否與分析師傾向相反。若 Reddit / StockTwits 於後續可存取, 應優先補查這一項。

## Data gaps (補查建議)

1. 允許 api.stocktwits.com 與 Reddit 存取後重跑散戶端。
2. 以 MOPS 公開資訊查詢董監持股申報, 補上 6 個月內部人買賣淨額。
3. 取得 11 月營收數字與個別券商評級變動明細, 補強分析師端的時間序列。

SENTIMENT REPORT COMPLETE
