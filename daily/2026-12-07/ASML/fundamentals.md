# Fundamentals — ASML as of 2026-12-07

資料說明：價格與市值為 USD（Nasdaq 掛牌，最近一個常規交易日 2026-12-04 收盤價 1323.35 USD；cache 寫入時間 2026-12-06 15:35 UTC）。財報科目為 EUR（yfinance `financialCurrency` = EUR），本報告以 EUR B 呈現，不混用億制；倍數估值處以隱含匯率換算（見估值段）。資料來源為 `pipeline/tools/yf` 的 cache 回退（`prices/yf/ASML.json`），未使用 2026-12-07 之後的資料。下次財報日 2027-01-27 為排程日期，屬於 as-of 之後的未來事件，不是已發生資料。

## Executive summary

ASML 財務體質極強：TTM 營收 39.47 EUR B、營業利益率 38.6%、淨利率 34.1%，淨現金約 10.77 EUR B（Q3'26 資產負債表），流動比率 1.49，負債權益比僅 8.9%。現金流品質良好（2025 年 FCF / NI = 1.15），但 2026 年 Q1 單季 FCF 為 -2.61 EUR B，Q3 單季 FCF 達 11.35 EUR B，現金流時序波動大。估值方面 trailing P/E 約 32.6x 偏高、forward P/E 約 20.7x，EV/EBITDA 估算約 26.5x；股價較 52 週高點 1999.96 USD 下跌 33.8%、低於 50 日與 200 日均線，分析師平均目標價 2071.9 USD（隱含上漲約 56.6%），但最低目標價 837.8 USD 低於現價，分歧明顯。

## 資料品質與欄位校正

- `pipeline/tools/yf ASML financials / balance_sheet / cashflow` 的輸出中混入一段與 ASML 無關的數值（營收約 510M 級別，且 JSON 結構損壞）。本報告改直接讀取 cache 檔案 `prices/yf/ASML.json` 的同名欄位，並以 TTM 營收 39,473.5M、TTM 淨利 13,474.3M、TTM 毛利 21,448.8M 與 `info` 的 totalRevenue / netIncomeToCommon / grossProfits 逐項核對，完全吻合，故採用 cache 數值。
- `info.enterpriseValue` = 28,154,527,744,000（約 28 兆），數量級錯誤，不採用；`enterpriseToEbitda` = 1739.97 由此衍生，亦不採用。
- `info.priceToSalesTrailing12Months` = 12.92 = USD 市值 510.04B ÷ EUR 營收 39.47B（未做匯率換算），本報告改以換算後 P/S 約 11.1x 呈現。
- `info.priceToBook` = 1136.3、`bookValue` = 1.16 明顯錯誤（單位異常），改由 Q3'26 股東權益 22.06 EUR B ÷ 385.4M 股計算 BVPS 約 57.25 EUR，P/B 約 19.9x。
- `info.debtToEquity` = 8.897 為百分比格式（即 8.9%），非 8.9 倍。
- `info.freeCashflow` = 10.37B 與由 quarterly_cf 加總得到的 TTM FCF 21.0B 不一致，本報告以 quarterly 加總與年度 Free Cash Flow 為主，info 值僅列為對照。
- `earnings_dates` 表中 2026-10-14 的 Reported EPS = 11.82，但 quarterly_fin 的 Q3'26 Diluted EPS = 12.93，兩者不一致，本報告兩者並列，未擇一定案。
- `info.numberOfAnalystOpinions` = 16，但 `rec_summary` 合計 7 + 31 + 2 + 1 = 41 家，口徑不同，評等分布以 rec_summary 為準，並註明差異。
- 匯率：`info.trailingEps` 40.64 USD ÷ TTM 稀釋 EPS 35.00 EUR（Q3'25 至 Q3'26 加總）得隱含 1 EUR ≈ 1.16 USD。此為推算值，非 FX 來源數據，僅用於估值倍數換算。

## Revenue & profitability

**年度營收與利潤（EUR B）**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 | R&D / 營收 |
|---|---|---|---|---|---|---|
| FY2022 | 21.17 | n/a | 50.5% | 30.7% | 26.6% | 15.4% |
| FY2023 | 27.56 | +30.2% | 51.3% | 32.8% | 28.4% | 14.4% |
| FY2024 | 28.26 | +2.6% | 51.3% | 31.9% | 26.8% | 15.2% |
| FY2025 | 32.67 | +15.6% | 52.8% | 34.6% | 29.4% | 14.4% |

- 營收 3 年 CAGR（FY2022 → FY2025）約 15.6%。資料中 2021 年營收為 null，無法計算 4 至 5 年 CAGR。
- 2024 年成長幾乎停滯（+2.6%），2025 年恢復至 +15.6%。

**季度趨勢（EUR B）**

| 季度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利 | 稀釋 EPS (EUR) |
|---|---|---|---|---|---|---|
| Q3'25 | 7.52 | n/a | 51.6% | 32.8% | 2.12 | 5.48 |
| Q4'25 | 9.72 | n/a | 52.2% | 35.3% | 2.84 | 7.34 |
| Q1'26 | 8.77 | n/a | 53.0% | 36.0% | 2.76 | 7.15 |
| Q2'26 | 9.33 | n/a | 54.0% | 37.1% | 2.92 | 7.58 |
| Q3'26 | 11.66 | +55.2% | 57.4% | 44.4% | 4.96 | 12.93（見資料品質段） |

- Q3'26 營收較 Q3'25 成長 55.2%，淨利成長 133.5%（`info.earningsQuarterlyGrowth` 1.335 吻合）。營收與毛利率同步上升，顯示近期成長具備利潤槓桿。
- TTM（Q4'25 至 Q3'26）：營收 39.47 EUR B、毛利 21.45 EUR B（毛利率 54.3%）、營業利益 15.22 EUR B（營業利益率 38.6%）、淨利 13.47 EUR B（淨利率 34.1%）。
- ROE：`info.returnOnEquity` = 65.6%（yfinance 值）；以 FY2025 淨利 / 期末股東權益計算為 49.0%；以 TTM 淨利 / Q3'26 股東權益計算約 61%。
- ROIC（FY2025 估算）：營業利益 11.30 EUR B × (1 - 稅率 17.7%) ÷ 投資資本 24.00 EUR B ≈ 38.7%。
- 業務分部：`info.longBusinessSummary` 僅列出 lithography、metrology、inspection 三類產品，未提供分部營收占比，segment mix 資料為 n/a。

## Cashflow & balance sheet

**現金流（EUR B）**

| 年度 | 營運現金流 (OCF) | Capex | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY2022 | 8.49 | 1.32 | 7.17 | 33.9% | 1.27 |
| FY2023 | 5.44 | 2.20 | 3.25 | 11.8% | 0.41 |
| FY2024 | 11.17 | 2.08 | 9.08 | 32.1% | 1.20 |
| FY2025 | 12.66 | 1.63 | 11.03 | 33.8% | 1.15 |

- FY2023 FCF 偏低主要因營運資金大幅增加（Change in Working Capital -3.66 EUR B），不屬於獲利品質問題。FY2025 FCF 年增 21.4%。
- TTM OCF 22.73 EUR B，TTM Capex 1.73 EUR B，TTM FCF 約 21.00 EUR B（FCF margin 53.2%，FCF / TTM NI = 1.56）。
- 季度波動：Q1'26 OCF -2.19 EUR B、FCF -2.61 EUR B；Q2'26 FCF 1.32 EUR B；Q3'26 FCF 11.35 EUR B。單季現金流與營收節奏不同步，需以 TTM 或年度口徑判讀。
- 投資項目：2025 年 Capex 1.63 EUR B（佔營收 5.0%，低於 2023 年的 8.0%）；2025 年另有 1.70 EUR B 的短期投資購買。

**資產負債表（EUR B，Q3'26 為最新季）**

| 項目 | Q3'26 | Q2'26 | Q1'26 | FY2025 |
|---|---|---|---|---|
| 現金與約當現金 | 8.03 | 6.67 | 7.97 | 12.92 |
| 現金 + 短期投資 | 12.74 | 7.58 | 8.38 | 13.32 |
| 總負債（有息） | 1.96 | 1.98 | 2.71 | 4.39 |
| 淨現金（現金+STI - 有息負債） | 10.77 | 5.60 | 5.67 | 8.93 |
| 股東權益 | 22.06 | 21.83 | 20.83 | 19.61 |
| 流動比率 | 1.49 | 1.33 | 1.36 | 1.26 |
| 負債權益比 | 8.9% | 9.1% | 13.0% | 22.4% |
| 存貨 | 11.91 | 11.74 | 11.71 | 11.43 |

- 淨現金以 Q3'26 為 10.77 EUR B，較 FY2025 期末 8.93 EUR B 增加，主因 Q3 FCF 強勁且有息負債由 4.39 降至 1.96 EUR B。
- 流動比率 1.49（`info.currentRatio` 1.487 吻合）。
- 存貨 11.91 EUR B 佔總資產約 20%，與營收相比規模大，存貨周轉需持續追蹤。
- 遞延收入（current deferred revenue）FY2025 為 16.01 EUR B，為客戶預付款性質，是營運現金流大幅波動的主要來源之一。

## Capital allocation & insider signal

**股東回報（EUR B）**

| 年度 | 股利 | 買回 | 股利 / FCF | 股東回報合計 / FCF |
|---|---|---|---|---|
| FY2022 | 2.56 | 4.64 | 36% | 101% |
| FY2023 | 2.35 | 1.00 | 72% | 103% |
| FY2024 | 2.45 | 0.50 | 27% | 33% |
| FY2025 | 2.55 | 5.95 | 23% | 77% |
| TTM（Q4'25–Q3'26） | 3.00 | 7.85 | 14% | 52% |

- 2026 年前三季買回合計 6.15 EUR B，其中 Q3'26 單季買回 4.07 EUR B，為近年最大單季買回。買回規模已明顯放大，為近期資本配置的主要變化。
- 股本由 FY2024 年底約 393.3M 股（已流通）降至 Q3'26 的 385.4M 股，期間合計淨減少約 2%。
- 股利：`info.dividendYield` 0.70%、`payoutRatio` 22.3%（以 EPS 計）、年化股利 `dividendRate` 9.31 USD（yfinance 另列 trailingAnnualDividendRate 7.5 USD）。以 FY2025 FCF 計，股利覆蓋倍數約 4.3 倍。
- 研發：FY2025 R&D 4.70 EUR B（佔營收 14.4%），季度 R&D 穩定在 1.1–1.3 EUR B，未見收縮。
- SBC：FY2025 202.3M EUR，佔 FCF 約 1.8%，稀釋影響低。

**內部人交易**
- `insider` 回傳空陣列，無法取得最近 6 個月內部人買賣紀錄，本欄位為資料缺口（n/a），不能解讀為「無交易」。
- `major_holders`：insidersPercentHeld = 0.009%，內部人持股極低，內部人交易對籌碼的參考意義有限。
- 機構持股比例 19.96%，機構數 2,996 家。前幾大持有人（2026-09-30 申報）：FMR LLC 1.54%（較前期 +9.2%）、Fisher Asset Management 1.25%（+2.1%）、Capital World Investors 0.88%（-8.1%）、Invesco 0.72%（-11.1%）。
- 空單：sharesShort 1.53M 股，佔流通股約 0.4%，shortRatio 0.87 日，空單壓力低。

## Valuation

**估值倍數（以現價 1323.35 USD，市值 510.04B USD）**

| 倍數 | 計算方式 | 數值 | 備註 |
|---|---|---|---|
| Trailing P/E | 1323.35 ÷ 40.64 USD（trailingEps） | 32.6x | 與 info.trailingPE 32.56 吻合 |
| Forward P/E | 1323.35 ÷ 64.01 USD（forwardEps） | 20.7x | 與 info.forwardPE 吻合；forwardEps 與 epsCurrentYear 41.37 USD 口徑不一，需注意 |
| PEG | info.pegRatio | 1.56 | yfinance 值 |
| EV（估算） | 市值 510.04B - 淨現金 10.77 EUR B（×1.16） | 約 497.5B USD | info.enterpriseValue 數值錯誤，不採用 |
| EV/EBITDA | 約 497.5B ÷ (TTM EBITDA 16.18 EUR B × 1.16) | 約 26.5x | info.enterpriseToEbitda 1740 為錯誤值 |
| P/S | 510.04B ÷ (39.47 EUR B × 1.16) | 約 11.1x | info 12.92x 未換算匯率 |
| P/FCF | 510.04B ÷ (TTM FCF 21.00 EUR B × 1.16) | 約 20.9x | 若採 info.freeCashflow 10.37B 則為 42.3x |
| P/B | 1323.35 ÷ (Q3'26 BVPS 57.25 EUR × 1.16) | 約 19.9x | info.priceToBook 1136x 為錯誤值 |

- 相對同業（估計，非 yfinance 資料）：半導體設備業 trailing P/E 中位數約 25–30x、EV/EBITDA 約 18–22x、P/S 約 6–9x。ASML 在 trailing 口徑下相對同業偏貴（P/E 約 32.6x 高於估計中位數），但 forward P/E 20.7x 位於估計區間內；P/S 偏高反映其高毛利與高淨利率結構。
- 股價技術位置（info 欄位）：現價低於 50 日均線 1564.66（-15.4%）與 200 日均線 1597.24（-17.1%），距 52 週高點 1999.96 下跌 33.8%，距 52 週低點 1010.01 上漲 31.0%。
- 分析師評等（rec_summary，0m）：strongBuy 7、buy 31、hold 2、sell 1、strongSell 0；`recommendationMean` 1.37（strong buy 區間）。
- 目標價（USD）：平均 2071.9（+56.6%）、中位數 2148.3（+62.3%）、最高 2847.5（+115.2%）、最低 837.8（-36.7%）。

## Key catalysts

- **下次財報**：2027-01-27（`earnings_dates` 與 info.earningsTimestamp，`isEarningsDateEstimate` = false），對應 Q4'26 業績；EPS 一致預期 15.39（`earnings_dates` 列）。此為未來排程事件，非 as-of 前資料。
- **最近一季（Q3'26，2026-10-14 公布）**：營收 11.66 EUR B（YoY +55.2%）、毛利率 57.4%、營業利益率 44.4%，EPS 實際值於兩個來源間不一致（11.82 vs 12.93）。EPS 一致預期為 10.76，若採 11.82 則為正向超預期 +9.9%，若採 12.93 則超預期幅度更大。
- **近期股東回報**：Q3'26 單季買回 4.07 EUR B，為本期最重要的資本配置動作，後續是否延續需追蹤。
- **股利**：除息日 2026-10-27，發放日 2026-11-04，皆已過；下一次除息時點資料為 n/a。
- **近期指引（guidance）**：yfinance 資料中無公司正式指引文字，本欄位為 n/a，需由新聞或法說資料補充。
- **分部變化**：無分部營收資料，n/a。

## Metrics table

金額單位：營收、利潤、現金流為 EUR B；市值與股價為 USD B / USD。同業中位數為估計值，非 yfinance 來源。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（EUR B） | 39.47 | FY25 +15.6%；Q3'26 +55.2% | n/a | 高成長，動能加速 |
| 營收 3Y CAGR（FY22–25） | 15.6% | n/a | 約 10–15% | 優於估計同業 |
| 毛利率 TTM | 54.3% | FY25 52.8%（+1.5pt） | 約 45% | 優 |
| 營業利益率 TTM | 38.6% | FY25 34.6%（+4.0pt） | 約 20–25% | 優 |
| 淨利率 TTM | 34.1% | FY25 29.4%（+4.7pt） | 約 15–20% | 優 |
| ROE（info） | 65.6% | n/a | 約 15–20% | 優（資本效率高） |
| ROIC（FY25 估算） | 38.7% | n/a | 約 10–15% | 優 |
| FCF margin TTM | 53.2% | FY25 33.8% | 約 15–20% | 優 |
| FCF / NI（FY25） | 1.15 | FY24 1.20 | 約 0.8–1.0 | 健康（>0.9） |
| 營運現金流 TTM（EUR B） | 22.73 | FY25 12.66 | n/a | 強，但季度波動大 |
| 淨現金（EUR B，Q3'26） | 10.77 | FY25 8.93 | 約 0 至 +5 | 優 |
| 流動比率 | 1.49 | FY25 1.26 | 約 1.5–2.0 | 中性 |
| 負債權益比 | 8.9% | FY25 22.4% | 約 20–40% | 優 |
| Capex / 營收（FY25） | 5.0% | FY24 7.4% | 約 6–10% | 中性偏低，需關注產能 |
| 股利殖利率 | 0.70% | n/a | 約 1–2% | 偏低 |
| 股利 / FCF（TTM） | 14% | FY25 23% | n/a | 極健康 |
| 買回（2026 YTD，EUR B） | 6.15 | FY25 全年 5.95 | n/a | 規模顯著放大 |
| 內部人交易（6 個月） | n/a（資料為空） | n/a | n/a | 資料缺口 |
| Trailing P/E | 32.6x | n/a | 約 25–30x | 偏高 |
| Forward P/E | 20.7x | n/a | 約 20–25x | 合理 |
| EV/EBITDA（估算） | 約 26.5x | n/a | 約 18–22x | 偏高 |
| P/S（換算後） | 約 11.1x | n/a | 約 6–9x | 偏高 |
| P/FCF（TTM，換算後） | 約 20.9x | n/a | 約 20–30x | 合理 |
| 分析師平均目標價隱含上漲 | +56.6% | n/a | n/a | 分析師樂觀，離散度大 |
| 股價距 52 週高點 | -33.8% | n/a | n/a | 股價動能弱 |

## Red flags

- **估值倍數與資料欄位錯誤**：info 中的 enterpriseValue、enterpriseToEbitda、priceToBook、bookValue、priceToSalesTrailing12Months 均有單位或幣別錯誤，下游若直接採用 info 欄位會嚴重高估 EV 與 P/B，已於本報告以手算值取代。
- **幣別混用**：財報為 EUR、股價與市值為 USD，任何跨口徑比較（P/S、EV/EBITDA、P/FCF）都需匯率換算，本報告採隱含匯率 1.16，該值並非實際即時匯率。
- **現金流季度波動**：2026 年 Q1 FCF 為 -2.61 EUR B，TTM 現金流強勁但依賴 Q3 單季的大額營運現金流（11.80 EUR B 的 OCF），若該季屬於客戶預付款或營運資金的一次性回收，後續季度可能回落。
- **Trailing 估值偏高**：trailing P/E 32.6x、EV/EBITDA 約 26.5x，獲利成長快速（Q3 淨利 YoY +133.5%）的前提下估值才顯得可接受，若成長放緩則估值壓力大。
- **EPS 口徑不一**：Q3'26 EPS 在 earnings_dates（11.82）與 quarterly_fin（12.93）之間不一致，forward EPS（64.01 USD）與 current-year EPS（41.37 USD）也不一致，預期與實際的比較需先確認口徑。
- **股價弱於基本面**：股價低於 50 日與 200 日均線，距 52 週高點 -33.8%，而基本面（營收、利潤、FCF）同期大幅改善，市場定價與基本面有明顯落差，原因需由 market / news 報告補充。
- **分析師目標價離散**：最低目標價 837.8 USD 低於現價、最高 2847.5 USD，平均隱含 +56.6%，共識不穩定；info.numberOfAnalystOpinions（16）與 rec_summary 合計（41）口徑不一。
- **內部人交易資料缺口**：insider 為空，無法判斷內部人近期動向。
- **資產負債表內的遞延收入**：FY25 遞延收入 16.01 EUR B 佔總負債相當比例，若客戶預付款節奏改變，將直接影響營運現金流。
- **資料未涵蓋項目**：分部營收、正式指引、下次除息日、ROIC 的 TTM 版本均為 n/a。

FUNDAMENTALS REPORT COMPLETE
