# Sentiment — DLR as of 2026-12-06

## Analyst consensus
34 家覆蓋中 30 buy（strongBuy 6 + buy 24）/ 4 hold / 0 sell，買進比例約 88%。與前兩個月相比，hold 由 5 降為 4、strongBuy 由 5 升為 6，sell 持續為 0。

資料來源注意：`recommendations` 工具回傳內容與 `rec_summary` 相同，只有三個月的計數快照，沒有個別評等變動明細，因此「近期評等變動」只能靠新聞補充。

近期評等與目標價變動（新聞來源，日期皆早於 2026-06，未能在 2026-12 前確認是否仍有效）：
- Barclays：1 月由 Underweight 升至 Equal-Weight。
- BofA Securities：1 月由 Buy 降至 Neutral，目標價由 $210 降至 $170。
- HSBC：4 月底由 Buy 降至 Hold，目標價由 $193 升至 $210。
- Scotiabank：4 月 27 日目標價由 $195 升至 $222。
- Deutsche Bank：5 月維持 Buy，目標價升至 $220。

2026-06 之後沒有找到可確認的評等變動。新聞來源之間的家數與目標價互有出入（例如 Benzinga 顯示 27 家、Barchart 顯示 33 家），以 yf 的 34 家快照為準。

## Retail social
- Reddit：無法取得。r/wallstreetbets 與 r/stocks 的搜尋端點皆被封鎖（WebFetch 無法連線 www.reddit.com），無法計算提及次數或取樣貼文，散戶傾向無法判定。
- StockTwits / X：StockTwits 的網域無法解析（api.stocktwits.com 不在允許網路範圍內），已略過。X / 新聞搜尋只找到 2026 年 1 月至 5 月的文章，沒有 2026-12 的散戶討論，無法評估近期聲量。
- 散戶聲量（相對基準）：無法量化，標記為「資料缺口」。
- Themes：無可靠樣本。媒體文章中反覆出現的主題為 AI 資料中心租賃需求、目標價上調，以及個別評等的分歧（BofA 的降評 vs Scotiabank / Deutsche 的加碼）。這些是分析師與媒體的論述，不是散戶的論述。
- 散戶傾向：無法判定（bullish / bearish / mixed 皆無足夠樣本）。

## Insider activity
Net 6mo（2026-06-06 至 2026-12-06）：$0 公開市場買入，$0.04M 賣出（1 筆）。
- 唯一區間內交易：PATTERSON MARK R（Director）2026-08-27 賣出 200 股，單價 $193.96，約 $0.04M（已驗算：200 × 193.96 ≈ $38.8K）。
- 區間內其他紀錄皆為獎勵授予（grant，$0 或非市場買入）：MANDEVILLE JEAN F H P（Director）2026-05-29 獲 1,289 股（在區間外，僅供參考）、KORNEGAY CHRISTINE BESEDA（Officer）2026-03-13 獲 626 股（區間外）。
- CEO / CFO 在區間內無任何交易。最近一次 CEO 交易為 POWER ANDREW P 2025-09-15 賣出 58,000 股，單價約 $175.1，約 $10.16M（區間外，但屬於大額賣出，值得留意）。CFO MERCIER MATT 最後一筆紀錄為 2024-12-12 賣出（區間外）。
- 整體解讀：內部人士淨態度偏中性至略偏空，主要依據是 CEO 在 2025 年的大額賣出與區間內的小額董事賣出，沒有內部人士公開市場買入。

## Ownership
- institutionsPercentHeld 回傳 1.0022（即 100.22%），超過 100%，明顯是資料重複計算的問題，不宜直接引用。institutionsCount 為 1,827。
- insidersPercentHeld 為 0.03%，內部人士持股比例極低。
- 工具只提供單一時點快照，無法判斷機構持股的增減趨勢。

## Net sentiment score
Composite: **bullish（信心：中低）**。
- 分析師側（權重最高）：88% buy，0 sell，評等偏多，目標價區間仍在上方。
- 內部人士側：區間內無公開市場買入，只有一筆小額董事賣出，以及 2025 年 CEO 大額賣出，偏中性至略偏空。
- 散戶側：無資料，無法計入。
- 信心偏低的原因：只有單一類型來源（分析師）有效，其他三項皆為資料缺口；新聞中的評等與目標價資料也已有數月未更新。

Divergence flag: **無法判定（no）**。散戶傾向資料缺口，無法確認是否與分析師傾向相反。若日後取得 Reddit 或 StockTwits 資料，需再次評估。

## 資料缺口與待補項目
1. Reddit（r/wallstreetbets、r/stocks）被封鎖，散戶聲量與傾向皆缺。
2. StockTwits 網域未開放，需由使用者在 session 網路設定中允許 api.stocktwits.com 後才能重試。
3. 2026-06 以後的個別評等變動未取得，建議以現時 analyst tracker 核對。
4. institutionsPercentHeld 數值異常（>100%），機構持股趨勢無法評估。

SENTIMENT REPORT COMPLETE
