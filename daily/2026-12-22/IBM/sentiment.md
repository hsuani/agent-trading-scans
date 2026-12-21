# Sentiment — IBM as of 2026-12-22

> 資料時點注意：本次執行日為 2026-12-21，報告依指示標示為 2026-12-22。yfinance 分析師與內部人資料為執行當下快照；網路新聞最新可辨識日期為 2026-12-15。Reddit 與 StockTwits 無法取得，社群情緒部分僅依第二手來源，信心偏低。

## Analyst consensus
26 家覆蓋：3 Strong Buy / 10 Buy / 11 Hold / 1 Sell / 1 Strong Sell。買進側 13 家（約 50%），持有 11 家（約 42%），賣出側 2 家（約 8%）。

| 期間 | Buy 側（SB+B） | Hold | Sell 側（S+SS） |
|---|---|---|---|
| 0m（現在） | 13 | 11 | 2 |
| -1m | 13 | 11 | 2 |
| -2m | 12 | 11 | 2 |
| -3m | 12 | 10 | 2 |

Recent moves: 近三個月買進側由 12 家增至 13 家，持有側由 10 家增至 11 家，賣出側維持 2 家，屬小幅上調趨勢，無降評跡象。yfinance 的 recommendations 端點僅回傳彙總計數，未提供逐筆升降評明細，因此無法列出具體升降評機構與日期。目標價變動未能由結構化資料確認；WebSearch 出現兩則標題為 "New Analyst Forecast: $IBM Given $320 / $217 Price Target" 的 QuiverQuant 條目，日期與機構未能驗證，暫不採信。Stocktwits 轉載文稱多家券商因量子運算布局而上調目標價，同樣未能查證原文。

## Retail social
- Reddit：無法取得。r/wallstreetbets 與 r/stocks 的 public JSON 端點回傳 "unable to fetch"，此來源缺漏，無貼文樣本與情緒比例。
- StockTwits / X：StockTwits API 因 api.stocktwits.com 無法解析而失敗，需在 session 網路設定中允許該網域後才能重試，本次未重試。WebSearch 第二手引用一則 TradingKey 報導（日期 2026-12-03）稱 StockTwits 情緒維持在 "extremely bullish" 區間；另一則 StockTwits 轉載文稱股價年初至今約跌 7%，但 12 月迄今約漲 11%。此兩項皆為轉述，未核對原始貼文，僅作參考。
- 聲量：無法量化提及次數，無法與常態水準比較。
- Themes（自第二手來源歸納）：量子運算布局與後量子加密（post-quantum security）題材偏多；12 月反彈後的動能討論；另有量子出口管制新聞（Simply Wall St，2026-12-15）作為偏空主題。早先的 mainframe 銷售警告與季度落空事件被提及，但日期與跌幅數字（文稱約 25%）未能確認。

Retail tilt（第二手判讀）：偏多，信心低。

## Insider activity
以 2026-06-22 至 2026-12-22 為 6 個月窗口。

Net 6mo：$0.0M 公開市場買進，$5.76M 賣出（約 25,000 股，單價 $230.32）。

| 日期 | 內部人 | 職稱（工具標示） | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-08-26 | THOMAS ROBERT DAVID | Officer | Sale @ $230.32 | 25,000 | 5.76 |
| 2026-07-01 | ROBINSON ANNE | Officer | 交易類型未標示，金額為空 | 7,295 | 未知 |
| 2026-06-04 | FEHRING NICOLAS A. | Officer | Stock Gift | 400 | 0 |

Notable: 6 個月內唯一的現金交易為 THOMAS ROBERT DAVID 的 25,000 股賣出，約 $5.76M，為本窗口最大單筆。CEO（KRISHNA ARVIND）與 CFO（KAVANAUGH JAMES J.）在窗口內無公開市場交易，僅見 2026-01-30 與 2026-02 的獎勵或既有配發紀錄（窗口外）。窗口外對照：2026-02-25 兩位董事小額買進（MIEBACH MICHAEL $0.10M，HOWARD MICHELLE J. $0.01M）；2026-01-30 FARR DAVID N 買進 1,000 股 @ $304.00（$0.30M）。

內部人持股比例僅 0.16%，樣本少，單筆賣出的訊號強度有限。

## Ownership shifts
- 機構持股：約 64.6%（流通股比例約 64.7%），機構家數 4,299。
- 內部人持股：約 0.16%。
- 歷史趨勢：工具僅回傳當前快照，無法判斷機構持股比例的季度變化方向，此項無法判定。

## Net sentiment score
Composite: 偏多（neutral-to-bullish），信心低。

判斷依據：
- 分析師側：偏多，買進側佔半數，近三個月小幅上調。權重高，信心中等。
- 零售側：第二手來源偏多，但無直接樣本，且 Reddit 與 StockTwits 皆缺漏。權重降低。
- 內部人側：窗口內淨賣出 $5.76M、無公開買進，偏空，但單一交易、樣本小，權重低。
- 機構：持股比例高且穩定，屬中性背景。

Divergence flag: 否（分析師與零售第二手來源方向一致，皆偏多）。另有一項內部與分析師的方向差異：內部人淨賣出與分析師偏多相反，屬值得留意的訊號，但單筆樣本不足以下定論。

資料缺口摘要：Reddit（403/無法取得）、StockTwits（DNS 失敗）、目標價與升降評明細（未結構化）、機構持股趨勢（僅快照）、最新新聞日期（2026-12-15）與本次標示日期（2026-12-22）之間的差距。

SENTIMENT REPORT COMPLETE
