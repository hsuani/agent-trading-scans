# Sentiment — EQIX as of 2027-01-02

資料說明：yf 的 recommendations 指令回傳的仍是彙總表（與 rec_summary 相同），無歷史評等變動明細；Yahoo 連線被 proxy 擋下（cookie/crumb 失敗），但 rec_summary、insider、major_holders 仍有回傳。Reddit、StockTwits 無法直接存取，僅能透過 WebSearch 取得第三方摘要，日期多半不明或早於 2026 年底。

## Analyst consensus

| 評等 | 家數（0m 快照） | 一個月前（-1m） | 兩個月前（-2m） |
|---|---|---|---|
| Strong Buy | 7 | 6 | 6 |
| Buy | 22 | 23 | 24 |
| Hold | 4 | 5 | 5 |
| Sell / Strong Sell | 0 / 0 | 0 / 0 | 0 / 0 |
| 合計 | 33 | 34 | 35 |

目前 33 家中 29 家為買進方向（Strong Buy + Buy），佔 88%；Hold 4 家，Sell 0 家。近兩個月 Hold 由 5 降為 4，合計家數由 35 降為 33，代表有 1 家 Hold 轉為買進方向，其餘家數變動無法從工具資料判定是否為調評或停止覆蓋。

Recent moves（以網路來源為主，均未能由 yf 工具確認）：
- Barclays：Quiver 頁面聲稱 2026-12-15 由 Equal Weight 升至 Overweight，目標價 1,135 升至 1,164 USD。僅單一來源（AI 生成摘要頁），未能交叉確認，標為未證實。
- BMO Capital：Arincen 頁面載明 2026-11-02 目標價 1,250 USD（來源未附評等）。
- Scotiabank：2026-04-07 由 Sector Outperform 降為 Sector Perform（降評理由為估值，非基本面轉弱）。
- Raymond James：2026-05 報導升至 Strong Buy，目標價 1,250 USD（Q1 2026 財報後）。
- Morgan Stanley：2026-02 目標價升至 1,075 USD。
- 共識目標價：Investing.com 快照（日期不明）平均 1,220 USD，高 1,350、低 1,060，共 29 家。此為未標註日期的快照，可能不含 12 月調整。
- 來源間衝突：Barchart 轉載稱 34 家中 24 家 Strong Buy，與 yf 的 7 家 Strong Buy 不一致；本報告以 yf rec_summary 為準。

## Retail social

- Reddit：WallStreetBets 與 r/stocks 均未搜尋到 2026 年底的 EQIX 討論串。ChartExchange 頁面提及的 r/stocks 討論串為 2025-05，已過時，不採用。提及量：DATA_UNAVAILABLE。
- StockTwits：AltIndex 估計單日約 9 則提及，位於同業第 3 百分位（偏低），追蹤者約 2,985 人。日期不明，僅作參考。多空比：DATA_UNAVAILABLE（StockTwits 情緒頁未能擷取）。
- X / 新聞輿論：Quiver 稱社群情緒偏正面，焦點在 AI 工作負載的既有地位；但該摘要為 AI 生成，且未標註日期。TipRanks 標示 Very Positive、SentiSense 30 日標示略偏多，兩者皆為第三方模型輸出，日期不明。Benzinga 顯示 put/call ratio 1.75 並標為偏空，日期不明，與其他來源方向相反。
- 本節整體信心：低。沒有可驗證的 2026-12 至 2027-01 零售文本，僅能判定「第三方模型彙總偏正面，原始貼文無法核對」。
- 代表性措辭：無法擷取可引用的原始貼文，因此不列引言。
- 主要題材（來自第三方摘要，非原始貼文）：AI 資料中心需求、Fabric One 等網路服務、估值是否已反映利多（Simply Wall St 與 Scotiabank 降評皆提及此點）。

## Insider activity

統計區間：2026-07-02 至 2027-01-02（6 個月）。依 yf insider 資料（僅計 Value 有值之交易，另有無金額列，標為未計價）。

Net 6mo：買進 0 USD，賣出約 5.46M USD（已計價列加總），另有無金額之賣出/其他交易約 1,056 股（含 PLETCHER KURT 182 股於 2026-12-01、ABDEL RAOUF F 364 股於 2026-12-01、PALADIN MICHAEL SHANE 510 股於 2026-09-01，交易性質未標示）。期間內無任何公開市場買進。

| 日期 | 內部人 | 職稱 | 性質 | 股數 | 金額（M USD） |
|---|---|---|---|---|---|
| 2026-08-03 | PAISLEY CHRISTOPHER B. | Director | 賣出 @1019.28 | 4,000 | 4.08 |
| 2026-12-02 | ABDEL RAOUF F | Officer | 賣出 @1001–1021 | 155 | 0.16 |
| 2026-12-02 | PLETCHER KURT | Officer | 賣出 @1001–1021 | 78 | 0.08 |
| 2026-11-16 | PLETCHER KURT | Officer | 賣出 @1041.36 | 135 | 0.14 |
| 2026-11-06 | PLETCHER KURT | Officer | 賣出 @1014.18 | 198 | 0.20 |
| 2026-09-04 | PALADIN MICHAEL SHANE | Officer | 賣出 @1035.01 | 307 | 0.32 |
| 2026-09-02 | PALADIN MICHAEL SHANE | Officer | 賣出 @1008–1018 | 203 | 0.21 |
| 2026-08-20 | PLETCHER KURT | Officer | 賣出 @1075.50 | 135 | 0.15 |
| 2026-08-18 | PAISLEY CHRISTOPHER B. | Director | 賣出 @1103.58 | 125 | 0.14 |

Notable：
- 期間內最大單筆為董事 PAISLEY CHRISTOPHER B. 於 2026-08-03 賣出 4,000 股（約 4.08M USD）。
- CEO FOX-MARTIN ADAIRE 與 CFO TAYLOR KEITH DAVID 在 6 個月區間內無任何交易紀錄（最近一筆分別為 2026-06-02 與 2026-03-12 之前），本區間內未見高階主管賣出。
- 多數賣出集中在 2026-08 至 2026-12，價位約 1,000–1,100 USD，顯示為股價高檔時的減持。
- 交易性質：所有已計價列皆為 Sale，無 Purchase；無 Stock Gift（區間內）。賣出是否來自預定交易計畫（10b5-1）yf 資料未標示，無法判定。
- 內部人持股比例：insidersPercentHeld 約 0.29%，屬極低持股。

## Ownership shifts

- 內部人持股：約 0.29%（yf major_holders）。
- 機構持股：yf 回報 institutionsPercentHeld 為 101.16%，超過 100%，屬資料異常（可能為重複計算或 13F 多重計入），不採用為集中度數字。機構家數 1,991。
- 趨勢（季度對比）：DATA_UNAVAILABLE（工具僅提供單一快照，無歷史序列）。

## Net sentiment score

Composite：偏多（信心：中低）

- 分析師面：偏多，信心中。33 家中 88% 買進方向，0 家賣出，近兩個月 Hold 減少；但網路來源的降評與估值疑慮仍存在。
- 內部人面：偏空訊號，信心中。6 個月內 0 買進、約 5.46M USD 賣出，大額集中於董事 PAISLEY；CEO 與 CFO 於區間內無交易。內部人賣出未必代表基本面看法，但方向上不支持多方。
- 零售面：無法判定。Reddit 與 StockTwits 原始資料不可得，第三方摘要偏正面但日期不明、且 Benzinga put/call 標為偏空，互相衝突，信心低。
- 綜合：分析師偏多、內部人偏空，零售無法量化，整體給出「偏多，中低信心」。

Divergence flag：是。分析師共識偏多，而內部人淨賣出為偏空訊號，兩者方向不一致。零售方向因資料不足無法判定，無法確認是否同時出現與分析師相反的零售偏向。

資料缺口摘要：
- 歷史評等變動明細：DATA_UNAVAILABLE（recommendations 回傳與 rec_summary 相同）
- Reddit 提及量與多空比：DATA_UNAVAILABLE
- StockTwits 情緒分數：DATA_UNAVAILABLE
- 機構持股趨勢：DATA_UNAVAILABLE
- Barclays 2026-12-15 升評：未證實（單一來源）

SENTIMENT REPORT COMPLETE
