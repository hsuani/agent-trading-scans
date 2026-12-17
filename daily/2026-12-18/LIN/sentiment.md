# Sentiment — LIN (Linde plc) as of 2026-12-18

資料說明：本報告以 2026-12-18 為基準日，2026-12-18 之後的資料一律視為未知。Reddit 與 StockTwits 依指示未重試（proxy 封鎖），標示為 DATA_UNAVAILABLE。yf 的 Yahoo 相關端點因 proxy 403 無法即時取得，使用 cache 回傳值（yf 指令輸出中的 cookie/crumb 失敗訊息即為此情形）。

## Analyst consensus

資料來源：`pipeline/tools/yf LIN rec_summary`（與 `recommendations` 0m 數字一致）。

| 評等 | 家數（0m，最新） | 3 個月前（-3m） | 變化 |
|---|---|---|---|
| Strong Buy | 5 | 5 | 持平 |
| Buy | 18 | 17 | +1 |
| Hold | 5 | 5 | 持平 |
| Sell | 1 | 1 | 持平 |
| Strong Sell | 0 | 0 | 持平 |

合計 29 家：買進以上（Strong Buy + Buy）23 家，約佔 79%；持有 5 家；賣出 1 家。

Recent moves（WebSearch 彙整，日期標示不一，需保留疑慮）：
- Citigroup：目標價 Benzinga 頁面顯示 2026-10-30 由 560 調至 580，維持 Buy。另一搜尋結果載 2026-04-13 由 545 調至 580，兩者日期與數字不完全一致，未能確認，標示為衝突。
- Argus：2026-05-18 目標價由 535 調至 563，維持 Buy（MarketScreener 列表）。
- RBC（目標 552 → 570，Outperform）、Deutsche Bank（目標 550 → 575，Buy）：列於 MarketScreener 共識頁，無年份，DATA_UNAVAILABLE（年份未確認）。
- UBS：由 Neutral 升至 Buy，目標價約 500，日期不明。
- TD Cowen：由 Hold 升至 Buy，目標 480 → 515，年份不明，可能為舊資料。
- yf recommendations 只提供家數彙總，無逐筆升降評等紀錄，因此上述個別動作無法以 yf 交叉驗證。

Analyst 整體結論：買方家數近 3 個月小幅增加（買進 +1），無降評紀錄可見。

## Retail social

- Reddit：DATA_UNAVAILABLE（proxy 封鎖，依指示未重試）。
- StockTwits：DATA_UNAVAILABLE（依指示未嘗試，同屬封鎖主機類別）。
- X / 新聞聚合（WebSearch）：未找到 2026-12 的散戶或社群情緒原文。可見的是聚合站的概括描述：過去一年整體氛圍偏正面，定位為防禦型標的，但提醒需留意總體經濟與地緣政治。此為媒體彙整，不是散戶原始聲量。
- 聲量（volume）：DATA_UNAVAILABLE，無法與歷史基準比較。
- 選擇權情緒：Benzinga 2026-09 快照指出近期選擇權交易偏負面（日期較舊，僅供參考）。
- Fintel 評分（標示 2026-12-01）：基金情緒約 29、內部人情緒約 25、分析師情緒約 53（0–100 量表，偏中性至偏弱）。此為第三方演算法分數，非原始數據。

Themes（可見來源中的重複主題）：
- 防禦型工業氣體龍頭、現金流與股東回報穩定。
- 2026-10-29 季報 EPS 報 4.59 美元，優於 4.52 美元預估（聚合站轉述，未經原始財報核對）。
- 估值偏高：P/E 約 34（聚合站轉述），1.26% 股息殖利率。
- 基金與內部人持股情緒偏冷（Fintel 分數），與分析師偏多形成對照。

## Insider activity

資料：`pipeline/tools/yf LIN insider`，6 個月窗口為 2026-06-18 至 2026-12-18。

窗口內（2026-06-18 之後）共 3 筆有效紀錄：

| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-11-02 | BICHARA GUILLERMO | Officer | 公開市場賣出 @518.91 | 9,350 | 4.85M |
| 2026-11-02 | BICHARA GUILLERMO | Officer | 選擇權行使轉換 @173.13（非市場買賣） | 26,155 | 4.53M（以行使價計） |
| 2026-08-18 | REYNOLDS PAULA ROSPUT | Director | 公開市場買進 @479.12 | 100 | 0.05M |
| 2026-06-08 | INNOCENZI STEFANOS | Officer | 類型不明，金額空白 | 4,035 | DATA_UNAVAILABLE |

計算核對：9,350 股 × 518.91 ≈ 4.85M（吻合）；100 股 × 479.12 ≈ 0.048M（吻合）。

Net 6mo：公開市場買進約 $0.05M，公開市場賣出約 $4.85M，淨額約 -$4.80M（不含 Bichara 的選擇權行使 $4.53M；若將行使後同步賣出視為一組，淨賣出規模相近）。

Notable：
- Bichara（Officer）為窗口內唯一大額賣出者，並同日行使選擇權。
- CEO Sanjiv Lamba 於窗口內無可辨識之公開市場交易（窗口外 2025-12-08 曾買進 2,520 股，約 $1.0M）。
- Director Paula Rosput Reynolds 於 2026-08-18 小額買進 100 股，屬象徵性買進。
- 2026-03 有多筆 null 金額的 Officer/Director 紀錄，窗口外，性質不明，未納入計算。

## Ownership shifts

資料：`pipeline/tools/yf LIN major_holders`。

- 機構持股比例：90.5%（流通股口徑 90.7%）。
- 機構家數：3,410 家。
- 內部人持股比例：0.25%。
- 趨勢（歷季比較）：DATA_UNAVAILABLE，本次 cache 僅回傳最新快照，無法判斷集中度是增加或減少。

## Net sentiment score

Composite：**偏多（中等信心）**
- 分析師面（權重最高）：偏多，信心中高。29 家中 79% 買進以上，近 3 個月無降評紀錄，目標價多數於 2026 年上修。
- 內部人面：偏空，信心中。窗口內公開市場淨賣出約 $4.8M，但規模相對市值有限，且主要為單一 Officer 的行使與賣出，無 CEO/CFO 的窗口內交易可辨識。
- 散戶面：DATA_UNAVAILABLE，無法評分。
- 基金與情緒分數（Fintel）：偏弱，屬第三方演算法，權重低。
- 信心受限因素：Reddit、StockTwits 全數缺漏；部分新聞與目標價日期不一或衝突（Citi 580 日期、RBC、DB、UBS、TD Cowen）；yf 的 Yahoo 端點 proxy 封鎖，使用 cache。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。散戶語氣缺漏，無法比較散戶與分析師方向。可見的對照僅為「分析師偏多」與「基金／內部人情緒偏冷」之間的差異，這是機構與內部人面的分歧，不等同於散戶與分析師的分歧。

資料缺口清單：
1. Reddit（r/wallstreetbets、r/stocks）：proxy 封鎖。
2. StockTwits：未取得。
3. 散戶聲量基準：無。
4. 持股集中度時序：無。
5. Citi、RBC、DB、UBS、TD Cowen 等個別評等日期與數字：部分不明或衝突。
6. yf Yahoo 端點：proxy 403，使用 cache 值。

SENTIMENT REPORT COMPLETE
