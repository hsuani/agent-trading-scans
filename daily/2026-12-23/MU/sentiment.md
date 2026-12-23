# Sentiment — MU as of 2026-12-23

資料說明：yf 工具回傳的 Yahoo 資料，proxy 同時記錄 query2/guce/fc.yahoo.com 被 403，cookie/crumb 取得失敗，但仍回傳資料，無法確認快取時點。Reddit 直接以 WebFetch 讀取被工具拒絕（soft-fail，未重試），改以 WebSearch 摘要補充。StockTwits 未直接抓取，僅使用 WebSearch 結果。單位：USD（美元），以 M（百萬）/ B（十億）表示。

## Analyst consensus

最新（0m）共 49 位分析師評等：9 Strong Buy / 34 Buy / 5 Hold / 0 Sell / 1 Strong Sell，即買方 43 家（約 88%）、持有 5 家（約 10%）、賣方 1 家（約 2%）。

近四個月趨勢（總數皆為 49）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買方占比 |
|---|---|---|---|---|---|---|
| -3m | 9 | 36 | 3 | 0 | 1 | 約 92% |
| -2m | 9 | 36 | 3 | 0 | 1 | 約 92% |
| -1m | 8 | 36 | 5 | 0 | 0 | 約 90% |
| 0m（最新） | 9 | 34 | 5 | 0 | 1 | 約 88% |

解讀：買方占比連續下降，持有從 3 增至 5，最近一個月新增 1 家 Strong Sell。整體仍偏多，但評等有鬆動跡象。

近期評等與目標價（來自 WebSearch 摘要，來源多為二手彙整，日期與數字需以券商原文為準）：
- Goldman Sachs（12/03）：由 Neutral 升至 Buy，目標價 1,100 USD（由 1,250 下修）。
- Bernstein（12/07）：由 Outperform 降至 Market Perform，目標價由 1,300 降至 760 USD，認為景氣循環接近高峰。
- BofA：來源衝突，一則稱目標價由 500 升至 950 USD 維持 Buy，另一則稱 950 USD 為下調。
- 12/14 前後有報導指多家分析師下修目標價（一則稱五家）。
- 較早期（2026 年中）：Ives 目標 1,400 USD、Argus 目標 1,500 USD、New Street 升至 Buy（目標 1,250 USD）、Cantor 目標 700 USD、JPMorgan 目標 550 USD 等，多為財報後調升。
- 目標價平均值來源不一：TIKR 約 1,503 USD，TipRanks 約 1,569 USD。

注意：yf 的 recommendations 工具只回傳月度彙總，未提供逐筆升降評等紀錄，因此上述個別事件僅來自新聞摘要，未經工具驗證。

## Retail social

- Reddit：r/wallstreetbets 與 r/stocks 的 JSON 搜尋被工具拒絕，無法取得貼文樣本與情緒計數。改以 WebSearch 的 Benzinga 週報摘要（12/14–12/18）判斷：MU 有在 r/WSB 與 X 的討論中出現，部分散戶擔心營收成長性。無法量化提及數。
- StockTwits / X：
  - 12/17 前後 StockTwits 報導稱散戶情緒由 bullish 升至 "extremely bullish"，當月股價約上漲 25%，年初至今約 +201%。
  - 較早一則 StockTwits 報導稱散戶信心降至 bearish 水準。另有無日期的 neutral 標籤。標籤為快照，日內可變。
  - 財報（12/17，FY Q1）後報導分為兩派：一派稱股價因前一段大漲後獲利了結，另一派認為 Q2 指引僅小幅優於預期。有評論者稱回檔為獲利了結，仍偏多。
  - 有分析師稱「upcycle flattening out in real time」（週期趨緩），預期 2028 年峰值後下行。此為標題語，代表空方論點。
- 聲量：無法取得可靠提及數。從新聞與 StockTwits 報導數量觀察，關注度屬高位，但這是定性判斷。
- 數據衝突：一則報導（約 12/14）稱股價約 685 USD、距 52 週高點（1,214 USD，2026 年 6 月）回落約 44%；另一則稱年初至今上漲 117%~201%。兩者日期與口徑不一致，本報告不以價格作為結論依據。

主要主題：
1. 記憶體（HBM / DRAM）供給偏緊，2027–2028 需求預期（CEO 表示供需 2027、2028 仍緊）。
2. 週期頂部判斷：多空對立，焦點在 2028 年後是否走下坡。
3. 財報後回檔是否為買點（dip buying）。
4. 回購與資本配置：有投資人與媒體呼籲加大回購規模。

## Insider activity

Net 6mo（2026-06-23 至 2026-12-23）：買入 0 USD，賣出約 207.8M USD（約 205,748 股）。

工具回傳的最新一筆內部人交易日期為 2026-10-16，之後至 12/23 無資料，需確認是否為資料缺口。

主要賣方（6 個月內）：

| 姓名 | 職稱 | 交易日 | 金額（USD） | 說明 |
|---|---|---|---|---|
| Sanjay Mehrotra | CEO | 2026-06-26 | 約 46.3M | 兩筆賣出，價格約 1,128–1,192 USD |
| Sanjay Mehrotra | CEO | 2026-07-24 | 約 37.3M | 兩筆賣出，價格約 906–966 USD |
| Sanjay Mehrotra | CEO | 2026-08-21 | 約 38.8M | 賣出，價格約 959–990 USD |
| April S. Arnzen | Officer | 2026-07-01 | 約 43.4M | 賣出，價格約 1,078–1,096 USD |
| Scott J. DeBoer | President（工具標示） | 2026-10-16 | 約 25.7M | 賣出，價格約 900–902 USD |
| Sumit Sadana | Officer | 2026-08-18 | 約 14.0M | 賣出，價格約 934 USD |
| Lynn A. Dugle | Director | 2026-06-30 | 約 1.5M | 賣出，價格約 1,150 USD |

CEO Mehrotra 6 個月內賣出合計約 122.4M USD，占總賣出額約 59%。

解讀：賣出集中於股價 900 USD 以上區間，且多數為 Officer / CEO 公開市場賣出。6 個月內無任何公開市場買入。獎勵股與贈與（如 Dugle、Liu 的 grant 與 gift）未計入買賣淨額。是否為 10b5-1 預定計畫，工具資料無法判定。

過去資料脈絡：2025 年 10 月前後亦有大量 grant 與 Mehrotra 賣出，2026-01-14 Liu（Director）曾以約 336 USD 買入約 7.8M USD，為近一年內唯一買入紀錄。

## Ownership shifts

- 機構持股占比約 79.9%（floated 口徑約 80.2%），機構數約 5,223 家。
- 內部人持股占比約 0.27%。
- 目前僅有單一快照，無法判斷機構持股趨勢是增加或減少。

## Net sentiment score

綜合判斷：**偏多（bullish），信心中等偏低**。

- 分析師：偏多（買方約 88%），但買方占比近四個月下降，評等有鬆動。
- 散戶：近期偏多（12/17 前後 bullish 至 extremely bullish），但月內翻轉，且來源多為標籤快照，穩定性差。
- 內部人：偏空（6 個月約 207.8M USD 賣出，零買入）。

Divergence flag: **是**。散戶（近期偏多）與分析師（偏多）同向；內部人賣出方向與分析師及散戶相反。內部人與分析師的分歧是本次最值得注意的訊號。

信心限制：（1）Yahoo 資料 proxy 異常，快取時點不明；（2）內部人資料止於 10/16；（3）價格與目標價在來源間不一致；（4）Reddit 無法取得。

本報告僅描述情緒與共識，不含交易建議。

SENTIMENT REPORT COMPLETE
