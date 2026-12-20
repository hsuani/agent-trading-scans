# Sentiment — IRM as of 2026-12-20

資料完整度提醒: 本次 Reddit 與 StockTwits 皆無法取得 (見下方), 散戶面僅有間接新聞資料, 整體信心偏低。Analyst 與 insider 數據為 yfinance 快照, 最新價格點約為 2026-11-06 (USD 105.02)。

## Analyst consensus

| 評級 | 0m (本期) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 4 | 4 | 4 | 4 |
| Buy | 8 | 7 | 7 | 7 |
| Hold | 1 | 0 | 0 | 0 |
| Sell | 1 | 1 | 1 | 1 |
| Strong Sell | 0 | 0 | 0 | 0 |
| 合計 | 14 | 12 | 12 | 12 |

目前分布: 14 家中 12 家 Buy 或 Strong Buy (約 86%), 1 Hold, 1 Sell。

近期變化: 相較上一期, Buy 由 7 增至 8, Hold 由 0 增至 1, Sell 持平。yfinance 的 recommendations 端點本次只回傳彙總計數, 無法確認個別升降評等的券商與日期, 也無法確認目標價變動。

目標價參考: WebSearch 找到的 TipRanks 頁面顯示平均 12 個月目標價約 USD 125.57, 日期不明, 與 2026-11-06 價位相比約 20% 上行空間。Benzinga 顯示 put/call ratio 0.55 (資料約為 2026-10-16)。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的搜尋端點回傳 "unable to fetch" (軟失敗)。本次無法計算貼文數、分數或語氣比例。
- StockTwits / X: StockTwits API 因網域無法解析而失敗 (軟失敗), 需在 session 網路設定允許 api.stocktwits.com 才能重試。X 端無直接資料。
- 替代來源 (WebSearch): 搜尋結果以財經媒體與 Barchart、Yahoo Finance 的分析文章為主, 不是散戶貼文, 因此只能當作「媒體框架」而非散戶情緒。代表性標題: "Analysts Remain Bullish on Iron Mountain (IRM) Amid Storage, Rentals, and ALM Business Growth" (媒體偏多)。
- 聲量 (相對量): 無法量化, 本次不作判斷。
- Themes (從媒體與分析文章歸納):
  - 多頭: 資料中心擴張與儲存、租賃業務成長; 2026 年至 Q2 股價累計漲幅接近 50%, 且連續四季優於市場預期。
  - 空頭: Gotham 做空報告質疑估值偏高、槓桿與現金流品質; 分析師多數回應 "no materially new information"。此報告發布於 2025 年底, 可能已過時。
  - 整體: 媒體與分析師口徑偏多, 空頭論點集中在估值。

## Insider activity

Window: 2026-06-20 至 2026-12-20 (6 個月)。金額單位 USD M。

| 日期 | 姓名 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-07-01 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.73 |
| 2026-07-01 | KIDD MARK | Officer | 賣出 | 6,000 | 0.75 |
| 2026-08-06 | MCINTOSH GREG W | Officer | 賣出 | 11,839 | 1.51 |
| 2026-08-07 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.68 |
| 2026-08-07 | KIDD MARK | Officer | 賣出 | 6,000 | 0.74 |
| 2026-09-01 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.39 |
| 2026-09-01 | KIDD MARK | Officer | 賣出 | 6,000 | 0.69 |
| 2026-09-01 | MCINTOSH GREG W | Officer | 賣出 | 5,000 | 0.58 |
| 2026-10-01 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.25 |
| 2026-10-01 | MCINTOSH GREG W | Officer | 賣出 | 5,000 | 0.55 |
| 2026-11-02 | MCINTOSH GREG W | Officer | 賣出 | 5,000 | 0.58 |
| 2026-11-06 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.07 |
| 2026-11-12 | RAKOWICH WALTER C. | Director | 贈與 (非市場賣出) | 5,000 | 0 |
| 2026-12-01 | MEANEY WILLIAM L | CEO | 賣出 | 38,474 | 4.08 |
| 2026-12-01 | KIDD MARK | Officer | 賣出 | 10,000 | 1.06 |
| 2026-12-01 | MCINTOSH GREG W | Officer | 賣出 | 5,000 | 0.53 |

合計 (6 個月):
- 買入: 0 (本窗口內無公開市場買入)
- 賣出: 約 USD 33.2M (CEO Meaney 約 26.2M, Kidd 約 3.2M, McIntosh 約 3.8M)
- 淨額: 約 -USD 33.2M

手算驗證: 2026-12-01 Meaney 38,474 股 × 約 USD 106 ≈ USD 4.08M, 與工具金額吻合。

說明:
- Meaney 幾乎每月 1 日 (或次一交易日) 進行約 38,474 股的選擇權行使後賣出 (行使價 USD 37.00), 形態呈規律性, 較像計畫性或 10b5-1 式的例行出售, 而非對股價的主動看法。此為推論, 本次未能從 SEC 申報確認是否為 10b5-1 計畫。
- 2026-03 曾有較大量的 CEO 賣出 (約 USD 47M 合計), 但已在 6 個月窗口之外。
- 窗口內沒有任何董事或高管公開市場買入。最近一次公開市場買入為 2025-11-19 獨立董事 Kelly 約 USD 3K, 屬小額。

## Ownership shifts

- 機構持股: 約 88.1% (institutionsPercentHeld), 機構數 1,599
- 內部人持股: 約 0.87%
- 趨勢: 工具只回傳單一快照, 無歷史序列, 無法判斷機構集中度是增加或減少。
- 結論: 機構持股比例高, 內部人持股比例低, 籌碼以機構為主; 集中度變化待下次快照比對。

## Net sentiment score

Composite: 偏多 (mildly bullish), 信心 低-中。

依據:
- 分析師: 高度偏多 (86% Buy/Strong Buy), 信心 中 (資料為近期快照, 目標價日期不明)。
- 散戶: 無資料 (Reddit 與 StockTwits 皆失敗), 只有媒體框架偏多。
- Insider: 窗口內 USD 33.2M 淨賣出, 無買入, 但主要來自 CEO 規律性行使後賣出, 解讀權重低。

Divergence flag: 無法判定 (缺散戶資料, 無法比對散戶與分析師傾向)。
另一個值得注意的分歧: 分析師偏多與 insider 淨賣出方向相反, 但 insider 賣出形態偏例行, 不宜直接視為看空訊號。

資料缺口與後續:
1. 允許 api.stocktwits.com 後重試 StockTwits。
2. Reddit 端點恢復後重抓 r/wallstreetbets 與 r/stocks。
3. 補抓最新 IRM 股價 (目前價格點為 2026-11-06), 以計算目標價距離。
4. 取得歷史 institutional holders 快照, 判斷機構持股趨勢。

SENTIMENT REPORT COMPLETE
