# Sentiment — VST as of 2026-12-22

> 資料時效註記：系統執行日為 2026-12-21，報告日期依任務指定為 2026-12-22。Analyst 計數來自 yf rec_summary（當期 0m）；價格與目標價來自 2026-12-15 前後的 TIKR 報導，非即時報價。Reddit、StockTwits 本次皆無法取得（見下方）。

## Analyst consensus

25 家券商（yf 計數）：23 buy（含 Strong Buy 4）/ 1 hold / 1 strong sell。

趨勢（yf 歷史快照）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（現在） | 4 | 19 | 1 | 0 | 1 |
| -1m | 4 | 19 | 2 | 0 | 0 |
| -2m | 4 | 18 | 0 | 0 | 1 |
| -3m | 4 | 15 | 0 | 0 | 1 |

近期動態（新聞標題，未能逐筆核對券商原文）：
- Wells Fargo（Shahriar Pourreza）維持 Overweight，目標價 198 USD，報導稱距 12/14 收盤價 127.60 USD 約 55% 上漲空間。
- Jefferies 於 12/8 將目標價由 164 上調至 166 USD，維持 Buy。
- yf 的 recommendations 端點只回傳計數，無逐筆升降評等紀錄，因此無法列出完整 upgrade/downgrade 清單。
- 資料不一致：Barchart 於 2026-08 的報導為 17 家分析師（16 Strong Buy、1 Hold），與 yf 的 25 家計數不同，兩者口徑或時點不同，以 yf 當期數字為準，Barchart 數字視為過時。

價格脈絡：股價 12/14 收於 127.60 USD，較 1 月高點約低 29%，即使 Q3 創下季度調整後 EBITDA 紀錄，股價仍未回升。

## Retail social

- Reddit：無法取得。r/wallstreetbets 與 r/stocks 的 search.json 皆被擋（WebFetch 回傳無法連線），本次無貼文樣本、無 tilt 判定。
- StockTwits / X：StockTwits API 因 DNS 無法解析被擋，無法取得 bullish/bearish 標籤比例。X 方面，一般網路搜尋只找到財經媒體與分析文章，沒有可辨識的散戶貼文樣本。
- 聲量（buzz volume）：無法量化，缺乏 Reddit 與 StockTwits 原始數據，不做高低判斷。
- Themes（從媒體標題推得，非散戶原文）：
  - 「2026 年股價低迷」敘事：媒體標題多以股價落後為主軸，例如 TIKR 標題 "Vistra Has Lost Its Spark in 2026"。
  - 德州選舉與監管環境變動：報導指出 11 月德州選舉結果被 CEO 視為州內更大的政策轉向，投資人重新評估前景。
  - 下一個催化劑為第四季財報，預計 2 月下旬公布。
- 結論：散戶情緒 **無資料**，不得用媒體敘事替代散戶 tilt。

## Insider activity

視窗：2026-06-21 至 2026-12-21（6 個月）。以下為 USD 換算，單位 M。

Net 6mo：約 16.6M USD 賣出 / 1.2M USD 買入，淨賣出約 15.5M USD。

| 日期 | 申報人 | 職位 | 方向 | 股數 | 金額（M USD） |
|---|---|---|---|---|---|
| 2026-09-08 | Moldovan Kristopher E. | CFO | 賣出 @151.03 | 20,000 | 3.02 |
| 2026-10-07 | Moldovan Kristopher E. | Officer | 賣出 @165.00 | 20,000 | 3.30 |
| 2026-09-08 | Hudson Scott A | Officer | 賣出 @150.97–152.56 | 44,444 | 6.75 |
| 2026-10-06 | Hudson Scott A | Officer | 賣出 @160.14 | 22,222 | 3.56 |
| 2026-08-24 | Burke James A. | CEO | 買入 @135.00 | 2,000 | 0.27 |
| 2026-09-01 | Burke James A. | CEO | 買入 @135.99 | 6,665 | 0.90 |

Notable：
- CEO James Burke 在 8 月底至 9 月初以約 135 USD 買入，合計約 1.2M USD，是視窗內唯一的高階主管買入，且買價低於其後的賣出價位。
- CFO 與 Hudson 的賣出集中在 9 月至 10 月，價位 150–165 USD，高於 12/14 收盤價 127.60 USD。這些賣出是否屬於預定交易計畫（10b5-1）資料中未標示，無法判斷。
- 視窗外（6 月中）仍有董事賣出（Helm、Sult、Acosta 等），因超出 6 個月範圍未計入。
- 董事 2026-05-15 的例行股票獎勵（每人約 1,268 股，0 USD）不計入買賣淨額。

## Ownership shifts

- 機構持股 88.3%（機構數 1,906）；內部人持股 0.77%。
- 本次只有單一時點快照，無法判斷機構集中度趨勢是增加或減少。

## Net sentiment score

Composite：**neutral 偏 bullish**（信心：中低）。

- 分析師面：bullish，信心高。23/25 為買方評級，目標價仍高於現價。近三個月 buy 家數由 15 增至 19（+ strong buy 維持 4），沒有明顯降級。
- 內部人面：偏 bearish。6 個月淨賣出約 15.5M USD，主要為 CFO 與 Hudson 在 150–165 USD 的賣出，但 CEO 在 135 USD 附近的買入是正向訊號。
- 散戶面：無資料，不納入計分。
- 信心較低的原因：兩個散戶來源皆無法取得，綜合分數只有分析師與內部人兩個維度，且兩者方向不一致。

Divergence flag：**yes（部分）**。分析師方向偏多，內部人淨賣出方向偏空，但內部人賣出價位高於現價，CEO 低價買入亦有反向訊號，所以此分歧訊號的解讀強度低。散戶與分析師的分歧無法判斷，因為缺乏散戶資料。

## 資料缺口與來源狀態

- Reddit（r/wallstreetbets、r/stocks）：WebFetch 失敗（無法連線 www.reddit.com），本次未取得。
- StockTwits：DNS 無法解析 api.stocktwits.com，本次未取得。需在 session 網路設定中允許該網域後才能重試。
- Yahoo Finance 相關的 cookie/crumb 取得失敗（fc.yahoo.com、query1/query2 被 403），但 yf 工具仍回傳 rec_summary、insider、major_holders 資料，可能是快取或降級模式，數值建議在使用前抽查。
- 價格與券商目標價來自 TIKR 與媒體報導（非券商原文），另有一則 Simply Wall St 社群敘事列出 142–408 USD 的目標區間，該數字與其他來源差距過大，未採用。

Sources（媒體參考）：
- TIKR — Vistra Can't Shake Its 2026 Slump（Wells Fargo 目標價報導）：https://www.tikr.com/blog/vistra-cant-shake-its-2026-slump-why-wells-fargo-sees-55-upside
- TIKR — Vistra Has Lost Its Spark in 2026（Jefferies 目標價報導）：https://www.tikr.com/blog/vistra-has-lost-its-spark-in-2026-why-jefferies-still-sees-27-upside
- Barchart — Vistra stock analyst estimates ratings（2026-08 consensus）：https://www.barchart.com/story/news/2121637/vistra-stock-analyst-estimates-ratings

SENTIMENT REPORT COMPLETE
