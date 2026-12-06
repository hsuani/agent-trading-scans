# Fundamentals — DLR as of 2026-12-06

> 資料時效：價格為最近一次正式收盤 169.42 美元（市場狀態 CLOSED，對應 2026-12-04 收盤，cache 時間 2026-12-06 02:49 UTC）。財務報表最新至 2026-09-30（Q3 FY2026）。Q2 FY2026（2026-06-30）GAAP 損益欄位大多缺漏。除下列已公告的未來事件外，未見超過 as-of 日期的資料：除息日 2026-12-15、下次財報預估 2027-02-11。
> 單位：本報告全部為美元，以 USD B（十億美元）與 USD M（百萬美元）標示，未使用其他幣別單位。

## Executive summary
DLR 2026 年 Q3 營收 1.90B USD、YoY +20.6%，營業利潤率升至 18.0%，營運面明顯改善。然而 FY2025 扣除投資型不動產資本支出後的自由現金流為 -0.77B USD，2026 年 Q3 淨負債升至 18.69B USD（較 2025 年底 +25%），現金降至 0.80B USD、流動比率僅 0.43x，財務槓桿與再融資壓力上升。Trailing P/E 71.5x、EV/EBITDA 25.8x 明顯偏高，分析師平均目標價 223.70 美元（+32%）為主要多方論點，但以本期財務數據看，財務體質承壓、估值吸引力有限。

## Revenue & profitability

### 年度趨勢（USD B）
| 指標 (USD B) | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營收 Total Revenue | 4.69 | 5.48 | 5.55 | 6.11 |
| 營收 YoY | n/a | +16.7% | +1.4% | +10.0% |
| 毛利 Gross Profit | 2.67 | 2.88 | 3.04 | 3.39 |
| 毛利率 | 57.0% | 52.6% | 54.7% | 55.4% |
| 營業利益 Operating Income | 0.66 | 0.73 | 0.76 | 0.92 |
| 營業利益率 | 14.1% | 13.3% | 13.6% | 15.1% |
| 淨利（普通股東）NI to Common | 0.34 | 0.91 | 0.56 | 1.27 |
| 淨利率 | 7.2% | 16.6% | 10.1% | 20.7% |
| 常態化淨利 Normalized Income | 0.33 | 0.30 | 0.32 | 0.59 |
| 常態化淨利率 | 7.0% | 5.5% | 5.8% | 9.7% |

- 營收 3 年 CAGR（FY2022→FY2025）約 9.2%。FY2021 資料為 null，無法計算 3–5 年以上 CAGR。
- FY2025 營收成長 +10.0%，但 FY2024 僅 +1.4%，成長並不穩定。
- FY2025 淨利率 20.7% 明顯受非營業利得支撐：Gain on investment securities 為 +1.00B，Operating Gains 為 +0.96B，同年 Special Income Charges 為 -0.26B。以常態化淨利計算，淨利率僅 9.7%。

### 季度趨勢（USD B）
| 指標 (USD B) | Q3 FY25 (2025-09) | Q4 FY25 (2025-12) | Q1 FY26 (2026-03) | Q2 FY26 (2026-06) | Q3 FY26 (2026-09) |
|---|---|---|---|---|---|
| 營收 | 1.58 | 1.63 | 1.64 | 約 1.91（推算） | 1.90 |
| 營業利益 | 0.225 | 0.227 | 0.283 | n/a | 0.343 |
| 營業利益率 | 14.3% | 13.9% | 17.3% | n/a | 18.0% |
| 淨利 | 0.068 | 0.099 | 0.179 | n/a | 0.195 |
| 淨利率 | 4.3% | 6.0% | 11.0% | n/a | 10.3% |
| 利息費用 | 0.114 | 0.117 | 0.116 | n/a | 0.093 |

- Q2 FY2026 營收為推算值：info 的 TTM 營收 7.08B 減去 Q4'25、Q1'26、Q3'26 三季之和（約 5.17B）得約 1.91B。Q2 的 Operating Income 與 Net Income 在 yfinance 季度損益表為 null。
- Q3 FY2026 YoY 營收 +20.6%（1.90B vs 1.58B），毛利率 55.5%（Q3'25 為 55.0%），營業利益率 +3.7pp。成長以營運面為主，非一次性利得。
- 利息費用自 Q3'25 的 0.114B 降至 Q3'26 的 0.093B，但淨負債同期上升，此降幅有待觀察是否持續。
- 盈餘品質：Q2 FY2026 的 Diluted EPS 為 1.21（季度財報），但 Net Income 欄位為 null，無法核對；earnings_dates 顯示 2026-07-23 報告 EPS 0.62 對 estimate 0.73（-15.0%）。兩個來源的 EPS 口徑不一致，見 Red flags。

### 獲利率與報酬
- ROE：FY2025 以 NI to Common 1.27B / 年底 Common Stock Equity 22.19B 推算為 5.7%；info 之 TTM returnOnEquity 為 3.3%。
- ROIC（估計）：FY2025 營業利益 0.92B × (1 - 2.4% 稅率) ≈ 0.90B，除以年底 Invested Capital 40.60B，約 2.2%。此值低於一般 REIT 的加權資金成本（估計 6–7%），即資本報酬偏低。

## Cashflow & balance sheet

### 現金流（USD B）
| 指標 (USD B) | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營業現金流 Operating CF | 1.66 | 1.63 | 2.26 | 2.41 |
| 營業現金流率 (OCF / 營收) | 35.4% | 29.9% | 40.7% | 39.5% |
| 投資型不動產購置（資本支出） | -2.64 | -3.53 | -2.83 | -3.18 |
| 資本支出 / 營收 | 56.3% | 64.4% | 51.0% | 52.0% |
| FCF 扣除資本支出 (OCF - 投資型不動產) | -0.98 | -1.89 | -0.57 | -0.77 |
| FCF 扣除資本支出之 FCF margin | -20.9% | -34.5% | -10.3% | -12.6% |
| 股利支付 | -1.45 | -1.52 | -1.63 | -1.73 |

- 資料來源 Free Cash Flow 欄位與 Operating Cash Flow 相同（FY2025 皆為 2.41B），即 yfinance 的 FCF 未扣除資本支出。上表的「扣除資本支出」為本報告自行計算。
- info 之 freeCashflow 為 TTM 3.93B，與 TTM OCF 2.70B 不一致，來源不明，本報告不採用。
- FCF / NI：FY2025 OCF / NI to Common = 2.41 / 1.27 = 1.90，表面上高於 0.9 門檻。但 NI 含約 1.0B 非現金投資收益，此比值並不具品質參考價值。扣除資本支出後 FCF / NI 為 -0.61，未達健康標準。
- 本業為 REIT，正式的 FFO / AFFO 資料不在 yfinance 範圍內。本報告以 OCF 與常態化淨利替代評估，無法直接比對 FFO 口徑的股利覆蓋率。

### 資產負債表
| 指標 (USD B，除非另註) | FY2025 年底 | Q3 FY25 (2025-09) | Q3 FY26 (2026-09) | Q3 FY26 vs Q3 FY25 |
|---|---|---|---|---|
| 總資產 Total Assets | 49.41 | 48.73 | 56.52 | +16.0% |
| 現金及約當現金 | 3.45 | 3.30 | 0.80 | -75.7% |
| 總負債 Total Debt（資料來源口徑） | 19.66 | 19.51 | 20.69 | +6.0% |
| 淨負債 Net Debt | 14.95 | 14.93 | 18.69 | +25.2% |
| 股東權益 Stockholders' Equity | 22.93 | 23.03 | 28.11 | +22.1% |
| 流動資產 Current Assets | 5.16 | 4.91 | 2.61 | n/a |
| 流動負債 Current Liabilities | 4.68 | 4.23 | 6.14 | n/a |
| 流動比率 Current Ratio | 1.10x | 1.16x | 0.43x | 明顯惡化 |
| 營運資金 Working Capital | +0.48 | +0.68 | -3.52 | 由正轉負 |
| 負債 / 股東權益 (Total Debt / SE) | 0.86x | 0.85x | 0.74x | 股權增加稀釋比值 |
| 流通股數 Shares Outstanding (M) | 343.6 | 343.0 | 374.9 | +9.3% |

- 淨負債 / EBITDA：FY2025 以常態化 EBITDA 2.95B 計算為 5.1x；以 info TTM EBITDA 3.37B 與 Q3 淨負債 18.69B 計算為 5.5x。
- 利息保障倍數：FY2025 營業利益 / 利息費用 = 0.92 / 0.44 = 2.1x；Q3 FY26 為 0.343 / 0.093 = 3.7x（Q3 FY25 為 2.0x）。
- 2026 年前三季淨負債增加約 3.7B USD，同期現金減少約 2.6B USD，且流動負債增至 6.14B USD，營運資金轉為 -3.52B USD。短期到期債務或再融資需求的細節在 yfinance 無法取得，需以公司 10-Q 確認。
- info 的 currentRatio 為 0.575，與依 Q3 資產負債表推算之 0.43x 不同，來源口徑不一，本報告以推算值為主並保留兩者。

## Capital allocation & insider signal

### 資本配置
- 股利：每股年化股利 4.88 美元（最近季股利 1.22 美元），殖利率 2.88%，5 年平均殖利率 3.27%。股利總額由 FY2022 的 1.45B 成長至 FY2025 的 1.73B，3 年 CAGR 約 6.0%。
- 股利覆蓋：FY2025 股利 / OCF = 1.73 / 2.41 = 72%（覆蓋尚可）。但股利 / 常態化淨利 = 1.73 / 0.59 = 291%，即股利超過常態化獲利。info 之 payoutRatio 為 206%。
- 買回：FY2022 至 FY2025 皆無買回紀錄（2021 年 Repurchase 為 -0.20B，2022 至 2023 為 0）。
- 股權籌資：FY2022 至 FY2025 股票發行淨額分別為 0.93B、2.21B、3.65B、1.11B。2026 年已知季度發行 Q1 為 0.87B、Q3 為 0.46B（Q2 資料缺漏）。
- 流通股數：FY2022 291.1M → FY2025 343.6M（年均約 +5.7%）；Q3 FY26 達 374.9M，2026 年前三季已增加約 9.1%（自 343.6M）。
- 資本支出：投資型不動產購置 FY2022–FY2025 合計約 12.2B，為同期 OCF 合計約 7.97B 的約 1.5 倍；FY2025 另有企業併購 (Purchase of Business) 0.84B。
- 結論：DLR 為淨股權發行者與借貸擴張型的資本配置模式，資本支出與股利主要靠外部融資支應。

### 內部人交易（最近 6 個月，約 2026-06-06 至 2026-12-06）
| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-27 | PATTERSON MARK R | Director | 賣出 @193.96 | 200 | 0.039 |

- 6 個月內唯一公開市場交易為董事 Patterson 賣出 200 股，金額約 0.04M USD，淨賣出。
- 2026-05-29 Mandeville 獲配 1,289 股（股票獎勵，非公開市場買賣），位於視窗外。2026-03-13 Kornegay 獲配 626 股（112K USD）亦位於視窗外。
- 規模：市值 65.2B USD，該筆賣出占市值約 0.00006%，訊號強度可忽略。
- 較早的重大交易：CEO Power 於 2025-09-15 賣出 58,000 股（約 10.16M USD）。此為約 15 個月前，不屬於近 6 個月視窗。
- 內部人持股比例 0.03%（yfinance heldPercentInsiders），內部人持股幾乎不具對齊參考價值。

### 機構持股
- 前五大機構合計約 38.97%：BlackRock 11.42%（2026-09-30）、Vanguard Portfolio Management 8.44%、Cohen & Steers 7.05%（季減 -8.7%）、Vanguard Capital Management 6.25%、State Street 5.81%。
- Norges Bank 5.10%（2026-06-30 資料，季減 -12.3%）。
- info 的 institutionsPercentHeld 為 100.2%（超過 100%，為資料口徑問題，不採用）。

## Valuation

以現價 169.42 美元計算（市值採 info marketCap 65.2B USD，該值內含隱含流通股數約 385.0M；Q3 FY26 資產負債表股數為 374.9M，市值區間約 63.5B–65.2B USD）。

| 估值指標 | 數值 | 計算或來源 |
|---|---|---|
| Trailing P/E | 71.5x | 股價 / trailingEps 2.37（info） |
| Forward P/E | 58.6x | 股價 / forwardEps 2.89（info） |
| 當年度 P/E（epsCurrentYear 3.29） | 51.5x | info priceEpsCurrentYear |
| EV / EBITDA | 25.8x | info enterpriseToEbitda，EV 87.0B / EBITDA 3.37B（TTM）|
| EV / Revenue (TTM) | 12.3x | info enterpriseToRevenue |
| P / S (TTM) | 9.2x | info priceToSalesTrailing12Months |
| P / B | 2.32x | 股價 / BVPS 73.04（info）|
| P / FCF（OCF 口徑） | 27.0x | 市值 65.2B / FY2025 OCF 2.41B |
| P / FCF（info freeCashflow 口徑） | 16.6x | 市值 65.2B / 3.93B，口徑不明，僅供參考 |
| P / FCF（扣除資本支出） | n/a | FCF 為負，倍數無意義 |
| PEG | n/a | info pegRatio 854.1，數值失真，不採用 |

- 驗算：trailing EPS 2.37 × Q3 股數 374.9M ≈ 888M，與 info netIncomeToCommon 885.8M 相符，TTM EPS 口徑內部一致。
- 股價位置：現價低於 50 日均線 175.73（-3.6%）與 200 日均線 184.07（-8.0%）。52 週區間 146.23–208.14，現價位於區間約 37% 位置。
- 分析師共識（33 位）：平均目標價 223.70、中位數 225.0、最低 190.0、最高 250.0；推薦平均 1.41（strong buy 區間）。以現價計，平均目標價 +32.0%、最低目標價 +12.1%。
- 相對同業：yfinance 不提供同業中位數。下表「Sector median (estimate)」為 REIT（data center / specialty）的粗估，未經工具驗證，僅供量級比較。
  - 一般 REIT 通常以 P/FFO 估值（估計約 18–22x），本報告無 FFO 資料，無法直接比較。
  - 資料中心 REIT 的 EV/EBITDA 估計區間約 20–25x，DLR 25.8x 處於偏高端。

## Key catalysts

- 除息：2026-12-15 除息，每股 1.22 美元（公司已公告，屬於 as-of 之後的已知未來事件）。
- 下次財報：預估 2027-02-11（Q4 FY2026），EPS 預估 0.43（earnings_dates，isEarningsDateEstimate = false）。
- 近期財報歷史（earnings_dates，EPS 口徑見 Red flags）：
  - 最近 8 季中 7 季 EPS 優於預估，最近一季 2026-10-29 報告 0.61 vs 預估 0.57（+5.7%）。
  - 2026-07-23 報告 0.62 vs 預估 0.73（-15.0%），為近期唯一明顯低於預估的季度。
- 營運動能：Q3 FY26 營收 YoY +20.6%、營業利益率改善，為近期最明確的正向訊號。
- 指引與分部：info 未提供 guidance 欄位，longBusinessSummary 僅描述全球 300+ 據點、55+ 都會區與 30+ 國家的 colocation / interconnection 業務，無分部營收資料，分部組合與指引數據均為 n/a。
- 資本市場事件：2026 年前三季股權發行約 1.33B（Q1 0.87B、Q3 0.46B）與債務淨增，後續若持續發行，將影響每股指標與淨負債走勢。
- 治理與股東事件：公司治理風險評分見 Red flags，若有股東議案或董事會變動需留意。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue (USD B，Q3 FY26) | 1.90 | +20.6% | 約 +5–8%（估計） | 強於同業（估計） |
| 營收 Revenue (USD B，FY2025) | 6.11 | +10.0% | 約 +5–8%（估計） | 中高成長 |
| 毛利率 Gross Margin (FY2025) | 55.4% | +0.7pp | 約 60%（估計） | 中性 |
| 營業利益率 Operating Margin (Q3 FY26) | 18.0% | +3.7pp | 約 25–35%（估計） | 改善中但偏低 |
| 淨利率 Net Margin，常態化 (FY2025) | 9.7% | +3.9pp | 約 10–15%（估計） | 偏低 |
| ROE (FY2025 推算) | 5.7% | n/a | 約 5–8%（估計） | 中性 |
| ROIC (FY2025 估計) | 2.2% | n/a | 約 5–7%（估計） | 偏弱，低於資金成本估計 |
| FCF 扣除資本支出 (USD B，FY2025) | -0.77 | -0.20（較 FY2024 -0.57 惡化 0.20） | 約 0 至小幅正值（估計） | 負向 |
| OCF 率 (FY2025) | 39.5% | -1.2pp | 約 30–40%（估計） | 中性 |
| 淨負債 Net Debt (USD B，Q3 FY26) | 18.69 | +25.2% | n/a | 惡化 |
| 淨負債 / EBITDA (TTM) | 5.5x | n/a | 約 5–6x（估計） | 中性偏高 |
| 利息保障 Interest Coverage (Q3 FY26) | 3.7x | +1.7x（Q3 FY25 為 2.0x） | 約 3–4x（估計） | 改善 |
| 流動比率 Current Ratio (Q3 FY26) | 0.43x | -0.73x（Q3 FY25 為 1.16x） | 約 1.0x（估計） | 轉弱 |
| 負債 / 股東權益 (Q3 FY26) | 0.74x | -0.11x | 約 1.0x（估計） | 尚可 |
| 現金 Cash (USD B，Q3 FY26) | 0.80 | -75.7% | n/a | 惡化 |
| 流通股數 (M，Q3 FY26) | 374.9 | +9.3% | n/a | 稀釋 |
| 股利殖利率 Dividend Yield | 2.88% | n/a | 約 3.5–4.0%（估計） | 中性 |
| 股利 / OCF (FY2025) | 72% | n/a | 約 60–80%（估計） | 可接受 |
| 股利 / 常態化淨利 (FY2025) | 291% | n/a | n/a | 不足 |
| Trailing P/E | 71.5x | n/a | 約 40–60x（估計，REIT 之 GAAP P/E 偏高） | 偏貴 |
| Forward P/E | 58.6x | n/a | 約 40–60x（估計） | 偏貴 |
| EV / EBITDA (TTM) | 25.8x | n/a | 約 20–25x（估計） | 偏高 |
| P / S (TTM) | 9.2x | n/a | 約 7–9x（估計） | 偏高 |
| P / B | 2.32x | n/a | 約 2.0x（估計） | 中性偏高 |
| P / FCF (OCF 口徑) | 27.0x | n/a | 約 18–22x（估計） | 偏貴 |
| 內部人 6 個月淨交易 (USD M) | -0.04（淨賣出） | n/a | 約 0（估計） | 訊號可忽略 |
| 分析師平均目標價 | 223.70（+32.0%） | n/a | n/a | 多方共識 |
| 股價 vs 200 日均線 | 169.42 vs 184.07（-8.0%） | n/a | n/a | 弱勢 |

## Red flags
- 自由現金流為負：FY2025 OCF 2.41B 不足以覆蓋投資型不動產購置 3.18B，缺口 0.77B 須靠舉債與股權發行支應；FY2024 缺口 0.57B，此缺口未收斂。
- 淨負債快速擴張：2026 年前三季淨負債由 14.95B 升至 18.69B（+25%），現金由 3.45B 降至 0.80B，流動比率 0.43x，營運資金 -3.52B。短期償債與再融資細節需以 10-Q 確認。
- 稀釋：流通股數 2026 年前三季增加約 9.1%（343.6M → 374.9M），股權發行為支應資本支出的主要來源之一。
- 獲利品質：FY2025 淨利 1.27B 含約 1.0B 非營業投資收益；常態化淨利僅 0.59B（淨利率 9.7%）。股利 1.73B 為常態化淨利的 2.9 倍。
- 估值偏高：trailing P/E 71.5x、EV/EBITDA 25.8x、P/S 9.2x，與 REIT 一般區間相比為明顯溢價，估值對成長預期高度敏感。
- 資本報酬偏低：ROIC 估計約 2.2%、ROE 約 3.3%–5.7%，低於估計資金成本。
- 盈餘來源不一致：yfinance 年度 Diluted EPS（FY2025 為 0.895）與淨利 / 股數不符（淨利 1.27B / 年均流通股數 343.6M ≈ 3.69）；年度 Diluted Average Shares 1.39B 亦與流通股數不符。Quarterly Diluted EPS 與 earnings_dates 報告 EPS（例如 Q3 FY26：季度財報 0.48 vs earnings_dates 0.61）口徑亦不同。本報告以淨利 / 股數與 info TTM 為準，EPS 絕對值僅供參考。
- Q2 FY2026 GAAP 損益缺漏：季度損益與現金流的 2026-06-30 欄位大多為 null，僅 Diluted EPS 1.21 與 Purchase of Business -2.16B 有值，無法完整驗證。
- 短期持股與做空資料不可靠：info sharesShort 13,584 股（前值 26,107 股）對 3.7 億股流通量明顯失真，shortPercentOfFloat 為 0.0，不採用。institutionsPercentHeld 100.2% 亦為口徑問題。
- 治理評分（Yahoo 來源，口徑未驗證）：shareHolderRightsRisk 9 / 10、compensationRisk 7 / 10、overallRisk 7 / 10。
- 價格動能偏弱：現價低於 50 日與 200 日均線，52 週區間位置約 37%。
- 資料完整度：fast_info 因代理伺服器 403 無法取得（price 與 previousClose 以 info 與 fast_info 的 last_price 一致驗證）；fast_info 之 50 / 200 日均線為 null，改用 info 數值。info 為 cache 資料（cached_at 2026-12-06 02:49 UTC）。sector median 為估計值，未由工具驗證。

FUNDAMENTALS REPORT COMPLETE
