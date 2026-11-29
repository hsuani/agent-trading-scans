# Sentiment — NVDA as of 2026-11-30 (資料截至 2026-11-29)

注意: Reddit 與 StockTwits 皆無法取得原始資料, 散戶面向資料品質低。

## Analyst consensus
資料來源: yfinance 經 pipeline/tools/yf (rec_summary, 目前期 0m)。

| 評級 | 0m (目前) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 10 | 10 | 10 | 9 |
| Buy | 39 | 49 | 49 | 48 |
| Hold | 12 | 2 | 2 | 2 |
| Sell | 2 | 1 | 1 | 1 |
| Strong Sell | 0 | 0 | 0 | 0 |

目前共 63 家: 49 buy (Strong Buy + Buy, 約 78%) / 12 hold / 2 sell。

近期變動: 上個月 (-1m 到 0m) Buy 由 49 降到 39, Hold 由 2 升到 12, Sell 由 1 升到 2, 共約 10 家由買進調降至持有, 屬一次明顯的評級下修群聚, 時間點與近期財報前後一致 (網路來源提到財報於 11/17 發布, 但日期互相矛盾, 未能完全確認)。Strong Buy 數量穩定在 10 左右, 高信念多頭未動搖。

Target price: 本次工具未提供目標價資料。網路摘要提到的 "$251" 共識目標價來源日期不明, 未採用。

網路來源提到 Summit Insights 調降至 Hold, Seeking Alpha 有人調降評級, Barclays 認為 leadership 議題 "In Limbo"。這些與 yfinance 的評級分布趨勢大致吻合, 但單一來源未獨立驗證。網路上 "只有一家 Sell" 的說法與 yfinance 的 2 家 Sell 不一致, 以 yfinance 為準。

## Retail social
- Reddit: 無法取得 (WebFetch 無法連上 www.reddit.com, r/wallstreetbets 與 r/stocks 皆失敗)。
- StockTwits / X: StockTwits API 無法解析 (api.stocktwits.com DNS 失敗, 需在 session 網路設定中允許該網域後才能重試)。X 無直接資料。
- 間接訊號: 一則網路新聞摘要引用 StockTwits 稱散戶情緒 "extremely bullish", 但這是二手轉述, 無法核對樣本數與時間窗, 僅供參考。
- 聲量 (buzz volume): 無法量化, 與典型水準比較無資料。
- 代表性標題 (二手轉述): "NVDA Premarket: Nvidia Leadership Decision Remains 'In Limbo'" (Barclays 觀點, StockTwits 新聞)。
- 主要主題 (依網路新聞歸納, 非原始貼文): (1) AI 泡沫疑慮與大型投資人減碼; (2) 估值便宜 (約 10x forward P/E, 五年低點); (3) 下一代 roadmap (Vera Rubin 之後) 不確定性; (4) 創辦人/CEO 接班或 leadership 討論。
- 傾向: 無法可靠判定, 以網路摘要看, 散戶偏多與分析師偏空評論並存。

## Insider activity
資料單位: USD。近 6 個月 (2026-05-29 至 2026-11-29) 公開市場交易:

| 類別 | 金額 (USD) | 筆數 |
|---|---|---|
| 公開市場賣出 (Sale) | 約 13.75 億 (1.37B) | 10 |
| 公開市場買入 (Buy) | 0 | 0 |
| 股票贈與 / 獎酬 (Gift / Grant) | 不計入金額 | 多筆 |

換算驗算: Stevens 合計 6.12M 股 × 約 $220 ≈ $1.35B, 與工具加總一致。

Notable:
- Mark A. Stevens (Director): 6 個月內 5 筆賣出, 合計約 $13.54 億 (2026-06-04 約 $2.2 億, 06-18 約 $1.86 億, 09-02 約 $4.11 億, 09-04 約 $2.36 億, 09-18 約 $3.00 億), 佔整體賣出金額 98% 以上。
- Timothy S. Teter (General Counsel): 3 筆賣出, 合計約 $1,790 萬 (08-31、09-21、11-19)。
- Stephen C. Neal (Director): 1 筆, 約 $330 萬 (06-03)。
- Colette M. Kress (CFO): 6 個月內無賣出 (前次為 2026-03-20 附近); 2026 年 3 月前後有賣出紀錄。
- Jen-Hsun Huang (CEO): 6 個月內無公開市場賣出, 僅 2026-06-16 贈與 400,000 股 (無金額); 2026-03-18 另有大規模贈與 (58,962,602 股, 無金額), 不計入。
- Tench Coxe (Director): 6 個月內 3 筆贈與 (無金額), 不計入。

解讀: 最大賣方為獨立董事 Stevens, 單一人佔金額絕大部分。Insider 無任何公開市場買入。大量董事賣出多半為既定計畫 (10b5-1) 或分散減持, 但工具無法確認計畫性質, 此點應保留。CEO 與 CFO 在 6 個月內無公開市場賣出, 這一點對 "管理層看空" 解讀偏弱。

## Ownership shifts
- 機構持股: 71.6% (機構總數 7,816 家); 機構佔流通股 74.6%。
- 內部人持股: 4.0%。
- 趨勢: 工具僅提供單一時點快照, 無歷史序列, 無法判定機構集中度趨勢是增加或減少。

## Net sentiment score
- 分析師面: 偏多 (78% buy), 但上月評級下修群聚, 動能轉弱。
- Insider 面: 偏空 (6 個月 $13.75 億賣出、零公開市場買入, 但集中於單一董事, 且 CEO/CFO 無賣出)。
- 散戶面: 無可靠資料, 不納入評分。
- 綜合: **中性** (信心: 低)。原因: 分析師多數仍 buy, 但近期下修明顯, insider 大額賣出有偏空訊號但來源集中、可能為計畫性, 散戶面資料缺失。

Divergence flag: **無法判定** (散戶資料缺失)。若以網路二手摘要看, 散戶偏多與分析師評級仍偏多方向一致, 與近期下修則方向相反, 此為低可信度觀察, 不作為正式背離訊號。

## Data gaps
- Reddit (r/wallstreetbets, r/stocks): 連線失敗, 無樣本。
- StockTwits: DNS 失敗, 需允許 api.stocktwits.com 網域。
- X: 無直接資料, 僅有網路新聞二手摘要。
- 目標價: 工具未提供。
- 網路來源多為 2025 年舊文或日期衝突, 已排除 2025 年內容, 2026 年內容未全部核實。

SENTIMENT REPORT COMPLETE
