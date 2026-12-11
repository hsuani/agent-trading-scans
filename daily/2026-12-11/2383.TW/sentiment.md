# Sentiment — 2383.TW (台光電) as of 2026-12-11

資料完整度注意: Reddit、StockTwits 無法取得,Yahoo Finance 相關端點多數被 proxy 擋下,內部人交易資料為空陣列且無法確認是「真的無交易」還是「抓取失敗」。本報告的情緒判斷主要依賴分析師評級,散戶與內部人面向信心低。

## Analyst consensus
目前 19 家: 6 Strong Buy / 13 Buy / 0 Hold / 0 Sell (rec_summary, 0m 期)。買進佔比 100%,無任何 Hold 或 Sell。

評級歷史 (推估家數變化,recommendations 只提供計數,無個別券商升降評等明細):

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 0m (當前) | 6 | 13 | 0 | 0 | 19 |
| -1m | 6 | 13 | 0 | 0 | 19 |
| -2m | 6 | 12 | 0 | 0 | 18 |
| -3m | 6 | 11 | 0 | 0 | 17 |

近三個月covering 家數由 17 增至 19,皆為 Buy 類新增,未見降評。目標價 (target price) 變動資料本次未取得。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 抓取失敗 (www.reddit.com 無法存取)。無法提供討論串樣本與多空傾向。
- StockTwits: 抓取失敗 (api.stocktwits.com DNS 無法解析)。需要在 session 網路設定中允許此網域後才能重試。
- X / 新聞:單次網路搜尋未找到 2026 年 12 月的散戶意見或社群討論,搜尋結果多為財報數字與舊文。其中一則標題為「投信跪求買回、股價逼近台積電」(LinkedIn 轉載,日期不明),屬於來源不明的轉載,不採信為散戶情緒證據。
- 聲量 (buzz volume): 無法量化,定性判斷為「資料不足」。
- 主題 (Themes): 本次可辨識的主題僅限基本面敘事 (見下方),非散戶原文。
  - 營收爆發: 11 月營收大幅成長,被媒體當作主要故事。
  - AI 伺服器 / 高速網路需求: 2025 年第三季報導中提到的成長驅動 (AI server、switch、edge computing),屬舊敘事。
  - 股價 vs 營收: 有報導提及股價在相關期間急漲,但無法確認現價與日期。

## Insider activity
Net 6mo: 資料不足 (insider 回傳空陣列,Yahoo 端點同時出現 403,無法區分「無交易」與「抓取失敗」)。
Notable: 無可驗證的交易紀錄。建議以 TWSE / MOPS 公開申報資料人工確認董監事與大股東持股變動。

## Ownership shifts
- 法人持股 (institutionsPercentHeld): 47.0%
- 法人持股 (占浮動股數 institutionsFloatPercentHeld): 58.1%
- 內部人持股 (insidersPercentHeld): 19.0%
- 機構家數 (institutionsCount): 384
- 趨勢: 單一時點快照,無歷史比較,無法判斷集中度是增加或減少。

## Fundamental datapoints used as sentiment context (來源為網路搜尋摘要,未能回原文驗證)
- 2026 年 11 月營收: 約 NT$265.12 億元 (約 NT$2.65 B),月增 8.3%、年增 226.1%。
- 2026 年 1-11 月累計營收年增約 125%。
- 以上數字為單一來源摘要,與 TechNews 原文的連結抓取失敗,建議下游以 MOPS 月營收公告交叉確認。

## Net sentiment score
Composite: **偏多 (bullish),信心中低**。
- 分析師面 (權重最高): 全數 Buy 且家數持續增加,強烈偏多。
- 基本面敘事 (輔助): 營收年增率極高,與分析師偏多方向一致。
- 散戶面: 無資料,無法評估。
- 內部人面: 無資料,無法評估。
- 信心偏低的原因: 兩個主要的情緒來源 (散戶、內部人) 皆缺失,且分析師評級只反映券商立場,不代表市場交易者的情緒。

Divergence flag: **無法判定**。散戶情緒資料缺失,無法確認散戶傾向是否與分析師傾向相反。若日後 Reddit 或 StockTwits 可用,需重新評估。

## Data gaps / 後續補抓建議
1. Reddit 與 StockTwits: 需允許 www.reddit.com 與 api.stocktwits.com 網域。
2. Yahoo Finance insider 與 target price 端點: 需允許 query1/query2.finance.yahoo.com 與 fc.yahoo.com 網域。
3. TechNews 原文: 需允許 finance.technews.tw 網域,以驗證營收數字。
4. 內部人交易: 建議直接查 MOPS 申報資料。

SENTIMENT REPORT COMPLETE
