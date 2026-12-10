# Sentiment — PANW as of 2026-12-11

資料限制：yfinance 介面在本沙盒無法取得 Yahoo 即時資料，analyst/insider/holders 取自 repo 快取（prices/yf/）；WebSearch 結果多為 2025 年或無日期，未找到 2026-12 當月的社群與新聞資料。

## Analyst consensus

目前 55 家：10 Strong Buy / 34 Buy / 9 Hold / 1 Sell / 1 Strong Sell（買方 44、持有 9、賣方 2）。近三個月趨勢：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（目前） | 10 | 34 | 9 | 1 | 1 |
| -1m | 10 | 34 | 10 | 1 | 0 |
| -2m | 10 | 32 | 12 | 1 | 0 |
| -3m | 10 | 32 | 11 | 1 | 1 |

Recent moves：工具只提供彙總計數，無個別升降評等紀錄，因此無法列出具名 upgrade/downgrade（DATA_UNAVAILABLE）。近三個月 Hold 由 11 降到 9，買方合計由 42 升到 44，評等有小幅上移傾向。WebSearch 提及 JPMorgan 重申 Overweight、Jefferies 目標價 $450、BofA $420、JPMorgan $384，但來源無日期，不採信為當前數字。目標價共識：TipRanks 平均 $337.92、StockAnalysis 平均 $215.97，兩者差距大且與日期不明，且 $216 低於近期 $393–407 的內部人成交價，判定為過時資料，不採用。

## Retail social
- Reddit：AltIndex 聚合頁顯示 r/wallstreetbets、r/stocks、r/investing 合計約 20 則/日，較其近期均值高約 347%，情緒分數 65/100（中性）。原始貼文因 reddit.com 被阻擋無法直接抽樣，時間點不明。整體傾向：中性，討論量升溫。
- StockTwits / X：AltIndex 顯示 StockTwits 約 298 則/日，較三個月前下降約 70%，訂閱者約 38,634。另一 AltIndex 綜合頁（Reddit + StockTwits + 論壇）給 78/100 偏多。兩個數字日期不一致，且 StockTwits 原站無法直接存取。整體傾向：討論量降溫，但綜合情緒偏多。
- 量能判斷（定性）：Reddit 相對自身均值偏高；StockTwits 相對三個月前偏低。
- 代表性文字（WebSearch 標題，年份不明，僅供參考）："Palo Alto Stock Sparks Retail Chatter After Price-Target Hikes"。
- 主要主題：AI 安全平台領先論、併購整合（Chronosphere；CyberArk 為舊聞）、FY27 自由現金流利潤率指引（BNP 指 37.5%–38%，低於買方預期）、盤後財報後的股價反應。

## Insider activity
過去 6 個月（2026-06-11 起）：買入 0 筆（無公開市場買進）；賣出合計約 $90.1M（USD）。受贈股票（Stock Award，2026-09/10）為 0 價值，不計入。

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額（M USD） |
|---|---|---|---|---|---|
| 2026-12-01 | GOETZ JAMES JOSEPH | Director | 賣出 | 95,000 | 38.2 |
| 2026-11-04 | JENKINS WILLIAM D JR | President | 賣出 | 37,992 | 13.4 |
| 2026-09-24 | GOLECHHA DIPAK | CFO | 賣出 | 27,500 | 10.8 |
| 2026-11-02 | JENKINS WILLIAM D JR | President | 賣出 | 18,222 | 6.5 |
| 2026-09-14 | KEY JOHN PHILLIP | Director | 賣出 | 2,500 | 0.9 |

Notable：最大一筆為董事 GOETZ 於 2026-12-01 賣出約 $38.2M，屬近期大額出售。CFO GOLECHHA 於 9 月賣出約 $10.8M（6 月另有 $1.4M）。President JENKINS 於 11 月合計賣出約 $19.9M。其餘為 Officer PAUL JOSHUA D. 及多位董事的小額賣出。工具未列出 CEO 的交易，不能判斷 CEO 是否有動作。工具未標示是否為 10b5-1 計畫，無法確認賣出是否為預定計畫。

## Ownership shifts
機構持股約 84.4%（機構數 4,104），內部人持股約 0.64%。工具只提供當期快照，無歷史序列，趨勢為 DATA_UNAVAILABLE。

## Net sentiment score
Composite：分析師面偏多（溫和上移）；內部人面偏空（6 個月賣出 $90.1M，零公開買入）；散戶面中性偏多但量能分歧（Reddit 升溫、StockTwits 降溫）。綜合判斷為 **neutral（略偏多的分析師與偏空的內部人資金流並存）**，信心度 **低至中**，主因社群資料時間點不一致與目標價資料不可靠。

Divergence flag: **否**（散戶傾向與分析師傾向大致同向，未見相反）。但 **內部人與分析師方向相反**（分析師買方占比高，內部人大額賣出），此為值得留意的訊號，需結合公司公告與 10b5-1 計畫資訊判讀。

SENTIMENT REPORT COMPLETE
