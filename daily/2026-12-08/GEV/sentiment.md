# Sentiment — GEV as of 2026-12-08

**資料缺口**: Reddit (r/wallstreetbets, r/stocks) 抓取失敗 (Claude Code 無法連線 www.reddit.com)；StockTwits 因 api.stocktwits.com 無法解析 (DNS 失敗) 而無資料，需在 session 網路設定中允許該網域後才能重試，本次未重複嘗試。X 與新聞僅以一次 WebSearch 補充，且多數結果為 2025 年或更早，無 2026-12 當月資料。

## Analyst consensus

目前 (yfinance rec_summary) 共 37 家: **31 buy (強力買進 7 + 買進 24) / 6 hold / 0 sell**。買進以上佔比 84%，無任何賣出評等。

| 期間 | Strong Buy | Buy | Hold | Sell | 買進以上合計 |
|---|---|---|---|---|---|
| 當期 (0m) | 7 | 24 | 6 | 0 | 31 |
| -1m | 7 | 25 | 5 | 0 | 32 |
| -2m | 6 | 26 | 6 | 0 | 32 |
| -3m | 6 | 24 | 7 | 0 | 30 |

近四個月評等分布穩定，買進以上家數在 30 至 32 之間震盪，無結構性轉向。yfinance 僅提供家數統計，無個別升降評與目標價明細，因此無法確認具體誰升評或降評。

目標價 (次級來源，未經 yfinance 驗證): 2026-11 下旬一篇文章引用平均目標價約 $1,148，股價約 $715，隱含上漲空間約 60%。

**不一致點**: 一篇 Stocktwits 新聞提到 GLJ Research 新發 Sell 評等 (目標價 $470)，但 yfinance 顯示 0 sell。可能原因是該評等未被 yfinance 彙整，或文章日期與本次資料不同步。此項標記為未確認。

## Retail social

- **Reddit**: 無資料 (抓取失敗)。
- **StockTwits / X**: StockTwits 無資料。WebSearch 找到一篇 Stocktwits 新聞，標題語意為 GLJ 賣出評等後股價重挫，但散戶認為是買進機會。此為媒體轉述，非原始貼文，無法量化。
- **聲量**: 無法量化，相對常態不明。
- **散戶傾向**: 數據不足，無法給出可靠判斷。散戶意見以媒體轉述為主，偏逆勢買進；選擇權市場的次級報導 (Benzinga) 則描述近期選擇權交易情緒偏負面。兩者方向不一。
- **主要主題 (次級來源)**: AI 資料中心電力需求是多方核心論點；空方關注股價本季下跌、本益比收縮、以及 2026-11 選後對 AI 基礎建設相關股的負面情緒。

## Insider activity

6 個月窗口 (2026-06-08 至 2026-12-08)，**淨買入 $0 / 公開市場賣出 $0**。

窗口內僅有 2026-12-01 兩筆 CFO Kenneth Scott Parks (17,730 股) 與 Pablo Koziner (3,547 股) 的紀錄，無金額、無交易代碼，與 2025-12-01 的 17,730 股完全相同，判斷為年度股權歸屬，非市場買賣。

窗口外的近期 officer 賣出 (供背景參考，不計入 6 個月淨額):

| 日期 | 人員 | 職位 | 股數 | 單價 (USD) | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-03-03 | Steven Baert | Officer | 5,300 | 850.00 | 4.51 |
| 2026-05-14 | Matthew Potvin | Officer | 2,333 | 1,059.09 | 2.47 |
| 2026-06-01 | Victor Abate | Officer | 4,819 | 948.08 | 4.57 |

2026-02 至 2026-06 期間合計 officer 賣出約 USD 11.6M，無公開市場買入。CEO Scott Strazik 於 2026-04-27 有一筆衍生性證券轉換 (44,496 股，成本 $92–150)，有 USD 5.35M 的名目價值，但不是賣出，且位於窗口外。

換算核對: Abate 4,819 × $948.08 ≈ $4.57M，與來源一致。

**解讀**: 內部人近六個月無買入，過去半年有持續性的 officer 減持，但單筆金額與持股比例相比不算大。CEO 與 CFO 在窗口內無公開市場買賣。

## Ownership

- 機構持股: 79.98% (institutionsCount 4,225 家)
- 內部人持股: 0.14%
- 歷史趨勢: yfinance 僅提供單一時點快照，無法判斷機構集中度的變化方向。

## Net sentiment score

**綜合: 分析師面偏多，內部人與股價動能偏中性至偏空，散戶面無可靠資料。整體判斷為中性偏多，信心低。**

- 分析師面 (高信心): 偏多。31/37 買進以上，四個月穩定，無賣出評等。
- 內部人面 (中信心): 中性偏空。6 個月無公開市場買入，前期有 officer 賣出。
- 散戶面 (低信心): 無直接資料。僅有間接訊號，方向不一。
- 股價動能 (次級來源，未驗證): 2026-07 底至 11 中旬約下跌 24%，主要由本益比收縮驅動，非盈餘下修。

**Divergence flag: 是 (弱)**。分析師傾向偏多，而選擇權與部分媒體描述的市場情緒偏負面，兩者方向相反。但此訊號只來自次級報導，且散戶原始貼文缺失，信心低，不宜單獨作為判斷依據。

## 限制與後續

1. Reddit 與 StockTwits 須重試，後者需在網路設定中允許 api.stocktwits.com。
2. 目標價、股價與 GLJ 評等等次級來源數字需與即時報價核對。
3. 窗口邊界: Abate 2026-06-01 的賣出在 6 個月窗口外 7 天，若窗口放寬至 2026-06-01，淨額會變為約 -$4.57M。

本報告僅整理情緒資料，不構成交易建議。

Sources:
- [Stocktwits 新聞: GLJ Sell 評等後的散戶反應](https://stocktwits.com/news-articles/markets/equity/gev-stock-plunges-after-new-sell-rating-but-retail-investors-smell-a-buying-opportunity/cZtVy4RRBTj?.tsrc=rss)
- [24/7 Wall St. 2026-11-27 目標價文章](https://247wallst.com/investing/2026/11/27/ge-vernova-dropped-another-11-this-month-it-will-gain-95-within-12-months-predicts-one-wall-street-pro/)
- [Trefis GEV 頁面](https://www.trefis.com/data/companies/GEV?from=section_ticker)
- [Benzinga GEV 報告與選擇權情緒](https://www.benzinga.com/quote/GEV/report)

SENTIMENT REPORT COMPLETE
