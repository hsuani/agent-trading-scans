# Fundamentals — GOOGL as of 2026-11-30

資料截至 2026-11-27 收盤（Nov 28-29 為週末，regularMarketTime 為 2026-11-27 18:00 UTC；yfinance cache 時間 2026-11-29）。Q3'26 財報（2026-10-28 發布）早於 DATE，非 post-date 資料。唯一的未來事件為 2026-12-07 除息與 2027-02-03 財報。幣別：USD，以 B（十億美元）表示。

## Executive summary
Alphabet 財務體質仍強：FY2025 營業利益率 32.0%、TTM 淨現金約 123.2B USD（現金及短期投資 265.1B 減總債務 141.9B）、流動比率 2.79。但資本支出爆發式成長（FY2025 CapEx 91.4B，TTM 159.8B，已占營收 33.9%），使 TTM 自由現金流縮到約 19.8B，且 GAAP EPS 被 Q2'26 約 +98.8B 的非營業收益大幅扭曲。估值上，GAAP trailing P/E 14.4x 因盈餘失真而偏低，以當年度一致預期 EPS 13.09 計算約 21.0x，EV/EBITDA 17.7x，股價距 52 週高點 408.61 已回落 32.7%。

## Revenue & profitability
- 營收（USD B，年度）：FY2022 282.8、FY2023 307.4、FY2024 350.0、FY2025 402.8。
- 營收 CAGR：2022-2025 (3y) 約 12.5%；2023-2025 (2y) 約 14.5%。FY2025 YoY +15.1%，FY2024 YoY +13.9%。
- 單季營收（USD B）：Q3'25 102.3、Q4'25 113.8、Q1'26 109.9、Q2'26 119.8、Q3'26 127.6。Q3'26 YoY +24.7%（與 info 的 revenueGrowth 24.7% 吻合），QoQ +6.5%。Q1-Q2'26 無去年同期資料可算 YoY。
- 分部：yfinance 僅提供 Google Services、Google Cloud、Other Bets 三大分部名稱（取自 longBusinessSummary），無分部營收數字，分部占比為 n/a。Cloud 的 AI 基礎設施、Vertex AI、Gemini Enterprise 屬於敘述性資訊。
- 毛利率：FY2022 55.4% → FY2023 56.6% → FY2024 58.2% → FY2025 59.7%；Q3'26 59.7%，Q2'26 61.6%，Q1'26 62.4%。毛利率穩步上升。
- 營業利益率：FY2022 26.5% → FY2023 27.4% → FY2024 32.1% → FY2025 32.0%；Q3'26 31.8%（Q3'25 為 30.5%），單季營業利益 40.6B，YoY +29.9%。營業面表現穩定。
- 淨利率：FY2025 32.8%（含大額非營業收益），FY2024 28.6%。TTM 淨利約 235.7B（季度加總，與 info netIncomeToCommon 相符）。
- 單季非營業項目（Gain On Sale Of Security，USD B）：Q3'25 +10.7、Q4'25 +2.3、Q1'26 +37.0、Q2'26 +98.8、Q3'26 -9.0。Q2'26 淨利 112.2B 遠高於營業利益 40.8B，Q3'26 淨利 26.5B 低於營業利益，GAAP 盈餘極不穩定。
- 稀釋 EPS（GAAP）：FY2025 10.81，TTM 19.15；季度 Q2'26 9.11、Q3'26 2.12。
- ROE 44.3%、ROA 12.7%（info）。ROIC 估算：FY2025 NOPAT = EBIT 159.6B × (1 - 16.8%) = 132.8B，除以期末投入資本 461.8B 約 28.7%（以期初、期末平均計約 33.3%）。
- EBITDA（TTM）185.5B，EBITDA margin 39.4%。

## Cashflow & balance sheet
Cashflow（USD B）：

| 年度 | OCF | CapEx | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY2022 | 91.5 | 31.5 | 60.0 | 21.2% | 1.00 |
| FY2023 | 101.7 | 32.3 | 69.5 | 22.6% | 0.94 |
| FY2024 | 125.3 | 52.5 | 72.8 | 20.8% | 0.73 |
| FY2025 | 164.7 | 91.4 | 73.3 | 18.2% | 0.55 |
| TTM（Q4'25-Q3'26） | 179.5 | 159.8 | 19.8 | 4.2% | 0.08 |

- FY2025 FCF / 正常化淨利（Normalized Income 112.0B）約 0.65。FCF/NI 低於 0.9 健康門檻，且自 2022 年起逐年下滑。
- 季度 FCF（USD B）：Q3'25 24.5、Q4'25 24.6、Q1'26 10.1、Q2'26 -5.9、Q3'26 -9.1。最近兩季為負。Q3'26 OCF 42.3、CapEx 51.4（YoY +114%，Q3'25 為 24.0）。
- 註：info 的 freeCashflow 為 -1.16B，與季度加總 19.8B 不一致，以季度加總為準，並列為資料差異。

Balance sheet（USD B）：

| 項目 | FY2024 | FY2025 | Q3'26 |
|---|---|---|---|
| 現金及短期投資 | 95.7 | 126.8 | 265.1 |
| 總債務 | 22.6 | 59.3 | 141.9 |
| 長期債務 | 10.9 | 46.5 | 125.1 |
| 股東權益 | 325.1 | 415.3 | 677.6 |
| 總資產 | 450.3 | 595.3 | 1,003.3 |

- 淨現金（現金及短期投資 - 總債務）：Q3'26 約 123.2B。yfinance 的 Net Debt 欄位為 68.8B，口徑不同，需以本報告的 123.2B 淨現金定義為準並注意。
- 流動比率 2.79（374.7 / 134.5）；負債/權益 約 0.21（總債務 / 股東權益），info debtToEquity 為 22.2%。
- 債務快速增加：總債務自 FY2024 的 22.6B 升至 Q3'26 的 141.9B，年初至今新增發債（TTM Issuance of Debt）約 111.8B，償還約 15.2B。
- 股東權益較 FY2025 增加 63%，總資產增加 68%。yfinance 未拆解權益變動原因，推測與未實現證券評價利益有關，但此為推論，需以 10-Q 確認。

## Capital allocation & insider signal
- CapEx 趨勢：FY2022 31.5B → FY2024 52.5B → FY2025 91.4B（+74%）；CapEx/D&A 約 4.3x（FY2025 D&A 21.1B）。
- 買回：FY2022 59.3B、FY2023 61.5B、FY2024 62.2B、FY2025 45.7B；yfinance 季度資料顯示 2026 Q1-Q3 買回皆為 0.0，此為需驗證的資料點（可能為資料缺漏）。
- 股利：FY2024 7.4B、FY2025 10.0B；季度股利 Q1'26 2.5、Q2'26 2.7、Q3'26 2.9（USD B）。TTM 股利約 10.7B，TTM FCF 覆蓋約 1.8x。info payoutRatio 4.5%，dividendRate 0.88 USD/年，殖利率 0.32%。
- 股東回報：FY2025 買回 + 股利合計 55.8B，占 FY2025 FCF 76%。
- 稀釋：diluted average shares FY2022 13.16B → FY2025 12.23B（-7.1%），但 Q3'26 為 12.37B，較 Q3'25 的 12.20B 增加 1.4%。SBC FY2025 25.0B（約占營收 6.2%）。
- 內部人交易（近 6 個月，2026-05-29 至 2026-11-29）：無公開市場買賣，僅有贈與（Stock Gift）：
  - Sergey Brin 2026-08-07 贈與 673,200 股（另有一筆重複列）。
  - Shriram Kavitark Ram 2026-10-13 贈與 396,700 股；2026-11-20 贈與 39,460 股。
  - 以 274.96 USD 估算，三筆合計名目價值約 0.31B USD，占市值約 0.009%。贈與不構成買賣訊號。
  - 1 月與 2 月的 Hennessy 小額賣出（約 0.2M USD 級）已在 6 個月窗口外。
- 機構持股 80.8%（7,486 家），內部人持股 1.65%。前幾大持股：BlackRock 7.8%、Vanguard 6.5%、FMR 4.2%、State Street 4.1%（皆為 2026-09-30 數據）。

## Valuation
- 股價：274.96 USD（2026-11-27 收盤）。52 週區間 262.73-408.61；50 日均線 316.79、200 日均線 336.14，股價低於兩條均線。
- 市值約 3,380.4B USD；企業價值（EV）約 3,283.6B USD。
- 估值比較（以 TTM 或 FY2025 計）：

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E（GAAP，EPS 19.15） | 14.4x | 含 Q2'26 大額非營業收益，偏低 |
| Forward P/E（forwardEps 15.30） | 18.0x | |
| P/E（當年度一致預期 EPS 13.09） | 21.0x | 較接近營業面估值 |
| EV/EBITDA（TTM 185.5B） | 17.7x | |
| P/S（TTM 471.1B） | 7.2x | |
| P/FCF（FY2025 FCF 73.3B） | 46.1x | |
| P/FCF（TTM FCF 19.8B） | 約 171x | CapEx 高峰期，失真，僅供參考 |
| P/B | 5.1x | |
| PEG | 0.48 | info 提供 |

- 分析師共識（info，54 位）：recommendationMean 1.38（strong buy）；目標價 mean 395.1、median 388.5、high 500.0、low 300.0；相對現價 mean 目標價隱含 +43.7%。此為市場共識，非本報告推薦。
- 同業中位數皆為估計值（Communication Services / Internet Content，無 API 資料來源）：trailing P/E 約 20x、forward P/E 約 18x、EV/EBITDA 約 13x、P/FCF 約 25x、P/S 約 3.5x。

## Key catalysts
- 2026-12-07：除息，每股 0.22 USD（corporate action 資料）。
- 2027-02-03：Q4'26 財報（earnings_dates 與 info 一致；isEarningsDateEstimate 為 False）。下一季 EPS 一致預期 3.19（earnings_dates 資料）。
- 近期財報：Q3'26（2026-10-28）GAAP EPS 2.12，相對一致預期 3.01 低 29.5%，主因非營業項目 -9.0B；營業利益 40.6B 仍年增 29.9%。Q2'26（2026-07-22）GAAP EPS 9.11 大幅超出一致預期 2.90，主因 +98.8B 非營業收益。
- 公司指引（guidance）：tools 未提供，n/a。
- 資本支出走勢：Q3'26 CapEx 51.4B，是下一季財報最關鍵的觀察變數（自由現金流與債務擴張的方向）。
- 分部轉變：Cloud AI 相關敘述見 longBusinessSummary；分部營收數字 n/a。

## Metrics table
（金額單位：USD B；比率為 %）

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 471.1 | Q3'26 單季 +24.7% | 約 8-10%（估，成長率） | 優 |
| 營收 FY2025 CAGR 3y | 12.5% | — | 約 8-10%（估） | 優 |
| 毛利率（FY2025） | 59.7% | +1.5pt | 約 50-55%（估） | 優 |
| 營業利益率（FY2025） | 32.0% | -0.1pt | 約 20%（估） | 優 |
| 淨利率（FY2025） | 32.8% | +4.2pt（含非營業） | 約 15%（估） | 優（盈餘品質需扣除非營業項目） |
| ROE（info） | 44.3% | — | 約 15%（估） | 優 |
| ROIC（FY2025 估算，期末 IC） | 28.7% | — | 約 10-12%（估） | 優 |
| FCF（TTM，USD B） | 19.8 | 大幅下滑（FY2024 72.8） | — | 警示 |
| FCF margin（TTM） | 4.2% | FY2025 18.2% | 約 12%（估） | 警示 |
| FCF / NI（FY2025） | 0.55 | 由 0.73 降至 0.55 | 約 0.8（估） | 警示（低於 0.9） |
| CapEx / 營收（TTM） | 33.9% | FY2025 22.7% | 約 10-15%（估） | 警示 |
| 流動比率 | 2.79 | — | 約 1.5x（估） | 優 |
| 淨現金（Q3'26，USD B） | 123.2 | 2025 年底淨現金 約 67（由 126.8-59.3 估） | — | 中性（由淨現金轉為債務增加中） |
| 總債務 / 股東權益 | 0.21 | 由 0.07（FY2024 估）升 | 約 0.5x（估） | 中性 |
| 股利覆蓋（TTM FCF / 股利） | 1.8x | — | — | 中性 |
| 買回（FY2025，USD B） | 45.7 | 2026 9M 數據為 0（待驗證） | — | 中性（需驗證） |
| 內部人淨買賣（近 6 月） | 0（僅贈與約 0.31B USD） | — | — | 中性 |
| Trailing P/E（GAAP） | 14.4x | — | 約 20x（估） | 中性（失真） |
| P/E（當年度一致預期） | 21.0x | — | 約 20x（估） | 中性 |
| Forward P/E | 18.0x | — | 約 18x（估） | 中性 |
| EV/EBITDA | 17.7x | — | 約 13x（估） | 偏貴 |
| P/FCF（FY2025） | 46.1x | — | 約 25x（估） | 偏貴 |
| P/S（TTM） | 7.2x | — | 約 3.5x（估） | 偏貴 |
| 稀釋股數（Q3'26，B） | 12.37 | YoY +1.4% | — | 警示（輕微稀釋） |

## Red flags
- 自由現金流急縮：TTM FCF 僅 19.8B（FY2024 為 72.8B），Q2'26 與 Q3'26 連續為負。
- CapEx 爆發：FY2025 91.4B（+74%），Q3'26 單季 51.4B（YoY +114%），CapEx/營收 TTM 33.9%。
- 負債快速擴張：總債務自 FY2024 22.6B 升至 Q3'26 141.9B，淨現金優勢逐步被侵蝕。
- GAAP 盈餘失真：Q2'26 非營業收益 +98.8B、Q3'26 -9.0B；trailing EPS 19.15 不能直接用於估值，需以營業面或一致預期 EPS 判斷。
- 股價弱勢：52 週 -12.7%，距高點 -32.7%，低於 50 日與 200 日均線。
- 資料品質問題（需複核）：
  - info sharesOutstanding 5.888B 與 implied shares 12.294B 不一致（推測前者僅為 Class A 股數）。
  - info freeCashflow -1.16B 與季度加總 19.8B 不符。
  - yfinance Net Debt 68.8B 與 cash-debt 計算 -123.2B（淨現金）口徑不同。
  - 2026 Q1-Q3 買回為 0.0，可能為資料缺漏。
- 治理風險分數：info 提供 overallRisk 10、compensationRisk 10、shareHolderRightsRisk 10、boardRisk 9、auditRisk 8。數值定義與量表未在工具中驗證，僅列為觀察項目。
- 分部資料缺口：無分部營收數字，無法驗證 Google Services 與 Cloud 的成長貢獻與 Other Bets 虧損規模。

FUNDAMENTALS REPORT COMPLETE
