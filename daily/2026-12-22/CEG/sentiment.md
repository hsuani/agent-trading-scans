# Sentiment — CEG as of 2026-12-22

> 資料完整度提示: 本次 Reddit 與 StockTwits 皆無法取得 (見下方), 散戶情緒部分缺資料, 結論信心偏低。另外 as-of 日期 2026-12-22 晚於系統今日日期 2026-12-21, 新聞與價格為 2026-12-12 至 12-14 前後的快照, 使用前需以即時報價核對。

## Analyst consensus

Yahoo (yfinance) 0m 期間: 6 Strong Buy / 13 Buy / 7 Hold / 0 Sell / 0 Strong Sell (共 26 家)。Buy 類合計 19 家 (約 73%), Sell 類 0 家。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 0m (現在) | 6 | 13 | 7 | 0 | 26 |
| -1m | 6 | 13 | 6 | 0 | 25 |
| -2m | 6 | 14 | 5 | 0 | 25 |
| -3m | 6 | 12 | 4 | 0 | 22 |

Recent moves:
- Hold 家數三個月內由 4 增至 7, Buy 類持平, 代表邊際上有家數轉為中性, 但沒有出現 Sell 評等。
- Citigroup 於 2026-07-01 目標價下調至 USD 297 (來源為第三方彙整, 未直接核實)。
- KeyBanc 於 2026-12-09 目標價由 USD 321 下調至 USD 308, 維持正向評等 (第三方報導, 日期與數字需核實)。
- 第三方平均目標價: Investing.com 約 USD 352.9 (日期不明); TradingKey 報導 2026-12-14 前一個月平均目標約 USD 340, 區間約 USD 251 至 399。
- 來源間家數不一致: Barchart 稱 22 家 (16 Strong Buy / 1 Moderate Buy / 5 Hold); Investing.com 稱 20 Buy / 0 Sell / 3 Hold。本表以 yfinance 為準。

## Retail social

- Reddit: **無法取得**。r/wallstreetbets 與 r/stocks 的 search.json 抓取被封鎖 (回應 "unable to fetch"), 無貼文樣本、無法判斷熱度與多空傾向。
- StockTwits: **無法取得**。api.stocktwits.com DNS 解析失敗, 該域名需於 session 網路設定中開放後方可重試。
- X / 新聞: 以網路搜尋代替, 結果以財經媒體文章為主, 未找到可靠的散戶貼文樣本。
- 聲量 (mention volume) 無法與基準比較, 不予評估。
- Themes (由新聞與媒體摘要歸納, 並非散戶原文):
  - 股價弱勢與政治定價風險: TIKR 認為 2026 年股價下跌約 36% 主因為政策與定價疑慮, 而非財報表現 (財報有 Q3 beat 與第二次上調指引)。
  - 估值與回檔爭論: 價格接近 52 週低點, 部分文章以 "sell or load up" 形式探討逢低買進。
  - 核電與 AI 資料中心需求敘事仍為主要多頭論點, 但本次搜尋未找到 2026-12 月的相關新聞。
- 散戶多空傾向: **無法判斷** (資料缺失)。

## Insider activity

Net 6mo (2026-06-22 至 2026-12-22): $0.42M 公開市場買進, $0 賣出。另有非現金的董事股票授予約 $0.12M。

Notable:
- Roger W. Crandall (Director): 2026-08-11 公開市場買進 1,500 股, 每股 USD 278.62, 合計約 USD 0.42M。為此期間唯一的現金買進交易。
- Crandall: 2026-08-04 股票授予 462 股, 每股 USD 267.25, 約 USD 0.12M (非市場交易)。
- 其他董事 2026-04-28 授予 556 股 (每股 USD 305.71) 落在 6 個月窗口之外, 不計入。
- CEO Joseph Dominguez、CFO Daniel Eggers 等於 2026-02-09 的持股紀錄無金額欄位, 且日期在窗口之外, 不計入。
- 最近一筆大額賣出為 2025-02 (Bauer, USD 1.24M), 同樣在窗口之外。
- 結論: 6 個月內 內部人以買方為主 (金額小, 且只有一名董事), 高階主管 (CEO/CFO) 在窗口內無買賣紀錄。

## Ownership shifts

- 機構持股約 85.1% (流通股比例 85.4%), 機構家數 2,545。
- 內部人持股約 0.35%。
- 僅有單一時點快照, 無法判斷機構持股趨勢是增加或減少, 需比對前期資料。

## Net sentiment score

Composite: **bullish (信心低)**

- 分析師面: 偏多。73% 為 Buy 類, 0 Sell, 但 Hold 家數上升, 且近期有兩次目標價下調。
- 內部人面: 小幅偏多。窗口內僅一筆董事公開市場買進, 無高階主管買賣。
- 散戶面: 無資料, 不計入。
- 價格與新聞面: 偏空。股價接近 52 週低點 (USD 約 225 至 378.5 區間之低端), 年內跌幅大。
- 因為散戶資料缺失、價格資料為快照, 信心評為低。

Divergence flag: **無法評估** — 因為缺少散戶資料, 無法判斷散戶與分析師是否方向相反。另一個值得留意的是「分析師評等偏多 vs 股價與新聞偏空」的張力, 並非散戶與分析師之間的背離。

## Data gaps and follow-up

1. Reddit (r/wallstreetbets, r/stocks) 無法存取, 需於 session 網路設定中開放或改用其他來源。
2. StockTwits 無法解析, 需開放 api.stocktwits.com。
3. 日期核對: 本報告 as-of 2026-12-22, 但系統今日為 2026-12-21, 部分新聞與價格為 12 月中的快照, 需用即時報價更新。
4. 機構持股趨勢需要前期快照比較。

SENTIMENT REPORT COMPLETE
