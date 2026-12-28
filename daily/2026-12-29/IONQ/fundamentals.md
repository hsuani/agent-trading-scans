# Fundamentals — IONQ as of 2026-12-29

> 資料說明：價格與市值取自 yfinance 快取 (cached_at 2026-12-28 16:15 UTC，regularMarketTime 2026-12-28)，財報最新至 2026-09-30 (FQ3'26)。無晚於 DATE 的財務數據。貨幣單位 USD，以 USD M / USD B 表示，全文不混用億元。缺值一律標示 DATA_UNAVAILABLE。部分 yfinance 欄位彼此不一致，已在各節註明。

## Executive summary
IONQ 財務體質目前靠現金與投資部位撐住：Q3'26 現金及短期投資 USD 1,069.5M、其他投資 USD 842.6M、總負債 USD 2,828.5M，流動比率 4.24，淨現金 (現金 − 總負債) 約 USD 915M。但 TTM 營收僅 USD 380.4M，營業虧損 USD 1,270M、FCF USD −685.5M，且 FQ3 單季 FCF 惡化至 USD −331.9M，獲利 (TTM 淨利 USD 255M) 主要來自投資評價利得而非本業。估值上，P/S 35.3x、EV/Revenue 32.9x、P/B 2.38x，EV/EBITDA、forward P/E、P/FCF 因虧損皆為 n/m，以基本面看估值支撐薄弱，吸引力取決於營收能否持續放大及燒錢速度是否收斂。

## Revenue & profitability

**營收 (USD M)**
- 年度：2022 11.1 → 2023 22.0 (+98%) → 2024 43.1 (+96%) → 2025 130.0 (+202%)。2022–2025 三年 CAGR 約 127%；因 yfinance 無 2021 年度營收，4–5 年 CAGR 為 DATA_UNAVAILABLE。
- 季度：Q3'25 39.9 → Q4'25 61.9 → Q1'26 64.7 → Q2'26 80.0 → Q3'26 173.8。Q3'26 YoY +336% (info revenueGrowth 3.36)、QoQ +117%。TTM 營收 USD 380.4M (與 info totalRevenue 380.4M 相符)。
- 營收跳升與 Q3'26 現金流量表「Purchase of Business」USD −894.4M、商譽由 Q2'26 USD 2,186.0M 增至 Q3'26 USD 3,222.1M 時點重疊，推測有併購貢獻，有機成長幅度需待 10-Q 分部揭露確認。
- 分部營收：DATA_UNAVAILABLE。info longBusinessSummary 列出業務包含量子電腦系統銷售、雲端存取 (AWS Braket、Azure Quantum、Google Cloud)、量子安全通訊、量子偵測系統及半導體製造服務，但無分部金額。

**毛利率 (計算值，毛利 ÷ 營收)**
- 年度：2022 74% → 2023 63% → 2024 52% → 2025 40% (毛利 USD 52.5M)。
- 季度：Q3'25 46.6% → Q4'25 29.6% → Q1'26 23.8% → Q2'26 24.9% → Q3'26 21.9%。四季內毛利率下滑約 25 個百分點，為明顯壓力。
- info grossMargins 25.3% (TTM)，與季度加總計算值 24.1% 略有差異，以 info 為參考。

**營業利益與淨利 (USD M)**
- 營業利益：2022 −85.7 → 2023 −157.8 → 2024 −232.5 → 2025 −633.7。2025 營業利益率 −487.5%。
- 營業費用 2025 USD 686.2M (R&D 305.7、SG&A 298.5)，年增約 169%，遠快於營收增幅 (202% 營收增長 vs 169% 費用增長，但費用基數已高於營收 5 倍)。
- TTM 營業利益 USD −1,270.4M (季度加總)；info operatingMargins −306.3%，與計算值 −334% 不同，以季度加總為準並註明差異。
- 淨利：2025 USD −510.4M。季度：Q3'25 −1,055.0 / Q4'25 +753.7 / Q1'26 +805.4 / Q2'26 −1,867.7 / Q3'26 +564.0。
- TTM 淨利 USD 255.2M (info netIncomeToCommon 255.2M 相符)，但由 Gain On Sale Of Security (投資證券損益) 支撐：TTM 合計約 +1,254M，與本業 TTM 營業虧損 −1,270M 相抵。此獲利非營運品質。
- ROE 6.9% (info)；ROA −12.0% (info)；ROIC 為 DATA_UNAVAILABLE，若以 TTM 營業利益 ÷ (權益 + 總負債 − 現金) 粗估約 −31%，屬本報告自行估算。

## Cashflow & balance sheet

**現金流量 (USD M)**
- 營業現金流：2022 −44.7 → 2023 −78.8 → 2024 −105.7 → 2025 −283.2；TTM −644.8 (與 info operatingCashflow −644.8 相符)。
- 資本支出：2025 −16.4；TTM −40.7 (季度加總)。
- FCF (OCF + Capex)：2025 −299.6；TTM −685.5 (計算值)。info freeCashflow 為 −120.7，與 OCF + Capex 不符，本報告採計算值。
- FCF margin (TTM)：−180.2%。
- FCF / NI：TTM NI 為正 (255.2) 而 FCF 為負，比值無意義 (n/m)；2025 兩者皆負，比值 0.59 亦不具健康參考價值。依門檻 >0.9 判定為不健康。
- SBC：TTM 523.9 (季度加總)，為營收 138%。扣除 SBC 後現金燒錢仍顯著。

**資產負債表 (Q3'26, USD M)**
- 總資產 7,853.0；總負債 2,828.5；股東權益 4,990.4；每股淨值 12.20。
- 現金及短期投資 1,069.5 (Q2'26 為 2,119.0，季減 1,049.5)；現金及約當現金 209.5；其他投資 (AFS 類) 842.6。
- 總債務 154.3 (YE25 為 30.0，Q3'26 增加)。
- 淨現金 (現金及短期投資 − 總債務) ≈ 915.2；含其他投資則約 1,757.8。
- 流動比率 4.24 (流動資產 1,538.1 ÷ 流動負債 363.0)；速動比率 3.60 (info)。
- 負債權益比：info debtToEquity 3.07 為百分比單位，即 3.1% (154.3 ÷ 4,990.4)。
- 商譽 3,222.1，佔總資產 41.0%，佔股東權益 64.6%，商譽減損風險需留意。
- 現金跑道 (粗估，非預測)：以 Q3'26 單季 FCF USD −331.9M 計，現金及短期投資約 3.2 季；加計其他投資約 5.8 季。TTM 平均季度燒錢約 USD 171M，但 Q3 已明顯加速。

## Capital allocation & insider signal

**資本配置**
- 股利：無 (payoutRatio 0.0，trailingAnnualDividendRate 0.0)。
- 回購：現金流量表列項中未見 repurchase 紀錄，判定為無。
- 股權籌資：2025 Issuance of Capital Stock USD 3,312.5M (Q3'25 1,000.0、Q4'25 1,954.3)。2026 Q1–Q3 的現金流列項為 0.0。
- 股數稀釋：YE24 221.9M → YE25 362.6M (+63%) → Q3'26 408.9M (YTD +12.8%)。info sharesOutstanding 為 462.9M，高於季報 Q3'26 股數，應為較新或不同口徑，需確認。
- 資本支出：2025 USD 16.4M，佔營收 12.6%；TTM USD 40.7M，佔營收 10.7%。資本支出本身佔比不高，燒錢主要來自營運費用。
- 併購：Q3'26 Purchase of Business USD −894.4M，是 2026 年最大現金支出。

**內部人交易 (近 6 個月，2026-06-29 至 2026-12-28)**
- 公開市場賣出 (Sale)：
  - WEST KENNETH J (Officer)：2026-07-27 賣出 17,032 股 (USD 4.15M)；2026-08-03 賣出 316 股 (USD 0.08M)。
  - LU SU PING (General Counsel)：2026-10-26 賣出 2,943 股 (USD 0.65M)。
  - KAPUR VIMAL M (CEO)：2026-10-26 賣出 6,459 股 (USD 1.43M)。
  - 合計賣出約 26,750 股、USD 約 6.31M (其中 WEST 一人占 17,348 股)。
- 衍生性證券轉換 (Conversion of Exercise)：WEST 17,032 股 (USD 3.31M，與當日賣出股數相同，屬行權後賣出)、LU 4,033 股 (USD 0.46M)、KAPUR 8,684 股 (USD 0.99M)。
- 公開市場買入：0 筆。
- 大量無文字說明的 Form 4 項目 (多為 award、withholding 或 grant)，性質為 DATA_UNAVAILABLE，未計入買賣。
- 量級：賣出 USD 6.31M ÷ 市值 USD 13.42B ≈ 0.047%。內部人持股 0.78%。整體為小額淨賣出，訊號強度低。
- 資料警示：內部人交易成交價 (2025–2026 年約 USD 218–245) 遠高於 info 的 52 週區間 (USD 20.28–73.65) 與 all-time high USD 84.64，價格序列明顯不一致。Value 欄位金額不可直接採信，本節以股數為主要依據。

**籌碼面 (info)**
- 機構持股 41.3% (1,014 家)。
- 空單占浮動股 11.9% (sharesShort 54.8M，截至 2026-12-15)。

## Valuation

**價格與技術位置 (info，2026-12-28)**
- 股價 USD 29.00 (regularMarketPrice 28.9998)，前收 USD 31.02，當日跌幅 −6.5%。fast_info 另有 last_price 29.145 (cnyes 快取)，差異屬正常口徑差。
- 50 日均線 USD 29.89，200 日均線 USD 40.33，股價同時低於兩線。
- 52 週區間 USD 20.28–73.65，股價位於區間約 16% 位置，距 52 週高點 −60.6%，52 週變動 −31.4%。
- Beta 3.42。

**估值倍數**
- 市值 USD 13.42B (29.00 × 462.9M 股，驗算相符)；EV USD 12.53B (info)。
- Trailing P/E：info 為 16.8x，但 info trailingEps 1.73 與季報 EPS 加總 (1.35 − 5.08 − 0.34 + 1.93 = −2.14) 相矛盾，故 P/E 判定為 n/m，16.8x 不採信。
- Forward P/E：−20.1x (forwardEps −1.44)，虧損期 n/m。下一季 EPS 預估 −0.82 (earnings_dates)。
- EV/EBITDA：−13.7x (EBITDA TTM USD −914.6M)，n/m。
- EV/Revenue 32.9x；P/S 35.3x (TTM)。
- P/B 2.38x (每股淨值 12.20)。
- P/FCF：n/m (FCF 為負)。
- 分析師共識 (15 家)：平均目標價 USD 53.46、中位數 USD 50、高 USD 70、低 USD 40，recommendationMean 1.33 (strong_buy)。目標價均值較現價高約 84%，僅為外部共識資料，不構成建議。

## Key catalysts
- 下次財報：2027-02-24 (earnings_dates 與 info 皆標示為預估，isEarningsDateEstimate = True)，EPS 預估 −0.82。
- 最近一次財報：2026-11-05 (FQ3'26) 報 EPS 1.35，對比預估 −0.77，超出 +274%。但 Q3 淨利 USD 564M 主要來自投資損益，本業仍虧損 USD 433M，此驚喜非本業驅動。
- 前一季 2026-08-05 報 EPS −5.08，對比預估 −0.60 (−749%)，當季 Gain On Sale Of Security 為 USD −1,649M。投資評價波動是 GAAP EPS 的主要變數。
- 營收結構：Q3'26 營收 173.8 大幅跳升，需確認併購貢獻與有機成長比重 (10-Q 分部)。
- 指引 (guidance)：DATA_UNAVAILABLE。
- 併購整合、股數稀釋、毛利率趨勢 (21.9%) 為後續追蹤重點。

## Metrics table
單位：金額欄位為 USD M 或 USD B；比率為 %，倍數為 x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD M) | 380.4 | +336% (Q3'26 單季) | 估計 USD B 級成熟企業，無直接可比 | 高成長，基數小 |
| 營收 2025 (USD M) | 130.0 | +202% | DATA_UNAVAILABLE | 成長強 |
| 毛利率 (TTM, info) | 25.3% | 2025 年 40% → Q3'26 21.9% | 估計 40–60% (硬體/軟體混合) | 偏弱，持續下滑 |
| 營業利益率 (TTM, 計算) | −334% | 2025 −487% | 估計 10–25% | 極弱 |
| 淨利率 (TTM, info) | 67.1% | 由投資利得驅動 | 估計 5–15% | 非營運品質，不採信 |
| ROE (info) | 6.9% | DATA_UNAVAILABLE | 估計 10–15% | 偏弱 |
| ROIC (粗估) | −31% | DATA_UNAVAILABLE | 估計 8–12% | 弱 |
| FCF (TTM, USD M) | −685.5 | 2025 −299.6 | 估計為正 | 嚴重燒錢 |
| FCF margin (TTM) | −180.2% | DATA_UNAVAILABLE | 估計 10–20% | 弱 |
| FCF / NI | n/m | n/m | 估計 0.9–1.2 | 不健康 |
| SBC / 營收 (TTM) | 138% | 2025 約 240% | 估計 5–10% | 極高 |
| 流動比率 | 4.24 | YE25 15.5 (2,586.4 ÷ 166.8)，季度間波動大 | 估計 1.5–2.5 | 強 |
| 淨現金 (USD M) | 915.2 | YE25 約 2,362 (2,392.2 − 30.0) | 估計 正值 | 流動性尚可，但季減快 |
| 負債權益比 | 3.1% | YE25 約 0.8% (30.0 ÷ 3,799.5) | 估計 30–60% | 低槓桿 |
| 商譽 / 總資產 | 41.0% | YE25 29.9% | 估計 <20% | 偏高，減損風險 |
| 股數 (Q3'26, M) | 408.9 | YE25 362.6 (+12.8%) | 估計 年增 <5% | 稀釋明顯 |
| 資本支出 (TTM, USD M) | 40.7 | 2025 16.4 | DATA_UNAVAILABLE | 占比低 |
| 股利 / 回購 | 無 | 無 | 估計 成熟企業多有 | 不適用 |
| 內部人淨買賣 (6 個月) | 賣出 USD 約 6.31M，買入 0 | — | DATA_UNAVAILABLE | 小額淨賣，訊號弱 |
| 市值 (USD B) | 13.42 | — | 估計 USD 10–50B 同業 | 中型 |
| P/E (trailing, info) | 16.8x (不採信) | — | 估計 25x | n/m，數據不一致 |
| P/E (forward) | −20.1x | — | 估計 25x | n/m (虧損) |
| EV/EBITDA | −13.7x | — | 估計 18x | n/m |
| P/S (TTM) | 35.3x | — | 估計 4–6x | 明顯偏高 |
| EV/Revenue | 32.9x | — | 估計 4–6x | 明顯偏高 |
| P/B | 2.38x | — | 估計 3x | 中性偏低 |
| P/FCF | n/m | — | 估計 25x | n/m |
| Beta | 3.42 | — | 估計 1.0–1.3 | 波動極高 |
| 空單占浮動股 | 11.9% | — | DATA_UNAVAILABLE | 偏高 |

註：Sector median 為依產業 (Computer Hardware / Technology) 的粗估，未取自 tool 資料，僅供量級參考。

## Red flags
- 營業虧損擴大：TTM 營業利益 USD −1,270M，季度由 Q1'26 −271.5 擴至 Q3'26 −433.1；營業費用 TTM USD 1,362M 為營收 3.6 倍。
- 燒錢加速：單季 FCF 由 Q4'25 −80.3 擴至 Q3'26 −331.9，TTM FCF USD −685.5M。
- 獲利品質差：TTM 淨利 USD 255M 由投資評價利得 (TTM 約 +1,254M) 支撐，Q2'26 單季 −1,649M 顯示波動極大。
- 毛利率持續下滑：由 Q3'25 46.6% 降至 Q3'26 21.9%。
- 股權稀釋：2025 年股數 +63%，2026 年至 Q3 再 +12.8%；SBC TTM USD 524M (138% 營收)。
- 併購與商譽：Q3'26 併購現金 USD −894.4M，商譽佔總資產 41.0%，減損風險與整合風險需追蹤。
- 估值極端：P/S 35.3x、EV/Revenue 32.9x，相對估計同業溢價顯著。
- 資料一致性問題 (需人工覆核)：
  - info trailingEps 1.73 與季報 EPS 加總 −2.14 矛盾。
  - info freeCashflow −120.7M 與 OCF + Capex −685.5M 不符。
  - info sharesOutstanding 462.9M 與季報 Q3'26 408.9M 不一致。
  - 內部人交易成交價 (約 USD 218–245) 與 52 週區間 (USD 20.28–73.65) 不一致。
  - info operatingMargins (−306%) 與季度加總 (−334%) 不一致。
- 股價弱勢：低於 50 日與 200 日均線，距 52 週高點 −60.6%，Beta 3.42，空單占浮動股 11.9%。

FUNDAMENTALS REPORT COMPLETE
