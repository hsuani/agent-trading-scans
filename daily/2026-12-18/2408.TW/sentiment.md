# Sentiment — 2408.TW (南亞科技) as of 2026-12-18

資料完整度：本次只取得分析師評等與部分持股資料。Reddit、StockTwits、X 皆無法取得可用的散戶聲量。所有網路來源的最新資料多落在 2026 年 7 月至 10 月，沒有找到 2026 年 12 月的資料。

## Analyst consensus

15 家中 12 買進（strongBuy 4 + buy 8）/ 2 持有 / 1 賣出（yf rec_summary，期間 0m）。

3 個月趨勢（來源：yf rec_summary 各期間）：

| 期間 | 買進 | 持有 | 賣出 |
|---|---|---|---|
| -3m | 11 | 0 | 1 |
| -2m | 12 | 1 | 1 |
| -1m | 12 | 1 | 1 |
| 0m | 12 | 2 | 1 |

買進家數維持在 12 家左右，持有家數由 0 增至 2。評等分布有往中性偏移的跡象，但幅度不大。

近期調整（來源為網路搜尋，日期未能完全確認）：
- 摩根大通（大摩）由「買進」降為「中立」，並將目標價由 348 TWD 調降至 298 TWD。報導標題為「南亞科為何遭降『中立』」，發布日期未能確認。
- Macquarie 有買進評等，Investing.com 其中一頁列出 681.40 TWD 目標價，日期為 2026-10-08。另一頁列為 300 TWD（2026-08-01），第三頁平均目標價為 548.17 TWD（約 2026-07）。各頁數字互相衝突，應以即時資料為準。

注意：yf recommendations 工具回傳的內容與 rec_summary 相同，沒有個別券商的升降評逐筆紀錄，因此無法確認完整的升降評歷史。

## Retail social

- Reddit：無法取得。www.reddit.com 的抓取被拒絕（Claude Code 無法抓取該網域）。r/wallstreetbets 與 r/stocks 的搜尋均未完成。
- StockTwits：無法取得。api.stocktwits.com 無法解析 DNS，需要在工作階段網路設定中開放此網域。
- X / 論壇：網路搜尋找到一則 disp.cc 股版討論串連結，但內容無法讀取，因此無法判斷情緒。
- 聲量：無法量化，無法與平時比較。
- 其他參考（非散戶，且時間為 2026 年 9 月）：財經節目的 5 位專家評比中，1 人偏多、1 人中立、3 人偏空。

Themes（來自上述網路摘要，為轉述而非引文）：
- 多方論點：記憶體供給吃緊、大廠集中資源生產 HBM 排擠一般 DRAM 產能；2026 年第三季 EPS 25.4 TWD 創紀錄；新廠於明年投產後出貨量成長；千張以上大戶持股比重超過 83%，籌碼穩定。
- 空方論點：股價已提前反映利多，高檔追價風險高；擔心國際記憶體股表現轉弱。
- 散戶論壇的實際主題無法確認，以上僅為法人與專家論點。

## Insider activity

yf insider 回傳空陣列，無法取得 6 個月內的內部人買賣資料。Net 6mo：無資料。

## Ownership shifts

yf major_holders（來源為 Yahoo，無時間序列）：
- insidersPercentHeld：51.66%（Yahoo 的內部人分類，在台股語境中多為大股東或策略持股，不代表買賣訊號）
- institutionsPercentHeld：15.21%；institutionsFloatPercentHeld：31.46%
- institutionsCount：251

持股變化趨勢無法判定，因為沒有歷史序列。

## Net sentiment score

綜合判斷：偏多（bullish lean），信心低。

理由：
- 分析師端約 80% 為買進評等，但持有家數近 3 個月增加，評等有往中性移動的跡象。
- 散戶端無資料，無法評估。
- 內部人端無資料。
- 專家評比（2026 年 9 月）偏空，但時間較舊，且不屬於散戶。

Divergence flag：無法確認。散戶資料缺失，因此無法判斷散戶與分析師是否同向。目前可見的是評論者之間的估值分歧：分析師偏多，專家評比偏空，但這不是散戶情緒的直接證據。

資料品質旗標：
- 股價來源衝突。網路搜尋的即時快照顯示約 329 TWD，Goodinfo 的 2026 年 10 月快照則約 440 TWD。
- 平均目標價在 285 至 655 TWD 之間，各來源數字差異極大。
- 2026 年 12 月的分析師資料未找到，最新可靠資料約在 2026 年 10 月。
- yf 的 Yahoo 端點多次回報 proxy 403，insider 與 recommendations 資料可能不完整。
- 需要開放的網域：www.reddit.com、api.stocktwits.com、udn.com（新聞全文抓取失敗，DNS 無法解析）。

SENTIMENT REPORT COMPLETE
