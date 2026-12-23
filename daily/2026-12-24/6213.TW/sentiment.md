# Sentiment — 6213.TW（聯茂）as of 2026-12-24

資料狀態：部分 DATA_UNAVAILABLE。Yahoo Finance 端點在本次執行被 proxy 擋下（403），`insider` 與 `inst_holders` 回傳空陣列，`rec_summary` 與 `recommendations` 可能來自快取，無法確認擷取時間。Reddit 與 StockTwits 本次未取得可用內容。

## Analyst consensus

以 `rec_summary`（期間 0m）計：強力買入 3 / 買入 5 / 持有 1 / 賣出 1 / 強力賣出 0，共 10 家。

| 欄位 | 數值 |
|---|---|
| 買入合計（strongBuy + buy） | 8 家 |
| 持有 | 1 家 |
| 賣出合計（sell + strongSell） | 1 家 |
| %BUY | 80%（8 / 10） |
| 對照約 3 個月前（-3m）%BUY | 78%（7 / 9） |

近期變化：評級分布在 -2m 至 -1m 之間由 4 買 / 1 持 / 1 賣（共 9 家）變為 5 買 / 1 持 / 1 賣（共 10 家），即新增一家買入評級。`recommendations` 只有彙總計數，沒有個別券商的升降評等與目標價變動紀錄，因此無法確認目標價調整。結論：分析師偏多，且幾乎沒有賣方評級變動，但樣本只有 10 家，單一評級變動就會明顯改變比例。

## Institutional flow

`major_holders` 提供的持股結構（無歷史序列）：

| 指標 | 數值 |
|---|---|
| 內部人持股（insidersPercentHeld） | 37.6% |
| 機構持股占已發行股數（institutionsPercentHeld） | 9.7% |
| 機構持股占流通股數（institutionsFloatPercentHeld） | 15.5% |
| 機構家數（institutionsCount） | 59 |

`inst_holders` 回傳空陣列，無法取得機構名單與季度增減。外部新聞摘要提到近期外資賣超、投信偶有買超，但這些是不同日期的快照，無法對照成完整的資金流向趨勢。機構持股占比低（不到一成）而內部人持股高，代表籌碼集中於內部人與大股東，機構面的分散度低。

## Insider activity

DATA_UNAVAILABLE。`insider` 回傳空陣列，本次無法計算近 6 個月淨買賣金額，也無法判斷 CEO / CFO 或其他董監事的交易方向。上面的 37.6% 是持股比例，不是交易紀錄，不能當作內部人買賣訊號。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次未取得。WebSearch 沒有回傳 Reddit 討論串，這裡不做推論。
- StockTwits / X：StockTwits 不在本次可用範圍。WebSearch 也沒有找到 X 上的可用貼文。
- 台灣股市討論區：CMoney 股市討論區的平台摘要顯示多空拉扯，有人看好主力回補後股價再上漲，也有人認為股價承壓、建議換股，整體偏謹慎。這是平台彙整內容，沒有標註日期，不代表完整留言。
- 聲量：無法量化。搜尋結果中的討論內容以平台摘要為主，沒有可比對的提及次數。
- 股價與處置狀態（來源日期不一，未能對齊）：
  - 證交所曾因本益比偏高將聯茂列為注意股，理由為 2026-10-28 本益比 120.62。
  - 有一則快照提到 11/05 股價因「PCB 利空」等因素雙觸跌停，另一則提到 12/07 因集中交易市場注意交易資訊而公告。
  - 有一則快照列出 27 日收盤 746 元，另一則列出 11/06 約 496 元，兩者時間點與價格不一致，本報告不採用。
- 主要題材（從搜尋摘要歸納，樣本少）：
  - 估值偏高（本益比與股價淨值比被視為風險）
  - 外資賣壓與法人買賣超
  - 股價波動與注意股、處置股風險
  - 獲利大增後的短線追價與獲利了結（09/24 有「獲利強增爆量鎖漲停」報導）
- 限制：搜尋結果最新只到 2026 年 11 月前後，沒有 2026 年 12 月的討論內容，與分析日期 2026-12-24 有明顯落差，零售情緒只能視為過時參考。

代表性句子（僅示意，已縮寫）：「快換股操作」「不要再拖這份了」，來源為平台摘要中的留言歸納，非原始貼文。

Retail tilt：偏謹慎 / 偏空（信心低）。

## Net sentiment score

- 分析師面：偏多（80% BUY，評級穩定）。信心中等，樣本僅 10 家。
- 內部人面：DATA_UNAVAILABLE。
- 機構面：無法判讀趨勢，僅知持股結構。
- 零售面：偏謹慎（信心低，資料過時且樣本少）。
- Composite：中性偏多（信心低）。分析師訊號偏多，但缺乏內部人與機構流向資料，零售訊號也不完整。

Divergence flag：是。分析師偏多，零售摘要偏謹慎，兩者方向相反。這個落差可能有參考價值，但目前資料的時間差與樣本量都不足，不能當成確定訊號。

## 資料來源

- Yahoo Finance 相關 `yf` 工具（rec_summary、recommendations、major_holders）：部分取得，insider 與 inst_holders 為空
- WebSearch 1：[CMoney 股市討論區](https://www.cmoney.tw/forum/stock/6213?tab=column)、[Wantgoo 新聞](https://www.wantgoo.com/stock/6213/news?page=-3)、[中時財經 2026-10-29](https://wantrich.chinatimes.com/news/20261029900069-420101)、[中時財經 2026-10-27](https://wantrich.chinatimes.com/news/20261027900070-420101)
- WebSearch 2：[Goodinfo 個股頁](https://goodinfo.tw/tw/StockDetail.asp?STOCK_ID=6213)、[Yahoo 股市新聞](https://tw.stock.yahoo.com/quote/6213/news)、[Investing.com 聯茂](https://hk.investing.com/equities/iteq)

摘要：6213.TW 分析師 80% BUY（8/10），評級穩定；內部人交易與機構名單 DATA_UNAVAILABLE；零售情緒偏謹慎但資料停在 2026 年 11 月前後，信心低；綜合為中性偏多、信心低，分析師與零售方向分歧。

SENTIMENT REPORT COMPLETE
