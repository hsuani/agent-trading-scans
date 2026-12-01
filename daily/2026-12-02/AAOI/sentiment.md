# Sentiment — AAOI (Applied Optoelectronics) as of 2026-12-02

資料時點: yf 快取 refreshed 2026-12-01；股價為 2026-11-30 收盤 $42.08；市值約 $3.82B（90.77M 股 × $42.08，已手算驗證）。所有金額以 USD 表示，單位 B/M。

## Analyst consensus

| 項目 | 數值 | 來源 |
|---|---|---|
| Strong Buy / Buy / Hold / Sell / Strong Sell（0m） | 2 / 2 / 2 / 0 / 0 | yf rec_summary |
| 共識評等 | buy（recommendationMean 2.0） | yf info |
| 分析師家數 | 5（info numberOfAnalystOpinions）；評等分布加總為 6，口徑不一致 | yf |
| 目標價 mean / median | $109 / $115 | yf info |
| 目標價 high / low | $165 / $45 | yf info |
| 距 mean 目標價隱含空間 | 約 +159%（相對 $42.08） | 手算 |

**近期評等變化**：1 個月前（-1m）為 2 SB / 1 B / 3 H，本期（0m）為 2 SB / 2 B / 2 H，淨增 1 檔買進，等同一家由 Hold 升為 Buy。yf 歷史只給 period 不給日期，無法定位是哪一天。

**目標價變化（搜尋補充，口徑不一）**：
- Needham：7 月由 $260 降至 $220，8/7 再降至 $190（維持 Buy）。
- Rosenblatt：5 月由 $140 升至 $220（「top pick」），8/7 維持 Buy $220。
- 快取 high 已降至 $165，表示 8 月後目標價整體下修。
- 一則 Benzinga 日文頁（11/25）列 Rosenblatt 為 $115 Buy，與 $220 衝突，視為不可靠。
- 一則搜尋結果稱 Benzinga「Outperform 7 家、均價 $69」，與快取不符，未採用。
- B. Riley 降評 Sell 的報導屬 2025 年 11 月，非本期事件，已排除。

## Retail social

- **Reddit**：直接抓取失敗（fetch 遭拒，無法存取 www.reddit.com）。WebSearch 找不到 r/wallstreetbets 或 r/stocks 的 AAOI 討論串，無法取樣。tilt 無法判定。
- **StockTwits**：api.stocktwits.com 無法解析（DNS 失敗，session 網路未開放），軟性失敗，略過。
- **X / 新聞鏈**：搜尋結果以媒體為主（247wallst、Trefis、AAII、Simply Wall St）。11/4 AAII 報 $59.27 單日跌 7.35%；Trefis 11/18 報一個月跌約 42%，歸因於 US 擴產第二階段在 11/5 法說會中被宣布延後數月。Simply Wall St 報 90 天跌幅約 68%、一年報酬仍大幅為正，敘事分歧。
- **Buzz 量**：無法量化（社群來源皆不可達）。以新聞量推估，11 月下旬密集報導為「執行風險 + AI 資本支出降溫」敘事，屬偏高熱度但非社群確認。
- **Retail tilt（代理判斷）**：偏空/分歧。媒體敘事以擴產延後與跌幅為主軸，但仍有 Simply Wall St 等「仍有上行空間」論述。信心低。

**主要主題（依新聞出現頻率）**
1. 擴產時程延後（US 第二階段）與 execution risk
2. AI data center 需求持續性與 revenue 集中（前十大客戶佔 99% 營收，單一 CATV 客戶約 42%，據 10 月報導）
3. 空頭部位與 squeeze 敘事：快取 shortPercentOfFloat 21.97%；Benzinga 另一快照 16.9%（日期不明）；MarketBeat 4/15 為 13.44%。三者口徑與日期不一，取 ~17–22% 區間。
4. 分析師目標價 vs 股價背離（$42 vs mean $109）

Quote sample（新聞標題，非社群）：「Applied Optoelectronics Falls 12%, Coherent and Lumentum Slide as AI Optics Trade Cools」（247wallst，2026/07，屬較早期事件）。

## Insider activity

6 個月窗口（2026-06-02 至 2026-12-02）：**淨買入 $0**；賣出 **$51.8M**（21 筆，326,801 股）。無公開市場買進。

| 內部人 | 職稱 | 6mo 賣出（USD M） | 備註 |
|---|---|---|---|
| CHANG HUNG-LUN FRED | Officer | 16.9 | 9/8 單筆 $3.5M；6/12 與 6/17 大額 |
| YEH SHU-HUA JOSHUA | Officer | 10.2 | 多筆 4–6k 股，時間分散（6/4 至 10/5） |
| LIN CHIH-HSIANG THOMPSON | CEO | 9.8 | 6/12 單筆 59,000 股（$9.8M）；最後一筆賣出為 6/12 |
| MURRY STEFAN J | CFO | 8.3 | 約每月 4,000 股小額賣出，節奏規律，疑似預定交易計畫（需 Form 4 確認） |
| KUO DAVID C. | Officer | 4.9 | 6/12 單筆 29,227 股 |
| CHEN MIN-CHU MIKE | Director | 1.7 | 6/2 單筆 |

**Notable**
- 2026-06-12：CEO、CFO 與三名高管同日以 $166.53 賣出，合計約 $30M，為窗口內最集中的一次。
- 2026-06-17 至 06-18、09-08 有 Chang 與 Yeh 的大額賣出，但 9 月後僅剩 CFO 小額與 Yeh 零星賣出。
- 2026-11-20：Director Black 贈與 1,000 股（gift，非市場交易）。
- 2026-07-31：CEO 獲發 9,251 股獎勵（非買入）。
- 以股價計，賣出價由 $166–205（6 月）降至 $48.83（11/10 CFO 小額賣出），內部人在低點仍有出售，但規模已遠小於 6 月。

## Ownership shifts

- Institutional 持股 69.95%（float 76.96%），機構家數 635。
- Insider 持股 9.11%。
- 最新季（2026-09-30）：BlackRock 7.01%，較前季 -1.4%；Vanguard Portfolio Management 4.53%，+55%；Vanguard Capital Management 4.02%，+8.6%；Invesco 3.26%，-13.4%。
- 整體：機構持股比例高，最新季前十大以 Vanguard 增持、Invesco 減持為主要分歧，無明顯集中撤離。持股比例趨勢需更多季度資料判定，目前只有單季 pctChange。

## Net sentiment score

- **分析師面**：偏多（2 SB + 2 B，mean target 遠高於股價，近一月淨升評等）。
- **內部人面**：偏空（6mo 淨賣 $51.8M，零買入，CEO 6/12 後無再賣但 CFO 持續小額賣出）。
- **散戶面**：無法直接量測（Reddit、StockTwits 皆不可達）；新聞代理為偏空/分歧。
- **綜合**：**偏空中性（bearish-leaning neutral）**。信心：低到中。分析師評等支撐，但目標價與股價嚴重背離、內部人零買入、擴產延後與空頭比例高，三者偏弱。主要不確定性來自散戶與社群缺口。

**Divergence flag**：**是**（有條件）。專業面內部分歧：分析師買進（目標價 $109 mean）vs 內部人持續賣出與新聞敘事偏空。散戶 tilt 無法確認，故無法判定「散戶 vs 分析師」是否相反。若補得到 StockTwits / Reddit 資料，應再校正此旗標。

## 資料缺口與可靠度

- Reddit 與 StockTwits 不可達，散戶段落為代理判斷，信心低。
- yf 快取 rec_summary 無日期，評等變化時點不明。
- 分析師家數 5 與分布加總 6 不一致。
- 目標價與空頭比例來源多個、口徑不一，已標註區間。
- 本報告不構成交易建議。

SENTIMENT REPORT COMPLETE
