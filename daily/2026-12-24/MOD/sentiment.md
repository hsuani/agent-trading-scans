# Sentiment — MOD (Modine Manufacturing) as of 2026-12-24

**Data coverage:** Reddit (r/wallstreetbets, r/stocks) and StockTwits were both blocked, so retail sentiment rests only on search snippets and is low-quality. yf tool data loaded for ratings, insider and holders. Yahoo cookie/crumb fetches failed, but the yf endpoints still returned data. Most search results are undated or from other months, so they are not treated as December 2026 evidence.

## Analyst consensus

yf rec_summary (monthly rating buckets, counts of analysts):

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（本月，12 月） | 0 | 1 | 8 | 0 | 0 | 9 |
| -1m（11 月） | 1 | 9 | 0 | 0 | 0 | 10 |
| -2m（10 月） | 1 | 9 | 0 | 0 | 0 | 10 |
| -3m（9 月） | 1 | 7 | 0 | 0 | 0 | 8 |

Consensus as of the latest bucket: 1 buy / 8 hold / 0 sell. The prior three months were 9 to 10 analysts, almost all buy. **The 0m bucket conflicts with the prior three months and with the web snippets.** A Seeking Alpha snapshot dated 2026-11-16 shows 10 bullish and none neutral. An Investing.com page shows 8 buy and 0 hold, with an undated price. The `recommendations` call returned the same monthly summary and no firm-level upgrade or downgrade rows, so individual rating moves cannot be itemized.

Target prices: no reliable December 2026 target changes were found. D.A. Davidson's Buy with a $200 target is from December 2025, so it is not a current data point.

Unresolved: whether the sharp shift from buy to hold in the 0m bucket is a real December downgrade wave or a data artifact. Check MarketBeat, Benzinga or Seeking Alpha before relying on it.

## Retail social

- **Reddit:** blocked (WebFetch error: Claude Code cannot fetch www.reddit.com). No thread data was collected, so the tilt is unknown.
- **StockTwits:** blocked (api.stocktwits.com does not resolve in this session). It needs to be added to the session's allowed network domains before it can be used.
- **X / news chatter:** a Quiver Quantitative AI summary (undated) says MOD is a "hot topic on X" with a mix of excitement and wariness about recent price performance. This is a summary of post data, not direct posts. Buzz volume cannot be measured quantitatively. It is qualitatively described as elevated, with no baseline available.
- **Themes from search snippets:**
  - Data center pivot (a CMC Markets article asks whether the pivot is paying off).
  - Valuation: a Simply Wall St piece says the stock trades at a discount of roughly 30% to analyst targets, which raises the question of whether data center growth is already priced in. Trailing P/E is high, at roughly 78 on one snapshot.
  - Earnings trend: Q1 FY2026 sales up 3% and adjusted EPS up 2% YoY, per an Investing.com summary. This is modest growth against a high valuation.
  - Wide price range: the 52-week range is about $87.84 to $323.25 per a Seeking Alpha snapshot, which signals high volatility. Price snapshots conflict across pages ($130.55, $149.65, $188.72, $247.09), so no single current price is reliable.

## Insider activity

yf insider data, USD. The 6-month window is 2026-06-24 to 2026-12-24.

| 日期 | 人員 | 職稱 | 類型 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-12-18 | Brinker, Neil David | CEO | 選擇權行使（conversion，應為 $16.73 履約） | 38,652 | 0.65M |
| 2026-12-18 | Roth, Erin Jennifer | General Counsel | 股票授予（grant） | 10,324 | 0 |
| 2026-11-13 | Furlong, David G | Officer | 股票授予 | 307 | 0 |
| 2026-09-10 | Agen, Brian Jon | Officer | 選擇權行使 | 5,269 | 0.06M |
| 2026-09-10 | Agen, Brian Jon | Officer | 賣出 @ $180.30 | 4,306 | 0.78M |
| 2026-08-20 | 多位董事 | Director | 股票授予（約 812 至 1,389 股/人） | — | 0 |

Net 6mo: open-market buys **$0M**. Open-market sales **$0.78M**（1 transaction, Agen, Sept）. Option exercises（not buys）**$0.71M**，including the CEO's Dec 18 exercise. Most of the 6-month activity is grants and exercises, not sales.

Notable: the CEO's Dec 18 conversion is an option exercise. The data shows no matching December sale, so the exercise by itself is not a bearish signal.

Just outside the window（June 2026）, there were heavy insider sales: Agen $11.30M at $284.80 to $300.04（06-18）, Ashleman（director）$4.33M（06-16）, McGinnis $10.86M（06-01）. Sales in CFO Lucareli's account ran through 2025. Trailing-12-month insider selling is heavy, and recent 6-month activity is light. Quiver's claim of 29 sales and 0 buys in 6 months does not match the yf list and is not used.

## Ownership shifts

- insidersPercentHeld: 2.0%.
- institutionsPercentHeld: 100.7%. **This is above 100% and is not usable as-is**（likely a double-counting artifact from 13F data）.
- institutionsCount: 750.
- Trend over time: not available from the tools. The concentration figures cannot be used to judge a shift.

## Net sentiment score

**Composite: neutral, low confidence.**
- Analyst side: mildly bullish on the 9-to-10-analyst buy tally through November. The 0m bucket of 8 holds points to neutral-to-cautious, but it is unverified.
- Insider side: neutral. Very little open-market buying and modest recent selling, with grants and exercises dominating.
- Retail side: unknown to mixed. Reddit and StockTwits could not be read. X chatter is described as split between excitement and wariness.

**Divergence flag: not determinable.** The analyst tilt is either bullish（through November）or neutral（0m bucket）. The retail tilt is not measured, so no divergence call is supported. If the 0m hold shift is real, it would sit against a bullish-leaning retail narrative on the data center pivot, but that cannot be confirmed from the sources available.

**Key open items:**
1. Verify the 0m rating bucket (1 buy / 8 hold) against MarketBeat, Benzinga or Seeking Alpha.
2. Re-run Reddit and StockTwits once access is allowed.
3. Confirm the current price; the snapshots conflict.
4. Treat the institutional ownership figure (100.7%) as bad data.

No trade recommendation is made.

SENTIMENT REPORT COMPLETE
