# Sentiment — FN as of 2026-12-30

資料來源狀態: Yahoo 系列 (rec_summary / recommendations / insider / major_holders) 本次讀取為快取資料; Reddit 與 StockTwits 無法取得 (見下方), X / 新聞僅有 WebSearch 結果, 且多數日期與價格彼此矛盾。以下結論信心偏低。

## Analyst consensus
目前 (0m) 共 10 家: 3 strongBuy + 5 buy = 8 buy / 2 hold / 0 sell (0 strongSell)。
近 1 個月前 (-1m) 為 7 buy / 2 hold / 0 sell, 近 3 個月 (-3m) 同為 7 buy / 2 hold / 0 sell; 本月淨增 1 家 Buy, 無降評紀錄。

| 項目 | 數值 | 備註 |
|---|---|---|
| 評級分布 (0m) | 8 Buy / 2 Hold / 0 Sell | 買方占比約 80% |
| 近 1 個月評級變化 | +1 Buy | 來源: AAII 統計 (截至 2026-12-16), 單一來源 |
| 評級變化 (2026 年 8 月起) | Fox Advisors 升至 Overweight (8/19); Needham 目標價 800 降至 650 (7/22); Rosenblatt 維持 Buy 目標 750 | 來自 WebSearch 摘要, 日期可核對但未全數驗證 |
| 目標價 | 各來源矛盾: Investing.com 平均約 732 USD (疑似過期); Fintel 9 月約 736 USD; TipRanks 平均 436.50 USD (日期不明) | 無法確定當下共識目標價 |
| 近期目標價調整 | Simply Wall St 提及 385→364、695→465 等下修 (發布機構與日期不明) | 方向偏向下修 |
| 反方評級 | JPMorgan Neutral (目標 695, 8 月); B. Riley Neutral | Hold 來源 |

分析師端整體偏多, 但目標價在近期呈下修跡象, 且各來源目標價差距極大, 不宜單一引用。

## Retail social
- Reddit: DATA_UNAVAILABLE (r/wallstreetbets 與 r/stocks 的 search.json 抓取被拒, 無法取得討論量與文章傾向)。
- StockTwits / X: StockTwits 無法解析 (api.stocktwits.com 不在可用網域內, 需由使用者於 session 網路設定允許), 故無訊息量與多空標記。X 無直接可用資料。
- 散戶輿論量: DATA_UNAVAILABLE (無法對照典型水準)。
- 間接訊號: WebSearch 指出 9 月時 Benzinga 的選擇權成交偏負面 (日期為 2026-09, 非本月)。散戶端無可靠方向判定。
- Themes (由新聞與公司端摘要推得, 非散戶原文):
  - 股價自 5 月高點大幅回落 (來源稱約 58%), 被視為「dead money 或待反彈」的討論框架。
  - AI 光通訊 / photonics 需求能見度是多方論點; 公司 (CEO) 強調需求能見度, 但利潤率壓力與以成長投資取代買回是空方疑慮。
  - 11 月 2 日 Q1 FY2027 財報 EPS 4.34 (預估 4.19), 營收約 14.7 億 USD (預估 14.0 億), 財報 beat 但股價續弱。

## Insider activity
Net 6mo (2026-07-01 至 2026-12-30): 公開市場買入 0 筆; 公開市場賣出 1 筆, 約 0.96 M USD (Edward T. Archer, Officer, 2026-09-03, 2,500 股, 均價約 385–386 USD)。
淨額: 買 0 M USD / 賣 約 0.96 M USD (不含無償配股與 gift)。
非市場交易: 2026-08-11 與 2026-08-20 對 CEO Seamus Grady、President Harpal Gill、CFO Csaba Sverha、Officer Edward Archer 的股票獎勵 (無現金流); 2026-12-10 董事會成員獎勵 676 股 (無現金流)。
Notable: 6 個月內無 CEO / CFO 公開市場交易; 2026-05-22 Homa Bahrami (Director) 售出 2,500 股約 1.78 M USD 位於窗口外。

過去 12 個月對照 (供趨勢判讀, 非本期): 2025 年 8 月至 12 月內部人以賣出為主, 包括 CEO Grady (2025-11-26, 約 10.0 M USD)、CFO Sverha (2025-08-25/28, 合計約 7.7 M USD)、President Gill (2025-09-04, 約 5.0 M USD)。2026 年 2 月至 12 月的賣出規模明顯縮小。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 0.27%
- 機構持股 (institutionsPercentHeld): 104.14% (數值超過 100%, 疑為資料源重複計算, 不可直接使用)
- 機構家數 (institutionsCount): 979
- 季度趨勢: DATA_UNAVAILABLE (本次快取僅有單期快照, 無法判定集中度增減方向)。

## Net sentiment score
Composite: **中性 (neutral)**, 信心: **低**。
- 分析師端: 偏多 (8 Buy / 2 Hold / 0 Sell, 本月微升), 但目標價有下修跡象。
- 內部人端: 偏中性至微偏空 (6 個月內僅 1 筆約 0.96 M USD 賣出, 無公開市場買入; 2025 年大額賣出的高峰已過)。
- 散戶端: DATA_UNAVAILABLE (Reddit / StockTwits 皆未取得), 僅有間接的負面選擇權訊號 (9 月, 已過時)。
- 股價動能偏弱 (來源多指向自高點大幅回落), 但價格來源彼此矛盾, 不採用為評分依據。

Divergence flag: **無法判定 (資料不足)**。分析師端偏多, 若散戶端確實偏空則屬於背離, 但目前沒有當期散戶資料可驗證。下次若能取得 Reddit 或 StockTwits 資料, 應優先重新核對此項。

PRICE_DATA_UNAVAILABLE: 本報告不提供進場、停損或目標價位; 當期可靠股價亦無法由本次來源確認 (Nov 6 約 320 USD 與 Dec 17 約 393.5 USD 兩組數字互相矛盾)。

SENTIMENT REPORT COMPLETE
