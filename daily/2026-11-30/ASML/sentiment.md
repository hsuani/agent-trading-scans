# Sentiment — ASML as of 2026-11-30

資料品質提醒：Reddit 兩個 subreddit 抓取失敗，StockTwits 因 api.stocktwits.com 無法解析而無資料，insider 查詢回傳空陣列。零售情緒主要靠網路搜尋摘要的第三方彙整數字，可信度低於直接抓取。

## Analyst consensus

41 位分析師（yfinance rec_summary，當期）：7 Strong Buy / 31 Buy / 2 Hold / 1 Sell / 0 Strong Sell，即約 90% 偏多。

近 3 個月趨勢（單位：家數）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（當期） | 7 | 31 | 2 | 1 | 0 |
| -1m | 7 | 31 | 2 | 1 | 0 |
| -2m | 7 | 31 | 3 | 1 | 0 |
| -3m | 6 | 32 | 4 | 1 | 0 |

Hold 從 4 降到 2，偏多家數小幅增加，沒有評級下調的跡象。

目標價（來源不一致，需留意）：
- MarketBeat：共識目標價約 2,079.12 USD
- Benzinga（更新於 11-12）：股價約 1,527.33 USD，共識目標價 1,705.00 USD
- 目標價共識差距約 20%，無法確定哪個數字最新，本報告不採用單一數字。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：直接抓取失敗。替代資料為彙整網站：一個情緒追蹤站給出 Reddit 專屬分數 58/100（中性），並標示低於 30 日均值。
- **StockTwits**：無法連線。搜尋摘要引用一則留言，語氣偏多：「nothing moves in the AI world without this company」。
- **X / 新聞**：一個情緒追蹤站綜合分數 76/100（偏多），但同樣標示近期轉弱、低於 30 日均值。
- **討論量**：無法量化。Tradestie 曾於 2026-10-14 報導 ASML「trending on Reddit」。

Tilt：整體偏多但有轉弱跡象（綜合 76 偏多、Reddit 專屬 58 中性）。

Themes：
- 偏多：定價能力、訂單能見度可延伸至 2030 年；供給「實質售罄」至少到 2028 年（來源為公司說法，未逐一核對）。
- 偏空：估值偏高；技術面 MACD 偏空、RSI 約 41.9。
- 地緣政治：一次中國晶片進展引發的拋售，BofA 認為反應過度並維持看多。

## Insider activity

Net 6mo：無法判定。yfinance insider 回傳空陣列，無法區分「確實無交易」與「抓取失敗」。內部人持股僅約 0.009%。ASML 是荷蘭上市公司，在 NASDAQ 掛牌，此處無法確認 CEO/CFO 的交易。

## Ownership shifts

- 機構持股約 19.9%，機構家數約 2,994
- 只有單一時點快照，無法判斷季度趨勢

## Net sentiment score

綜合判斷：**偏多（信心中等偏低）**

- 分析師：偏多（約 90% Buy/Strong Buy，評級小幅上修）
- 零售：偏多但轉弱（綜合 76，Reddit 專屬 58）
- 內部人：無資料，不納入評分
- 機構：持股穩定，無明顯減持跡象

信心偏低的原因：零售面的主要來源（Reddit、StockTwits）都沒取到，且目標價共識來源之間差距約 20%。

Divergence flag: **否**。零售與分析師方向一致（都偏多），但零售動能較前期降溫，可視為輕微背離。

SENTIMENT REPORT COMPLETE
