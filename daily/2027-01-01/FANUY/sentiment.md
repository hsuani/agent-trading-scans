# Sentiment — FANUY as of 2027-01-01

> 注意: 系統今日日期為 2026-12-31, 本報告以 DATE=2027-01-01 命名。所有資料皆取自 2026-12-31 前可得來源, 不含 2027-01-01 當日資訊。

## Analyst consensus

yf `rec_summary` (0m) 顯示 **1 strong buy / 0 buy / 1 hold / 0 sell / 0 strong sell**, 覆蓋家數僅 2 家, 樣本過少, 不宜單獨作為共識依據。

| 來源 | 評級分布 | 時間點 | 備註 |
|---|---|---|---|
| yf rec_summary | 1 SB / 1 Hold | 當期 (0m) | 覆蓋極少 |
| Investing.com (經搜尋摘要) | 0 Buy / 2 Hold / 0 Sell | 約 2026-08 快照 | 平均 12 個月目標價 21.72 USD, 資料已偏舊 |

近期動向 (皆來自第三方聚合網站, 未核對原始券商報告):
- 2026-12-24: Zacks Research 將 FANUY 由 strong-buy 下調為 hold (dailypolitical 轉載)。這是本次搜尋中唯一的 2026 年末評級變動。
- Tokyo 6954 (非 ADR) 個別券商: Goldman Sachs Sell, 目標 ¥5,300 (2026-04-27); Jefferies Hold, 目標 ¥7,000 (2026-05-07); Nomura Buy, 目標 ¥8,500 (2026-05-14)。另有 Citi Hold、CLSA Buy 的記錄, 日期未確認。
- 衝突點: 另一份 TipRanks 新聞標題顯示 Goldman 曾由 conviction buy 降為 buy, 日期不明, 與上述 Goldman Sell 記錄矛盾, 無法判定 Goldman 現行評級。
- 2025-08: HSBC 由 buy 降為 hold, 同期 UBS 由 hold 升為 buy (舊資料, 僅供背景)。

整體分析師傾向: **中性偏保守**。ADR 層級覆蓋薄, 上調與下調訊號並存, 最新一筆為下調。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): **DATA_UNAVAILABLE** — 來源遭 proxy 封鎖 (403), 依指示未重試。
- StockTwits: **DATA_UNAVAILABLE** — 同上未取得。
- X / 新聞搜尋: 本次兩次 WebSearch 未找到 FANUY 相關的散戶討論串或社群情緒文章, 結果幾乎全為評級聚合站與財務摘要。
- 提及量: **無法估計** (相對於一般水準無資料可比)。
- 散戶傾向: **無法判定**。
- 主要主題: 無可靠樣本。搜尋結果中反覆出現的敘述是基本面面向, 非散戶論述: 日本工業自動化需求回升、Fanuc 首季營收年增約 17.7%、訂單年增約 36.9% (Morningstar 摘要, 以 6954 計)。這屬於新聞/基本面描述, 不代表散戶情緒。

## Insider activity

Net 6mo: **DATA_UNAVAILABLE**。yf `insider` 回傳空陣列, 無法區分「期間內無交易」與「資料缺漏」, 故不以零計。此外 FANUY 為日本發行人 ADR, 內部人交易通常揭露於日本交易所制度, 不一定出現在 yf 來源。

## Ownership shifts

yf `major_holders` 回傳: 機構持股比 0.19% (institutionsPercentHeld = 0.0019), 機構家數 27, 內部人持股比 0.0%。

- 數值疑似不完整: 內部人持股 0.0% 與 ADR 實際結構不符, 機構持股比偏低也可能是 ADR 單位或資料源缺漏所致。
- 機構持股趨勢: **DATA_UNAVAILABLE** (無季度比較資料)。
- 集中度判斷: 無法可靠判定。

## Net sentiment score

**Composite: 中性 (neutral), 信心度低。**

依據:
- 分析師面: 中性偏保守, 覆蓋家數少 (2 家), 最新一筆為 Zacks 下調至 hold。
- 散戶面: DATA_UNAVAILABLE (Reddit / StockTwits 皆無法取得)。
- 內部人面: DATA_UNAVAILABLE。
- 機構面: 數據不完整, 不列入評分。

信心度低的主因是有效訊號來源只剩分析師面, 而其樣本數僅 2 家, 且聚合站資料有日期與標的不一致 (ADR 與 6954 混用) 的問題。ADR 價格亦有衝突: Yahoo 顯示 2026-12-15 約 $16.65, TipRanks 快照約 $19.7, 日期不一致, 未採用。

**Divergence flag: 無法判定 (no)。** 因散戶面無資料, 無法確認散戶傾向與分析師傾向是否相反。

## 資料限制摘要

- Reddit、StockTwits: 封鎖, DATA_UNAVAILABLE
- 內部人交易: 空回傳, DATA_UNAVAILABLE
- yf 來源 Yahoo cookie/crumb 取得失敗 (ConnectionError, proxy 對 Yahoo 網域回 403), 但 rec_summary 與 recommendations 仍有回傳值, 已採用但需留意
- 聚合站評級與目標價為非官方快照, 未核對原始券商報告

SENTIMENT REPORT COMPLETE
