# Sentiment — WDC as of 2026-12-30

## Analyst consensus
目前分布 (yf rec_summary, 0m): 4 strongBuy / 17 buy / 5 hold / 0 sell / 0 strongSell，共 26 家。以 buy 系合計 21 家、hold 5 家、sell 0 家。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m (目前) | 4 | 17 | 5 | 0 | 0 |
| -1m | 5 | 17 | 4 | 0 | 0 |
| -2m | 4 | 17 | 5 | 0 | 0 |
| -3m | 4 | 17 | 5 | 0 | 0 |

近四個月評級結構幾乎不變，沒有賣方評級。yf recommendations 工具回傳的內容與 rec_summary 相同，沒有個別券商的升降評等紀錄，因此無法確認近期 upgrade / downgrade 的明細。

近期單一券商動態 (WebSearch，來源為 Benzinga 頁面摘要，未能直接核對原文): Morgan Stanley 於 2026-12-07 維持 Overweight，目標價由 $668 下調至 $620。另一個未標註日期的 investing.com 頁面顯示 22 buy / 3 hold / 1 sell、平均目標價 $415，與 yf 工具的 0 sell 不一致，本報告以 yf 工具數字為準。目標價取得的來源時間不一，不作為目前共識價使用。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 JSON 端點於本次執行時被封鎖 (無法抓取 www.reddit.com)，無法取得樣本貼文、發文量或語氣比例。
- StockTwits / X: StockTwits API 無法解析 (api.stocktwits.com 不在允許網域內)，原始訊息流 DATA_UNAVAILABLE。以下為 WebSearch 的間接快照，日期分散，僅供參考:
  - 2026-06 StockTwits 文章描述散戶情緒偏多、訊息量明顯增加，部分交易者以 $1,000 為目標，語氣偏多。
  - 2026-10 Tradestie 文章: 雖有 Reddit 提及量飆升，情緒分數 47.8/100 (HOLD)，交易者等待 V 底訊號，語氣偏中性偏保守。
  - 無法找到 2026-12 當月的散戶情緒讀數。
- 提及量: 無法與歷史基準比較，定性判斷為 DATA_UNAVAILABLE。
- Themes (由快照歸納): AI 資料中心需求與 HDD 供給緊俏、記憶體板塊 (SNDK、MU) 帶動的聯動交易、對高價位的估值與回檔風險的爭論。

## Insider activity
Net 6mo (2026-06-30 至 2026-12-30，依 yf insider 紀錄): 公開市場買進 $0M，賣出約 $22.8M (USD)。

主要賣出明細 (以 USD M 計):

| 日期 | 人員 | 職稱 | 股數 | 金額 (USD M) | 價格區間 (USD) |
|---|---|---|---|---|---|
| 2026-08-11 | Tan Irving | CEO | 20,000 | 8.9 | 441.48 - 447.18 |
| 2026-11-13 | Tan Irving | CEO | 20,000 | 6.2 | 305.14 - 311.54 |
| 2026-09-01 | Streeter Stephanie A | Director | 5,600 | 2.5 | 447.06 - 455.00 |
| 2026-07-28 | Cole Martin I | Director | 4,000 (合計) | 1.8 | 424.04 - 465.12 |
| 2026-09-04 | Gubbi Vidyadhara K | Officer | 1,795 | 0.8 | 459.87 |
| 2026-08-27 | Tregillis Cynthia Lock | Officer | 1,483 | 0.7 | 450.78 - 478.36 |

其餘 Tregillis 多筆賣出 (合計約 $1.9M，含 2026-07 至 12 月共 7 筆)。CEO 另有兩筆 gift (2026-09-01 112,500 股；2026-12-01 209,000 股)，無現金對價。CFO Kris Sennesael 於此區間僅有 award 與小額交易，無賣出紀錄。

觀察: 賣出集中於 CEO 與多位董事/高階主管，且 2026-11 至 12 月的成交價落在 $305-313，低於 2026-08 至 09 月的 $440-478。因此 6 個月內的賣壓並非單純在高點出脫，但不能判斷賣出是否有 10b5-1 計畫或稅務安排。

## Ownership shifts
- 機構持股 89.18% (流通股持股 89.52%)，機構數 2,440 家。
- 內部人持股 0.37%。
- 歷史時間序列未提供，機構集中度變化趨勢 DATA_UNAVAILABLE。

## Net sentiment score
Composite: neutral (信心: 低至中)

- 分析師面: 偏多。21/26 家為 buy 系，0 家 sell，評級結構四個月穩定。
- 內部人面: 偏空傾向。6 個月內約 $22.8M 賣出、0 買進，CEO 有兩筆大額賣出。
- 散戶面: 無法定量。Reddit 與 StockTwits 不可得，間接快照由偏多轉為中性偏保守。
- 信心受限: 散戶訊號缺失，且 analyst 與網路來源的 sell 數不一致，綜合判斷信心降為低至中。

Divergence flag: yes。分析師 (偏多) 與內部人交易 (賣出為主) 方向相反。散戶端因缺乏當期資料無法判定是否同向。

SENTIMENT REPORT COMPLETE
