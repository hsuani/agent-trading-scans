# Sentiment — POET as of 2026-12-20

資料截止: 2026-12-20。晚於此日期之資料一律視為未知。資料來源可用性: Yahoo Finance 端點經代理被拒 (403), Reddit 與 StockTwits 無法連線, 僅 WebSearch 與 insider / major_holders 有效。

## Analyst consensus
無法取得。`rec_summary` 與 `recommendations` 回傳全為 0 筆, 原因是 query2.finance.yahoo.com 與 guce.yahoo.com 遭代理 403 拒絕, 並非真正 0 位分析師覆蓋。因此不能把 0 buy / 0 hold / 0 sell 當作事實。目標價調整與評等升降級皆無法確認。

WebSearch 找到的非券商評等 (需注意為媒體或模型性質, 非分析師共識):
- 2026-12-04: 24/7 Wall St. 給予 buy, 目標價 8.96 USD (信心中等)。
- 2026-12-16: 24/7 Wall St. 維持 buy, 目標價 5.21 USD。
- 同一媒體兩次目標價差距大, 且摘要稱兩者皆來自同一模型, 不代表市場共識。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 皆被 WebFetch 拒絕 (無法連線 www.reddit.com), 無討論串樣本與 tilt 數據, 本節留空。
- StockTwits: 無法取得。api.stocktwits.com 無法解析 (DNS 失敗), 需於 session 網路設定中允許該網域後重試。
- X / 新聞 chatter (WebSearch, 摘要整理):
  - TipRanks 顯示部落客情緒 85% 偏多, 但 crowd wisdom 顯示非常負面, 新聞情緒中性, 多空新聞各半。
  - Benzinga 指選擇權交易近期負面情緒多於正面。
  - 數篇 2026-12 的文章以 "Fear of Missing Out" 與 "massive attention" 為標題, 顯示短期關注度上升 (文章來源多為聚合站或促銷性質)。
  - Finimize 指 short interest 偏高, 並警告客戶認證延遲可能傷害情緒。
  - 2026-04 Wolfpack Research 發表空頭報告, 稱該故事為股票促銷加稅務問題 (屬歷史事件, 非本日新聞)。
  - 股價來源互相衝突: 2026-12-01 約 4.35 USD、12-04 約 4.88 USD、12-11 約 3.90 USD。無法調和, 需以即時報價為準。
- 聲量: 無法與平均值比較。僅能定性為近期 12 月媒體討論量上升。

- Themes (由 WebSearch 摘要歸納, 信心低):
  - 現金價值支撐: 市值低於或接近現金, 被看多者引用。
  - 客戶認證與出貨時程: 被視為主要催化劑與風險。
  - 新聞驅動的高波動: 股價對公告反應劇烈。
  - 股權稀釋與稅務問題: 空頭過往論點。

## Insider activity
資料期間 2026-06-20 至 2026-12-20 (6 個月)。以下金額為 USD, 以 M 表示。

Net 6mo: 約 $0.00M 買入 (未見公開市場買入紀錄), 約 $1.05M 賣出 (8 筆有金額的 Disposition)。

| 日期 | 申報人 | 職務 | 股數 | 價格 (USD) | 金額 (USD, M) |
|---|---|---|---|---|---|
| 2026-06-30 | Ende (Theresa Lan) | 董事 | 7,085 | 6.71 | 0.05 |
| 2026-06-30 | Riley (Glen) | 董事 | 7,024 | 6.71 | 0.05 |
| 2026-06-30 | Tirva (Robert Linas) | 董事 | 6,307 | 6.71 | 0.04 |
| 2026-07-08 | Khan (Sohail A) | 董事 | 9,924 | 5.84 | 0.06 |
| 2026-08-07 | Mika (Thomas R) | 資深主管 | 45,799 | 8.93 | 0.41 |
| 2026-08-07 | Kankipati (Venkata Rama Raju) | 資深主管 | 23,241 | 8.93 | 0.21 |
| 2026-08-10 | Barnes (Kevin) | 資深主管 | 14,655 | 8.93 | 0.13 |
| 2026-08-19 | Riley (Glen) | 董事 | 10,892 | 9.45 | 0.10 |

- 未標示金額的紀錄 (同日多筆): 2026-08-07 多位主管與董事 (包括 Venkatesan 合計約 54 萬股、Mika 12.3 萬股、Jinyu 7.7 萬股、James 4.6 萬股等), 2026-06-30 與 2026-07-08 亦有類似紀錄。這些多半為 grant、稅務代扣或衍生證券異動, 性質無法由本工具判定, 需以原始 Form 4 核對。
- 未見 CEO / CFO 的公開市場交易紀錄。Mika (Thomas R) 與 Kankipati 為 2026-08-07 賣出金額最大者。
- 6 個月前段 (2026-06-01 至 06-16) 有 James、Barnes、Jinyu、Kankipati 大量賣出 (合計約 USD 3M 以上), 但落在 6 個月視窗之外, 未計入上方淨額。
- 驗算: Riley 10,892 股 × 9.45 = 102,929 USD, 與工具回報值一致。
- 價格位階: 6 月初賣出價約 14 USD, 6 月底約 6.71, 8 月初約 8.93–9.45。

## Ownership shifts
- insidersPercentHeld: 0.072% (內部人持股極低)。
- institutionsPercentHeld: 16.48%, institutionsFloatPercentHeld: 16.49%, 機構數量 185。
- 僅有單一快照, 無法判定趨勢。需下一期資料比較。

## Net sentiment score
Composite: bearish (信心: 低)。

判斷依據:
- 內部人淨賣出約 1.05M USD (6 個月內全為賣出, 無公開市場買入), 且 8 月初有多位主管同日賣出, 偏空。
- 散戶: 無直接樣本, 僅有媒體彙整, 呈現多空分歧, 文章本身偏促銷, 權重低。
- 分析師: 無可靠數據, 不納入計算。
- 信心偏低的主因是 Reddit、StockTwits 與 yf 分析師資料皆缺。

Divergence flag: 無法判定。分析師 tilt 缺失, 故無法比較散戶與分析師方向是否相反。

資料缺口與後續建議:
1. 允許 api.stocktwits.com, 並確認 www.reddit.com 可連線後重跑散戶面向。
2. 修復 Yahoo Finance 代理存取後重跑 rec_summary 與 recommendations, 取得真實評等分布與目標價。
3. 核對 2026-08-07 未標示金額的 Form 4 性質。
4. 價格來源不一致, 需以即時報價校正。

此報告不構成交易建議。

SENTIMENT REPORT COMPLETE
