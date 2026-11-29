# Fundamentals — 6515.TW (穎崴科技 WinWay Technology) as of 2026-11-29

資料說明：本報告所有數字來自 `pipeline/tools/yf.py` 輸出（來源為 repo cache，`prices/yf/6515.TW.json`，cached_at 2026-11-29T02:41 UTC）。最新股價為 2026-11-27 13:30 CST 收盤（regularMarketTime），早於 as-of 日期，無 post-date 資料。幣別為 TWD，金額統一以「億 TWD」表示（1 億 = 100,000,000）。本 session 未提供 WebSearch 工具，故無法補充近期新聞、法說會指引或股價大跌原因，相關欄位標為 DATA_UNAVAILABLE。內部人交易工具回傳空陣列，同樣標為 DATA_UNAVAILABLE。

## Executive summary

穎崴 2025 年營收 78.57 億 TWD（YoY +35.5%）、淨利 16.73 億 TWD（淨利率 21.3%），2026 年前三季營收已達 110.60 億 TWD，Q3'26 營收 YoY +152.6%，財務體質偏強：截至 Q3'26 帳上現金與短期投資 59.30 億 TWD、總負債 15.59 億 TWD，淨現金約 43.7 億 TWD，流動比率 2.61。然而 2026 年現金流品質明顯轉弱，TTM FCF/NI 僅 0.28（9M'26 為 0.51），主因應收帳款從 YE25 的 21.45 億 TWD 增至 Q3'26 的 40.65 億 TWD，加上 9M'26 資本支出 11.47 億 TWD 約為 FY25 全年（2.80 億 TWD）的四倍。估值方面，trailing P/E 41.4x、EV/EBITDA 32.3x 偏高，forward P/E 18.6x 則建立在 provider 未標明期間定義的 forwardEps 176.99 之上；股價自 52 週高點 11,490 TWD 回落 71.4% 至 3,290 TWD，已低於 50 日與 200 日均線，且低於分析師最低目標價 3,645 TWD，市場定價的疑慮來源在本次資料中無法確認。

## Revenue & profitability

**營收趨勢（annual，單位：億 TWD）**
- 2022：51.22（financials: Total Revenue 5,122,173,000）
- 2023：36.82（3,682,049,000，YoY -28.1%）
- 2024：57.98（5,798,096,000，YoY +57.5%）
- 2025：78.57（7,857,179,000，YoY +35.5%）
- 3 年 CAGR（2022→2025）：約 +15.3%；2023 為谷底，2024–2025 為復甦後加速。

**季度營收（quarterly，單位：億 TWD）**
- Q3'25：18.04；Q4'25：22.34；Q1'26：29.80；Q2'26：35.23；Q3'26：45.56
- Q3'26 YoY +152.6%（45.56 vs 18.04）；連續四季 QoQ 成長。
- 2026 前三季合計營收 110.60 億 TWD；TTM 營收 132.94 億 TWD（與 info.totalRevenue 13,293,690,880 一致）。
- Segment mix：provider 未提供分部營收數字。longBusinessSummary 列出產品線包括 test socket、probe card（vertical/WLCSP）、i-Bump interposer、thermal control（ATC、E-Flux 4.0、HEATCon Titan、chiller）等，但無分部金額，故無法量化 mix 變化，標為 DATA_UNAVAILABLE。

**獲利能力**
- 毛利率（annual）：2022 45.3%、2023 37.1%、2024 43.7%、2025 45.3%（gross profit 35.56 億 / revenue 78.57 億）。
- 毛利率（quarterly）：Q3'25 42.1%、Q4'25 41.7%、Q1'26 43.0%、Q2'26 38.3%、Q3'26 40.6%。2026 Q2 毛利率下滑，Q3 略為回升，但仍低於 2025 全年水準。
- TTM 毛利率 40.7%（info.grossMargins 0.40705 與 TTM gross profit 54.11 億 TWD 一致）。
- 營業利益率（annual）：2022 26.5%、2023 15.3%、2024 23.3%、2025 26.3%（operating income 20.64 億 / revenue 78.57 億）。
- 營業利益率（quarterly）：Q3'26 27.2%（12.39 億 / 45.56 億），Q2'26 23.4%，Q1'26 26.0%。
- 淨利率（annual）：2022 21.5%、2023 12.6%、2024 20.5%、2025 21.3%。
- 淨利率（TTM）21.7%（info.profitMargins 0.21724）；Q3'26 單季淨利率 22.7%（10.34 億 / 45.56 億）。
- 稅率：2025 tax rate for calcs 18.8%，Q3'26 為 19.4%。
- ROE：info.returnOnEquity 36.8%（provider 定義，未說明分母期間）；以 2025 年底權益計算的簡單 ROE 為 26.0%（16.73 / 64.45 億）。
- ROIC（估算）：2025 NOPAT（EBIT 20.65 億 × (1 - 18.8%)）≈ 16.76 億，除以 provider 的 Invested Capital 64.45 億，約 26.0%。

**EPS（quarterly diluted，TWD）**：Q3'25 10.43（earnings_dates reported）、Q4'25 13.53、Q1'26 19.29、Q2'26 18.50、Q3'26 28.24。trailingEps 79.47 與最近四季合計（79.56）接近。2025 全年 diluted EPS 46.54。

## Cashflow & balance sheet

**現金流（annual，單位：億 TWD）**

| 年度 | 營業現金流 OCF | 資本支出 (PPE + intangibles) | FCF | FCF/NI | FCF margin |
|---|---|---|---|---|---|
| 2022 | 10.63 | 7.80 | 2.83 | 0.26 | 5.5% |
| 2023 | 6.00 | 8.71 | -2.72 | n/m（負值） | -7.4% |
| 2024 | 10.49 | 3.02 | 7.47 | 0.63 | 12.9% |
| 2025 | 18.03 | 2.91 | 15.12 | 0.90 | 19.2% |

- 2025 FCF/NI 0.90，接近 0.9 健康門檻；2024 為 0.63，2022 為 0.26，過去四年僅 2025 達標。
- FCF 定義為 yfinance 的 OCF - PPE 採購 - intangibles 採購。

**2026 年季度現金流（單位：億 TWD）**
- Q1'26：OCF 1.20、capex 2.99、FCF -1.79
- Q2'26：OCF 9.04、capex 3.54、FCF 5.50
- Q3'26：OCF 13.49、capex 4.93、FCF 8.56
- 9M'26 合計：OCF 23.74、capex 11.47、FCF 12.27；9M 淨利 24.05，9M FCF/NI = 0.51。
- Q3'26 應收帳款變動 -9.69 億（營運資金吸收），Q1'26 為 -7.97 億，Q2'26 為 -1.24 億。
- TTM OCF 26.15 億、TTM FCF 8.14 億（info.freeCashflow 814,427,776），TTM FCF/NI = 0.28。

**資產負債表（單位：億 TWD）**

| 項目 | YE2025 | Q2'26 | Q3'26 |
|---|---|---|---|
| 總資產 | 90.44 | 156.43 | 158.23 |
| 總負債 | 25.99 | 70.23 | 60.41 |
| 股東權益 | 64.45 | 86.20 | 97.81 |
| 現金與短期投資 | 26.74 | 68.84 | 59.30 |
| 總債務（含租賃） | 0.83 | 15.72 | 15.59 |
| 應收帳款 | 21.45 | 30.91 | 40.65 |
| 存貨 | 8.42 | 12.02 | 12.63 |
| 應付帳款（payables 總額） | 22.09 | 49.46 | 38.15 |
| 流動資產 | 64.26 | 122.71 | 117.40 |
| 流動負債 | 25.24 | 54.52 | 45.00 |

- 淨現金：YE25 約 25.9 億 TWD（現金與短期投資 26.74 減總債務 0.83）；Q3'26 約 43.7 億 TWD（59.30 - 15.59）。
- 2026 Q1 總債務曾達 29.17 億 TWD（Q1'26 有 38.96 億 TWD 長期借款發行紀錄），Q2 起降至約 15.7 億，Q3 持平於 15.59 億。借款用途在工具資料中無法確認。
- 流動比率：YE25 2.55（64.26 / 25.24）；Q2'26 2.25；Q3'26 2.61（info.currentRatio 2.609）。
- 負債權益比：Q3'26 15.9%（info.debtToEquity 15.943，對應 total debt 15.59 億 / equity 97.81 億）；YE25 僅 1.3%。
- 應收帳款：Q3'26 應收 40.65 億 TWD，較 YE25 增 89.5%；以季營收推算 DSO 約 81 天，Q3'25 約 83 天（16.34 億 / 18.04 億 × 92 天），天數大致持平，應收增加主要反映營收大幅成長。
- 存貨：Q3'26 12.63 億 TWD，較 YE25 增 50%。
- 無形資產與商譽 YE25 為 0.51 億 TWD，規模很小。

## Capital allocation & insider signal

**資本支出**
- 年度 PPE 採購（億 TWD）：2022 7.69、2023 8.60、2024 2.99、2025 2.80。
- 2026 前三季 PPE 採購合計 11.46 億 TWD（Q1 2.99、Q2 3.54、Q3 4.92），為 FY25 的約 4.1 倍，顯示進入明顯擴產期。
- D&A 同步上升：Q3'26 0.88 億 TWD（Q3'25 0.64 億 TWD）。

**股利**
- 現金股利支出（億 TWD）：2022 3.76、2023 7.54、2024 3.78、2025 8.90。
- 2025 股利覆蓋：FCF 15.12 / 股利 8.90 = 1.70x；NI payout 約 53%（8.90 / 16.73）。
- info.dividendRate 49.44 TWD/股，dividendYield 1.5%（以 3,290 計）；info.payoutRatio 62.2%（以 trailingEps 79.47 計）。
- 依 dividendRate 與 Q3'26 股數 36.48M 股推算，年化股利現金需求約 18.0 億 TWD，高於 TTM FCF（8.14 億 TWD），以 TTM 計覆蓋不足，需留意。上述為由 provider 欄位推算，非公司公告金額。
- 最近除息日（exDividendDate）為 2026-07-17（已過）。

**股本與回購**
- 流通股數：YE24 35.82M、YE25 36.04M、Q3'26 36.48M；2026 年迄今增加約 1.2%。
- 2022–2025 cash flow 中無股票回購紀錄；2025 stock-based compensation 0.88 億 TWD（2024 為 0.93 億，2023 為 0.89 億）。

**內部人與股權結構**
- 內部人持股（heldPercentInsiders）29.37%；機構持股（heldPercentInstitutions）26.40%，institutions float 持股比 37.38%，機構數 118 家。
- Insider transactions（last 6 mo）：DATA_UNAVAILABLE。工具回傳空陣列，無法判斷淨買或淨賣，亦無法計算相對市值比重。台灣內部人申報資料不在 yfinance 範圍內，建議另查公開資訊觀測站。
- info.companyOfficers 列出 Founder/Chairman Jiahuang Wang 等，持股數欄位為 0，未提供個人持股明細。

## Valuation

**股價與市值（TWD）**
- 最新收盤價 3,290 TWD（2026-11-27）；day range 3,265–3,505；成交量 923,424 股，三個月均量 583,499 股。
- 市值 1,200.1 億 TWD；企業價值（EV）1,156.5 億 TWD（info.enterpriseValue 115,645,374,464）。
- 52 週區間 2,470–11,490 TWD，現價較 52 週高點 -71.4%，較 50 日均線（4,717.5）-30.3%，較 200 日均線（6,911.5）-52.4%。
- 52 週股價變動 +29.0%（info.52WeekChange），與 52 週低點仍相差很大；股價走勢與盈餘走勢明顯背離，需注意。

**估值倍數**

| 倍數 | 數值 | 計算/來源 |
|---|---|---|
| Trailing P/E | 41.4x | 3,290 / trailingEps 79.47 |
| Forward P/E | 18.6x | 3,290 / forwardEps 176.99（期間定義 provider 未標示） |
| P/S (TTM) | 9.0x | info.priceToSalesTrailing12Months |
| P/B | 12.3x | 3,290 / bookValue 268.13 |
| EV/EBITDA | 32.3x | info.enterpriseToEbitda；另以季度 EBITDA 合計 39.04 億 TWD 計算約 29.6x（與 info.ebitda 35.78 億 TWD 不一致，見 Red flags） |
| PEG | 0.79 | info.pegRatio |
| P/FCF (TTM) | 147x | 1,200.1 億 / TTM FCF 8.14 億 |

- 同業中位數（sector median）：DATA_UNAVAILABLE（本次工具未提供同業資料，不估算）。
- forwardEps 176.99 約為 trailingEps 的 2.2 倍；2026 前三季實際 diluted EPS 合計約 66.0（19.29 + 18.50 + 28.24），若 forwardEps 指 2026 全年，則 Q4'26 單季 EPS 需達約 111 TWD（177 - 66），明顯超出近季水準（Q3'26 為 28.24）；若指 FY2027 或 NTM，則期間定義需向 provider 確認。因此 forward P/E 應視為高度不確定。

**分析師共識（12 位）**
- 評級分布（rec_summary 0m）：strongBuy 4、buy 8、hold 0、sell 0；recommendationMean 1.33（strong_buy）。
- 目標價：平均 8,485.4 TWD、中位 8,175 TWD、最高 12,800 TWD、最低 3,645 TWD。最低目標價高於現價約 10.8%。

## Key catalysts

- **最近財報**：2026-11-09 公布 Q3'26，diluted EPS 28.24 vs 市場估計 27.09（surprise +4.26%），營收 45.56 億 TWD（YoY +152.6%）。
- **下次財報**：DATA_UNAVAILABLE（earnings_dates 未列出未來日期）。依歷年節奏推估，FY2026 年報（對應 2026-03-05、2025-02-27 的報告）可能於 2027 年 2–3 月公布，Q1'27 約為 2027 年 5 月（參考 2026-05-11）。以上為規律推估，非公司公告日期。
- **近四季 EPS surprise**：Q4'25 +9.31%（2026-03-05 公告）、Q1'26 +1.19%、Q2'26 -6.02%、Q3'26 +4.26%。2025 年 Q2 曾大幅未達標（-22.52%），EPS 波動仍大。
- **產能與擴產**：2026 前三季 PPE 採購 11.46 億 TWD，為擴產信號；產能利用與新產線投產時程 DATA_UNAVAILABLE。
- **近期指引（guidance）與新聞**：DATA_UNAVAILABLE（本 session 無 WebSearch）。
- **股價大跌原因**：DATA_UNAVAILABLE。52 週高點到現價跌 71.4% 與盈餘成長同時發生，原因需另行查證（例如產業或客戶集中度事件、股本/除權事件、市場情緒等），本報告不作推測。

## Metrics table

金額單位：億 TWD（除非另註）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（億 TWD，FY） | 78.57（FY25） | +35.5% | DATA_UNAVAILABLE | 成長強勁 |
| 營收（億 TWD，Q3'26） | 45.56 | +152.6% | DATA_UNAVAILABLE | 高速成長 |
| 3Y 營收 CAGR（2022–2025） | +15.3% | n/a | DATA_UNAVAILABLE | 中高 |
| 毛利率（TTM） | 40.7% | FY25 45.3% vs FY24 43.7% | DATA_UNAVAILABLE | 尚可，Q2'26 下滑 |
| 營業利益率（FY25） | 26.3% | FY24 23.3%（+3.0 pt） | DATA_UNAVAILABLE | 強 |
| 淨利率（TTM） | 21.7% | FY25 21.3% vs FY24 20.5% | DATA_UNAVAILABLE | 強 |
| ROE（provider） | 36.8% | 2025 年底簡單 ROE 26.0% | DATA_UNAVAILABLE | 強 |
| ROIC（估算，FY25） | 約 26.0% | n/a | DATA_UNAVAILABLE | 強 |
| FCF（億 TWD，FY25） | 15.12 | FY24 7.47（+102%） | DATA_UNAVAILABLE | 改善 |
| FCF/NI（FY25） | 0.90 | FY24 0.63 | DATA_UNAVAILABLE | 接近健康門檻 |
| FCF/NI（TTM） | 0.28 | n/a | DATA_UNAVAILABLE | 弱，需關注 |
| FCF margin（FY25） | 19.2% | FY24 12.9% | DATA_UNAVAILABLE | 良好 |
| 淨現金（億 TWD，Q3'26） | 43.7 | YE25 約 25.9 | DATA_UNAVAILABLE | 強 |
| Debt/Equity（Q3'26） | 15.9% | YE25 1.3% | DATA_UNAVAILABLE | 低，但 2026 年升高 |
| Current ratio（Q3'26） | 2.61 | YE25 2.55 | DATA_UNAVAILABLE | 強 |
| 應收帳款（億 TWD，Q3'26） | 40.65 | YE25 21.45（+89.5%） | DATA_UNAVAILABLE | 風險點 |
| 9M'26 資本支出（億 TWD） | 11.46 | FY25 全年 2.80 | DATA_UNAVAILABLE | 擴產中 |
| 股利覆蓋（FCF/股利，FY25） | 1.70x | FY24 1.98x（7.47/3.78） | DATA_UNAVAILABLE | 2025 尚可，TTM 不足 |
| 股利殖利率 | 1.5% | n/a | DATA_UNAVAILABLE | 偏低 |
| 流通股數變化 | +1.2%（YE25→Q3'26） | n/a | DATA_UNAVAILABLE | 輕度稀釋 |
| 內部人交易（6 mo） | DATA_UNAVAILABLE | n/a | n/a | 無法判定 |
| Trailing P/E | 41.4x | n/a | DATA_UNAVAILABLE | 偏高 |
| Forward P/E | 18.6x | n/a | DATA_UNAVAILABLE | 依賴未標明期間之 consensus，不確定 |
| EV/EBITDA | 32.3x（info）/ 約 29.6x（季度合計） | n/a | DATA_UNAVAILABLE | 偏高 |
| P/S (TTM) | 9.0x | n/a | DATA_UNAVAILABLE | 偏高 |
| P/B | 12.3x | n/a | DATA_UNAVAILABLE | 偏高 |
| PEG | 0.79 | n/a | DATA_UNAVAILABLE | 合理（若 forward 成立） |
| 股價 vs 52 週高點 | -71.4%（3,290 vs 11,490） | 52 週 +29.0% | n/a | 大幅回落，原因未明 |
| 股價 vs 200 日均線 | -52.4% | n/a | n/a | 弱勢 |
| 分析師平均目標價 | 8,485 TWD（隱含上漲約 158%） | n/a | DATA_UNAVAILABLE | 分歧大（最低 3,645） |
| Beta | 1.54 | n/a | DATA_UNAVAILABLE | 高波動 |

## Red flags

- 股價自 52 週高點 11,490 TWD 回落 71.4%，現價 3,290 TWD 低於分析師最低目標 3,645 TWD，且跌破 50 日（4,717.5）與 200 日（6,911.5）均線。原因在本次資料中無法確認，屬最大不確定性。
- TTM FCF/NI 僅 0.28，2026 年營運資金大量吸收現金：應收帳款 YE25 至 Q3'26 增 89.5%，存貨增 50%。獲利高但現金轉換率低，需追蹤應收品質與回收天數。
- 2026 年資本支出快速放大（9M 11.46 億 TWD，為 FY25 的約 4 倍），折舊同步上升，未來現金流與折舊攤提壓力需觀察。
- 2026 年借款曾升至 29.17 億 TWD（Q1'26 有 38.96 億 TWD 借款發行紀錄），用途未知；淨現金雖仍為正，但現金由 Q2 的 68.84 億降至 Q3 的 59.30 億。
- 季度毛利率波動：Q2'26 降至 38.3%，為近五季低點，2023 全年毛利率亦僅 37.1%，毛利率對產品組合與客戶訂單波動敏感。
- 估值倍數偏高：trailing P/E 41.4x、P/B 12.3x、P/FCF 約 147x；forward P/E 18.6x 依賴 provider 未標明期間的 forwardEps 176.99，該數字與 2026 前三季實際 EPS 合計（約 66.0）之間的關係需確認。
- 股利覆蓋：依 dividendRate 49.44 TWD 與股數推算，年化股利約 18.0 億 TWD，高於 TTM FCF 8.14 億 TWD。
- EBITDA 資料不一致：info.ebitda 為 35.78 億 TWD，季度 EBITDA 合計為 39.04 億 TWD，差距約 9%，EV/EBITDA 因定義不同會有 29.6x 與 32.3x 之別。
- 內部人交易資料缺失（DATA_UNAVAILABLE），無法確認內部人是否在股價大跌期間淨買或淨賣。
- Earnings 波動：近八季 EPS surprise 在 -22.5% 至 +9.3% 間擺動，2025 年 Q2 曾大幅未達標。
- 流通股數於 2026 年增加約 1.2%，屬輕度稀釋；SBC 每年約 0.9 億 TWD。

FUNDAMENTALS REPORT COMPLETE
