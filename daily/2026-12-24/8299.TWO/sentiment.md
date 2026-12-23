# Sentiment — 8299.TWO (群聯電子 Phison Electronics) as of 2026-12-24

> 資料可信度提醒: 系統日期為 2026-12-23, 本報告標示日期為 2026-12-24 (未來一日)。Reddit、StockTwits 與 Yahoo Finance 內部人資料來源本次皆無法取得, 報告僅有分析師評級與持股結構可用, 整體信心偏低。

## Analyst consensus

目前評級分布 (yf rec_summary, 13 家): **Strong Buy 4 / Buy 7 / Hold 0 / Sell 2 / Strong Sell 0**, 買方占比約 85%。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 目前 (0m) | 4 | 7 | 0 | 2 | 0 |
| 1 個月前 (-1m) | 4 | 7 | 0 | 2 | 0 |
| 2 個月前 (-2m) | 4 | 7 | 1 | 1 | 0 |
| 3 個月前 (-3m) | 4 | 7 | 1 | 1 | 0 |

近期動向: 買方家數 (11 家) 在四個期間不變。自 -2m 到 -1m 之間, 一家 Hold 轉為 Sell, 賣方由 1 家增為 2 家。這是本期唯一的評級變化, 屬小幅轉向保守, 未見大規模降評。

目標價: 本次工具未提供目標價歷史。網路搜尋結果中 (Investing.com 與 Macquarie 相關頁面) 出現 2,564 TWD (2026-10-13) 與 3,000 TWD (Macquarie, 2026-10 前後) 等目標價, 但各來源快照價格不一致, 無法確認哪一筆為最新, 此處不採信為定論。

## Retail social

- Reddit (r/wallstreetbets、r/stocks): **無法取得**。WebFetch 回傳 "unable to fetch from www.reddit.com", 本次無樣本可引用, 無法判斷聲量與多空傾向。
- StockTwits: **無法取得**。api.stocktwits.com DNS 解析失敗 (本次雲端會話網路白名單未開放), 需由使用者於會話設定中允許該網域後再重試。
- X / 新聞搜尋: 一般 Web 搜尋未找到 2026-12 當月的散戶意見。Investing.com 使用者情緒表 (2026-07) 有多空混合的個別評論, 時效過舊, 僅作參考, 不計入綜合評分。
- 聲量相對常態: **無法量化** (無 Reddit / StockTwits 計數)。
- 主題 (由新聞標題歸納, 非散戶貼文): NAND 缺貨週期、2027 年供給緊縮論述、基本面成長預估。這些主題偏多方, 但來源為媒體與法人, 不等同散戶情緒。

## Insider activity

Net 6mo: **無法確認**。yf insider 回傳空陣列, 但同批次 Yahoo 端點 (query2.finance.yahoo.com、guce、fc.yahoo.com) 被 proxy 以 HTTP 403 拒絕, 空陣列可能是連線失敗而非真正無交易。**不應解讀為「內部人零交易」**。

Notable: 無資料。建議於 Yahoo 端點放行後重跑 `pipeline/tools/yf 8299.TWO insider`, 或改查台灣公開資訊觀測站的董監事持股申報。

## Ownership shifts

單一快照 (yf major_holders), 無時間序列, 無法判斷集中度趨勢:
- 內部人持股: 15.8%
- 機構持股 (佔流通股數): 22.7%; 佔流通股 (float): 26.9%
- 持有機構家數: 185

解讀: 內部人持股比重高 (約 16%), 機構持股約四分之一, 股權並非高度機構化; 單一快照無法判斷近期是增持或減持。

## Net sentiment score

**Composite: 偏多 (bullish), 信心低 (low)。**

- 分析師面 (權重最高, 有數據): 偏多。買方 11 / 13, 無 Hold 以外的大幅轉空, 但賣方由 1 增至 2, 有小幅保守化跡象。
- 散戶面: 無資料, 不計分。
- 內部人面: 無資料, 不計分。
- 基本面相關媒體論述 (非情緒指標): 偏多, 但來源時效與單位需再核對。

單位備註: 網路來源提到 2026 年營收預估 283,505 與 2027 年 340,828, 單位推定為百萬 TWD, 約合 2,835 億 TWD 與 3,408 億 TWD (1 億 = 100,000,000 TWD)。此為第三方彙整數字, 未經交叉驗證, 僅供參考。

**Divergence flag: 無法判定 (no)。** 因缺乏散戶與內部人資料, 無法確認散戶傾向是否與分析師相反。分析師傾向為偏多, 若日後取得 Reddit 或 StockTwits 資料顯示明顯偏空, 應重新評估此旗標。

## 資料缺口與後續

1. Reddit 與 StockTwits 網域被封鎖, 散戶面板為空白。
2. Yahoo Finance 端點被 proxy 拒絕, insider 與目標價歷史未取得。
3. 目前使用的分析師數據來自 yf 工具, 同一工具的 cookie/crumb 取得失敗, 但仍回傳數值; 網路搜尋的另一快照 (10 buy / 1 hold / 0 sell) 與此處不同, 以工具數據為準。

Sources (網路搜尋, 時效與一致性有限):
- [Investing.com Phison Electronics consensus estimates](https://www.investing.com/equities/phison-electronics-consensus-estimates)
- [Nasdaq: Phison Electronics (TPEX:8299) Price Target Increased](https://www.nasdaq.com/articles/phison-electronics-tpex-8299-price-target-increased-2488-110466)
- [MarketScreener Phison Electronics finances](https://ca.marketscreener.com/quote/stock/PHISON-ELECTRONICS-CORP-6497570/finances/)

SENTIMENT REPORT COMPLETE
