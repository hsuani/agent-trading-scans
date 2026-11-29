# Sentiment — CRWV as of 2026-11-30

注意: 請求的 as-of 日期為 2026-11-30, 但本機今日為 2026-11-29; 最新可取得的內部人交易日期為 2026-11-20, 分析師數據無明確日期。以下以可取得的最新資料為準。

## Analyst consensus
41 家分析師: 7 strong buy / 24 buy / 7 hold / 2 sell / 1 strong sell, 即 31 買 (約 76%) / 7 持有 / 3 賣。
3 個月趨勢 (買 / 持有 / 賣): 約 26 / 10 / 3 → 32 / 7 / 3 (1 個月前) → 31 / 7 / 3 (現在)。持有數下降, 買方略增, 近 1 個月基本持平。
工具 `recommendations` 只回傳彙總計數, 沒有逐筆評等變動明細, 因此無法列出個別升降評。

近期個別動態 (來自新聞搜尋, 日期與數字不一致, 請視為未完全驗證):
- Stifel: 維持 Hold, 目標價由 $120 降至 $60 (財報後調降, 報導當時股價約 $61)。
- Davidson: 由買進轉中性 (標題來源, 日期不明)。
- Needham: 維持 Hold。
- Morgan Stanley: 報導稱維持 Buy, 目標 $300 (未能在工具資料中核對)。
- Rosenblatt: Buy, 目標 $160; JPMorgan: Overweight, 目標 $125 (報導引用)。
- Jefferies: 肯定營收、backlog 與毛利率, 但質疑 backlog 能否轉為獲利營收。
- Barchart 引用共識目標價約 $137; 但同一來源的股價約 $73, 與工具中 11/20 內部人售出價 $42.28 明顯衝突, 此共識數字不可直接採用。

## Retail social
- Reddit: 資料不可得。WebFetch 對 r/wallstreetbets 與 r/stocks 的 search.json 皆回傳無法存取 (soft-fail), 未取得任何貼文樣本與散戶傾向。
- StockTwits: api.stocktwits.com DNS 解析失敗, 需在 session 網路設定中允許該網域後才能重試。僅能取得二手報導: 一篇新聞稱散戶情緒曾由 bearish 轉為 extremely bullish, 另一篇稱情緒在 bullish 與 neutral 間來回, 時間點不明。
- X / 新聞: 搜尋結果顯示近期討論集中在債務, 而非單純看多或看空。另一篇報導引用情緒指標由約 61 (偏多) 降至約 41 (中性), 但未明確其來源平台, 不能確認是否為 Reddit。
- 聲量: 無法量化對比基準。從新聞數量判斷, 10 月債務事件後討論度明顯升高, 但這是定性判斷。
- 散戶傾向: 整體分歧, 無法定論, 信心低。

主要主題 (依出現頻率排序):
1. 債務與資本結構: 2032 到期無擔保債券據報跌破 80 美分; 引述 Bernstein 稱債券殖利率接近 15%, 「levels typically associated with distress」 (接近困境水準)。債務加租賃約 $52B (2026 年 6 月底)。
2. Backlog 與轉換: backlog 約 $55B, 但市場質疑能否轉化為獲利營收。
3. AI capex 與同業 de-rating: 市場擔心 AI 雲端產業重估與 capex 循環。
4. 動能與反向交易: 報導指出散戶多以動能交易, 股價劇烈波動時易出現反向操作。
5. 管理層回應: 共同創辦人 Brannin McBee 稱市場反應過度 (報導引述)。

## Insider activity
資料區間: 2026-06-30 至 2026-11-20 (工具只回傳約 6 個月)。
Net 6mo: 公開市場買入 $0 (0 筆); 售出約 $1.11B (含 78 筆有價格的 Sale 紀錄)。
排除 Magnetar 重複列 (08-14 同數量同金額可能重複計算, 約 $33M) 後, 售出約 $1.07B。

| 內部人 | 職位 | 6 個月售出 (USD M) | 筆數 |
|---|---|---|---|
| MAGNETAR FINANCIAL, L.L.C. | >10% 持股人 | 512.2 (含疑似重複 33.4) | 4 |
| INTRATOR MICHAEL N | CEO | 348.9 | 15 |
| MCBEE BRANNIN | Officer | 176.1 | 22 |
| MCVEETY KRISTEN J | General Counsel | 22.6 | 7 |
| AGRAWAL NITIN | CFO | 19.6 | 10 |
| VENTURO BRIAN M | Officer and Director | 13.8 | 3 |
| GOLDBERG CHEN | Officer | 6.4 | 6 |
| JONES JONATHAN | Officer | 2.9 | 1 |
| JAIN SACHIN | COO | 2.8 | 6 |
| BAKER JEFFREY R | Officer | 0.6 | 4 |

Notable:
- CEO INTRATOR 在 7 月至 11 月多次以約 307,692 股為單位售出 (以 $65–$104 區間), 呈規律性, 可能為計畫性出售, 但工具未標示 10b5-1, 需查 Form 4 確認。
- 2026-11-20 全體高階主管同日以 $42.28 售出 (合計約 $2.4M), 數量接近各人 RSU 歸屬後的股數, 疑似 sell-to-cover, 非主動看空訊號。
- 2026-11-09 COO JAIN 以 $46.23 售出 13,611 股 (約 $0.63M)。
- 董事僅有 stock award 與小額持股變動, 未見公開市場買入。
- 解讀: 內部人售出金額大, 但股價由 8 月約 $110 下跌至 11 月約 $42, 售出價格隨下跌而下降, 無任何公開市場買入可對照。

## Ownership shifts
- 內部人持股 18.37%, 機構持股 74.97%, 流通股機構持股比例 91.84%, 機構數 1,384 家。
- 工具僅提供單一時點, 無法判斷 3 個月或 1 年趨勢, 機構集中度變化資料不足。
- 已知: Magnetar (>10%) 於 8 月中旬在 $107–$115 區間售出約 420 萬股 (約 $0.45B 含重複項目前), 屬大股東減持訊號。

## Net sentiment score
Composite: 中性偏空 (信心: 中低)
- 分析師端偏多 (76% 買進評等, 但目標價調降與 Hold 增加的個案存在)。
- 內部人端偏空 (6 個月零公開買入, 大額售出, 主要來自 CEO 與大股東), 信心中等, 但售出性質需 Form 4 確認。
- 散戶端無可靠量化資料, 主題以債務風險為主, 偏負面, 信心低。

Divergence flag: 部分分歧。分析師普遍偏多但內部人持續售出, 形成 sell-side 與 insider 的落差。散戶端資料不足, 無法判定是否與分析師方向相反。

資料缺口: Reddit 與 StockTwits 不可得; 股價來源互相矛盾 ($42 / $61 / $73), 目標價共識未驗證; 分析師逐筆評等歷史不可得。建議補齊 StockTwits 網域權限與 Reddit 存取後重跑散戶面向。

Sources (新聞搜尋):
- [Stifel cut PT to $60 (tikr)](https://www.tikr.com/blog/stifel-just-cut-its-coreweave-target-from-120-to-60-even-after-a-raised-outlook)
- [Analysts warn CRWV is high risk (Yahoo Finance)](https://finance.yahoo.com/news/analysts-warn-coreweave-stock-high-121501696.html)
- [D. Davidson goes neutral on CoreWeave (Yahoo Finance)](https://finance.yahoo.com/markets/stocks/articles/d-davidson-goes-neutal-coreweave-150002169.html)
- [CoreWeave backlog vs debt reality (247wallst)](https://247wallst.com/investing/2026/02/19/55-billion-backlog-cannot-hide-coreweaves-29-billion-debt-reality/)
- [CoreWeave debt drama, canary in the coal mine (KRDO/CNN)](https://krdo.com/news/2026/10/20/canary-in-the-coal-mine-or-just-a-bad-apple-coreweave-debt-drama-roils-wall-street/)
- [CoreWeave Just Slipped Under $50 Billion (247wallst)](https://247wallst.com/investing/2026/07/02/coreweave-just-slipped-under-50-billion-is-the-debt-finally-catching-up/?.tsrc=rss)

SENTIMENT REPORT COMPLETE
