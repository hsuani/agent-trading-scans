# Sentiment — APD (Air Products and Chemicals, Inc.) as of 2026-12-04

> 資料說明: 本次 yf 工具的即時 Yahoo 連線失敗 (cookie/crumb ConnectionError), 所有 yf 數據皆取自 repo 快取 (`prices/yf/APD.json`, 更新時間 2026-12-03 06:59 UTC)。股價為 2026-12-03 收盤附近的快取值 (USD 320.99), 非 12-04 盤中或收盤。Reddit 兩個 JSON 端點被工具拒絕 (無法存取 reddit.com), 視為 soft-fail。StockTwits 未直接取得, 以 WebSearch 摘要替代。未發現 2026-12-04 之後的資料, 亦未採用任何之後日期的內容。

## Analyst consensus

單位: 分析師家數 (個)

| 評等 | 目前 (0m) | 3 個月前 (-3m) | 變化 |
|---|---|---|---|
| Strong Buy | 4 | 4 | 0 |
| Buy | 11 | 11 | 0 |
| Hold | 9 | 7 | +2 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 |
| 合計 | 24 | 22 | +2 |

目前 **15 Buy / 9 Hold / 0 Sell** (Buy 佔 62.5%)。注意: `info.numberOfAnalystOpinions` 為 21, 與 rec_summary 合計 24 不一致, 可能是計算口徑差異 (例如部分評等無目標價), 本報告以 rec_summary 為準並標註。

- 平均評等 recommendationMean 1.92 (yahoo 量表 1 = Strong Buy, 5 = Sell), 落在 Buy 區間。
- 目標價 (USD, 單位: USD): 平均 346.95, 中位數 347.0, 最高 375.0, 最低 320.0。相對快取股價 320.99, 平均目標價隱含上漲約 8.1%; 最低目標價幾乎等於現價 (約 -0.3%)。
- 近期動態: 過去三個月無 Sell 評等出現, 淨變化是 2 家分析師評等落在 Hold 區間, 屬於評等向中性集中, 非向空方轉向。工具不提供個別升降評紀錄, 無法確認具體是哪家機構調整。
- 次要來源 (WebSearch, 日期不明, 僅供參考): 提及 Wells Fargo 於 2025-12-19 下調評等 (Finviz 摘要), 與 rec_summary 的 Hold 增加方向相容, 但未經一手資料確認。

## Retail social

- **Reddit**: r/wallstreetbets 與 r/stocks 搜尋兩次皆被拒絕 (soft-fail), 本次無直接樣本, 無法評估帖文情緒傾向。
- **StockTwits / X / 其他**:
  - StockTwits 個股頁面無可用數據。搜尋摘要所見文章標題為 "Retail Sentiment Turns Bullish" (年份不明, 疑為舊文), 稱散戶情緒由中性轉偏多、訊息量升至「高」。時效性存疑, 不納入主要判斷。
  - TipRanks 部落客情緒 Bullish 70%, 但僅 5 則觀點, 樣本過小。
  - LunarCrush 摘要顯示 24 小時內僅 1 則 $APD 相關貼文, 社群聲量偏低 (日期不明)。
  - Autobound 摘要稱近 7 天 Reddit 提及 13 次, 情緒中性 (日期不明)。
- **聲量 (定性)**: 整體偏低, 與 APD 過去大型市場事件 (如 Q4 財報) 相比沒有明顯放大。無法與「平常水準」做定量比較, 因為本次未取得歷史提及數。
- **Themes (依可取得來源歸納)**:
  1. 清潔能源 (clean hydrogen) 專案退出與重組認列 (搜尋摘要提及 fiscal Q3 2026 約 US$2.9B 重組損失, 與 GAAP 虧損並存的 EPS beat, 屬於空方論點的主要素材)。
  2. 估值: trailing P/E 133 vs forward P/E 20.7, 落差大, 常被用來爭論一次性損失是否扭曲盈餘。
  3. 大股東/激進投資人 (Mantle Ridge) 的減持與董事會變動。
  4. 財報品質: fiscal Q4 2026 (2026-11-05) EPS 3.61, 與預估 3.61 持平 (surprise -0.02%), 屬「符合預期、無超預期」。

## Insider activity

Net 6mo (2026-06-03 至 2026-12-03, USD): **買入 $0.00M, 賣出 $0.14M, 淨 -$0.14M**。6 個月內僅一筆公開市場交易。

- 2026-11-16: KURT LEFEVERE (Officer), 賣出 450 股, 約 $0.14M (@ $316.86)。

6 個月窗口外的背景資料 (供參考, 不計入淨額):
- 2026-05-01: Melissa N. Schaeffer (CFO), 賣出 2,714 股, 約 $0.82M (@ $303.76)。
- 2026-02-12: Mantle Ridge L.P. (>10% 持股者), 賣出 70,175 股, 約 $19.94M (@ $284.21), 另有 1,759 股贈與。
- 2025 年含 CEO Eduardo Menezes 等的多筆 RSU 授予 (Value 0), 非市場交易, 不具情緒意義。
- 內部人持股比例 1.9%。

解讀: 金額小, 只有一筆 CFO 以外的 Officer 賣出, 無 CEO 或 CFO 在窗口內買入。大額賣出來自 Mantle Ridge, 但發生在 10 個月前與 6 個月前, 屬於較舊的減持動作。

## Ownership shifts

機構持股 94.6% (流通股占比 96.4%), 持有機構 2,247 家。資料為 2026-09-30 申報 (季度 13F 類資料)。

| 機構 | 持股比例 | 持股股數 (M 股) | 市值 (USD B) | 季度變化 |
|---|---|---|---|---|
| BlackRock | 8.82% | 19.65 | 6.31 | +7.3% |
| Vanguard Capital Mgmt | 6.54% | 14.57 | 4.68 | +0.2% |
| Vanguard Portfolio Mgmt | 5.35% | 11.92 | 3.83 | +34.7% |
| State Farm | 5.32% | 11.84 | 3.80 | 0.0% |
| Capital Research Global | 4.86% | 10.83 | 3.48 | +2.2% |
| State Street | 4.65% | 10.35 | 3.32 | +0.8% |
| Capital International | 4.33% | 9.63 | 3.09 | +0.7% |
| Dodge & Cox | 4.05% | 9.02 | 2.90 | -4.0% |
| JPMorgan Chase | 2.93% | 6.52 | 2.09 | +24.0% |
| Geode Capital | 2.28% | 5.08 | 1.63 | +1.1% |

- 前十大合計約 49.1%, 集中度中等偏高, 以指數型與大型被動資金為主。
- 主動型資金訊號混合: JPMorgan (+24%) 與 Vanguard Portfolio Mgmt (+35%) 增持, Dodge & Cox (-4%) 減持。Vanguard Portfolio Mgmt 的大幅增幅可能源於基金間的結構調整, 不能直接視為看多。
- 市值與股數: 約 222.7M 股 × USD 320.99 ≈ USD 71.5B, 與快取 marketCap 71.48B 吻合。

## Net sentiment score

- **Analyst tilt**: 偏多 (Buy 佔 62.5%, 無 Sell, 平均目標價上漲約 8%)。信心: 中。資料為快取, 且家數口徑有 21 vs 24 的不一致。
- **Insider tilt**: 輕微偏空 (6 個月內 $0.14M 賣出, 無買入)。金額小, 對情緒影響有限。信心: 低至中。
- **Institutional tilt**: 中性偏多 (前十大多數持平或增持, 但含被動資金的結構性變動)。信心: 中。
- **Retail tilt**: 無法判定。Reddit 無法存取, StockTwits 與 LunarCrush 數據為舊文或樣本極小, 聲量偏低。信心: 低。

**Composite: 偏多 (中等信心, 主要由分析師與機構面支撐; 散戶面數據不足, 不納入加權)。**

**Divergence flag: 無法判定 (資料不足)。** 分析師與機構方向偏多, 內部人輕微偏空, 散戶方向缺乏可靠樣本, 無法確認是否與分析師方向相反。若日後取得 Reddit 或 StockTwits 的實際樣本, 應再評估是否出現散戶偏空、分析師偏多的背離。

本報告僅呈現情緒面資料, 不含交易建議。

SENTIMENT REPORT COMPLETE
