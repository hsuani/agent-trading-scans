# Sentiment — IPGP as of 2026-12-25

資料可信度提醒：本次 Yahoo Finance 相關主機多數被 proxy 拒絕 (403)，Reddit 直接拒絕存取，StockTwits 依任務限制未抓取。以下以 yf 工具可取得的分析師與內部人資料為主，散戶情緒欄位大多為 DATA_UNAVAILABLE。

## Analyst consensus

| 評級 | 家數 |
|---|---|
| Strong Buy | 2 |
| Buy | 4 |
| Hold | 2 |
| Sell | 0 |
| Strong Sell | 1 |
| 合計 | 9 |

6 buy (含 strong buy) / 2 hold / 1 sell (含 strong sell)。

Recent moves: yf recommendations 工具回傳的三個月份快照 (0m、-1m、-2m) 家數完全相同，近兩個月未見評級淨變動；工具未提供個別券商的升降等級明細，因此無法確認個別 upgrade/downgrade 日期。WebSearch 搜尋結果中出現「Needham upgrades IPG Photonics」的標題，但未能確認日期與內容，視為未驗證。

Target price: 次要來源 (CleaRank) 列出 9 位分析師的中位數 12 個月目標價為 $100.00，較當時股價高約 44.8%。來源未附日期，且其他快照日期不明，目標價變動趨勢為 DATA_UNAVAILABLE。

Price context (次要來源，2026-12-17): 股價約 $69.04，低於 50 日均線 $69.33 約 0.4%，低於 200 日均線 $93.83 約 26.4%。Macroaxis 於 12/15 將趨勢標為 Downtrend。52 週區間來源互相矛盾 ($56.55–$155.82 vs 48.59–110.00)，不採信。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 皆被拒絕存取 (WebFetch 回報無法存取 www.reddit.com)，依規定不重試。樣本討論串 0 則，散戶傾向 DATA_UNAVAILABLE。
- StockTwits: 本次未抓取 (任務限制不使用金融類 WebFetch)，DATA_UNAVAILABLE。
- X / 新聞討論: WebSearch 未找到 2026 年 12 月專門討論 IPGP 情緒的文章。可見的財經與入口網站內容多為股價與評級快照，缺乏可辨識的散戶論述。
- 討論量 (buzz volume): DATA_UNAVAILABLE，無法與平常水準比較。
- Themes (由次要來源摘要歸納，非散戶原文):
  - 股價位於 200 日均線之下，趨勢偏弱。
  - 大型半導體或國防客戶出貨時點若延後，財報可能受衝擊 (Motley Fool 類文章的論點)。
  - 毛利率回升速度被質疑，有文章以「Slog Toward Historic Margins Is Taking Too Long」作為看空理由。
- 散戶傾向: DATA_UNAVAILABLE (無足夠樣本，不做多空判斷)。

## Insider activity

視窗：2026-06-25 至 2026-12-25 (yf insider 最新交易日為 2026-11-03)。

| 項目 | 金額 (USD M) | 筆數 |
|---|---|---|
| 買進 (open-market purchase) | 0.2 | 1 |
| 賣出 | 23.4 | 11 |
| 淨額 | −23.2 | — |

Net 6mo: $0.2M buys, $23.4M sells (USD M)。

Notable:
- 賣出金額大多來自 >10% 大股東實體：Valentin Gapontsev Trust I (2026-07-21 約 $5.8M，2026-09-02 約 $2.1M，2026-11-03 約 $1.6M)，以及 IP Fibre Devices Ltd (2026-06-29 約 $6.8M，2026-08-05 約 $2.9M，2026-07-31 約 $2.3M，2026-10-02 約 $1.3M)。這兩者屬於大股東層級，並非 CEO/CFO 的個人決策，解讀上需保留。
- 董事 Eugene Scherbakov (同時為 >10% 持有人) 有多筆小額賣出，合計約 $0.8M。
- General Counsel Angelo LoPresti 於 2026-06-29 以 $110.33 賣出 1,000 股，約 $0.1M。
- 唯一的公開市場買進：董事 John R. Peeler 於 2026-08-26 以約 $72.84–74.57 買進 2,710 股，約 $0.2M。
- CEO Mark Gitin 於視窗內無公開市場交易，僅有 2026-02-18 的股票授予 (視窗外)。CFO Timothy Mammen 最近一筆為 2026-05-22 賣出 (視窗外)。
- 股價區間：內部人賣出價格多介於 $100–$137 (2026 年上半年)，目前股價約 $69 (12/17)，賣出價高於現價。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 38.96%
- 機構持股 (institutionsPercentHeld): 79.59%
- 機構家數 (institutionsCount): 486
- 趨勢 (季度變化): DATA_UNAVAILABLE，目前僅為單一快照。
- 資料品質注意: institutionsFloatPercentHeld 回傳 130.4%，超過 100%，疑為來源計算問題，本報告不採用該數值。

## Net sentiment score

Composite: **偏空 (bearish-leaning neutral)，信心度低**

依據:
- 分析師面: 6/9 買進，評級分布偏多，且近兩個月無淨變動，屬偏多但無動能。
- 內部人面: 6 個月淨賣出約 $23.2M，但多數來自 >10% 大股東實體，個人買進僅一筆，偏空訊號的解讀力道有限。
- 價格趨勢: 股價低於 200 日均線約 26%，趨勢偏弱 (次要來源)。
- 散戶面: 資料不足，無法納入評分。

信心度低的原因: 散戶來源全數缺失、股價與目標價來自次要來源且日期不一致、內部人資料距今約 7 週。

Divergence flag: **無法判定 (no)**。分析師傾向偏多、內部人傾向偏空，兩者方向相反，但散戶傾向缺失，無法確認是否存在散戶與分析師背離。

資料缺口與日期提醒:
- Reddit、StockTwits、X 即時討論量: DATA_UNAVAILABLE
- 分析師評級快照日期未知，價格資料截至 2026-12-17
- 內部人最新交易 2026-11-03

SENTIMENT REPORT COMPLETE
