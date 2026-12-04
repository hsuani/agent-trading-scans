# Fundamentals — DLR as of 2026-12-05

資料基準：yfinance 快取於 2026-12-04（股價 170.22 USD，前收 171.26）；財報至 2026-09-30 (Q3 FY26)。金額單位統一為 USD B（十億美元），每股為 USD，比率為 %/x。DLR 為資料中心 REIT，無工具提供 FFO / AFFO 官方數字，以下 FFO 為由 GAAP 欄位粗估之 proxy，已標示。

## Executive summary
DLR 營收成長動能明確（Q3 FY26 YoY +20.6%），但財務健康度偏弱：2026 前三季淨負債由 14.95 升至 18.69 USD B（+25%），流動比率僅 0.43x，股本 9 個月內稀釋約 9.1%，且 2025 年 GAAP 淨利有 9.96 億美元證券處分利得支撐，核心獲利品質需打折。估值上 GAAP P/E 約 71.8x、粗估 P/FFO 約 27x，高於一般 REIT 常態區間，但分析師平均目標價 223.70（+31.4%）且評等偏向 Strong Buy，市場對 AI 資料中心需求之成長敘事仍給予溢價。整體結論：營運面成長強、資產負債與估值面需要保留風險。

## Revenue & profitability

**營收與成長（USD B）**
- 年度營收：2022 4.69 → 2023 5.48 → 2024 5.55 → 2025 6.11。
- YoY：2023 +16.7%、2024 +1.4%、2025 +10.0%。
- 3 年 CAGR（2022–2025）：約 9.2%。yfinance 無 2021 年度資料，無法計算 5 年 CAGR。
- 季度營收：Q2 FY25 1.49、Q3 FY25 1.58、Q4 FY25 1.63、Q1 FY26 1.64、Q3 FY26 1.90。Q3 FY26 YoY +20.6%，較 Q1 FY26 +16.3%。
- 注意：quarterly_fin 缺 2026-06-30（Q2 FY26）及 2025-03-31（Q1 FY25）欄位，無法完整重建 TTM。info 的 totalRevenue TTM 為 7.08 USD B，revenueGrowth 為 20.7%。
- 業務組成：info 的 longBusinessSummary 僅描述 300+ 設施、55+ 都會區、30+ 國家，未提供分部營收，分部組合 n/a。成長可能部分來自 2026 年併購（現金流量表 Purchase of Business：Q1 0.46、Q2 2.16、Q3 1.07 USD B），但此為推論，工具未拆分有機與併購成長。

**獲利能力**
- 毛利率：2025 為 55.4%（GP 3.39 / Rev 6.11），Q3 FY26 為 55.5%（Q3 FY25 為 55.0%），維持穩定。
- 營業利益率（Total Operating Income As Reported）：2025 為 10.8%；Q3 FY26 為 15.4%，Q3 FY25 為 8.8%，改善明顯。
- 淨利率：2025 GAAP 為 21.4%（NI 1.31 USD B），但其中 Gain On Sale Of Security 達 0.996 USD B。扣除此利得後 Normalized Income 為 0.59 USD B，對應淨利率約 9.7%。Q3 FY26 淨利率 10.3%（Q3 FY25 為 4.3%）。
- ROE：info 的 returnOnEquity 為 3.3%。2025 GAAP 普通股 ROE 約 5.7%；扣除利得後約 2.7%。
- ROIC（proxy）：Operating Income 0.658 × (1 − 有效稅率 2.4%) / Invested Capital 40.60 ≈ 1.6%。REIT 因折舊與併購費用高，GAAP ROIC 偏低屬正常，但仍低於多數資本成本估計。
- FFO（proxy，非官方）：Net Income 1.313 + D&A 1.895 − 證券處分利得 0.996 − 權益法損益 0.032 ≈ 2.18 USD B；扣除特別股股利 0.041 後約 2.14 USD B，除以年末股數 343.6M，每股約 6.23。此為粗估，未扣除非房地產 D&A 等項目，請以公司 Core FFO 公告為準（工具無法取得）。
- EPS 資料：earnings_dates 的 Reported EPS 為 Q4 FY25 0.40、Q1 FY26 0.46、Q2 FY26 0.62、Q3 FY26 0.61，與 DLR 慣用之 Core FFO 口徑不同，不宜直接套用 FFO 估值。

## Cashflow & balance sheet

**現金流（USD B）**
- 營運現金流（OCF）：2022 1.66 → 2023 1.63 → 2024 2.26 → 2025 2.41。TTM（info）2.70。
- Q3 FY26 OCF 0.38，較 Q3 FY25 之 0.65 下降 41%；Q1 FY26 為 0.53。Q3 FY26 營運資金變動為 −0.35，是主要拖累。
- FCF 口徑：yfinance FreeCashFlow（2025 為 2.41）等於 OCF，未扣除資本支出。若扣除 Purchase of Investment Properties（2025 為 3.18），2025 FCF 為 −0.77 USD B，代表成長性資本支出遠高於營運現金流。
- info 的 freeCashflow TTM 為 3.93 USD B，高於 TTM OCF 2.70，口徑不一致，不採用。
- FCF/NI：OCF/NI 2025 為 1.84x（分子分母均含利得，失真）；OCF/FFO proxy 為 1.11x。以 >0.9 健康標準衡量，OCF 品質尚可，但自由現金流仍為負。

**資產負債表（USD B）**
- 2026-09-30：Total Debt 20.69、Net Debt 18.69、Cash 0.80、Total Assets 56.52、Stockholders Equity 28.11、Total Equity（含少數股權）30.24。
- 對比 2025-12-31：Net Debt 14.95（9 個月增加 3.74）、Cash 3.45（大幅下降，已用於併購與資本支出）。
- 流動性：Current Assets 2.61 / Current Liabilities 6.14 = 流動比率 0.43x（YE25 為 1.10x）。Working Capital −3.52（YE25 為 +0.48）。Current Debt 由 0.90 升至 1.64。info 的 currentRatio 為 0.575，與計算值口徑略異，兩者均顯示流動性偏緊。
- 槓桿：Net Debt / EBITDA 在 YE25 以 normalized EBITDA 2.95 計為 5.1x；以 Q3 FY26 Net Debt 除以 info TTM EBITDA 3.37 計為 5.6x。info debtToEquity 為 69.1%；以 Q3 FY26 計 Total Debt / Stockholders Equity 為 73.6%；Total Debt / Total Assets 為 36.6%。
- 利息保障：2025 normalized EBITDA / 利息費用 = 6.7x；EBIT（含利得）/ 利息 = 4.1x。Interest Expense 2025 為 0.44 USD B。
- 資產結構：Investment Properties 由 YE25 的 26.43 升至 Q3 FY26 的 34.65（+31%）；Goodwill 與無形資產 11.92（占總資產 21%）；有形帳面價值 TBV 15.47（Q3 FY26）。
- 資料缺口：2026-06-30 資產負債表欄位不完整（Current Liabilities 等僅有部分），Q2 FY26 資產負債以 Q1 與 Q3 為準。

## Capital allocation & insider signal

**資本配置**
- 資本支出（Purchase of Investment Properties）：2022 2.64、2023 3.53、2024 2.83、2025 3.18 USD B。2026 已知 Q1 0.87、Q3 1.38，Q2 缺。
- 收購（Purchase of Business）：2025 0.84；2026 Q1–Q3 合計約 3.69（Q2 欄位為單獨一欄，需注意口徑）。
- 股利：Cash Dividends Paid 2022 1.45、2023 1.52、2024 1.63、2025 1.73 USD B，3 年 CAGR 約 6.0%。dividendRate 4.88（年化）、殖利率 2.85%、最近一期配息 1.22（2026-09-15 發放）。
- 股利覆蓋：以 OCF 計 2025 覆蓋倍數為 1.40x；以 FFO proxy 計 payout 約 78%；以 GAAP EPS 計 payout 為 206%（info payoutRatio 2.06，因 GAAP EPS 受利得與折舊影響）。
- 買回：2022–2025 無實際買回（Repurchase of Capital Stock 為 0 或空值）。
- 股權募資：Issuance of Capital Stock 2022 0.93、2023 2.21、2024 3.65、2025 1.11 USD B；2026 Q1 0.87、Q3 0.46，9M 合計約 1.33 USD B（Q2 缺）。
- 股數：普通股 2022 年底 291.1M → 2025 年底 343.6M → 2026-09-30 374.9M。2026 年至今 +9.1%，2022 以來 +18%。info sharesOutstanding 378.3M，impliedSharesOutstanding 385.0M。
- 結論：DLR 以股權與債務雙重募資支持成長與股利，每股盈餘與 FFO 成長會被稀釋，需追蹤每股指標而非總量。

**內部人與持股**
- 6 個月窗口（2026-06-04 至 2026-12-04）內唯一交易：PATTERSON MARK R（董事）2026-08-27 賣出 200 股，單價 193.96，金額約 0.000039 USD B（約 3.9 萬美元）。
- 同期股票獎勵：MANDEVILLE（2026-05-29）與 KORNEGAY（2026-03-13）為 6 個月窗口外或不屬於市場操作。
- 淨買賣：約 −0.00004 USD B；占市值 65.53 USD B 約 0.00006%，訊號可忽略。
- 歷史較大賣出：CEO POWER ANDREW P 於 2025-09-15 賣出 58,000 股，金額約 10.16 USD M（窗口外）。
- 內部人持股占比 0.03%。
- 機構持股：top5 合計 39.0%（BlackRock 11.42%、Vanguard PM 8.44%、Cohen & Steers 7.05%（QoQ −8.7%）、Vanguard Capital 6.25%、State Street 5.81%）；Norges Bank 5.10%（2026-06-30，QoQ −12.3%）。機構家數 1,827。
- 空頭：short interest 約 13.6 千股，占流通股比例趨近 0。
- 資料限制：yfinance insider 資料可能未完整涵蓋所有 Form 4，結論以方向性為準。

## Valuation

**估值倍數（股價 170.22）**
- 市值 65.53 USD B；企業價值 EV 87.70 USD B。
- P/E（trailing，GAAP EPS 2.37）：71.8x；Forward P/E（EPS 2.89）：58.8x。
- P/B：2.33x（bookValue 73.04）。
- P/S（trailing）：9.26x。
- EV/EBITDA（info，EBITDA 3.37 USD B）：26.0x。
- P/OCF（TTM OCF 2.70 USD B）：24.3x。
- P/FFO（proxy，每股約 6.23）：約 27.3x。
- P/FCF：info 之 TTM FCF 口徑不一致，不採用。
- 行業中位數（估計，非工具資料）：資料中心與專業型 REIT 之 P/FFO 約 20–25x、EV/EBITDA 約 18–22x、P/S 約 8–10x（REIT 不宜以 P/E 比較）。DLR 倍數落於或略高於估計區間上緣。
- 股價技術位置：現價低於 50 日均線 175.96 及 200 日均線 184.11；52 週區間 146.23–208.14，位於區間中下部，距 52 週高點 −18.2%，距低點 +16.4%。

**分析師共識（33 家）**
- 目標價：平均 223.70、中位 225.00、最高 250.00、最低 190.00。相對現價，平均目標上行 +31.4%，最低目標仍 +11.6%。
- recommendationMean 1.41（strong_buy）。

## Key catalysts
- 最近財報：2026-10-29 公布 Q3 FY26，EPS 0.61 vs 預估 0.57（+5.7%），營收 YoY +20.6%。前一季 2026-07-23 之 Q2 FY26 EPS 0.62 vs 預估 0.73（−15.0%）為近期唯一明顯不及預期。
- 下次財報：2027-02-11（Q4 FY26），EPS 預估 0.43（yfinance earnings_dates）。
- 股利除息：ex-dividend 2026-12-15，每股 1.22（corporate action 資料）；dividendDate 為 2027-01-15。
- 指引（guidance）：工具未提供管理層指引，n/a。
- 分部與產品組合變化：工具未提供，n/a。
- 其他觀察點：2026 年併購規模與資本支出進度（Q2 缺資料）、淨負債與股權募資的再融資節奏、AI 資料中心需求對租賃量的影響（僅為定性，工具未量化）。

## Metrics table
單位：金額為 USD B（Revenue、OCF、Net Debt、Market Cap 等）與 USD（每股），比率為 %/x。

| Metric | Latest（單位） | YoY / 變化 | 行業中位數（估計） | Verdict |
|---|---|---|---|---|
| Revenue（USD B，FY25） | 6.11 | +10.0%（3y CAGR +9.2%） | n/a | 成長穩健 |
| Revenue（USD B，Q3 FY26） | 1.90 | +20.6% | n/a | 強 |
| Gross margin（%，Q3 FY26） | 55.5 | +0.5 pt | 估計 55–65% | 中性 |
| Operating margin（%，Q3 FY26，as reported） | 15.4 | +6.6 pt | 估計 20–30% | 改善中 |
| Net margin（%，FY25 含利得） | 21.4 | 不具代表性 | n/a | 失真 |
| Net margin（%，FY25 扣除利得） | 約 9.7 | n/a | n/a | 偏低 |
| ROE（%，info） | 3.3 | n/a | 估計 5–8% | 偏弱 |
| ROIC（%，proxy） | 1.6 | n/a | 估計 4–6% | 偏弱 |
| OCF（USD B，FY25） | 2.41 | +6.6% | n/a | 正向 |
| OCF（USD B，Q3 FY26） | 0.38 | −41%（vs 0.65） | n/a | 警示 |
| FCF after 投資物業支出（USD B，FY25） | −0.77 | n/a | 估計接近 0 或正 | 警示 |
| OCF / NI（x，FY25） | 1.84（失真） | n/a | >0.9 | 需看 FFO 版 |
| OCF / FFO proxy（x，FY25） | 1.11 | n/a | >0.9 | 健康 |
| Net Debt（USD B，Q3 FY26） | 18.69 | 較 YE25 +25% | n/a | 警示 |
| Net Debt / EBITDA（x） | 5.1（YE25）、5.6（Q3 TTM） | 上升 | 估計 5–6x | 中性偏高 |
| Current ratio（x，Q3 FY26） | 0.43 | 較 YE25 1.10 下降 | 估計 1.0 以上 | 警示 |
| Debt / Equity（%，info） | 69.1 | n/a | 估計 80–120% | 中性 |
| Interest coverage（x，FY25，normalized） | 6.7 | n/a | 估計 3–4x | 健康 |
| Dividend yield（%） | 2.85 | n/a | 估計 3–4% | 偏低 |
| Payout（%，FFO proxy） | 約 78 | n/a | 估計 70–85% | 中性 |
| Payout（%，GAAP EPS，info） | 206 | n/a | n/a | 不具代表性 |
| Share count（M，Q3 FY26） | 374.9 | +9.1% YTD，+18% since 2022 | n/a | 稀釋警示 |
| Insider net（USD B，6mo） | −0.00004 | 占市值約 0.00006% | n/a | 中性 |
| P/E（x，trailing GAAP） | 71.8 | n/a | 不宜比較 | 偏貴 |
| Forward P/E（x） | 58.8 | n/a | 不宜比較 | 偏貴 |
| P/FFO（x，proxy） | 約 27.3 | n/a | 估計 20–25x | 略貴 |
| EV/EBITDA（x） | 26.0 | n/a | 估計 18–22x | 略貴 |
| P/B（x） | 2.33 | n/a | 估計 2–3x | 中性 |
| P/S（x） | 9.26 | n/a | 估計 8–10x | 中性偏貴 |
| 分析師平均目標價（USD） | 223.70（+31.4%） | n/a | n/a | 正向 |

## Red flags
- 淨負債快速攀升：2026 前三季 Net Debt 由 14.95 增至 18.69 USD B（+25%），Net Debt / EBITDA 約 5–6x。
- 流動性偏緊：流動比率 0.43x、營運資金 −3.52 USD B、短期負債 1.64 USD B。
- 股權持續稀釋：2026 年至今股數 +9.1%，2022 年以來 +18%，併購與資本支出高度依賴發股與舉債。
- 自由現金流為負：扣除投資物業支出後 FY25 FCF 為 −0.77 USD B；Q3 FY26 OCF 年減 41%。
- 獲利品質：FY25 GAAP 淨利含 0.996 USD B 證券處分利得，扣除後淨利率僅約 9.7%，ROE 約 2.7%，ROIC proxy 約 1.6%。
- GAAP 股利覆蓋不足：payout 206%，股利需仰賴 FFO 與資本市場。
- 估值偏貴：GAAP P/E 71.8x、Forward P/E 58.8x、粗估 P/FFO 約 27x，股價跌破 50 日與 200 日均線。
- 季度 EPS 不及預期：Q2 FY26 較預估少 15%。
- 資料缺口與口徑不一：2026-06-30 季度資料缺漏；yfinance FCF 與 OCF 口徑不一；institutionsPercentHeld 為 100.2%（資料異常）；無 Core FFO / AFFO、分部與指引數據，本報告 FFO 為粗估，需以公司公告校正。
- 資料時點：股價與 info 為 2026-12-04 快取，分析基準日為 2026-12-05，未包含 12-05 收盤價。

FUNDAMENTALS REPORT COMPLETE
