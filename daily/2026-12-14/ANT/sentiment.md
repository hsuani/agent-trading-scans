# Sentiment — ANT as of 2026-12-14

> 標的說明：ANT 為 Anthropic, PBC 的上市代號（約 2026-11-20 掛牌，IPO 價 $83），非 Ant Group 或 Antalpha。
> 資料限制：Yahoo Finance 端點被代理拒絕（僅取得 rec_summary、insider 空值、major_holders 摘要）；Reddit 無法抓取；StockTwits API 無法解析（DNS 封鎖）；X 無可用樣本。以下零售與部分內部人數據來自二手新聞彙整，未經 SEC 原文核對。所有數據皆僅限 2026-12-14 以前。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 4 | 13 | 3 | 0 | 1 | 21 |
| 前一期 (-1m) | 3 | 11 | 3 | 0 | 0 | 17 |

當期 21 家覆蓋中，17 家 Buy / Strong Buy（約 81%），3 家 Hold，1 家 Strong Sell。與前一期比較：覆蓋家數增加 4 家，Buy 系由 14 增至 17，Hold 持平，新增 1 家 Strong Sell（券商未具名）。

Recent moves：yf 的 recommendations 工具只回傳彙總，未取得逐筆升降評等紀錄，無法列出具體上調或下調事件。二手報導提到 CLSA 態度保守（用語為 "few friends, many frenemies"），並引述目標價區間約 $90 至 $125。另有來源指 Public.com 為 8 家分析師中 63% Buy，LSEG 指 15 家中 13 家 Buy 或 Strong Buy，與 yf 數字不一致，本報告以 yf 為主。

價格背景（僅供參考，來源分歧）：早期 12 月報導價位落在約 $114.6 至 $119.4 之間，另一來源為 $126。未能以即時報價核對。

## Retail social

- **Reddit**：無法取得。r/wallstreetbets 與 r/stocks 的 search.json 均被封鎖，無貼文樣本，無法給出 tilt。
- **StockTwits**：API 無法解析。僅能從新聞報導間接觀察：IPO 前後情緒曾被描述為 "extremely bullish"，後轉為 "bullish"；另一份快照顯示為 "bearish"，報導本身也註明該快照早於近期價格變動，可能已過時。
- **X**：無可靠樣本，未納入評分。
- **聲量（相對）**：高於一般水準（報導提及訊息量 "extremely high"）。因為標的剛上市，缺乏歷史基準線，只能定性判斷。零售資金流向據報導為 IPO 前三個交易日約 $252M 買入，掛牌首日約 $772M 成交（二手數字，未核對）。
- **Tilt**：混合偏空（信心低）。IPO 初期偏多，之後股價跌破發行價，近期快照偏空。
- **主要話題**：
  1. 掛牌後跌破發行價（"pop then fade" 敘事），股價曾觸及 $73.85 低點。
  2. 運算與基礎建設承諾約 $909.3B 的財務負擔疑慮。
  3. 內部人出售的觀感（見下節）。
  4. 與 OpenAI 的相對比較。
  5. 基金代理產品（proxy funds）的零售買盤。

## Insider activity

Net 6mo：買入 $0（未發現公開市場買入紀錄）；賣出約 $636M（不含稅款扣繳）。單位：USD M。

| 日期 | 人員 | 職位 | 交易性質 | 股數 | 金額 (USD M) | 備註 |
|---|---|---|---|---|---|---|
| 2026-11-19 | Dario Amodei | CEO | 稅款扣繳 | 345,011 | 約 28.6（按 $83 估算） | 非市場賣出，未計入合計 |
| 2026-11-20 | Dario Amodei | CEO | 售予 IPO 承銷商 @ $83 | 3,378,378 | 280.4 | IPO 相關，非公開市場賣出 |
| 2026-11-20 | Daniela Amodei | President | 售予 IPO 承銷商 @ $83 | 3,378,378 | 280.4 | 同上 |
| 2026-11-27 | Krishna Rao | CFO | 期權行使後賣出，約 $90–91.8 | 830,000 | 75.2 | 是否為 10b5-1 計畫未證實 |

驗算：3,378,378 股 × $83 ≈ $280.4M，與來源一致；830,000 股 × 約 $90.6 均價 ≈ $75.2M，一致。

解讀：CEO、總裁與 CFO 皆有出售紀錄，但最大金額來自 IPO 承銷相關交易，不宜直接視為對後市的看法。公開市場的獨立買入訊號目前缺席。SEC Form 4 原文未能直接查閱，來源對交易所名稱（NYSE 或 Nasdaq）亦有分歧。

## Ownership shifts

yf major_holders 當前快照：
- insidersPercentHeld：21.69%
- institutionsPercentHeld：0.45%
- institutionsFloatPercentHeld：0.57%
- institutionsCount：62

趨勢：無前期比較，無法判斷機構持股變化。資料品質存疑：機構持股比例僅約 0.45%，與 62 家機構持有人的組合不太相符，推測為掛牌初期資料未完整更新，或統計基準與一般定義不同。內部人持股 21.7% 與 IPO 後的大額出售並存，需以 Form 4 原文重新核對。

## Net sentiment score

**綜合：中性（neutral），信心：低。**

- 分析師：偏多（17 / 21 家 Buy 或 Strong Buy），信心：中。覆蓋家數近一期增加，但 CLSA 持保留態度，且多家機構目標價來源不一。
- 內部人：偏空（約 $636M 賣出、0 買入），信心：低至中。因金額多來自 IPO 承銷交易，訊號強度被稀釋。
- 零售：混合偏空，信心：低。快照可能過時，StockTwits 與 Reddit 皆無法取得即時樣本。

**Divergence flag：是。** 分析師傾向偏多，而零售（近期快照）與內部人出售方向偏空，方向相反。此訊號具參考價值，但因資料缺口多，信心仍低。

**資料缺口與後續補充：**
- api.stocktwits.com 需於 session 網路設定中允許後方可重試。
- Yahoo Finance 的 recommendations 逐筆紀錄、insider 明細與機構持股趨勢均需補抓。
- Reddit search.json 目前被封鎖，需開放或改用其他來源。
- 內部人交易金額建議以 SEC EDGAR Form 4 原文核對後再用於下游。

SENTIMENT REPORT COMPLETE
