# Sentiment — MRVL as of 2026-12-08

資料來源：yf 快取的 recommendations / rec_summary / insider / major_holders。Reddit 直連被封鎖；StockTwits DNS 解析失敗，皆依規則不重試，改用 WebSearch 二手資料替代，日期多不確定。

## Analyst consensus
目前 42 家評級：36 buy（7 strong buy + 29 buy）/ 6 hold / 0 sell。
近三個月趨勢（yf rec_summary 快照）：

| 期間 | Strong Buy + Buy | Hold | Sell |
|---|---|---|---|
| 目前 (0m) | 36 | 6 | 0 |
| -1m | 38 | 5 | 0 |
| -2m | 43 | 4 | 0 |
| -3m | 40 | 6 | 0 |

評級結構仍偏多，沒有任何 sell，但 Buy 家數從 -2m 的 43 降到目前 36，Hold 由 4 增至 6，屬於緩步降溫。

近期動作（WebSearch 彙整，日期精確度有限）：
- 2026-10 投資人日後：TD Cowen 由 Hold 升 Buy，目標價 $350（前 $245）；Piper Sandler、Needham、BofA 目標 $400；Jefferies $450（前 $325）；Evercore ISI $433（前 $275）；Stifel $370；JPMorgan $360；Morgan Stanley Equal Weight $300。
- 2026-12：多家目標價下修，BofA 由 $400 下調（新目標價未在來源中確認）；Summit Insights 降評，理由為 co-packaged optics 侵蝕光學晶片銷售，並擔心 Lumentum 全股票交易造成供給過剩。
- 來源中另有一筆平均目標價 $305.46，但屬於 10 月前後數據，已過時，不作為現行共識價。
- 工具未提供目標價時間序列，目標價變動僅能依上列新聞判讀。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：WebFetch 被封鎖，無法取得樣本貼文與 tilt，標記 DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 解析失敗，標記 DATA_UNAVAILABLE。
- X / 新聞鏈：WebSearch 未找到可用的 Reddit 或 X 貼文，僅有新聞站轉述。一篇 StockTwits 新聞稿引述散戶情緒在 24 小時內由 neutral 轉 extremely bullish，訊息量大增。這是二手轉述，未能獨立驗證。
- 聲量：無法量化提及次數。以新聞覆蓋密度判斷，11 月 2 日 Lumentum 交易公告後討論明顯升溫，屬「高於平常」的定性判斷，信心低。
- 主要議題（依新聞推估）：
  1. Lumentum 全股票收購（公告日 MRVL 跌約 12%）的稀釋與定價疑慮。
  2. 光學/CPO 是否侵蝕既有業務。
  3. AI 資本支出與估值修復，Morningstar 等認為 fiscal 2029 EPS 估值仍低。
  4. 下一個檢驗點為 2027 年 3 月前後的 Q4 財報。
- Tilt：散戶面（二手來源）偏多但分歧，多頭押注估值修復，空頭聚焦稀釋與 CPO 風險。信心低。

## Insider activity
過去 6 個月（2026-06-08 起）共 30 筆申報紀錄，其中 13 筆有明確金額的公開市場賣出，合計約 $21.48M。
- 買入：0 筆。
- 有金額的賣出（13 筆，約 $21.48M）：
  - CEO Matthew Murphy：7 筆，合計約 $9.0M（最近 2026-11-16，7,500 股 @ $146.54）。
  - President Christopher Koopmans：5 筆，合計約 $8.9M（最近 2026-12-01，10,000 股 @ $150.44；單筆最大 2026-07-01 @ $281.92）。
  - 其他 Officer / CFO：Sandeep Bharathi（2 筆）、Daniel Durn CFO（1 筆）。
- 其餘約 17 筆為無金額紀錄（多為 RSU 歸屬、扣繳或選擇權行使相關），未計入賣出總額。另有贈與（Stock Gift，$0）。
- 注意：CEO 與 President 的賣出價格由約 $300（6 月）降至約 $146–150（12 月），與股價大幅回落一致，屬於持續性的高層減持，而非單一事件。
- 持股比例：insidersPercentHeld 0.495%。

## Ownership shifts
- 機構持股 80.87%（流通股 81.27%），持有機構 3,113 家。
- 機構持股比例時間序列工具未提供，趨勢標記 DATA_UNAVAILABLE。

## Net sentiment score
- 分析師面：偏多（36 buy / 6 hold / 0 sell），但 Buy 家數與目標價均呈下修跡象。
- 內部人面：偏空（6 個月約 $21.5M 公開市場賣出，零買入，CEO 與 President 持續減持）。
- 散戶面：未能獨立量測，二手來源偏多但分歧，信心低。
- 綜合：**中性（neutral）**，信心中低。分析師仍看多，但內部人持續賣出加上目標價下修，多空訊號相互抵消。

Divergence flag: **否（no）**。以可得資料看，散戶（二手）與分析師均未明顯反向；真正的分歧發生在「分析師評級偏多」與「內部人大量賣出」之間，這一點值得上層注意。散戶面數據不足，此判斷信心低。

## 資料品質備註
- 一則 WebSearch 結果提及 MRVL 股價 $694.68 與 $1,132 交易價，與 yf 內部人交易價（6 月約 $300、12 月約 $146–150）明顯不一致，判定為不可靠來源，未採用。
- 另一則稱 MRVL 年初至今上漲 80%，與「較 6 月高點低 51%」矛盾，未採用。
- 股價水準以 yf 內部人交易價為準做一致性判斷，未用於任何進出場數字。

SENTIMENT REPORT COMPLETE
