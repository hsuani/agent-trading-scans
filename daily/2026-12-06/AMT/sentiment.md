# Sentiment — AMT as of 2026-12-06

## Analyst consensus
Rec summary（yfinance 工具，0m 快照）：26 家覆蓋，**23 buy**（strongBuy 7 + buy 16）/ **3 hold** / **0 sell**。Buy 占比約 88%，無賣出評等。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（目前） | 7 | 16 | 3 | 0 | 0 |
| -1m | 7 | 16 | 3 | 0 | 0 |
| -2m | 7 | 15 | 3 | 0 | 0 |
| -3m | 7 | 15 | 3 | 0 | 0 |

Recent moves：近四個月評等分布幾乎不變，僅在 -2m 至 -1m 之間 buy 增加 1 家，未見降評。工具未提供個別券商的升降評事件、目標價變動，因此無法列出 target price 修正。網路彙整（非工具、日期不一）提到 Mizuho 由 Neutral 升至 Outperform（目標價 $205），RBC 於 2026-04 維持 Hold（目標價 $195）。各來源的家數與目標價不一致，應以工具數字為準。

## Retail social
- Reddit：**資料無法取得**。r/wallstreetbets 與 r/stocks 搜尋 JSON 端點被 WebFetch 工具拒絕（無法連線 www.reddit.com）。依規則軟失敗，未納入判斷。
- StockTwits / X：StockTwits 主機無法解析（DNS 失敗，疑似 session 網路白名單未開放 api.stocktwits.com），軟失敗。X 端改以網路搜尋代替，僅找到機構分析與新聞型內容，沒有可辨識的散戶貼文樣本，搜尋結果也沒有 2026-12 當月的資料。
- 聲量：無法量化（無 Reddit / StockTwits 計數），定性判斷為低關注度標的，無明顯話題波動。
- 散戶傾向：**無法判定**（資料缺失）。
- Themes（僅能由新聞型網路內容歸納，非散戶原文）：防禦型 REIT 定位、5G 與資料中心（data center）題材是否被低估、股價相對 REIT 族群落後的原因。

## Insider activity
取樣區間：2026-06-06 至 2026-12-06（6 個月）。以工具回傳的 Sale / Purchase 類交易計，排除 Stock Award（0 價）、Gift 與 derivative conversion（僅為行權配對，不計入買賣）。

| 日期 | 內部人 | 職位 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-08-21 | KALATHUR RAJESH | Director | Purchase @ $177.00 | 2,829 | +0.50 |
| 2026-07-29 | MEYER ROBERT JOSEPH JR | Officer | Sale @ $178.89 | 5,000 | -0.89 |
| 2026-07-29 | DOWLING RUTH T | General Counsel | Sale @ $169.54–174.96 | 1,791 | -0.31 |
| 2026-10-30 | FONT JUAN HERNANDEZ | Officer | Sale @ $189.63 | 592 | -0.11 |

Net 6mo：**買進 $0.50M，賣出 $1.32M，淨賣出約 $0.82M**（USD M）。
- 買方僅一筆：董事 Kalathur（約 $0.50M，兩次買進中的 2026-08 一次；2026-03 另有 $0.49M 買進，已超出 6 個月窗口）。
- CEO（VONDRAN STEVEN OWEN）與 CFO（SMITH RODNEY M）在 6 個月窗口內**無公開市場交易**，僅有 2026-03 的大額行權後賣出與 2026-02-25 的股票授與（超出窗口）。
- 窗口外背景：2026-02 至 2026-03 期間，CEO、COO（NOEL EUGENE M）、CFO、Meyer、Dowling 等合計賣出約 $21.9M（USD M，多為選擇權行權後出售，股價約 $186–193）。此為窗口外資料，僅作背景參考。
- 整體解讀：窗口內為小幅淨賣出，且主要為高階主管的例行或計畫性出售，金額相對於 AMT 市值屬小額，訊號強度有限。

## Ownership shifts
- 機構持股比例約 97.9%（institutionsPercentHeld 0.979），機構數 2,414 家。
- 內部人持股比例約 0.1%（insidersPercentHeld 0.001）。
- 趨勢：工具僅回傳單一時點快照，**無法判定機構集中度的變化方向**。持股接近全機構化，集中度本身不構成明顯多空訊號。

## Net sentiment score
Composite：**中性偏多（neutral-to-bullish）**，信心 **中低**。
- 分析師面：強烈偏多（88% buy，0 sell，評等近四個月穩定）。權重高。
- 內部人面：小幅偏空（6 個月淨賣出約 $0.82M，CEO / CFO 窗口內無交易）。權重低。
- 散戶面：無資料，無法納入，為信心下降主因。

Divergence flag：**無法判定**。散戶傾向資料缺失，無法與分析師的偏多傾向比較。若日後補齊 Reddit / StockTwits 資料，需再檢視是否出現散戶偏空、分析師偏多的背離。

資料缺口與建議：api.stocktwits.com 與 Reddit 需在 session 網路設定中允許，本次報告才能補齊散戶面。

SENTIMENT REPORT COMPLETE
