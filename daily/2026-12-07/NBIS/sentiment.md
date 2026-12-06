# Sentiment: NBIS (Nebius Group) as of 2026-12-07

**資料說明**
- 分析師評等、內部人交易、機構持股來自 `pipeline/tools/yf` 快取（live host 被封鎖，依指示視為正常）。
- 散戶情緒以 WebSearch 取代 Reddit / StockTwits / X 直接存取。最新可得的第三方情緒數據停在 2026-03，另有零星 2026-11 散戶意見，當期散戶資料缺口明顯。

## 1. 分析師共識 (Analyst consensus)

**當前分布 (rec_summary, 0m)**：4 Strong Buy / 13 Buy / 5 Hold / 1 Sell / 0 Strong Sell，合計 23 筆評等（info 欄位顯示 21 位分析師意見，兩來源口徑略有差異）。`recommendationKey` = buy。

**評等趨勢 (四個快照)**

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買方占比 (SB+B) |
|---|---|---|---|---|---|---|
| 0m | 4 | 13 | 5 | 1 | 0 | 74% (17/23) |
| -1m | 3 | 13 | 5 | 1 | 0 | 73% (16/22) |
| -2m | 2 | 13 | 6 | 1 | 0 | 68% (15/22) |
| -3m | 2 | 12 | 5 | 1 | 1 | 67% (14/21) |

買方占比三個月內由 67% 升至 74%，賣方評等由 2 家降為 1 家，方向偏多。

**目標價 (USD)**：平均 226.62 / 中位 223 / 最高 380 / 最低 84。現價 101.65，平均目標價隱含約 +123% 上漲空間。最低目標價 84 是唯一低於現價的目標。目標價可能未隨股價大幅下修，應視為偏舊的數據。

**近期升降評**：`recommendations` 指令回傳的內容與 rec_summary 相同（只有計數快照），無法列出逐家券商的升降評紀錄，需人工補查。

**最近一次財報 (2026-11-12)**：EPS -0.13，對比預估 -1.24，超出 +89.5%。下次財報 2027-02-11。

## 2. 散戶社群 (Retail social)

**Reddit (WebSearch 第三方統計，非 Reddit 直接數據)**
- 2025-12：第三方情緒分數 18 至 35（偏空），討論以 r/wallstreetbets 為主。
- 2026-02：財報後多空辯論激烈。WSB 熱門貼文聚焦 ClickHouse 股權，約 294 upvotes。
- 2026-03：第三方追蹤器顯示情緒由 35 升至 72（偏多），當時股價約 $93。
- 2026-03 之後無可查到的 Reddit 數據。
- 聲量定性：WSB 單篇互動多為數百 upvotes 等級，屬一般水準；當期聲量無法與平常基準比較。

**StockTwits / X / 其他**
- StockTwits 情緒頁面在搜尋結果中僅見頁面標題，無可讀取的 2026-12 數字。直接存取被封鎖，未取得即時數據。
- 2026-11 Stockchase 散戶意見（日期對應未逐篇確認）：一則認為約 20x 全年營收預估、「非常昂貴」；另有 2026 年意見認為「適合獲利了結」。整體偏謹慎。
- TipRanks 部落客統計：86% 看多，樣本 29 則（日期不明，多為 Seeking Alpha 文章）。
- Benzinga 頁面：空單比例 21.9%，標示為上升、偏空（日期不明）。info 欄位 shortPercentOfFloat = 21.27%，兩者一致。

**主要話題 (Themes)**
1. ClickHouse 約 28% 股權（估值約 $15B）是多頭核心論點。
2. Microsoft 多年合約最高 $19.4B、Meta $3B 基礎設施協議，為訂單能見度的論據。
3. 資本支出與基礎設施交付執行風險，為空方主要論點。
4. 估值偏高，相對營收預估過度溢價。
5. 空單比例約 21%，軋空與逼空的討論存在。

**代表性標題 (非貼文原文)**：「Reddit Fell in Love With Nebius Then Panic Sold the Wrong Miss」（247wallst，2026-03-10）。

**散戶傾向**：當期無法確認。最後可得訊號為 2026-03 偏多，2026-11 意見偏謹慎。判定為混合偏謹慎，信心低。

## 3. 內部人交易 (Insider activity)

統計區間：2026-06-07 至 2026-12-07（6 個月）。金額以 USD 計，單位 M。

| 類別 | 金額 (USD M) | 筆數 | 備註 |
|---|---|---|---|
| 公開市場賣出 | 190.1 | 20 | 06-15 Boynton 兩列重複，僅計一次 |
| 公開市場買進 | 0.26 | 4 | 全部為董事 Grimme Arne，2026-10 |
| 淨額 | -189.9 | | 明顯淨賣出 |
| 股權獎勵 (非現金) | 1.70 | 1 | Almog 2026-07-22；其他 grants 面值為 0 |

**重點交易**
- **Nave Ophir (COO)**：2026-10-05 賣出 500,000 股，價格 231–244，約 $117.8M，為區間內最大單筆。
- **Volozh Arkady (CEO)**：2026-04-01 賣 33,358 股（約 $3.5M）；2026-07-01 賣 46,627 股（約 $11.0M）；2026-10-01 賣 37,778 股（約 $8.8M）。三次皆在季初。
- **Ryan Charles E (董事)**：2026-08-14 賣 50,000 股，約 $13.3M。
- **Korolenko Andrey (officer)**：2026-07-01 約 $8.0M、2026-10-01 約 $6.8M，同樣為季初賣出。
- **Shtan Danila (CTO)**：2026-07-01 約 $4.0M、2026-10-01 約 $3.4M。
- **Boroditsky Marc (officer)**：2026-07-15 約 $5.5M、09-14 約 $1.5M、10-12 約 $1.5M、11-11 約 $1.0M，並伴隨 7,000 股期權行使（行使價 $40）。
- **Alonso Sanchez (CFO)**：2026-09-01 賣 470 股（約 $0.09M）。
- **Grimme Arne (董事)**：2026-10 共四筆小額買進，合計 1,570 股、約 $0.26M，為區間內唯一的公開市場買入。

**觀察**
- 買進幾乎只有一位董事的小額買進，高階主管與 CEO 無買進紀錄。
- 大額賣出集中於 CEO、COO、CTO 與 officer，且多在季初（04-01、07-01、10-01）重複出現，型態類似定期或預定計畫。資料未標示 10b5-1 計畫，無法確認。
- 價格對照：10 月大額賣出價約 $231–244，現價 $101.65（info 快照）低約 56–58%。此跌幅與目標價未下修的狀態並存，建議以即時報價複核。
- insidersPercentHeld = 3.13%。

## 4. 機構持股 (Institutional flow)

- institutionsPercentHeld = 70.76%，institutionsCount = 1,497（快照日期 2026-09-30，13F 有季度落後）。
- 前十大持有人方向（快照）：

| 持有人 | 股數 (M) | 持股比 | 季變化 |
|---|---|---|---|
| Luminarx Capital Management | 16.50 | 7.52% | +100% |
| BlackRock | 12.80 | 5.83% | +11% |
| GQG Partners | 10.98 | 5.00% | +100% |
| Invesco | 7.63 | 3.47% | +9.8% |
| Fred Alger Management | 6.40 | 2.92% | +11.7% |
| Orbis Allan Gray | 5.75 | 2.62% | -11.4% |
| UBS | 5.06 | 2.31% | -3.5% |
| Goldman Sachs | 5.08 | 2.31% | -48.2% |
| Morgan Stanley | 4.51 | 2.05% | +19.9% |
| State Street | 4.41 | 2.01% | +8.5% |

- 前十大合計持股約 36.0%。10 家中 7 家增持、3 家減持，淨方向偏向累積，但僅為 Q3 快照。
- 假設 pctChange 欄位 1.0 代表 +100%（工具未明列單位）。

## 5. 綜合情緒評分 (Net sentiment score)

| 來源 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師 | 偏多 | 中 | 買方占比 74%，三期上升；目標價可能過時 |
| 內部人 | 偏空 | 中高 | 6 個月淨賣出約 $190M，買進極少 |
| 機構 | 中性偏多 | 中 | 前十大 7 增 3 減，為 Q3 資料 |
| 散戶 | 混合偏謹慎 | 低 | 最新可得資料停在 2026-03 與 2026-11 零星意見 |

**綜合：中性偏空，信心中低。**

**背離旗標 (Divergence flag)：是。** 分析師買方占比高、目標價遠高於現價，但內部人大額淨賣出，且股價較 10 月下跌約 56%。散戶當期傾向無法確認，因此無法判定其是否與分析師反向。

**資料缺口與風險**
1. 散戶資料落後 3 個月以上，當期聲量與傾向皆未驗證。
2. `recommendations` 指令未提供逐家升降評歷史。
3. 目標價平均 $226.6 與現價 $101.65 差距大，可能未更新。
4. 內部人交易價格與 info 現價之間的落差，需以即時報價確認。
5. 機構持股僅 Q3 快照，Q4 13F 尚未納入。

**參考來源**
- [247wallst, Reddit Fell in Love With Nebius Then Panic Sold the Wrong Miss (2026-03-10)](https://247wallst.com/investing/2026/03/10/reddit-fell-in-love-with-nebius-then-panic-sold-the-wrong-miss/)
- [247wallst, Why Nebius Group Is Drawing Both Bulls and Bears After Earnings (2026-02-14)](https://247wallst.com/investing/2026/02/14/why-nebius-group-is-drawing-both-bulls-and-bears-after-earnings/)
- [Stocktwits NBIS sentiment page](https://stocktwits.com/symbol/NBIS/sentiment)
- [Stockchase NBIS-Q opinions (2026 意見，個別日期未逐一核對)](https://stockchase.com/NBIS-Q/opinions/267967)
- [TipRanks NBIS bloggers](https://www.tipranks.com/stocks/nbis/bloggers)

SENTIMENT REPORT COMPLETE
