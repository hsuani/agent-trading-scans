# Sentiment — 8046.TW (南電) as of 2026-12-24

> 資料說明：系統今日日期為 2026-12-23，分析基準日為 2026-12-24，屬於未來日期，部分資料無法與當日行情對齊。Yahoo 相關端點多數遭代理阻擋（HTTP 403），rec_summary 疑似使用快取。社群搜尋結果集中於 2026 年 1 月至 8 月，缺少年底資料。

## 資料可用性

| 來源 | 狀態 | 備註 |
|---|---|---|
| yf rec_summary | 可用，疑似快取 | 四個期間數字完全相同 |
| yf recommendations（歷史評等變動） | 未取得 | 未在本次指定範圍內，未執行 |
| yf insider | DATA_UNAVAILABLE | 回傳空陣列，無法確認為零交易或資料缺漏 |
| yf major_holders | 部分可用 | 只有比例快照，無趨勢 |
| yf inst_holders | DATA_UNAVAILABLE | Yahoo 端點遭代理 403，回傳空陣列 |
| Reddit / StockTwits | 未使用 | 依指示改以 WebSearch 取得社群資料 |
| WebSearch（社群與新聞） | 可用，時效偏舊 | 來源為 2026 年 1 月至 8 月的文章 |

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | %BUY（含 Strong Buy） |
|---|---|---|---|---|---|---|
| 0m（當期） | 3 | 10 | 1 | 0 | 0 | 92.9%（13/14） |
| -1m | 3 | 10 | 1 | 0 | 0 | 92.9%（13/14） |
| -2m | 3 | 10 | 1 | 0 | 0 | 92.9%（13/14） |
| -3m | 3 | 10 | 1 | 0 | 0 | 92.9%（13/14） |

共 14 家分析師覆蓋，14 家中 13 家給予買進或強力買進，1 家持有，0 家賣出。四個期間數字完全相同，代表本次未取得真正的評等變動，不能判斷近期升降評等趨勢。

由搜尋結果得知的個別券商動態（時間為 2026 年，非本次 yf 資料）：
- 中信投顧（1 月）：買進，合理股價 330 元（TWD）。
- 摩根士丹利與花旗（Citi）：優於大盤，目標價上調至 1,550 元（TWD）。
- 注意：330 元與 1,550 元的目標價差距很大，兩者發布時點不同，無法直接比較，也無法確認是否為同一時點的共識。

## Institutional flow

- 機構持股比例快照：institutionsPercentHeld 約 16.6%，institutionsFloatPercentHeld 約 42.8%，機構家數 153 家。
- 內部人持股比例約 61.1%，顯示股權高度集中（可能為大股東或家族持股，需另行確認）。
- 機構持股變動趨勢：DATA_UNAVAILABLE（inst_holders 端點遭阻擋，無法比較前後期）。
- 搜尋結果提及 8 月底三大法人近期偏空，股價高檔震盪。此為媒體描述，無具體買賣超金額可核對。

## Retail social

- Reddit：本次未抓取（依指示改用 WebSearch）。DATA_UNAVAILABLE。
- StockTwits / X：本次未取得直接貼文。以下為 WebSearch 摘要的媒體與論壇觀點，非社群原文統計。
- 聲量：無法量化與常態比較的提及數。
- 語氣傾向：偏多為主，但有明顯的估值疑慮聲音。
  - 樂觀面：ABF 載板供需缺口、800G 與 ASIC 需求、載板漲價效益。引述：「2026–2027 年將進入新一輪獲利擴張期」（媒體轉述的樂觀派觀點）。
  - 保守面：以最樂觀 EPS 估算，千元以上股價前瞻 P/E 約 70–80 倍，市場可能已提前反映。
- 主要主題：
  1. ABF 載板景氣反轉與供需缺口
  2. AI ASIC 與 800G 需求拉動
  3. 估值偏高（前瞻 P/E）與 2026 年資本支出創高帶來的風險
  4. 三大法人籌碼變化
- 基本面補充（搜尋結果）：2026 年第二季合併營收 135.75 億元（TWD），年增 41.66%；毛利率與營益率為近 13 季新高。6 月股價曾於 7 月 9 日漲停至 1,215 元（TWD）。

## Insider activity

Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，無法確認買進或賣出金額，也無法判斷是否為零交易）。

Notable: 無可確認的內部人交易紀錄。

## Net sentiment score

Composite: 偏多（bullish），信心度中低。

理由：
- 分析師評等高度集中於買進（%BUY 92.9%），但評等數字在四個期間完全相同，可能為舊快取，時效性存疑。
- 社群與媒體語氣偏多，但時間集中於 2026 年上半年，與分析基準日（2026-12-24）相距甚遠。
- 內部人與機構流向無有效資料，無法交叉驗證。
- 估值爭議存在，多空分歧明顯。

Divergence flag: 不明確。分析師端偏多，社群端亦偏多，兩者方向一致，但社群樣本過舊，且含有估值保守派的聲音，不宜視為強烈背離。若取得近期（11 至 12 月）的社群資料，應重新評估是否出現與分析師相反的語氣。

## 待補資料

1. 取得最新 recommendations 歷史，確認近 3 至 6 個月是否有評等調升或調降。
2. 補齊 insider 與 inst_holders 資料（待代理放行 Yahoo 端點或改用其他來源）。
3. 補抓 Reddit（r/stocks、r/taiwanstock 等）與 StockTwits 近期貼文，以確認年底語氣。

Sources:
- [statementdog 南電 8046 分析](https://statementdog.com/analysis/8046)
- [經濟日報 ABF 景氣反轉文](https://money.udn.com/money/amp/story/5607/9344938)
- [中時 2026 年 8 月報導](https://wantrich.chinatimes.com/news/20260827900319-420101)
- [科技新報 2026 年 1 月財報](https://finance.technews.tw/2026/02/03/n-p-c-8046-202601-financial-report/)
- [Yahoo 股市 8046 比較頁](https://tw.stock.yahoo.com/quote/8046.TW/compare)

SENTIMENT REPORT COMPLETE
