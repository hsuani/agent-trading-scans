# Fundamentals — AVGO as of 2026-12-07

## Executive summary
Broadcom 最新季 (FY26 Q3, 截至 2026-07-31) 營收 29.59B USD、YoY +85.5%，毛利率 69.1%、營業利益率 54.3%，財務體質穩健 (net debt/EBITDA 約 0.68x、current ratio 2.50、TTM FCF 約 39.4B USD)。估值面對 TTM 盈餘而言偏高 (trailing P/E 38.4x、EV/EBITDA 29.7x、P/S 17.0x)，但以 forward EPS 19.31 計算 forward P/E 為 16.4x，市場定價高度依賴 AI 相關營收持續成長的假設。股價 317.18 USD 較 52 週高點 495.00 回落 35.9%，且位於 50 日與 200 日均線之下；下一個重要事件為 2026-12-09 (美東 16:00 收盤後) 的 FY26 Q4 財報。

資料說明: 所有數值取自 `pipeline/tools/yf` 的 cache (`source: cache`，cache 產生時間 2026-12-06 15:35 UTC)，未使用 2026-12-07 之後的資料。價格為 2026-12-04 美股收盤 (regularMarketTime 2026-12-04 16:00 EST)，盤後 312.20 USD 同日。單位: USD 以 B (十億美元) 表示；股數以 B 股表示。

## Revenue & profitability

**營收趨勢 (USD B)**

| 期間 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| FY22 (Oct-22) | 33.20 | n/a | 66.6% | 43.0% | 33.8% |
| FY23 (Oct-23) | 35.82 | +7.9% | 68.9% | 45.9% | 39.3% |
| FY24 (Oct-24) | 51.57 | +44.0% | 63.0% | 29.1% | 11.4% |
| FY25 (Oct-25) | 63.89 | +23.9% | 67.8% | 40.8% | 36.2% |
| Q4 FY25 (Oct-25) | 18.02 | n/a | 68.0% | 42.5% | 47.3% |
| Q1 FY26 (Jan-26) | 19.31 | n/a | 68.1% | 44.9% | 38.1% |
| Q2 FY26 (Apr-26) | 22.19 | n/a | 69.5% | 48.9% | 42.0% |
| Q3 FY26 (Jul-26) | 29.59 | +85.5% (vs Q3 FY25 15.95) | 69.1% | 54.3% | 44.2% |

- 3 年 CAGR (FY22 → FY25): 約 24.4%。FY25 YoY +23.9%，FY26 TTM 營收 89.10B USD (與 info `totalRevenue` 89.10B 一致)，info `revenueGrowth` 0.855 為最近一季 (Q3 FY26) YoY，非 TTM 年增率。
- 季度營收動能明顯加速: Q4 FY25 → Q3 FY26 連續三季 QoQ 成長 (18.02 → 19.31 → 22.19 → 29.59)。
- 營收分部: info 之 `longBusinessSummary` 列示兩大分部 (Semiconductor Solutions 與 Infrastructure Software)，但 cache 內無分部營收金額，無法量化分部占比，標示為 n/a。
- 獲利: FY24 淨利率僅 11.4%，主因 FY24 所得稅費用 3.75B USD (稅率 37.8%) 壓低 NI；FY25 所得稅為 benefit (-0.40B USD)，淨利 23.13B USD 高於稅前 22.73B USD。TTM 有效稅率僅約 5.4%，TTM 淨利 38.26B USD 的可持續性需留意。
- 獲利 TTM: 營業利益 43.24B USD、淨利 38.26B USD (與 info `netIncomeToCommon` 38.26B 一致)。
- EPS: FY25 GAAP diluted EPS 4.77 (FY24 1.23、FY23 3.30)。Yahoo `trailingEps` 8.25 (TTM)；季度 GAAP diluted 加總約 7.83；`earnings_dates` 所列 adjusted EPS 加總約 8.13。三者口徑不同，見 Red flags。
- ROE 44.2% (info `returnOnEquity` 0.44245)、ROA 15.4%。ROIC 以 TTM NOPAT / (total debt + equity − cash) 估算約 30.3% (Q3 FY26 BS，稅率取 TTM 有效稅率 5.4%)，為近似值。

## Cashflow & balance sheet

**現金流 (USD B)**

| 期間 | OCF | Capex | FCF | FCF/NI | FCF margin |
|---|---|---|---|---|---|
| FY23 | 18.09 | 0.45 | 17.63 | 1.25x | 49.2% |
| FY24 | 19.96 | 0.55 | 19.41 | 3.29x | 37.6% |
| FY25 | 27.54 | 0.62 | 26.91 | 1.16x | 42.1% |
| TTM (Q4 FY25–Q3 FY26) | 40.65 | 1.25 | 39.40 | 1.03x | 44.2% |

- FCF/NI: TTM 1.03x (>0.9 健康)；FY25 1.16x。FY24 比值 3.29x 因 NI 被稅費壓低，不具代表性。
- info `freeCashflow` 為 30.60B USD，與季度現金流加總之 39.40B USD 不一致 (差額來源未在 cache 說明)，本報告以季度加總為準並標註。
- Capex 極低 (TTM 1.25B USD，約 1.4% 營收)，屬輕資產、無晶圓廠的 fabless 型態。

**資產負債表 (USD B, Q3 FY26 2026-07-31 為最新)**

| 項目 | Q3 FY26 (Jul-26) | FY25 (Oct-25) |
|---|---|---|
| Cash & ST investments | 23.98 | 16.18 |
| Total debt | 59.42 | 65.14 |
| Net debt | 35.44 | 48.96 |
| Total assets | 188.15 | 171.09 |
| Stockholders' equity | 99.69 | 81.29 |
| Current assets / liabilities | 52.17 / 20.84 | 31.57 / 18.51 |
| Current ratio | 2.50 | 1.70 |
| Debt / Equity | 59.6% (info) | 80.1% |

- Net debt/EBITDA (TTM EBITDA 52.26B): 約 0.68x，槓桿可控。
- 利息費用: 季度約 0.76–0.80B USD (Q3 FY26 0.78B)。TTM EBITDA / 利息 約 17x。
- 淨負債自 FY25 的 48.96B 降至 Q3 FY26 的 35.44B，主要為 EBITDA 擴張 (非大幅還債)。
- 股本: 流通股 4.774B 股 (info `sharesOutstanding`)；FY23 為 4.14B 股，FY25 為 4.741B 股，兩年增加約 14.5%，cache 未說明增發原因，推測與收購股份及 SBC 有關。

## Capital allocation & insider signal

**資本配置 (USD B)**

| 項目 | FY23 | FY24 | FY25 | TTM |
|---|---|---|---|---|
| Dividends paid | 7.65 | 9.81 | 11.14 | 12.08 |
| Share repurchase | 7.69 | 12.39 | 6.31 | 8.45 |
| FCF / dividends | 2.30x | 1.98x | 2.42x | 3.26x |

- 股利: 每季 0.65 USD (年化 2.60 USD)，殖利率 0.82%，payout ratio 32.4% (info)。最近一次除息日 2026-09-21、發放日 2026-09-30；下一次除息日 cache 中無資料，標示為 n/a。
- 回購: TTM 回購 8.45B USD，但集中於 Q1 FY26 (7.85B USD)，Q3 FY26 為 0。股本仍淨增加，回購不足以完全抵銷股本增加 (推測與 SBC 有關)。
- 股利覆蓋: TTM FCF 為股利的 3.26 倍，覆蓋充足。

**內部人交易 (2026-06-07 至 2026-12-07 區間，依 `insider` 資料)**

| 類別 | 筆數 | 金額 (USD B) | 說明 |
|---|---|---|---|
| 賣出 (Sale) | 7 | 0.284 | 主要為 Henry Samueli (Director, 間接持股) 2026-06-24 賣出 654,241 股，約 0.250B USD；Mark Brazeal (CLO) 合計約 0.032B USD (4 筆)；Gayla Delly 0.0007B；Justine Page 0.0006B |
| 買進 (Purchase) | 1 | 0.0004 | Harry You (Director) 2026-06-11 買進 1,000 股 @373.57 |
| 贈與 / 獎勵 | 3 | n/a (0) | Samueli 贈與 336,893 股、Delly 贈與 500 股、CFO O'Toole 獲配 50,000 股 (grant)；不計入買賣淨額 |

- 淨賣出約 0.283B USD，占市值 (1,514.1B USD) 約 0.019%，規模小，訊號偏中性。
- 買賣以集中於 6 月中至 7 月上旬為主。cache 之最後一筆交易日為 2026-07-10，之後到 2026-12-07 無任何紀錄，超過 4 個月的空窗與一般 Form 4 申報頻率不符，應視為 cache 不完整，而非「無交易」。
- 股權結構: 內部人持股 1.96%，機構持股 79.7% (6,309 家)。Short interest 57.82M 股，占流通股 1.23%，short ratio 2.18 天。

## Valuation

**估值倍數 (價格 317.18 USD，市值 1,514.1B USD，EV 1,549.5B USD)**

| 倍數 | 數值 | 計算/來源 |
|---|---|---|
| Trailing P/E | 38.4x | 317.18 / TTM EPS 8.25 |
| Forward P/E | 16.4x | 317.18 / forward EPS 19.31 |
| Current-year P/E (epsCurrentYear 11.65) | 27.2x | 317.18 / 11.65 |
| PEG | 1.04 | info `pegRatio` |
| EV/EBITDA (TTM) | 29.7x | info `enterpriseToEbitda` (EBITDA 52.26B) |
| EV/Revenue (TTM) | 17.4x | info `enterpriseToRevenue` |
| P/S (TTM) | 17.0x | info `priceToSalesTrailing12Months` |
| P/B | 15.2x | info `priceToBook` |
| P/FCF (TTM) | 38.4x | 1,514.1 / 39.40 (季度加總) |
| P/FCF (info FCF 30.60B) | 49.5x | 1,514.1 / 30.60，僅供對照 |

- 估值面 trailing 口徑偏貴，forward 口徑在 AI 獲利放大假設下合理。forward EPS 19.31 相對 TTM 8.25 隱含 EPS 成長約 134%，此假設為主要風險。
- Analyst 評級 (`rec_summary` / info): 47 位分析師，recommendationMean 1.28 (strong buy 區間)；0m 期間 strong buy 8、buy 39、hold 3、sell 0、strong sell 0。
- 目標價: 平均 519.17 USD、中位數 520.00 USD、最高 660.00 USD、最低 398.47 USD。相對現價: 平均目標 +63.7%、最低目標 +25.6%。
- 技術位置 (僅列示，非本報告範圍): 52 週區間 278.00–495.00 USD，現價較高點 −35.9%、較低點 +14.1%；較 50 日均線 337.40 USD −6.0%，較 200 日均線 367.21 USD −13.6%。

## Key catalysts

- **FY26 Q4 財報 (2026-12-09 21:00 UTC，即美東 16:00 收盤後)**: `earnings_dates` 與 info `earningsTimestamp` 一致，為 `isEarningsDateEstimate: False`。EPS 一致預期 3.83 (Yahoo 來源，口徑未明列，推測為 adjusted EPS)。
- 歷史 EPS 驚喜: `earnings_dates` 所列之最近 20 季 (2021-09 至 2026-06) 皆為正向驚喜，幅度約 +0.5% 至 +6.1%；最近三季 (FY26 Q1 +1.32%、Q2 +1.74%，FY25 Q4 +4.38%)。
- 上一季 (FY26 Q2，2026-06-03 公布) adjusted EPS 2.44 vs 預期 2.40；GAAP diluted EPS Q2 FY26 1.91。
- 近期股價事件: 2026-12-04 單日 −7.8% (由 344.08 跌至 317.18)，盤後 312.20。cache 內無新聞或原因資料 (`news` 指令未回傳資料)，無法確認事件來源，此為待查項目。
- 股利: 下一次除息日 n/a (cache 最近為 2026-09-21)。
- 內部人交易: 2026-07 之後無紀錄，無法判斷近期申報動態。

## Metrics table

金額單位: USD B (十億美元)。YoY 指年增率，TTM 為最近四季合計。Sector median 為估計值 (非 yfinance 資料，僅供參考)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Revenue (TTM, USD B) | 89.10 | +85.5% (Q3 FY26) | 約 10% 成長 | 顯著高於同業，動能強 |
| Revenue FY25 (USD B) | 63.89 | +23.9% | n/a | 三年 CAGR 24.4% |
| Gross margin (Q3 FY26) | 69.1% | Q3 FY25 67.1% | 約 50–55% | 高於同業 |
| Operating margin (Q3 FY26) | 54.3% | 由 FY25 40.8% 上升 | 約 20% | 高於同業 |
| Net margin (TTM) | 42.9% | FY25 36.2% | 約 15% | 高於同業，稅率偏低為部分原因 |
| ROE (TTM) | 44.2% | n/a | 約 15% | 高，受股東權益基數較小影響 |
| ROIC (approx., TTM) | 約 30.3% | n/a | 約 12–15% | 高於同業 |
| FCF (TTM, USD B) | 39.40 | n/a | n/a | 規模大 |
| FCF margin (TTM) | 44.2% | FY25 42.1% | 約 25% | 高於同業 |
| FCF / NI (TTM) | 1.03x | FY25 1.16x | 約 0.9x | 健康 (>0.9) |
| Net debt (USD B) | 35.44 | 由 48.96 下降 | n/a | 可控 |
| Net debt / EBITDA (TTM) | 0.68x | n/a | 約 1.5x | 低槓桿 |
| Current ratio (Q3 FY26) | 2.50 | 由 1.70 上升 | 約 2.0x | 健康 |
| Debt / Equity | 59.6% | 由 80.1% 下降 | 約 40% | 中性 |
| Capex (TTM, USD B) | 1.25 | FY25 YoY +13.7% | 占營收 3–5% | 輕資產 |
| Dividend yield | 0.82% | n/a | 約 1.0% | 偏低 |
| Dividend coverage (FCF/div, TTM) | 3.26x | FY25 2.42x | n/a | 充足 |
| Buyback (TTM, USD B) | 8.45 | FY25 6.31 | n/a | 集中於 Q1 FY26 |
| Shares outstanding (B) | 4.774 | FY23 4.14 (+14.5% 兩年) | n/a | 稀釋中，需留意 |
| Insider net (6mo, USD B) | −0.283 | n/a | 占市值 0.019% | 規模小，中性偏空 |
| Trailing P/E | 38.4x | n/a | 約 30x | 偏高 |
| Forward P/E | 16.4x | n/a | 約 22–25x | 相對便宜 |
| EV/EBITDA (TTM) | 29.7x | n/a | 約 18–20x | 偏高 |
| P/S (TTM) | 17.0x | n/a | 約 6–8x | 偏高 |
| P/FCF (TTM) | 38.4x | n/a | 約 30x | 偏高 |
| PEG | 1.04 | n/a | n/a | 合理 |
| Analyst mean target (USD) | 519.17 | 較現價 +63.7% | n/a | 分析師高度看多 |
| Beta | 1.50 | n/a | 約 1.2 | 高於市場 |

## Red flags
- 估值倍數偏高: trailing P/E 38.4x、EV/EBITDA 29.7x、P/S 17.0x；估值依賴 forward EPS 19.31 之高成長假設，若營收或毛利率成長放緩，倍數壓縮風險大。
- 獲利品質 / 稅率: TTM 有效稅率僅約 5.4%，FY25 出現稅收 benefit；FY24 則因 37.8% 稅率使淨利率跌至 11.4%。淨利波動很大，不宜以單一年度淨利外推。
- EPS 口徑不一致: Yahoo TTM EPS 8.25、季度 GAAP diluted 加總 7.83、adjusted EPS 加總 8.13。forward P/E 與 EPS 一致預期多半為 adjusted 口徑，與 GAAP 盈餘有差距。
- FCF 口徑不一致: info `freeCashflow` 30.60B USD 與季度加總 39.40B USD 差異約 29%，本報告採季度加總，需以原始財報核對。
- 股本稀釋: FY23 至 FY25 股本增加約 14.5%；TTM 回購 8.45B USD 仍不足以抵銷稀釋 (股本 Q1 FY26 至 Q3 FY26 由 4.736 增至 4.774 B 股，即約 +0.8%)。
- 股價動能與事件風險: 2026-12-04 單日 −7.8%，現價較 52 週高點 −35.9%、位於 50/200 日均線之下；原因 cache 無法確認。
- 治理: info `compensationRisk` 10 (滿分 10)、`overallRisk` 9，為高風險區間 (Yahoo 治理風險評分)。
- 資料缺口: (1) 內部人交易 cache 最後一筆為 2026-07-10，之後空窗 4 個月，可能不完整；(2) `earnings_dates` 中 2026-09-02 那一季之 reported EPS 為 null，但 `quarterly_fin` 已含 2026-07-31 季度資料，兩者不一致；(3) 分部營收金額 cache 內無；(4) `news` 指令無回傳，無法驗證 12-04 股價下跌原因；(5) 下一次除息日 n/a。
- 同業中位數為本報告估計值，非資料來源，判讀時僅供量級參考。

FUNDAMENTALS REPORT COMPLETE
