# Sentiment — 3231.TW 緯創 (Wistron) as of 2026-12-10

資料基準：yfinance 快取 2026-12-09 更新（價格 155.5 TWD，為快取報價，非即時）。Reddit、StockTwits、PTT、X 皆無法直接存取，散戶面以 WebSearch 新聞與投顧文章替代。

## Analyst consensus

16 位分析師：5 strong buy / 11 buy / 0 hold / 0 sell（recommendationKey: strong_buy，recommendationMean 1.31）。

| 欄位 | 數值 | 備註 |
|---|---|---|
| 目前評級分布 | 5 SB / 11 B / 0 H / 0 S | rec_summary，0m |
| 三個月前評級分布 | 6 SB / 11 B / 0 H / 0 S | rec_summary，-3m |
| 目標價 mean / high / low | 294.1 / 400.0 / 188.0 TWD | yf info 快取 |
| 目標價相對現價 | mean 約 +89%，low 亦高於現價 | 以 155.5 TWD 計 |

近期變動：strong buy 由 6 降為 5，其餘評級不變，整體共識維持強烈買進。屬小幅降級訊號，但非評級翻轉。個別券商升降評的時間序列快取中無（recommendations 欄位與 rec_summary 相同，只有計數），標記為 DATA_UNAVAILABLE。

WebSearch 補充：大摩（2026-01）維持買進、目標價 215 TWD；某投顧（2026-06）目標價由 190 上修至 240 TWD。這些數字與快取 mean 294 差距大，來源之間目標價口徑不一致，採用時需留意。

盈餘動能：Q2 2026 EPS 4.72 vs 預估 4.06（+16.2%）；Q3 2026 EPS 5.74 vs 預估 4.78（+20.0%），連續兩季大幅超標。下次財報日 2026-11-11 已過（依快取 earnings_dates，Q3 已列為 reported）。

## Retail social

- Reddit：DATA_UNAVAILABLE（egress 封鎖，無法取得 r/wallstreetbets 或 r/stocks 討論）。
- StockTwits：DATA_UNAVAILABLE（同上，無法取得）。
- PTT / X / 一般社群：WebSearch 找不到 2026-12 月的 PTT 或 X 討論串，搜尋結果以新聞與投顧文章為主。
- 聲量（buzz volume）：DATA_UNAVAILABLE，無法與一般水準比較。
- 散戶傾向：無可靠樣本，無法判定 bullish / bearish / mixed。
- 新聞面主題（非散戶原文，僅作背景）：
  - AI 伺服器需求與營收創高（2026 上半年營收約 1.74 兆 TWD，年增 94%）
  - 「雙利差」（毛利率與營益率）是否能轉成 EPS 的爭點，毛利率受 Buy and Sell 模式影響
  - 估值偏低的論述（大摩以約 10.7 倍 2026 EPS 評估）
  - 2026-11 至 12 月的新聞與股價走勢未能查證，WebSearch 最新結果約為 2026-07 至 2026-11 間

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 快取為空陣列，且 WebSearch 找不到 2026 年董監持股申報明細（鉅亨網頁面為 2023 年資料）。無法判斷 CEO / CFO 或其他內部人是買或賣。

注意：2026-08 董事會通過發行不超過 2.5 億股 GDR 的現金增資案，屬公司籌資，不是內部人買賣，不計入上述淨額。

## Ownership shifts

- insidersPercentHeld 4.77%
- institutionsPercentHeld 34.4%（float 口徑 36.2%）
- institutionsCount 253
- 持股趨勢：快取只有單期快照，inst_holders 為空，無法判斷機構持股增減，標記為 DATA_UNAVAILABLE。

## 市值與單位核對

| 項目 | 數值 | 換算 |
|---|---|---|
| 市值（yf info marketCap） | 5,333.4 億 TWD | 533,340,454,912 TWD |
| 重新推算：155.5 TWD × 3.1798 億股 | 約 4,945 億 TWD | 與 info 市值差約 8%，疑為股數或價格時點不一致，以推算值為參考 |
| 2026 Q3 淨利 | 184.0 億 TWD | 18,401,661,000 TWD |
| 2026 上半年淨利 | 244.6 億 TWD | 與 Q1+Q2 相加（96.3 + 148.3 億）吻合 |

## Net sentiment score

Composite：**bullish（信心：中低）**。

- 分析師面：bullish，信心高（16 家一致偏多，盈餘連續超標，目標價全數高於現價）。但 strong buy 小幅下降，需留意。
- 散戶面：DATA_UNAVAILABLE，無法納入評分。
- 新聞面：中性偏多，AI 需求與營收強勁，但毛利率與估值分歧仍在。
- 內部人與機構：內部人資料缺失；機構持股 34% 無趨勢資料。

Divergence flag：無法判定。散戶傾向缺失，無法確認是否與分析師方向相反。

本報告僅呈現情緒與共識資料，不構成交易建議。

SENTIMENT REPORT COMPLETE
