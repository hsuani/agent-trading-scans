# Sentiment — ALAB as of 2026-12-20

資料完整度: 分析師與內部人資料可用；Reddit、StockTwits 無法取得（見下方）；WebSearch 結果零散且日期不明。整體信心偏低。

## Analyst consensus
目前 28 位分析師: 21 buy（7 Strong Buy + 14 Buy）/ 7 hold / 0 sell。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 | 買入類占比 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 7 | 14 | 7 | 0 | 28 | 75% |
| 前1月 (-1m) | 6 | 12 | 7 | 0 | 25 | 72% |
| 前2月 (-2m) | 7 | 11 | 8 | 0 | 26 | 69% |
| 前3月 (-3m) | 7 | 12 | 7 | 0 | 26 | 73% |

Recent moves: 過去一個月買入類評級淨增 3 家（18 → 21），hold 維持 7 家，無賣出評級。過去三個月買入類占比在 69%–75% 之間，變化不大。

限制: `recommendations` 工具回傳的內容與 `rec_summary` 相同，只有各期彙總，沒有個別升降評等事件與目標價變動紀錄，因此無法列出具體 upgrade / downgrade 日期與目標價調整。WebSearch 提到 Northland 由 Outperform 降至 Market Perform，以及 Fubon 以 Buy、目標價 500 美元首次覆蓋，但兩則均無可靠日期，未納入計分。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 端點均回傳 "unable to fetch"（疑似網路白名單限制），本次無貼文樣本，無法判定熱度與傾向。
- StockTwits / X: StockTwits 無法解析 api.stocktwits.com（DNS 失敗，疑似未列入 session 允許網域），無訊息流樣本。X 端未取得可靠即時內容。WebSearch 只找到 2026 年春季前後的媒體與評等彙整頁，未找到 2026 年 12 月的散戶討論。
- 聲量 (buzz volume): 無法量化，無法與平常水準比較。
- 散戶傾向: 無法判定（資料缺失）。
- Themes（僅依 WebSearch 媒體彙整，非散戶原文）: (1) 估值偏高，前瞻 P/E 約 111 倍（來源時點不明）；(2) 短期動能指標偏弱，TipRanks 標示短期情緒為負面；(3) 空單比例約 6.8% of float、put/call 約 1.12，屬中性偏防禦的選擇權訊號；(4) 分析師多數仍維持買入。

## Insider activity
統計區間 2026-06-20 至 2026-12-20（工具資料最後一筆為 2026-12-01，無 12-20 之後的資料）。

| 項目 | 筆數 | 股數 | 金額 (USD M) |
|---|---|---|---|
| 公開市場賣出 (Sale) | 17 | 801,391 | 253.0 |
| 公開市場買入 | 0 | 0 | 0 |
| 股票獎勵 (Stock Award) | 3 | 1,591 | 0.04 |

Net 6mo: 買入 0 USD M，賣出 253.0 USD M，淨賣出 253.0 USD M。獎勵與贈與不計入買賣。

依人員彙總（6 個月賣出, USD M）:
| 人員 | 職稱 | 賣出金額 (USD M) |
|---|---|---|
| ALBA MANUEL | Director | 132.5 |
| MOHAN JITENDRA | CEO | 50.7 |
| GAJENDRA SANJAY | President | 50.7 |
| DYCKERHOFF STEFAN A | Director | 15.6 |
| MAZZARA PHILIP | General Counsel | 3.2 |
| MAYER BETHANY J | Director | 0.3 |
| COTA GERMAINE | Officer | 0.02 |

Notable:
- ALBA MANUEL（Director）: 2026-07-01 多筆賣出，價格約 430–468 USD，合計約 132.5 USD M，為期間內最大賣方。
- MOHAN JITENDRA（CEO）與 GAJENDRA SANJAY（President）: 2026-08-17 各賣出 90,630 股，價格約 334–352 USD，各約 30.8 USD M；2026-11-16 再各賣出 96,089 股，價格約 202–211 USD，各約 19.9 USD M。
- DYCKERHOFF STEFAN A（Director）: 2026-07 至 2026-11 間多次小額賣出，合計約 15.6 USD M。
- 全部期間（自 2025-02 起）賣出 100 筆、合計約 1,329 USD M；6 個月以外的資料未納入本期淨額。
- 本期無 CFO 交易紀錄（CFO 於 2025 年有賣出，不在本區間內）。
- 限制: 工具未提供 10b5-1 計畫標記，無法判斷賣出是否為預先排定。

以成交價推算的股價區間（僅供參考，非報價）: 2026-07 約 430–468、2026-08 約 334–352、2026-09 約 273–288、2026-11 約 201–211、2026-12-01 約 225。賣出價格自 7 月至 11 月大致下降一半以上。

## Ownership shifts
- 內部人持股: 約 10.1%
- 機構持股: 約 74.5%（占流通股約 82.9%）
- 機構家數: 1,395
- 趨勢: 工具只回傳單一時點快照，無法判斷機構持股近期增減。

## Net sentiment score
Composite: **中性 (信心低)**，分項如下:
- 分析師: 偏多（信心中高；21/28 買入類，0 賣出，近月淨增 3 家買入評等）
- 內部人: 偏空（信心中高，單純就賣出規模而言；6 個月淨賣出約 253 USD M，無公開市場買入）
- 散戶: 無法判定（Reddit 與 StockTwits 皆無資料）

Divergence flag: **無法判定（散戶端缺資料）**。若只看機構分析師與內部人，兩者方向相反: 分析師買入、內部人大量賣出，此為值得留意的分歧，但並非散戶與分析師之間的分歧。待 Reddit 或 StockTwits 可用後再重新評估。

## 待補事項
1. api.stocktwits.com 與 reddit.com 需於 session 網路設定中允許後重試。
2. 需要個別評等變動與目標價紀錄，才能判斷分析師近期是加碼還是減碼。
3. 內部人賣出是否為 10b5-1 計畫，需查 SEC Form 4 附註。

SENTIMENT REPORT COMPLETE
