# Fundamentals — IBM as of 2026-12-17

## Executive summary
IBM 財務體質屬於「穩健但成長緩慢」：FY2025 營收 67.54B USD、GAAP 淨利 10.59B USD，TTM 營收 69.87B USD、TTM FCF 約 14.0B USD（以季度 OCF 減 capex 推算），FCF/NI 約 1.1–1.3 倍，現金流品質良好。資產負債表槓桿偏高（淨負債約 54.6B USD、Net debt/EBITDA 約 3.3 倍、current ratio 0.855、有形淨值為負），並非財務危機但也沒有太多緩衝空間。估值方面，trailing P/E 22.8 倍、forward P/E 20.2 倍、EV/EBITDA 18.6 倍，相對大型軟體與 IT 服務同業並不便宜，但也不算極端；分析師平均目標價 276.35 USD 僅較收盤價 267.77 USD 高約 3%。以上為基本面評估，不構成交易建議。

資料說明：本報告數值來自 repo 快取 (`"source": "cache"`，info 快取時間 2026-12-17T12:52 UTC)。價格為 2026-12-16 常規盤收盤 267.77 USD；2026-12-17 盤前報價 273.34 USD（+2.09%）屬於當日盤前資料，未用於估值計算。最新財報為 2026-09-30 季度，未發現晚於 2026-12-17 的財務資料。

## Revenue & profitability

**營收與成長**
- FY2022–FY2025 營收 (Operating Revenue)：60.53B → 61.86B → 62.75B → 67.54B USD。
- FY2025 YoY +7.6%；2022–2025 三年 CAGR 約 3.7%。FY2021 資料在快取中為 null，故無法計算四至五年 CAGR，此處以三年為準。
- TTM 營收 69.87B USD，yfinance `revenueGrowth` 為 4.7%。
- 最新季度 (2026-09-30) 營收 17.10B USD，YoY 約 +4.7%（對照 2025-09-30 季度 16.33B USD）。
- 季度營收序列：2025-12 季 19.69B、2026-03 季 15.92B、2026-06 季 17.16B、2026-09 季 17.10B USD，各季營收大致持平，未見加速跡象。

**分部 (Segment) 組合**
- 快取 `longBusinessSummary` 僅列出四大分部：Software、Consulting、Infrastructure、Financing；快取工具不提供各分部營收、毛利數字。分部營收與占比：DATA_UNAVAILABLE。
- 量子 (quantum) 相關營收在工具資料中無獨立揭露，無法量化其占比：DATA_UNAVAILABLE。
- 摘要文字提及與 Arm Holdings 合作開發 AI 與資料密集型雙架構硬體，以及 UK Ministry of Defence 的 Team ORION 合約，屬於定性資訊，無金額可量化。

**獲利能力趨勢 (FY, USD)**

| 年度 | 營收 (B) | 毛利率 | 營業利益率 | 淨利率 | 淨利 (B) |
|---|---|---|---|---|---|
| FY2022 | 60.53 | 54.0% | 13.5% | 2.7% | 1.64 |
| FY2023 | 61.86 | 55.4% | 15.2% | 12.1% | 7.50 |
| FY2024 | 62.75 | 56.7% | 16.1% | 9.6% | 6.02 |
| FY2025 | 67.54 | 58.2% | 18.5% | 15.7% | 10.59 |

- 毛利率連續四年改善，FY2022→FY2025 提升約 4.2 個百分點；營業利益率同期提升約 5.0 個百分點，營運槓桿明確。
- FY2023 淨利率 12.1%、FY2025 淨利率 15.7%，其中 FY2025 包含稅務與非經常項目影響（Total Unusual Items -1.03B；有效稅率 25.6%）。
- 2025-Q4 (2025-12-31 季) GAAP 淨利 5.60B USD 明顯高於同季營業利益 (4.85B)，主因為稅務利益（Tax Provision -1.44B），此為一次性因素，不應外推。
- 最新季 (2026-09) 毛利率 56.8%、營業利益率 16.9%，相較 2025-09 季 (57.3% / 17.1%) 略降約 0.5 個百分點，季度層面毛利率小幅承壓。

**ROE / ROIC**
- ROE：yfinance `returnOnEquity` 34.8%；以 FY2025 淨利 / 平均股東權益 (32.65B 與 27.31B) 計算約 35.3%。高 ROE 主要受股東權益較薄（有形淨值為負）放大。
- ROIC（估算）：以 FY2025 EBIT 12.26B × (1 − 有效稅率 25.6%) = NOPAT 9.13B，除以平均投入資本 88.1B，約 10.4%（年末投入資本 93.9B 則為 9.7%）。此為本報告自行推算，非 yfinance 欄位。

## Cashflow & balance sheet

**現金流品質**
- FY2025 營業現金流 (OCF) 13.19B USD、capex 1.74B、FCF 11.46B USD。
- FCF margin (FY2025)：11.46 / 67.54 = 17.0%。
- FCF / NI (FY2025)：11.46 / 10.59 = 1.08，高於 0.9 健康門檻。
- TTM（以季度加總）：OCF 15.83B、capex 1.81B、FCF 約 14.02B，FCF/NI (TTM NI 11.16B) 約 1.26。yfinance 提供的 `freeCashflow` TTM 為 12.35B（定義略有差異），FCF/NI 約 1.11。兩者均 >0.9。
- 注意：FY2025 OCF (13.19B) 低於 FY2024 (13.45B)，OCF 年度趨勢持平偏弱；FY2022 OCF 10.44B 為較低基期。

**資產負債表 (2026-09-30)**
- 總資產 155.01B、總負債約 119.1B（年末）、股東權益 35.54B。
- 現金與短期投資 11.06B USD，較 FY2025 年末 14.42B 減少約 3.36B；2026-06 季為 8.13B，季度間波動明顯。
- 總負債 (Total Debt) 67.14B，其中長期債務 (年末 FY2025) 54.84B、短期債務 6.42B。
- 淨負債 (Net Debt, Yahoo 定義) 54.58B USD；yfinance 快取 `totalCash` 為 11.06B。
- Net debt / EBITDA：54.58 / 16.63 (TTM EBITDA) ≈ 3.3 倍。
- 利息覆蓋：FY2025 EBIT 12.26B / 利息費用 1.94B ≈ 6.3 倍，償債能力尚可。
- Debt / Equity：yfinance `debtToEquity` 185.4%；以 Q3 數字計算約 189%。
- Current ratio：yfinance 0.855、quick ratio 0.681；以 Q3 計算 31.19 / 36.49 = 0.855，年末為 0.956。流動負債大於流動資產，工作資本為負 (Working Capital -1.71B，FY2025 年末)。
- 有形淨值 (Tangible Book Value) 為 -46.46B USD（FY2025 年末），大量商譽與無形資產（主要來自歷年併購）使有形資產負值。

## Capital allocation & insider signal

**資本配置**
- 股利：每股年化 dividendRate 6.76 USD，殖利率 2.52%，yfinance `payoutRatio` 57.5%。FY2025 現金股利支付 6.26B USD。
- 股利覆蓋：TTM FCF 14.02B / 股利 6.34B ≈ 2.2 倍；以 TTM GAAP NI 計算約 1.8 倍。股利覆蓋充足。
- 股利節奏：最近除息日 2026-11-10，發放日 2026-12-10（均早於 as-of）；下一次除息日尚未公布。
- 買回：FY2025 回購 1.02B USD，FY2024 為 0.65B，FY2023 為 0.40B，逐年增加；TTM 買回約 0.98B USD。
- 資本支出：capex FY2022 1.97B → FY2023 1.81B → FY2024 1.69B → FY2025 1.74B，維持在營收約 2.5–3%，TTM 1.81B，capex 強度穩定偏低，不是高資本投入型公司。
- 股本淨增加：已發行股數 (Ordinary Shares) 由 FY2025 年末 0.937B 增至 2026-09-30 的 0.945B（約 +0.9%），顯示 SBC 稀釋大於買回的抵銷效果。Stock-based compensation FY2025 1.72B USD，約為買回金額的 1.7 倍。
- 併購 / 債務：FY2025 發行債務 8.39B、償還債務 5.49B，淨舉債 2.9B，為槓桿增加的主要來源。

**內部人交易（6 個月窗口：2026-06-17 至 2026-12-17）**
- 窗口內僅 2 筆可辨識交易：
  - 2026-08-26 Robert David Thomas（Senior VP、Software 與 Chief Commercial Officer）賣出 25,000 股，價格 230.32 USD，金額約 5.76M USD，持股性質 D（直接持有）。
  - 2026-07-01 Anne E. Robinson（Senior VP & Chief Legal Officer）7,295 股，交易文字欄位空白，無法判斷為賣出、扣繳或其他處分性質：DATA_UNAVAILABLE（交易類型）。
- 窗口內無公開市場買進紀錄。
- 規模判斷：窗口內賣出金額約 5.76M USD，占市值 253.07B USD 的 0.002%，量級極小，不足以作為方向性訊號。
- 較早期紀錄：2026-02-25 有 Michael Miebach (434 股，約 0.10M USD) 與 Michelle J. Howard (50 股，約 0.01M USD) 小額買進；2026-01-30 David N. Farr 買進 1,000 股，價格 304.00 USD，約 0.30M USD。上述均在窗口外，僅作脈絡參考。
- 2026-02-18 / 02-20 有大量 Stock Award / 歸屬類紀錄 (Krishna 16,903 股、Kavanaugh 9,832 股等)，屬例行薪酬歸屬，不應視為市場交易。
- 總結：內部人近期淨賣出但金額極小，無顯著方向性訊號。內部人持股比例 (insidersPercentHeld) 僅 0.16%。

## Valuation

依快取 info（價格 267.77 USD，市值 253.07B USD，企業價值 EV 309.83B USD）：

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E | 22.8x | 以 TTM EPS 11.72 計 |
| Forward P/E | 20.2x | 以 forwardEps 13.25 計 |
| FY2026 consensus P/E | 21.6x | epsCurrentYear 12.41 |
| PEG | 0.92 | yfinance `pegRatio` |
| EV/EBITDA | 18.6x | yfinance `enterpriseToEbitda` (TTM EBITDA 16.63B) |
| EV/Revenue | 4.43x | yfinance `enterpriseToRevenue` |
| P/S | 3.62x | 市值 / TTM 營收 69.87B |
| P/FCF | 18.1x（季度推算）/ 20.5x（yfinance FCF） | 以 TTM FCF 14.02B 或 12.35B 計 |
| P/B | 7.12x | yfinance `priceToBook`，股東權益 35.5B 薄 |

- 同業中位數為本報告估計值（非工具輸出）：大型軟體與 IT 服務族群 trailing P/E 約 25 倍、EV/EBITDA 約 17 倍、P/S 約 3 倍、P/FCF 約 25 倍。依此估計，IBM 的 P/E 與 P/FCF 略低於同業中位數，EV/EBITDA 與 P/S 略高，整體屬「合理偏中性」。
- 目標價 (24 位分析師)：平均 276.35 USD（+3.2%）、中位數 272.75 USD（+1.9%）、最高 345.00 USD（+28.8%）、最低 174.00 USD（-35.0%）。
- 評級分布 (0m)：Strong Buy 3、Buy 10、Hold 11、Sell 1、Strong Sell 1；yfinance `recommendationKey` 為 buy，`recommendationMean` 2.23（買進區間偏多）。過去三個月評級分布變動不大。
- 52 週區間 199.19–332.46 USD；現價位於區間約 51% 位置，距 52 週高點 -19.5%，52 週漲跌幅 -10.9%，跑輸 S&P 500 52 週漲幅 (+2.9%) 約 13.8 個百分點。
- 股價相對均線：50 日均線約 248.21 USD（現價高於約 7.9%）；200 日均線約 245.34 USD（現價高於約 9.1%）。均線數字由 fiftyDayAverageChange / twoHundredDayAverageChange 反推。
- Beta 0.777，屬低波動股。

## Key catalysts

- 下次財報：yfinance 2027-01-27（`isEarningsDateEstimate` = true，屬預估日期），對應 FY2026 Q4 與全年財報；Q4 EPS 一致預期 4.62 USD（由 FY2026 consensus 12.41 減去前三季實際 EPS 1.91 + 2.93 + 2.95 = 7.79 反推）。
- 最近一次財報 (2026-10-21，Q3 2026)：EPS 2.95 USD，優於預期 2.87 USD（+2.7%）。
- 財報歷史表現（近 11 季）：除 2026-07 季（2.93 對 2.93，持平）外，其餘皆為 beat；過去 11 季僅 1 季持平、其餘全數 beat，EPS 超預期幅度多在 2–12% 區間。
- 財測 / guidance：工具未提供公司官方全年財測，DATA_UNAVAILABLE。
- 股利：除息 2026-11-10 已過；下一次股利公告與除息日 DATA_UNAVAILABLE。
- 分部與量子業務：工具未提供量子相關營收或分部數字，相關催化劑無法量化。
- 內部人：Anne Robinson 2026-07-01 交易類型未知，後續 Form 4 內容無法於工具中確認。

## Metrics table

金額單位：USD，B = 十億美元，M = 百萬美元。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (FY2025, B USD) | 67.54 | +7.6% | n/a | 穩定，成長緩慢 |
| 營收 TTM (B USD) | 69.87 | +4.7% (revenueGrowth) | n/a | 中低個位數成長 |
| 營收 3 年 CAGR (FY22–25) | 3.7% | n/a | 約 5–6%（估計） | 偏低 |
| 毛利率 (FY2025) | 58.2% | +1.5 pp | 約 55–60%（估計） | 持平至優於同業 |
| 營業利益率 (FY2025) | 18.5% | +2.4 pp | 約 18–20%（估計） | 中性 |
| 淨利率 (FY2025) | 15.7% | +6.1 pp | 約 12–15%（估計） | 優於中位數（含稅務因素） |
| ROE (yfinance) | 34.8% | n/a | 約 15%（估計） | 高，受薄股東權益放大 |
| ROIC (估算) | 約 10.4% | n/a | 約 10%（估計） | 中性 |
| FCF margin (FY2025) | 17.0% | n/a | 約 15–20%（估計） | 良好 |
| FCF / NI (FY2025) | 1.08 | n/a | >0.9 健康門檻 | 健康 |
| FCF / NI (TTM, 季度推算) | 1.26 | n/a | >0.9 健康門檻 | 健康 |
| Current ratio (Q3 2026) | 0.855 | 年末 0.956 | 約 1.2–1.5（估計） | 偏弱 |
| Debt / Equity (yfinance) | 185% | n/a | 約 80–120%（估計） | 偏高 |
| Net debt (2026-09-30, B USD) | 54.58 | 年末 47.67 | n/a | 偏高 |
| Net debt / EBITDA (TTM) | 3.3x | n/a | 約 2–2.5x（估計） | 偏高 |
| Tangible book value (FY2025, B USD) | -46.46 | n/a | 正值（估計） | 負值，商譽密集 |
| 利息覆蓋 (EBIT / interest, FY2025) | 6.3x | n/a | 約 8–10x（估計） | 尚可 |
| 現金與短期投資 (2026-09-30, B USD) | 11.06 | 年末 14.42 | n/a | 下降 |
| Capex (TTM, B USD) | 1.81 | FY25 1.74 | 營收占比約 3–5%（估計） | 低資本密集 |
| 股利殖利率 | 2.52% | n/a | 約 1.5–2%（估計） | 中上 |
| 股利覆蓋 (TTM FCF / 股利) | 2.2x | n/a | n/a | 充足 |
| 買回 (TTM, B USD) | 0.98 | FY25 1.02 | n/a | 規模不足以抵銷 SBC 稀釋 |
| 股數 (B) | 0.945 | 年末 0.937 (+0.9%) | n/a | 微幅稀釋 |
| 內部人 6 個月淨交易 | 淨賣出 5.76M USD（1 筆已知） | n/a | n/a | 金額極小，無方向性 |
| Trailing P/E | 22.8x | n/a | 約 25x（估計） | 略低於同業 |
| Forward P/E | 20.2x | n/a | 約 22x（估計） | 略低於同業 |
| PEG | 0.92 | n/a | n/a | 合理 |
| EV/EBITDA (TTM) | 18.6x | n/a | 約 17x（估計） | 略高於同業 |
| P/S (TTM) | 3.62x | n/a | 約 3x（估計） | 略高於同業 |
| P/FCF (TTM) | 18.1x–20.5x | n/a | 約 25x（估計） | 略低於同業 |
| P/B | 7.12x | n/a | n/a | 高，但受薄權益影響 |
| 分析師平均目標價 | 276.35 USD（+3.2%） | n/a | n/a | 接近現價 |
| 分析師評級均值 | 2.23（buy） | n/a | n/a | 偏多 |
| 最近財報 EPS 超預期 | +2.7%（2026-10-21） | n/a | n/a | 正面 |
| 52 週股價漲跌 | -10.9% | n/a | S&P 500 +2.9% | 相對弱勢 |

## Red flags
- 槓桿偏高：淨負債 54.6B USD、Net debt/EBITDA 約 3.3 倍，有形淨值 -46.5B USD，若營收或 EBITDA 下滑，利息與再融資壓力將放大。
- 流動性偏緊：current ratio 0.855 且工作資本為負，依賴持續的營運現金流與再融資能力。
- 現金水位下降：現金與短期投資由年末 14.42B 降至 11.06B USD，季度間波動大（2026-06 僅 8.13B）。
- 成長停滯：三年營收 CAGR 僅 3.7%，TTM 成長 4.7%，最新季度營收幾乎持平；分析師目標價上行空間有限。
- 股東稀釋：SBC 大於買回，股數 2026 年前三季增加約 0.9%。
- 獲利品質：FY2025 與 2026-Q4 GAAP 淨利含顯著稅務利益與非經常項目，需以 FCF 而非 GAAP NI 判斷實際獲利。
- 季度毛利率小幅下滑：2026-09 季毛利率 56.8%，低於 2025-09 季 57.3%。
- 股價弱勢：52 週 -10.9%，距 52 週高點 -19.5%，相對 S&P 500 落後。
- 內部人：窗口內唯一已知交易為賣出 25,000 股（約 5.76M USD），且另有一筆交易類型未知，資料不足以判斷其意涵（金額量級極小）。
- 資料缺口：分部營收、量子業務營收、官方財測、分析師評級歷史細節、Robinson 交易類型等皆為 DATA_UNAVAILABLE；同業中位數為估計值，非工具輸出。

FUNDAMENTALS REPORT COMPLETE
