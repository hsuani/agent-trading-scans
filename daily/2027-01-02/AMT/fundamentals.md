# Fundamentals — AMT as of 2027-01-02

資料說明：價格與 info 為 2027-01-01 cache 快照（最新報價 USD 195.84）；季度財報最新至 2026-09-30（Q3 FY2026）；2027-02-23 財報日為 Yahoo 估計值，屬 DATE 之後的未來資訊。Yahoo 即時 cookie/crumb 取得失敗，部分欄位來自 cache。AMT 為 REIT（tower / data center），yfinance 未提供 FFO / AFFO、segment 營收、租約到期表，這些是評估 REIT 的關鍵指標，本報告列為 n/a。

## Executive summary
AMT 財務體質屬「現金流穩定但槓桿高」：TTM 營收 USD 11.01B、營業利潤率約 46%、TTM OCF-capex 約 USD 3.96B，股利覆蓋仍可接受但已接近 100% 盈餘配發；淨負債約為 EBITDA 的 6.1 倍，有形淨值為負。估值不便宜：trailing P/E 27.6x、EV/EBITDA 19.9x、P/B 25.9x，且營收成長僅 2.5%（Q3 FY2026 YoY），相對於 analyst 平均目標價 USD 217.83（+11.2%）之溢價主要建立在長期現金流與股息殖利率 3.66% 之上。內部人近 6 個月淨賣出金額極小（約 USD 0.82M），對市值影響可忽略。

## Revenue & profitability

**營收趨勢（Operating Revenue，USD B）**

| 年度 | 營收 (USD B) | YoY |
|---|---|---|
| 2022 | 9.65 | n/a |
| 2023 | 10.01 | +3.8% |
| 2024 | 10.13 | +1.2% |
| 2025 | 10.64 | +5.1% |

- 2022–2025 3 年 CAGR 約 3.3%（2021 資料缺，無法算 5 年）。
- TTM 營收 USD 11.01B（info totalRevenue 11,009.5M），YoY 成長 2.5%（info revenueGrowth 0.025，與 Q3 FY2026 營收 2,785.4M vs Q3 FY2025 2,717.4M 吻合）。
- 季度營收：Q3 FY2025 2,717.4M、Q4 FY2025 2,737.5M、Q1 FY2026 2,737.5M、Q2 FY2026 2,749.1M、Q3 FY2026 2,785.4M。成長動能為緩步爬升。
- 分部：info.longBusinessSummary 僅提及 U.S. tower 與 CoreSite 數據中心（data center），未提供 segment 營收占比，n/a。

**獲利能力（USD M）**

| 項目 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| Gross Profit | 7,076.2 | 7,450.7 | 7,552.8 | 7,896.5 |
| Operating Income | 2,922.7 | 3,536.8 | 4,603.0 | 4,929.2 |
| EBIT (yf) | 3,222.0 | 2,917.5 | 5,029.3 | 4,403.6 |
| Net Income to Common | 1,765.8 | 1,483.3 | 2,255.0 | 2,529.5 |

- 毛利率（2025）：7,896.5 / 10,644.6 = 74.2%（2022 為 73.4%）。
- 營業利潤率（2025）：4,929.2 / 10,644.6 = 46.3%；TTM operatingMargins 45.5%。
- 淨利率：2025 為 23.8%（2,529.5 / 10,644.6）；TTM 為 30.1%（3,313.5 / 11,009.5，info profitMargins 0.30097）。TTM 淨利高於 2025 主要因 non-operating 項目波動，Other Income Expense 2025 為 -659.6M，2024 為 +291.1M，淨利品質波動大。
- ROE 32.96%（info），但分母為 2025 年底股東權益僅 USD 3.65B，數字被小分母放大，不具可比性。
- ROA 4.9%（info）。
- ROIC（估算）：2025 EBIT 4,403.6M × (1 − 稅率 13.7%) ≈ 3,800M ÷ Invested Capital 40,872.8M ≈ 9.3%。
- EBITDA 利潤率（TTM）64.3%；normalized EBITDA 2025 為 USD 7.34B。

## Cashflow & balance sheet

**現金流（USD M）**

| 項目 | 2022 | 2023 | 2024 | 2025 | TTM（至 Q3 FY2026） |
|---|---|---|---|---|---|
| Operating Cash Flow | 3,696.2 | 4,722.4 | 5,290.5 | 5,464.0 | 5,707.7 |
| Capital Expenditure | -1,873.6 | -1,798.1 | -1,590.0 | -1,680.4 | -1,747.0 |
| FCF（OCF − Capex） | 1,822.6 | 2,924.3 | 3,700.5 | 3,783.6 | 3,960.7 |
| Net Income（to common） | 1,765.8 | 1,483.3 | 2,255.0 | 2,529.5 | 3,313.5 |

- TTM FCF margin（OCF − Capex）：3,960.7 / 11,009.5 = 36.0%。
- FCF / NI：2025 為 1.50x；TTM 為 1.20x（高於 0.9 健康門檻）。注意 info 的 freeCashflow 為 3,017.3M，其 FCF/NI 為 0.91x，與 OCF−Capex 口徑有 USD ~0.94B 差異，需以 yfinance 定義說明（見 Red flags）。
- Debt issuance 2025 為 9,077.9M，repayment 為 9,450.1M（淨還款約 372M）；2024 為淨償還 1,919.3M。

**資產負債表（USD B）**

| 項目 | 2024-12-31 | 2025-12-31 | TTM / 最新 (info) |
|---|---|---|---|
| Total Debt | 43.95 | 44.96 | 45.29 |
| Cash & Equivalents | 2.00 | 1.47 | 1.87 |
| Net Debt（由 Debt − Cash 推算） | 41.95 | 43.49 | 43.42 |
| Net Debt（yf 欄位 Net Debt） | 34.50 | 35.75 | n/a |
| Stockholders Equity | 3.38 | 3.65 | n/a |
| Tangible Book Value | -22.86 | -23.13 | n/a |
| Total Assets | 61.08 | 63.19 | n/a |
| Current Ratio | n/a | 0.40（2,741.8 / 6,913.8） | 0.353 |

- 淨負債 / TTM EBITDA：43.42 / 7.08 ≈ 6.1x（使用 info ebitda 7,076.6M）。
- 利息覆蓋：2025 EBIT 4,403.6M / Interest Expense 1,359.4M ≈ 3.2x。
- Debt / Equity：info 463.8%（小分母）。
- Working Capital 2025 為 -4.17B，流動負債大於流動資產屬 REIT 常見結構但仍需注意短期到期債務（Current Debt 2025 為 3.39B）。
- 現金部位薄（2025 為 1.47B，約佔總債務 3.3%），流動性依賴再融資市場。
- 債務到期結構、利率組合（固定 / 浮動）、租約負債明細：n/a。

## Capital allocation & insider signal

**資本配置（USD M）**

| 項目 | 2022 | 2023 | 2024 | 2025 | TTM |
|---|---|---|---|---|---|
| Capex | 1,873.6 | 1,798.1 | 1,590.0 | 1,680.4 | 1,747.0 |
| Dividends Paid | 2,630.4 | 2,949.3 | 3,074.9 | 3,157.2 | 3,271.8 |
| Share Repurchase | 18.8 | 0 | 0 | 364.6 | 503.0（2026 Q1–Q3：176.2 + 26.7 + 300.1） |

- 股利：每季 USD 1.79，年化 USD 7.16，殖利率 3.66%（info dividendYield）。股利 2022–2025 CAGR 約 6.3%（2,630.4 → 3,157.2）。
- 股利覆蓋：
  - 盈餘基礎：info payoutRatio 99.6%，即股利約等於淨利，覆蓋薄。
  - 現金流基礎（OCF−Capex）：TTM 3,960.7 / 股利 3,271.8 ≈ 1.21x。
  - info freeCashflow 基礎：3,017.3 / 3,271.8 ≈ 0.92x，覆蓋不足 1 倍。
  - AFFO 基礎覆蓋率：n/a（yfinance 未提供，REIT 應以 AFFO 評估，為主要缺口）。
- 回購：2026 年前三季合計 USD 503M，規模有限；2025 全年 364.6M；股本由 2024 年 467.4M 股降至 2025 年 466.3M 股（流通股數）。當前 sharesOutstanding 463.76M。
- 資本支出：2022–2025 資本支出由 1.87B 降至 1.59B 後回升至 1.68B，TTM 1.75B，佔營收約 16%。

**內部人交易（最近 6 個月：2026-07-02 至 2027-01-01）**

| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-07-29 | MEYER ROBERT JOSEPH JR | Officer | 賣出 | 5,000 | 0.894 |
| 2026-07-29 | DOWLING RUTH T | General Counsel | 賣出 | 1,791 | 0.310 |
| 2026-08-21 | KALATHUR RAJESH | Director | 買進 | 2,829 | 0.501（@177.00） |
| 2026-10-01 | BLANCHETT PAUL | Officer | 股票授予 | 16,299 | 0 |
| 2026-10-30 | FONT JUAN HERNANDEZ | Officer | 賣出 | 592 | 0.112 |

- 6 個月合計：賣出 USD 1.32M（3 筆）、買進 USD 0.50M（1 筆），淨賣出約 USD 0.82M。
- 占市值比例：淨賣出 0.82M / 市值 90,823.5M ≈ 0.001%，可忽略。內部人持股比例 0.1%（info heldPercentInsiders 0.001）。
- 更早的大額交易（2026-02 至 2026-03，CEO / CFO / COO 行使衍生性證券 strike 約 USD 94.71 後賣出，單筆 USD 6–8M）落在 6 個月視窗外，屬既有 option 行使後的變現，非近期趨勢訊號。
- 2026 年 10 月以後未見大額內部人買進；唯一買進來自董事。

## Valuation

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| 股價 | USD 195.84 | info currentPrice（cache 2027-01-01） |
| 市值 | USD 90.82B | info marketCap |
| 企業價值 EV | USD 140.49B | info enterpriseValue |
| Trailing P/E | 27.6x | 195.84 / EPS 7.10 |
| Forward P/E | 28.0x | 195.84 / forwardEps 6.997 |
| EV / EBITDA（TTM） | 19.9x | 140.49 / 7.08 |
| P / S（TTM） | 8.25x | 90.82 / 11.01 |
| P / B | 25.9x | 195.84 / BVPS 7.576 |
| P / FCF（OCF−Capex TTM） | 22.9x | 90.82 / 3.96 |
| P / FCF（info 口徑） | 30.1x | 90.82 / 3.02 |
| PEG（yf） | 5.29 | info pegRatio |
| 股息殖利率 | 3.66% | 7.16 / 195.84 |
| P / FFO、P / AFFO | n/a | yfinance 未提供 |

- 股價位置：52 週區間 USD 160.06–205.38，現價距 52 週高點 -4.6%；距 50 日均線 USD 189.49 +3.4%；距 200 日均線 USD 178.99 +9.4%；52 週漲幅 +12.0%（S&P 500 同期 +5.9%）。
- 分析師共識：24 位，recommendationMean 1.5（strong buy），目標價平均 USD 217.83、中位數 USD 219.5、最低 USD 188.0、最高 USD 260.0。
- 與產業中位數比較（估計，非工具輸出）：REIT 類股一般以 P/FFO 與 EV/EBITDA 為主要估值，估計 EV/EBITDA 中位數約 17–20x、股息殖利率約 3.0–4.0%、淨負債 / EBITDA 約 5–6x。以此估計，AMT 的 EV/EBITDA 處於中上段，槓桿略高於中位數，殖利率處於中段。P/E 在 REIT 不具可比性，僅供參考。
- Beta 0.835；空單佔流通股 1.76%（shortRatio 2.78 天）。

## Key catalysts
- 下次財報：2027-02-23（Yahoo 估計，isEarningsDateEstimate = true，屬 DATE 之後）；Q4 FY2026 EPS 估計 USD 1.64。
- 上次財報：2026-10-27，Q3 FY2026 EPS 實際 USD 1.64 vs 估計 1.63（+0.47%）。過去 9 季 EPS surprise 波動大（+20.65%、+17.04%、+19.05%、+10.06%、-53.01%、-33.66%、+32.02%、-42.59% 等），GAAP 與調整後口徑不一，需以財報揭露為準。
- 股利：最近一次 ex-dividend 2026-12-29（timestamp 換算），每季 USD 1.79；下一次發放日 2027-02-01（換算，DATE 之後）。
- 近期 guidance：n/a（yfinance 未提供）。
- 分部轉變：info 提及 CoreSite 數據中心（Juan Font 為 CoreSite 總裁）與 U.S. tower 業務，但未提供分部營收 / 成長率，n/a。
- 公司名稱：info nameChangeDate 為 2026-12-31，shortName 顯示 "American Tower Corporation (REI"，僅屬名稱顯示變更。

## Metrics table

表頭單位：USD B / USD M / 倍數（x）/ %

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD B, TTM) | 11.01 | +2.5% | n/a | 穩定，成長偏慢 |
| 營收 3Y CAGR（2022–2025） | 3.3% | — | n/a | 中低 |
| 毛利率（2025） | 74.2% | -0.4 pt（2024：74.6%；2022：73.4%） | n/a | 高 |
| 營業利潤率（TTM） | 45.5% | — | n/a | 高 |
| 淨利率（TTM） | 30.1% | — | n/a | 高，但非營業項目波動 |
| ROE（info） | 33.0% | — | n/a | 小分母扭曲，不採信 |
| ROIC（估算） | 9.3% | — | 估計 6–8% | 略高於估計中位數 |
| FCF（OCF−Capex, TTM, USD B） | 3.96 | +4.7%（TTM 對 2025 FY） | n/a | 強 |
| FCF 利潤率（TTM） | 36.0% | — | n/a | 強 |
| FCF / NI（TTM） | 1.20x | — | > 0.9 | 健康 |
| 淨負債 / EBITDA（TTM） | 6.1x | — | 估計 5–6x | 偏高 |
| 利息覆蓋（EBIT / 利息, 2025） | 3.2x | — | n/a | 偏低 |
| Current Ratio（TTM） | 0.35 | — | n/a | 偏低（REIT 常見） |
| 有形淨值（USD B） | -23.13 | — | n/a | 負值，警示 |
| 股息殖利率 | 3.66% | — | 估計 3.0–4.0% | 中段 |
| 股利 / NI（payout） | 99.6% | — | n/a | 偏高 |
| 股利 / FCF（TTM, OCF−Capex） | 0.83x | — | n/a | 可接受 |
| 股利 / FCF（info 口徑） | 1.08x | — | n/a | 覆蓋不足 |
| Trailing P/E | 27.6x | — | 估計 15–20x（P/FFO 口徑更合適） | 偏貴 |
| EV / EBITDA（TTM） | 19.9x | — | 估計 17–20x | 中上段 |
| P / FCF（TTM） | 22.9x | — | n/a | 偏貴 |
| P / B | 25.9x | — | n/a | 高（小分母） |
| 內部人 6 個月淨買賣（USD M） | -0.82 | — | n/a | 影響可忽略 |
| 分析師平均目標價 | USD 217.83（+11.2%） | — | n/a | 上行空間 |

註：估計中位數不來自工具輸出，僅供粗略參考。「Sector median (estimate)」欄位以外之數字均自 yfinance JSON 計算。

## Red flags
- 淨負債約 USD 43.4B，淨負債 / EBITDA 約 6.1x，利息覆蓋約 3.2x，槓桿為主要風險。
- 有形淨值為負（-USD 23.1B），股東權益僅 USD 3.65B，資產負債表依賴持續再融資。
- 股利 / 淨利 約 99.6%，盈餘覆蓋薄；以 yfinance info 的 freeCashflow（3.02B）計算，股利覆蓋僅 0.92x，低於 1.0x。
- Current ratio 0.35，短期負債壓力需以債務到期表確認（n/a）。
- 營收成長放緩：Q3 FY2026 YoY 僅 +2.5%，3Y CAGR 3.3%。
- 估值偏高：P/E 27.6x、P/B 25.9x、PEG 5.29、EV/EBITDA 19.9x，對利率敏感度高（Beta 0.835 為低波動但非利率免疫）。
- 淨利波動大：EPS surprise 歷史正負極端差異，non-operating 項目（Other Income Expense 2025 為 -659.6M）影響 GAAP 盈餘品質。
- REIT 核心指標缺失：FFO、AFFO、租約到期、租戶集中度、segment 營收皆為 n/a，本報告對 REIT 估值的判斷信心有限。

## 資料品質備註
- info freeCashflow（3,017.3M）與 OCF − Capex（TTM 3,960.7M）差異約 USD 0.94B，本報告兩者並列；以 OCF−Capex 為主要口徑並標示。
- yfinance 欄位 Net Debt（2025 為 35,745.5M）與 Total Debt − Cash（2025 為 43,489.1M）不一致，本報告以 Debt − Cash 推算之值為準。
- EV（140.49B）與市值（90.82B）差 49.67B，大於 Debt − Cash（約 43.4B），差額可能來自非控制權益或其他負債項目，未確認，標示為未解釋差異。
- quarterly_fin 之 Operating Revenue 在 2025-12-31 與 2026-03-31 皆為 2,737.5M，疑似重複列示；TTM 總和與 info totalRevenue 吻合，故採用。
- 2025 年 Q2（2025-06-30）季度財務欄位為 null，季度序列有缺口。
- 部分 Yahoo 端點於本次抓取失敗（cookie/crumb 取得失敗，cache 回傳），price / info 採 cache 資料，時點為 2027-01-01。

FUNDAMENTALS REPORT COMPLETE
