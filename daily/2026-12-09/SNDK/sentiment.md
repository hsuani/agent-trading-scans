# Sentiment — SNDK as of 2026-12-09

資料來源狀態：Reddit（r/wallstreetbets、r/stocks）WebFetch 失敗（沙盒封鎖），StockTwits API DNS 解析失敗，兩者皆 soft-fail，零樣本。零售情緒僅能以 WebSearch 的舊時點快照代替，不是今日讀數。

## Analyst consensus
25 家分析師：4 strong buy / 17 buy / 4 hold / 0 sell / 0 strong sell（rec_summary，本月）。
近三個月趨勢（單位：家數）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 本月 (0m) | 4 | 17 | 4 | 0 | 0 |
| -1m | 5 | 17 | 3 | 0 | 0 |
| -2m | 4 | 17 | 3 | 0 | 1 |
| -3m | 4 | 17 | 3 | 0 | 1 |

近期變動：賣出評等由 -2m 的 1 家 strong sell 歸零；上月 strong buy 減 1、hold 增 1，屬小幅降溫，評等仍一面倒偏多。
個別升降評等與目標價調整：工具未提供逐筆日期（recommendations 回傳的仍是彙總表），標記 DATA_UNAVAILABLE。WebSearch 顯示 Goldman Sachs 於 2026-12-03 前後以 SNDK 優於新升評的 Micron 為由強調 SNDK，但未確認 SNDK 本身的評等變動，不採計。
WebSearch 的 Investing.com 頁面為 18 buy / 4 hold / 1 sell，時點較舊（資料至 2026-07），與工具數字不一致，以工具為準。

## Retail social
- Reddit：DATA_UNAVAILABLE（沙盒封鎖，未取得任何討論串）。
- StockTwits：API 解析失敗，無法取得當期訊息流。WebSearch 找到的最近一篇 StockTwits 報導為 2026-07 下旬，標題為「Retail Traders Debate Whether $1,000 Will Hold」（SNDK 單週跌逾 30% 時），當時零售情緒自 bearish 回到 neutral。此為七月舊資料，不代表今日。
- X / 新聞：WebSearch 無 2026-12 的零售情緒結果。24/7 Wall St（2026-07-22）指出 Wall Street 偏多但零售「異常沉默」，且零售選擇權流偏向 puts。
- 聲量：無法判斷今日提及量相對常態（DATA_UNAVAILABLE）。
- 主題（取自舊時點快照，僅供參考）：「AI 記憶體超級週期」與「泡沫是否已成形」的辯論；空頭部位與短利率同創高，市場在問空方是否掌握訊息。AltIndex 情緒分數 65/100 偏多，但無日期。

零售傾向：無法確認今日方向，舊快照為偏多與偏空並陳，判定 mixed，信心低。

## Insider activity
6 個月窗口：2026-06-09 至 2026-12-09。

Net 6mo：$0 open-market buys，約 $124.8M open-market sells（13 筆，5 位內部人）。
單位：USD M。

| 內部人 | 職稱 | 窗口內賣出 (USD M) | 主要交易 |
|---|---|---|---|
| David V. Goeckeler | CEO | 105.0 | 2026-09-14 約 33,838 股 @ 1522–1542；2026-09-17 約 33,841 股 @ 1567–1587 |
| Alper Ilkbahar | CTO | 8.3 | 2026-09-03 約 4,712 股 @ 1513–1559（另 400 股）；2026-11-23、11-27 小額 |
| Bernard Shek | Officer | 7.6 | 2026-09-08 2,308 股 @ 1767；2026-07-01、08-03、09-01、11-02 等 |
| Michael Pokorny | Officer | 2.4 | 2026-11-23 26,016 股 @ 90.99 |
| Luis Visoso | CFO | 1.6 | 2026-09-15 1,000 股 @ 1568.83 |

- 另有董事與高管於 2026-11-17 及 2026-09-17 的股票授予（grant，0 價），不計入淨買賣。
- 窗口外 2026-05-12（Pokorny，$3.5M）與 2026-06-01、06-03 的賣出未納入。
- 2026-08-20 Ilkbahar 276 股無價格，未計入。
- 資料一致性警示：內部人成交價在 9 月約 1500–1770，11 月降至 78–98，前後落差約 16–18 倍；WebSearch 提到的 8-for-1 分割（2026-11-19 生效）只能解釋約 8 倍。成交價序列與分割不完全吻合，因此不以價格水準判讀，只採用金額與股數。
- 賣出集中於 CEO 的 9 月大額出售，以及 11 月多位內部人小額至中額出售。資料無法判斷是否為 10b5-1 計畫，須保留此不確定性。

## Ownership shifts
- 機構持股 76.9%（institutionsCount 2,437 家），內部人持股 1.1%。
- Western Digital 持有約 29.86M 股，屬 10% 以上實益持有人，申報日為 2025-02-13，為舊申報，不代表現況。
- 機構持股的時間序列：DATA_UNAVAILABLE，無法判斷近季增減趨勢。

## Net sentiment score
- 分析師面：偏多（21 buy 類 / 25，0 sell，近月小幅降溫）。
- 內部人面：偏空（6 個月約 $124.8M 淨賣出，零公開市場買進，CEO 為最大賣方）。
- 零售面：無法判定今日方向（舊快照 mixed）。
- 綜合：neutral，信心低。分析師偏多與內部人淨賣出相互拉扯，零售資料缺席使綜合判斷缺乏第三面支撐。

Divergence flag：無法判定（零售今日資料缺失）。分析師偏多與內部人淨賣出之間存在張力，但這是「專業面對內部人」的分歧，不是零售與分析師的分歧。

SENTIMENT REPORT COMPLETE
