# Sentiment — IPGP (IPG Photonics) as of 2026-12-02

資料截止: 2026-12-02。本報告未使用此日期之後的資料。
資料品質: 中低。yfinance 快取的 rating 歷史三個期間數字完全相同 (疑似未更新快取)；網路來源的日期與價格互相衝突；Reddit / StockTwits 無法取得。

## Analyst consensus

9 位分析師: 6 buy (2 strong buy + 4 buy) / 2 hold / 1 sell (1 strong sell)。
金額單位: 目標價為 USD。

| 項目 | 數值 | 來源 / 日期 |
|---|---|---|
| 評級分布 | 6 Buy / 2 Hold / 1 Sell | yf rec_summary (0m) |
| 平均目標價 | 約 USD 126-128 | MarketBeat 約 127.83; Investing.com 約 126.21 |
| 近期評級變動 | Needham Hold → Buy, PT USD 110 (2026-05-06) | WebSearch |
| 其他已知動作 | Stifel Buy, PT USD 92 → 165 (2026-02-13); Citigroup PT USD 150, Buy (2026-05-06) | WebSearch (Benzinga) |
| 負面評級 | Citi 降至 Sell (2026-02-15) 的報導; Zacks strong-buy → hold | WebSearch (CNN、MarketBeat)，與 Citi Buy 的記載相衝突 |
| 量化模型 | Trefis 2026-03 評為 "Unattractive"，估值 USD 84 | WebSearch |

Recent moves: yf 歷史 (0m / -1m / -2m) 皆為 2/4/2/0/1，代表近三個月無可見的評級變動，但三列完全相同，無法排除快取過期。近期主要動作為 2026-05 Needham 升評與 Citi 目標價 150；Citi 目前是 Buy 或 Sell 仍有衝突，需以原始報告確認。

注意: 網路上的多筆目標價 (USD 126-165) 與近期股價 (USD 64-85) 差距很大，目標價可能是 2026 年上半季度的快照，未必反映 12 月的共識。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 直接存取被封鎖，WebSearch 也未找到 IPGP 相關的近期討論串。無法判斷 tilt。
- StockTwits: api.stocktwits.com DNS 無法解析 (未開放網路網域)，軟失敗，無資料。
- X / 新聞: 無可用的 12 月社群輿論。Fintel 的 put/call ratio 0.09 (日期未明) 被解讀為偏多，但此為選擇權指標，不代表散戶情緒。TipRanks blogger 偏多，僅 4 則意見，樣本太少。
- 負面文章: Yahoo Finance / Barchart 文章 "3 Reasons IPGP is Risky"，指出平均營業利益率 -11.1% (過去兩年)，屬於媒體評論，不是散戶情緒。
- 聲量: 無法量化，定性判斷為低 (未見 IPGP 在主要散戶平台的討論量)。
- Themes: 目前可見的主題是估值偏高 (Trefis)、獲利能力弱 (Barchart)，以及分析師對訂單回升的樂觀 (Needham 升評理由為 "orders coming in faster than it can fill")。

## Insider activity

Net 6mo (2026-06-02 至 2026-12-02，以 yf insider 資料計): 買入約 USD 0.20M，賣出約 USD 23.56M，淨賣出約 USD 23.4M。

| 日期 | 申報人 | 職位 | 類型 | 金額 (USD M) |
|---|---|---|---|---|
| 2026-11-03 | Valentin Gapontsev Trust I | 10% 以上持股人 | 賣出 (約 75.18/股) | 1.55 |
| 2026-10-02 | IP Fibre Devices Ltd | 10% 以上持股人 | 賣出 (約 85.4/股) | 1.32 |
| 2026-10-02 | Scherbakov Eugene A | 董事 / 10% 以上 | 賣出 | 0.26 |
| 2026-09-02 | Valentin Gapontsev Trust I | 10% 以上持股人 | 賣出 | 2.07 |
| 2026-08-26 | Peeler John R | 董事 | 買入 (約 73.7/股) | 0.20 |
| 2026-08-05 | IP Fibre Devices Ltd | 10% 以上持股人 | 賣出 (約 96-99/股) | 2.90 |
| 2026-07-31 | IP Fibre Devices Ltd | 10% 以上持股人 | 賣出 | 2.32 |
| 2026-07-21 | Valentin Gapontsev Trust I | 10% 以上持股人 | 賣出 (約 100-103/股) | 5.76 |
| 2026-06-29 | IP Fibre Devices Ltd | 10% 以上持股人 | 賣出 (約 100-106/股) | 6.81 |
| 2026-06-29 | LoPresti Angelo P | General Counsel | 賣出 (1,000 股，約 110.3/股) | 0.11 |
| 2026-06-22 | Agnes Tang | 董事 | 賣出 | 0.18 |

Notable:
- 大額賣出來自 10% 以上持股人 (Gapontsev 信託與 IP Fibre Devices)，不是 CEO 或 CFO。
- CEO Gitin Mark Milton 在窗口內只有 2026-02 的股票獎勵，無公開市場買賣。
- CFO Mammen Timothy 最近一次賣出為 2026-05-22 (120/股)，已超出 6 個月窗口。
- 唯一窗口內的公開市場買入為董事 Peeler John R (USD 0.20M)。
- 2025 年下半年起，IP Fibre Devices 與 Gapontsev 信託幾乎每月都有賣出，頻率規律。是否屬於預先安排的交易計畫 (10b5-1)，資料無法確認。
- 內部人持股比例約 39% (yf major_holders)，大部分集中於上述 10% 以上持股人，因此「內部人賣出」有相當部分是家族或大股東減持。

## Ownership shifts

- 機構持股比例約 79.2%，機構數 477 (yf major_holders，單一快照，無時間序列)。
- 網路來源 (Fintel) 提及最近一季機構持有人數下降，日期未明，無法確認趨勢方向。
- 內部人 / 大股東持續減持，對 float 的影響值得留意，但無足夠資料判斷機構是否同步出清。

## Net sentiment score

Composite: **neutral 偏空 (confidence: 低)**

- 分析師: 偏多 (6/9 buy，平均目標價遠高於近期報價)。權重中。
- 內部人: 偏空 (6 個月淨賣出約 USD 23.4M，主要為 10% 以上持股人的規律減持；僅有一筆董事買入)。權重高，因為金額大且持續。
- 散戶: 無資料 (Reddit / StockTwits 無法取得，X 無有效樣本)。不納入加權。
- 量化模型 (Trefis): 偏空，但日期為 2026-03，已過時。

信心低的原因: 散戶資料缺失；評級歷史快取疑似過期；網路來源的目標價、評級日期與股價互相衝突，尤其 Citi 的評級方向無法定案。

Divergence flag: **no (散戶側無資料，無法判斷與分析師是否相反)**。但分析師偏多與內部人淨賣出之間有明顯背離，這是值得後續確認的訊號，應由後續階段以原始 SEC Form 4 與最新股價驗證。

本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
