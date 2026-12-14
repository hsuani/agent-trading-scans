# Sentiment — GEV (GE Vernova) as of 2026-12-15

資料快照：yf 快取 refreshed 2026-12-14 09:46 UTC；報價快取 2026-12-14 09:43 UTC。Yahoo 直連遭代理 403，全部 yf 數據皆來自 repo 快取（prices/yf/GEV.json），非即時。

## Analyst consensus
rec_summary（快取）：**37 家**，6 Strong Buy + 24 Buy + 7 Hold + 0 Sell + 0 Strong Sell。即 30 家買方評等（約 81%）、7 家持有（約 19%）、0 家賣方。
- 注意：快取 `info` 的 numberOfAnalystOpinions 為 33，與 rec_summary 加總 37 不一致，以 rec_summary 為準，此差異未解。
- 近期評等變動（WebSearch 交叉比對）：
  - 2026-12-04：Rothschild & Co Redburn（Simon Toyne）由 Buy 下調為 Neutral，目標價由 $1,200 降至 $590。
  - 2026-12-07：JPMorgan（Julian Mitchell）由 Overweight 下調為 Neutral，目標價由 $1,000 降至 $950，理由為 Power 訂單放緩與 FCF 高峰。
  - 2026-04：BNP Paribas 下調為 Neutral（來源未完整驗證）。
  - 2026-06-11：Jefferies 目標價降至 $1,210（來源未完整驗證）。
- 目標價（快取 info）：平均 $1,121.49、最高 $1,400、最低 $590。以現價約 $684.93 計，平均目標隱含約 +64% 上行空間，但可能尚未完全反映 12 月兩次下調。
- 評等走向：多數仍為買方評等，但 12 月出現連續兩家大行下調，評等動能轉向偏保守。

## Retail social
- **Reddit (r/wallstreetbets, r/stocks)：** WebSearch 間接結果顯示第三方追蹤器報告近 7 日約 47 則提及、較前 7 日 +47%、淨情緒 +0.09。資料日期窗口不明，僅作參考。
- **StockTwits / X：** StockTwits 新聞報導標題為「GEV Stock Plunges After New Sell Rating, But Retail Investors Smell A Buying Opportunity」，顯示下跌後散戶出現逢低買進論調。另有報導指出散戶情緒在 24 小時內由 bearish 轉為 bullish，整體仍標示為 Neutral。
- **Retail tilt：** 中性偏多（dip-buying 為主）。
- **主要主題：** (1) AI 資料中心電力需求是否持續帶動 Power 訂單；(2) 燃氣渦輪機產能過剩與 peaking orders 下滑疑慮；(3) 股價自 7 月高點回落約 39% 後是否為逢低機會；(4) 價格來源衝突（本報告以快取 $684.93 為準）。

## Insider activity
查詢區間：2026-06-15 至 2026-12-15（6 個月）。
- **已定價買入：** 0 筆。**已定價賣出（區間內）：** 0 筆。
- **區間外背景：** Baert Steven 2026-03-03 賣出 5,300 股 @$850（約$4.5M）；Potvin Matthew Joseph 2026-05-14 賣出 2,333 股 @$1,059（約$2.5M）；Abate Victor 2026-06-01 賣出 4,819 股 @$948（約$4.6M，剛好落在區間之外）；CEO Strazik Scott 2026-04-27 衍生性證券轉換 44,496 股（非公開市場賣出）。
- **區間內無價格資訊：** 2026-12-01 CFO Parks Kenneth Scott 17,730 股、Officer KozinER Pablo 3,547 股，性質不明，無法量化。
- **結論：** 6 個月淨買賣為 $0（無可量化公開市場交易）。CEO/CFO 在區間內無公開市場買入。

## Ownership shifts
機構持股約 80.0%（4,234 家）。內部人持股約 0.14%。前十大：BlackRock 7.97%（-3.1%）、Vanguard Capital 6.59%（-0.7%）、FMR 5.58%（-8.6%）、State Street 4.42%（-0.6%）、Fisher Asset Management 1.86%（+38.3%）、JPMorgan 1.42%（-39.8%）。整體屬持平至輕微減碼。

## Net sentiment score
**綜合：中性（Neutral），信心：低至中。**
- 分析師：多數偏多（81% 買方評等），但 12 月兩次大幅下調，動能偏空。
- 散戶：中性偏多，逢低買進為主，缺乏可靠基準。
- 內部人：6 個月無公開市場買入，近期以賣出為主。
- 機構：前十大持平至輕微減碼。

**Divergence flag：是（部分）。** 近期分析師動作偏空（連續下調），散戶則視下跌為買點。

## 指標表

| 指標 | 數值 | 來源／備註 |
|---|---|---|
| 分析師家數 | 37（rec_summary） | info 顯示 33，不一致 |
| 買方評等 | 30 家（約 81%） | rec_summary |
| 持有評等 | 7 家（約 19%） | rec_summary |
| 賣方評等 | 0 家 | rec_summary |
| 近期下調 | 2 家（12/04 Redburn、12/07 JPM） | WebSearch |
| 平均目標價 | $1,121.49 | yf info 快取 |
| 最高／最低目標價 | $1,400 ／ $590 | yf info 快取 |
| 現價（快取） | $684.93（前收 $691.76） | cnyes 快取 2026-12-14 |
| 隱含上行 | 約 +64% | 計算值 |
| 市值 | 181.3B USD | yf info 快取 |
| 6 個月內部人淨買賣 | $0 | yf insider |
| 內部人持股比例 | 0.14% | yf major_holders |
| 機構持股比例 | 80.0%（4,234 家） | yf major_holders |
| Reddit 提及（7 日） | 約 47 則，+47% | 第三方追蹤器 |
| 綜合情緒 | 中性，信心低至中 | 本報告判定 |
| 背離旗標 | 是（部分） | 分析師動能偏空 vs 散戶逢低買 |

SENTIMENT REPORT COMPLETE
