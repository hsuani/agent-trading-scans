# Fundamentals — ASML as of 2026-12-21

## Executive summary
ASML 財務體質屬於極強等級：2026 Q3 營收年增 55.2%、TTM 營業利益率 38.6%，淨現金約 107.7 億 EUR（Q3'26），負債比極低。估值方面，trailing P/E 35.4x 偏高，但 forward P/E 22.4x 顯示市場預期 EPS 大幅成長；以 TTM 計 EV/EBITDA 約 28.6x、P/FCF 約 22.6x（皆為本報告換算值）。股價 1434.43 USD 仍低於 200 日均線 1591.19 USD 約 9.9%，分析師平均目標價 1960.03 USD（上行約 36.6%）。資料面有數個明顯單位與幣別不一致（見各節說明），本報告以財報原始 EUR 數字為準並自行換算。

**資料說明**：Yahoo Finance 連線遭 proxy 阻擋，本次資料全部來自 repo cache（`"source": "cache"`，cached_at 2026-12-20T11:57 UTC，早於分析日 2026-12-21，未見 2026-12-21 之後的資料）。財報原始幣別為 **EUR**（financialCurrency），市值與股價為 **USD**（currency）。本報告以 EUR B 標示財報金額、USD B 標示市值與 EV。EUR/USD 換算匯率**未提供**，本報告以 TTM EPS 40.52 USD 除以 TTM 淨利每股推算隱含匯率約 1.16（非官方匯率，僅供換算估算）。

---

## Revenue & profitability

**營收趨勢（EUR B，annual，來源 financials “Operating Revenue”）**

| 年度 | 營收 (EUR B) | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| 2022 | 21.17 | n/a | 50.5% | 30.7% | 26.6% |
| 2023 | 27.56 | +30.2% | 51.3% | 32.8% | 28.4% |
| 2024 | 28.26 | +2.6% | 51.3% | 31.9% | 26.8% |
| 2025 | 32.67 | +15.6% | 52.8% | 34.6% | 29.4% |
| TTM (至 2026-Q3) | 39.47 | n/a | 54.3% | 38.6% | 34.1% |

- 2022–2025 三年 CAGR 約 **15.6%**（由 21.17 → 32.67 EUR B 推算）。2021 年財報欄位為 null，無法計算四年 CAGR。
- 最新季 2026 Q3 營收 **11.66 EUR B**，對比 2025 Q3 的 7.52 EUR B，年增 **+55.2%**，與 info.revenueGrowth 0.552 一致。Q3 較 Q2（9.33 EUR B）環比增加約 25%。
- TTM 營收 39.47 EUR B = 2025 Q4 (9.72) + 2026 Q1 (8.77) + 2026 Q2 (9.33) + 2026 Q3 (11.66)，與 info.totalRevenue 39,473.5M 相符。
- **分部資訊**：yfinance 未提供分部營收拆分。longBusinessSummary 僅描述 lithography（EUV/DUV）、metrology、inspection 三大產品線，分部營收占比 **DATA_UNAVAILABLE**。

**獲利能力**
- 毛利率由 2022 的 50.5% 持續升至 TTM 54.3%；2026 Q3 單季毛利率 57.4%（2025 Q3 為 51.6%）。
- 營業利益率 2026 Q3 為 44.4%（2025 Q3 為 32.8%），TTM 38.6%。
- 淨利率 2026 Q3 為 42.5%，**但 Q3 淨利含非營業收益**：Pretax 5.75 EUR B 高於營業利益 5.17 EUR B，差額約 0.58 EUR B，性質未在資料中說明，應視為非經常性或需確認之項目。
- ROE：info.returnOnEquity 65.6%（TTM）；以 2025 年淨利 9.61 EUR B ÷ 平均股東權益 19.04 EUR B 手算約 50.5%。
- ROIC（本報告估算，非 yfinance 原始欄位）：2025 年 NOPAT ≈ 營業利益 11.30 × (1 − 有效稅率 15.8%) ≈ 9.52 EUR B；以 2025 年底 投入資本 (debt 4.39 + equity 19.61 − cash 13.32 ≈ 10.68 EUR B) 計算約 **89%**，以 2026 Q3 投入資本 (1.96 + 22.06 − 12.74 ≈ 11.29 EUR B) 計算約 **84%**。

**EPS 手算驗證**：2025 年淨利 9.61 EUR B ÷ 約 387M 股 ≈ 24.8 EUR/股，與 2025 四季報 EPS 合計 24.73 EUR（6.00 + 5.90 + 5.49 + 7.34）相符。

**資料不一致警示**：2026 Q3 淨利 4.96 EUR B ÷ 約 386M 股 ≈ 12.8 EUR/股，但 earnings_dates 記載 Q3 Reported EPS 為 11.82。兩者相差約 1 EUR/股，無法確認原因，建議以官方季報核對。

---

## Cashflow & balance sheet

**現金流（EUR B）**

| 年度 | OCF | Capex | FCF (yf) | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| 2022 | n/a | 1.32 | 7.17 | 33.9% | 1.27x |
| 2023 | n/a | 2.20 | 3.25 | 11.8% | 0.41x |
| 2024 | n/a | 2.08 | 9.08 | 32.1% | 1.20x |
| 2025 | n/a | 1.63 | 11.03 | 33.8% | 1.15x |
| TTM (2026 Q4'25–Q3) | 22.73 | 1.73 | 21.00（OCF − Capex 手算） | 53.2% | 1.56x |

- 2025 年 FCF / NI = 1.15x，高於 0.9 健康門檻；2023 年僅 0.41x，為年度波動特例（Capex 與營運資金波動），屬年度間不穩定。
- **季度波動極大**：2026 Q1 OCF −2.19 EUR B（FCF −2.61），Q2 FCF 1.32，Q3 OCF 11.80 EUR B（FCF 11.35）。TTM FCF 約 21.0 EUR B 高度依賴 Q3 單季，屬現金流品質上的警訊（推測為客戶預付款或營運資金變化，資料未揭露細項）。
- **yfinance info.freeCashflow 為 10.37B，與季度加總之 21.0 EUR B 不一致**，本報告採用季度加總值並標示差異；info.operatingCashflow 22.73B 與季度 OCF 加總完全一致。

**資產負債表**

| 項目 | 2025-12-31 | 2026-09-30 (Q3) |
|---|---|---|
| Cash + 短期投資 (EUR B) | 13.32 | 12.74 |
| Total Debt (EUR B) | 4.39 | 1.96 |
| 淨現金 (EUR B) | +8.93 | +10.77 |
| Stockholders Equity (EUR B) | 19.61 | 22.06 |
| Current Ratio | 1.26x | 1.49x |
| Quick Ratio (info) | n/a | 0.93x |
| Debt / Equity | 22.4% | 8.9% |
| Current Liabilities (EUR B) | 24.26 | 24.90 |

- 公司處於**淨現金**狀態，淨現金約 10.8 EUR B（Q3'26）。
- Total Debt 由 2025 年底 4.39 EUR B 降至 2026 Q3 的 1.96 EUR B，本季有償債或再融資動作，細節 DATA_UNAVAILABLE。
- 流動負債自 2025 Q3 的 19.22 EUR B 增至 2026 Q3 的 24.90 EUR B（+29.5%），流動比率改善主要來自流動資產增至 37.03 EUR B（Q3'26，2025 Q3 為 25.15）。流動負債快速增長，推測含大量客戶預收款（contract liabilities），資料未拆分，列為待確認項目。
- 現金 + 短期投資在 Q2'26 降至 7.58 EUR B（Q3'25 為 5.13），Q3 大幅回升至 12.74，與 Q3 OCF 相符。

---

## Capital allocation & insider signal

**資本配置（EUR B）**

| 項目 | 2022 | 2023 | 2024 | 2025 | TTM / 2026 YTD |
|---|---|---|---|---|---|
| Capex | 1.32 | 2.20 | 2.08 | 1.63 | TTM 1.73 |
| 買回股票 | 4.64 | 1.00 | 0.50 | 5.95 | 9M'26 6.15（TTM 7.85） |
| 現金股利 | 2.56 | 2.35 | 2.45 | 2.55 | TTM 3.00 |

- **Capex**：2023 年高峰 2.20 後降至 2025 年 1.63（−26%）；capex/營收 2025 年約 5.0%，TTM 約 4.4%，資本支出壓力低。
- **買回**：2025 年買回 5.95 EUR B，為 2022 年以來高點；2026 年前三季已買回 6.15 EUR B，Q3 單季 4.07 EUR B，顯示管理層積極回饋股東。
- **股利覆蓋**：2025 年 NI / 股利 = 3.77x；FCF / 股利 = 4.3x（2025）；TTM FCF / 股利 = 7.0x。股利殖利率 0.67%，payout ratio 22.3%（info），覆蓋充足。
- **股東總回報 vs FCF**：2025 年 買回 + 股利 = 8.50 EUR B，約為 FCF 的 77%；2026 前 9 個月 買回 + 股利 = 8.52 EUR B，約為同期 FCF 10.06 EUR B 的 85%。Q1'26 FCF 為負時仍維持買回與股利，屬於以資產負債表現金支撐回購，需注意可持續性。
- 股本由 2022 年約 394.6M 股降至 2026 Q3 約 385.4M 股（約 −2.3%）。
- 除息日（ex-dividend）為 2026-10-27，已過去（分析日 2026-12-21 之前）。

**內部人交易（insider）**
- yfinance insider 欄位回傳為空陣列（最近 6 個月無交易紀錄），**判定為 DATA_UNAVAILABLE**，不等同於「無內部人交易」。ASML 為荷蘭上市公司，內部人申報依 Dutch MAR 於 AFM 登記，yfinance 覆蓋可能不完整。
- major_holders：insidersPercentHeld = 0.009%，內部人持股比例極低，內部人交易對市場訊號的代表性有限。
- 無法計算淨買賣金額與市值占比。

**機構持股（inst_holders，報告日 2026-09-30）**
- 機構持股占比 20.0%（institutionsCount 3,003）。
- 前十大持股中，FMR LLC 持 1.54%（+9.2% QoQ）、Fisher Asset Management 持 1.25%（+2.1%）為增持；Capital World Investors（−8.1%）、Invesco（−11.1%）、JPMorgan（−12.2%）為減持。
- 整體機構動向為**增減混合，無明確一致性方向**。

---

## Valuation

估值計算使用 USD 市值 552.85B（1434.43 × 385.4M 股），換算匯率以隱含 1.16 估算。

| 指標 | 數值 | 計算說明 | 同業中位數（估計） |
|---|---|---|---|
| Trailing P/E | 35.4x | info.trailingPE（股價 1434.43 ÷ TTM EPS 40.52 USD） | ~30x（估計） |
| Forward P/E | 22.4x | info.forwardPE（forward EPS 64.01 USD） | ~25x（估計） |
| EV/EBITDA (TTM) | ~28.6x | EV ≈ 540.3B USD；TTM EBITDA 16.24 EUR B ≈ 18.9B USD | ~25x（估計） |
| P/FCF (TTM) | ~22.6x | 市值 552.85B ÷ TTM FCF 21.0 EUR B（≈ 24.5B USD） | ~30x（估計） |
| P/S (TTM) | ~12.0x | 552.85B ÷ TTM 營收 45.98B USD；info 所列 14.0x 未做幣別換算 | ~8–9x（估計） |
| P/B | ~25x | 市值 ÷ 股東權益 22.06 EUR B（≈ 25.6B USD） | n/a |

- **info 欄位異常**：enterpriseValue（30.5 兆）、enterpriseToEbitda（1886x）、priceToBook（1231.7x）、enterpriseToRevenue（773x）數值明顯為單位錯誤，**不採用**，改以上表手算值。
- 分析師一致預期：recommendationMean 1.37（strong buy 區間）；rec_summary 近期 41 位（strongBuy 7 / buy 31 / hold 2 / sell 1）。info.numberOfAnalystOpinions 為 16，兩者計數口徑不一，需注意。
- 目標價：平均 1960.03 USD（上行 +36.6%）、最高 2804.40 USD（+95.5%）、最低 825.39 USD（−42.5%）。最低目標價遠低於現價，屬離群值，應留意。
- 股價技術位置（僅作基本面背景）：現價 1434.43 USD，低於 50 日均線 1467.26 USD 約 2.2%，低於 200 日均線 1591.19 USD 約 9.9%，距 52 週高點 1999.96 USD 約 −28.3%，距 52 週低點 1050.00 USD 約 +36.6%。
- 估值判讀：以 forward P/E 22.4x 與 EPS 高速成長為基礎，估值具吸引力；以 trailing P/E 35.4x 與 Q3 非經常性收益影響看，估值在盈餘高點仍偏高。

---

## Key catalysts

- **下次財報**：2027-01-27（yfinance 排程日期，尚未發生）；EPS 預估 15.39 EUR。此日期在分析日之後，為即將到來的關鍵事件。
- **上次財報**：2026-10-14，2026 Q3 EPS 實際 11.82 vs 預估 10.76，超出 +9.86%。
- **EPS 超預期歷史**：近 24 季（2021 Q1 至 2026 Q3）中 22 季超預期，僅 2021 Q3（−0.05%）與 2026 Q1（−2.72%）低於預估。平均超預期幅度明顯為正。
- **財測 / 指引（guidance）**：資料未提供公司指引數字，**DATA_UNAVAILABLE**。
- **分部轉移**：DATA_UNAVAILABLE（見營收章節）。
- **產業與資金面**：2026 Q3 營收與利潤大幅擴張，EPS 預期自 2026 Q4 估計 15.39 EUR 起大幅上升；forward EPS 64.01 USD 隱含 NTM 獲利大幅成長，是市場重要預期來源。
- **資本配置事件**：2026 年持續高額買回，後續買回節奏與 Q4 FCF 是否延續高位，為觀察重點。

---

## Metrics table

金額單位：財報 EUR B（annual / quarterly 原始幣別）；市值與 EV 為 USD B。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (EUR B, FY2025) | 32.67 | +15.6% | n/a | 穩健成長 |
| 營收 (EUR B, 2026 Q3) | 11.66 | +55.2% | n/a | 高速成長 |
| 毛利率 (TTM) | 54.3% | 2025 年 52.8%，上升 | ~45%（估計） | 優於同業 |
| 營業利益率 (TTM) | 38.6% | 2025 年 34.6%，上升 | ~20%（估計） | 優於同業 |
| 淨利率 (TTM) | 34.1% | 2025 年 29.4%，上升 | ~15–18%（估計） | 優於同業 |
| ROE | 65.6%（info）/ 2025 手算 50.5% | n/a | ~15–20%（估計） | 極高 |
| ROIC（估算） | ~84%（2026 Q3 IC） | n/a | ~15%（估計） | 極高 |
| FCF margin (2025) | 33.8% | 2024 年 32.1% | ~15%（估計） | 優 |
| FCF / NI (2025) | 1.15x | 2024 年 1.20x | ~0.9x（健康門檻） | 健康，但年度與季度波動大 |
| 淨現金 (EUR B, 2026 Q3) | +10.77 | 2025 年底 +8.93 | n/a | 強 |
| Debt / Equity (2026 Q3) | 8.9% | 2025 年底 22.4% | ~40%（估計） | 極低 |
| Current Ratio (2026 Q3) | 1.49x | 2025 年底 1.26x | ~1.8x（估計） | 尚可 |
| Quick Ratio (2026 Q3) | 0.93x | n/a | ~1.2x（估計） | 偏弱，流動負債高 |
| Trailing P/E | 35.4x | n/a | ~30x（估計） | 偏貴 |
| Forward P/E | 22.4x | n/a | ~25x（估計） | 合理 |
| EV/EBITDA (TTM, 手算) | ~28.6x | n/a | ~25x（估計） | 略貴 |
| P/FCF (TTM, 手算) | ~22.6x | n/a | ~30x（估計） | 合理 |
| P/S (TTM, 手算) | ~12.0x | n/a | ~8–9x（估計） | 偏貴 |
| 股利殖利率 | 0.67% | n/a | ~1%（估計） | 低，覆蓋充足 |
| 買回 (2026 9M, EUR B) | 6.15 | 2025 全年 5.95 | n/a | 積極 |
| 內部人淨買賣 (6 月) | DATA_UNAVAILABLE | n/a | n/a | 無法判定 |
| 分析師平均目標價 | 1960.03 USD | 現價 +36.6% | n/a | 正面 |
| 分析師 Recommendation Mean | 1.37 | n/a | ~2.0（估計） | strong buy |

---

## Red flags

- **現金流季度波動**：2026 Q1 FCF 為 −2.61 EUR B，Q3 單季 +11.35 EUR B，TTM FCF 高度集中於 Q3，品質不穩定，需確認是否為一次性預付款。
- **流動負債快速增長**：2026 Q3 流動負債 24.90 EUR B，較 2025 Q3 增 29.5%，流動比率 1.49x 雖改善，但 quick ratio 僅 0.93x，短期償債彈性需留意。
- **Q3 淨利含非營業收益**：Pretax 高於營業利益約 0.58 EUR B，Q3 淨利率 42.5% 可能被一次性項目推高。
- **EPS 資料不一致**：Q3 NI 推算 EPS 約 12.8 EUR 與 earnings_dates 記載 11.82 不符。
- **yfinance FCF 不一致**：info.freeCashflow 10.37B vs 季度加總 21.0 EUR B。
- **info 估值欄位單位錯誤**：EV、EV/EBITDA、P/B、EV/Revenue 數值不合理，已棄用；info.priceToSalesTrailing12Months 未做幣別換算。
- **分析師目標價離群**：最低目標 825.39 USD 為現價 −42.5%，離散度大；分析師數量 info（16）與 rec_summary（41）不一致。
- **內部人交易資料缺失**：6 個月 insider 空陣列，無法判斷內部人動向。
- **股價仍遠低於高點**：現價距 52 週高點 −28.3%，低於 200 日均線 −9.9%，市場對估值或週期仍有保留（僅作背景，非交易建議）。
- **資料來源限制**：本次為 cache 資料，Yahoo 即時連線不可用，匯率與分部資料缺失，本報告數字需以官方財報複核。

FUNDAMENTALS REPORT COMPLETE
