# Fundamentals — DELL as of 2026-12-12

## Executive summary
DELL 最近兩季營收與獲利明顯回升（2026-07 季營收 +57.7% YoY，2026-11 季報 EPS 9.45 高於預估 6.59），但 FY26 毛利率由 FY24 的 23.8% 壓縮至 20.0%，GAAP 淨利率僅 5.2%，財務體質仍偏薄：股東權益為負（2026-07 為 -1.43B USD）、總債務 34.5B USD、流動比率低於 1，FY26 營運現金流主要靠應付帳款增加 12.67B USD 支撐。估值上 trailing P/E 12.7x、forward P/E 8.6x 帳面便宜，但 TTM P/FCF 約 36.5x，且 Silver Lake 相關主體在 2026-07 至 2026-11 間合計減持約 0.96B USD、內部人零買入，股價較 52 週高點 595.51 回落 49.5%，屬於獲利成長與現金轉換、籌碼訊號相互拉扯的狀態。

## 資料來源與注意事項
- 本次工具回傳皆來自 repo 快取（`source = cache`，`cached_at = 2026-12-12`），yfinance 即時來源於本沙盒不可達，屬預期行為。
- 最新收盤價 300.8 USD 對應 `regularMarketTime` 為 2026-12-11 收盤；前收 329.99，單日 -8.8%。as-of 日（2026-12-12）尚無正式日收盤。
- 財年定義：FY26 = 截至 2026-01-31 之財年；季度欄位最新至 2026-07-31（Q2 FY27）。`info` 之 TTM 欄位已含 2026-10-30 結束之季（Q3 FY27，財報 2026-11-24 公布），但季度報表 API 未回傳該季，因此 2026-10 季數字為由 TTM 反推之**推算值**，已標註。
- 依指示，晚於 2026-12-12 之日期欄位忽略（下次財報估計 2027-02-25、下次除息 2027-01-19）。
- 金額單位：USD 一律以 B（十億）或 M（百萬）表示，本報告未涉及 TWD/KRW。

## Revenue & profitability

### 年度趨勢（USD B）
| 指標 (USD B) | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| 營收 | 102.30 | 88.43 | 95.57 | 113.54 |
| 營收 YoY | n/a（無 FY22） | -13.6% | +8.1% | +18.8% |
| 毛利 | 22.69 | 21.07 | 21.25 | 22.71 |
| 毛利率 | 22.2% | 23.8% | 22.2% | 20.0% |
| 營業利益 | 5.77 | 5.93 | 6.66 | 8.45 |
| 營業利益率 | 5.6% | 6.7% | 7.0% | 7.4% |
| 淨利 | 2.44 | 3.39 | 4.59 | 5.94 |
| 淨利率 | 2.4% | 3.8% | 4.8% | 5.2% |

- 營收 3 年 CAGR（FY23→FY26）為 3.5%；FY26 單年 +18.8%，成長主要在後段。
- 毛利率 FY26 下滑 2.2pt，營業利益率與淨利率仍分別上升 0.5pt、0.4pt，代表費用率下降（FY26 營業費用 14.26B，FY25 為 14.59B）支撐了獲利。
- 業務結構：`longBusinessSummary` 列示 ISG（儲存、伺服器、網路）與 CSG（筆電、桌機、工作站）兩大部門，但工具未提供部門營收金額，**部門組合 DATA_UNAVAILABLE**。

### 季度趨勢（USD B）
| 季度（期末） | 營收 | 營收 YoY | 毛利率 | 營業利益率 | 淨利 |
|---|---|---|---|---|---|
| 2025-10 | 27.01 | n/a | 20.7% | 8.0% | 1.55 |
| 2026-01 | 33.38 | n/a | 20.2% | 9.4% | 2.26 |
| 2026-04 | 43.84 | n/a | 17.7% | 8.6% | 3.44 |
| 2026-07 | 46.97 | +57.7%（對 29.78） | 20.9% | 11.7% | 4.13 |
| 2026-10（推算） | ≈54.94 | ≈+103%（對 27.01） | n/a | n/a | ≈5.67 |

- 2026-10 季為由 `info` TTM 反推（TTM 營收 179.13 減去 2026-01、04、07 三季）；其 YoY +103% 與 `info.revenueGrowth = 1.034` 相符，淨利 ≈5.67 與 `earningsQuarterlyGrowth = 2.665` 相符，交叉驗證通過。
- 2026-04 季毛利率 17.7% 為近四季低點，2026-07 回升至 20.9%。

### 報酬指標
- ROE：股東權益為負，**ROE 不具意義（n/m）**。
- ROA（TTM，`info.returnOnAssets`）：10.9%。
- ROIC（推算）：FY26 EBIT 8.82B × (1 - 稅率 18.3%) ≈ 7.21B，除以期末投入資本 29.03B，約 24.8%。

## Cashflow & balance sheet

### 現金流（USD B）
| 指標 (USD B) | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| 營運現金流 (OCF) | 3.57 | 8.68 | 4.52 | 11.19 |
| 資本支出 (Capex) | 3.00 | 2.76 | 2.65 | 2.63 |
| 自由現金流 (FCF) | 0.56 | 5.92 | 1.87 | 8.55 |
| FCF / 淨利 | 0.23x | 1.75x | 0.41x | 1.44x |
| FCF margin | 0.5% | 6.7% | 2.0% | 7.5% |
| 營運資金變動 | -3.19 | 0.61 | -4.21 | 0.84 |

- FY26 FCF / NI 為 1.44x，雖高於 0.9 健康門檻，但品質存疑：FY26 營運資金變動中，應付帳款增加 12.67B 為主要來源，應收帳款增加 -7.02B、存貨增加 -3.99B 為抵銷。若扣除應付帳款增加，FY26 OCF 約 -1.5B、FCF 約 -4.1B（推算）。
- 季度 FCF：2026-07 季 0.99B（OCF 2.23B 減 Capex 1.24B）；2026-10 季由 TTM 反推約 -2.9B（推算）。
- 資本支出強度低：FY26 Capex / 營收 2.3%，FY25 為 2.8%；D&A 3.03B，Capex 與 D&A 大致相當，資本支出金額 3 年來約 2.6–3.0B 持平，未隨營收同步放大。

### 資產負債表
| 指標 (USD B) | FY26（2026-01） | 2026-07（季） |
|---|---|---|
| 現金及約當現金 | 11.53 | 11.57 |
| 總債務 | 31.50 | 34.47 |
| 淨債務 | 19.98 | 22.90 |
| 股東權益 | -2.47 | -1.43 |
| 流動資產 | 57.60 | 80.55 |
| 流動負債 | 63.27 | 83.70 |
| 流動比率（計算） | 0.91x | 0.96x |
| 存貨 | 10.44 | 21.29 |
| 應收帳款 | 17.59 | 22.92 |
| 應付帳款 | 33.63 | n/a |

- 淨債務 / EBITDA：FY26 以 normalized EBITDA 11.75B 計為 1.70x；FY25 為 2.11x。以 `info` TTM（totalDebt 38.56B、totalCash 13.55B、EBITDA 23.05B）計約 1.08x。
- 流動比率：`info.currentRatio` 為 1.049，quickRatio 0.594，但以季報計算 FY26 為 0.91x、2026-07 為 0.96x，兩者口徑不同，已併列。
- 負債權益比：股東權益為負，D/E **不適用**；每股帳面價值（`info.bookValue`）為 -0.72 USD。
- 存貨於 2026-01 至 2026-07 間由 10.44B 增至 21.29B（+104%），應收由 17.59B 增至 22.92B（+30%），營運資金壓力升高。

## Capital allocation & insider signal

### 資本配置
- 股份回購：FY26 6.40B（FY25 3.17B，+102%）；2026-07 季單季 3.81B。
- 股利：FY26 1.46B（FY25 1.28B，+14%）；股利覆蓋率以 FCF 計為 5.9x、以淨利計為 4.1x。`info.dividendRate` 2.52 USD、殖利率 0.84%、payout ratio 10.2%。
- 回購 + 股利合計 7.86B，約為 FY26 FCF 的 92%；同期淨借款（發債 15.00B 減還債 8.52B）為 +6.48B，回購有部分由舉債支應。
- 流通股數：普通股 674.7M（2025-07）→ 640.1M（2026-07），約 -5.1%。

### 內部人交易（過去約 6 個月，2026-07-06 至 2026-11-23）
- 共 150 筆紀錄，其中賣出 76 筆、買入 0 筆。
- 有金額紀錄（62 筆 `Value` 為 null 未計入）合計賣出約 1.02B USD，占市值 187.6B 的 **0.55%**。
- 其中 Silver Lake 相關主體（Partners IV、Partners V、SPV-2、Technology Investors IV/V）合計約 0.96B USD，占總額 94%；其餘為 CFO / 主要高管（Trizzino 21.1M、Kennedy 14.0M、Saavedra 13.1M、Rothberg 5.6M、Tunnell 2.8M 等）。
- 交易文字所載成交價最低為 USD 379，均高於現價 300.8。
- 紀錄中未見 CEO Michael Dell 之交易。
- 內部人持股比例 `heldPercentInsiders` 7.96%；機構持股 78.3%（3,050 家）。
- 空頭：short interest 12.25M 股，占流通股 4.2%，days to cover 1.15，屬低水準。

## Valuation

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| 股價（2026-12-11 收盤） | 300.8 USD | 前收 329.99；52 週區間 110.22–595.51 |
| 市值 | 187.6B USD | 以 implied shares 623.5M 計 |
| 企業價值 EV（yfinance） | 230.8B USD | `info.enterpriseValue` |
| trailing P/E | 12.7x | GAAP TTM EPS 23.72 |
| forward P/E | 8.6x | forward EPS 34.78 |
| 當年度 P/E | 10.1x | epsCurrentYear 29.88 |
| PEG | 0.54 | `info.pegRatio` |
| EV / EBITDA（TTM） | 10.0x | EBITDA TTM 23.05B |
| EV / 營收（TTM） | 1.29x | 營收 TTM 179.13B |
| P / S（TTM） | 1.05x | |
| P / FCF（TTM） | 36.5x | TTM FCF 5.14B（口徑存疑，見紅旗） |
| P / FCF（FY26） | 21.9x | FY26 FCF 8.55B |

- 股價位於 50 日均線（414.75）與 200 日均線（362.27）之下，較 52 週高點回落 49.5%。
- 同業中位數（sector median）：**DATA_UNAVAILABLE**，工具未提供產業基準，故無法做相對估值判斷。
- 分析師共識（`info` / `rec_summary`）：`recommendationMean` 1.86（買進）；目標價平均 477.24 USD（較現價 +58.7%），中位數 500、最高 700、最低 325（最低目標價仍高於現價）。
- 分析師人數：`numberOfAnalystOpinions` 為 25，但評級分布加總為 29（強買 5、買進 14、持有 10），口徑不一致。

## Key catalysts
- **最近一次財報（2026-11-24，Q3 FY27）**：EPS 9.45 vs 預估 6.59，超出 +43.5%。
- 過去三季 EPS 超預期幅度：2026-09-01 季 +43.1%（7.04 vs 4.92）、2026-05-28 季 +63.8%（4.86 vs 2.97）、2026-02-26 季 +10.7%（3.89 vs 3.51）。EPS 連續高於預估。
- 季度 YoY 成長加速：營收 2026-07 季 +57.7%，2026-10 季推算 +103%；淨利 2026-10 季推算 +266%。
- **下次財報日**：DATA_UNAVAILABLE（yfinance 之 2027-02-25 為估計值且晚於 as-of，依規定忽略）。
- **管理層指引（guidance）**：DATA_UNAVAILABLE（工具未提供指引數字）。
- **部門組合轉移**：DATA_UNAVAILABLE（工具未提供 ISG / CSG 營收金額）。
- 股利：最近一次除息 2026-10-20；下次除息 2027-01-19 晚於 as-of，忽略。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY26，USD B） | 113.54 | +18.8% | DATA_UNAVAILABLE | 成長回升 |
| 營收（2026-07 季，USD B） | 46.97 | +57.7% | DATA_UNAVAILABLE | 強 |
| 毛利率（FY26） | 20.0% | -2.2pt | DATA_UNAVAILABLE | 偏弱，持續壓縮 |
| 營業利益率（FY26） | 7.4% | +0.5pt | DATA_UNAVAILABLE | 中性偏升 |
| 淨利率（FY26） | 5.2% | +0.4pt | DATA_UNAVAILABLE | 中性 |
| ROE | n/m（權益為負） | n/a | DATA_UNAVAILABLE | 不適用 |
| ROA（TTM） | 10.9% | n/a | DATA_UNAVAILABLE | 尚可 |
| ROIC（推算，期末投入資本） | ≈24.8% | n/a | DATA_UNAVAILABLE | 高 |
| FCF / 淨利（FY26） | 1.44x | FY25 為 0.41x | DATA_UNAVAILABLE | 偏高，靠應付帳款 |
| FCF margin（FY26） | 7.5% | +5.6pt | DATA_UNAVAILABLE | 改善，但不穩 |
| 流動比率（FY26，計算） | 0.91x | FY25 為 0.78x | DATA_UNAVAILABLE | 偏弱 |
| 淨債務 / EBITDA（FY26） | 1.70x | FY25 為 2.11x | DATA_UNAVAILABLE | 中性 |
| 股東權益（FY26，USD B） | -2.47 | FY25 為 -1.48 | DATA_UNAVAILABLE | 紅旗 |
| 總債務（2026-07，USD B） | 34.47 | FY25 為 24.57（至 FY26 為 31.50） | DATA_UNAVAILABLE | 上升 |
| 股份回購（FY26，USD B） | 6.40 | +102% | DATA_UNAVAILABLE | 積極，部分舉債支應 |
| 股利覆蓋（FCF / 股利） | 5.9x | n/a | DATA_UNAVAILABLE | 健康 |
| 內部人交易（6 個月） | 淨賣 1.02B USD，買入 0 | n/a | DATA_UNAVAILABLE | 負面 |
| trailing P/E | 12.7x | n/a | DATA_UNAVAILABLE | 帳面便宜 |
| forward P/E | 8.6x | n/a | DATA_UNAVAILABLE | 帳面便宜 |
| EV / EBITDA（TTM） | 10.0x | n/a | DATA_UNAVAILABLE | 中性 |
| P / FCF（TTM） | 36.5x | n/a | DATA_UNAVAILABLE | 偏高 |
| P / S（TTM） | 1.05x | n/a | DATA_UNAVAILABLE | 中性 |
| 分析師平均目標價 upside | +58.7% | n/a | DATA_UNAVAILABLE | 共識偏多 |

## Red flags
- **股東權益為負**：FY26 -2.47B、2026-07 -1.43B，每股帳面價值 -0.72 USD；以回購消化股本為主要因素，帳面安全邊際薄。
- **FY26 現金流品質**：應付帳款增加 12.67B 為 OCF 主要來源，扣除後 FCF 約 -4.1B（推算）；應付帳款佔流動負債約 53%，供應商條件若轉弱，現金流壓力會很快放大。
- **營運資金快速膨脹**：存貨 2026-01 至 2026-07 間 +104%，應收 +30%；2026-10 季推算 FCF 約 -2.9B。
- **毛利率持續壓縮**：FY24 23.8% → FY26 20.0%；2026-04 季 17.7% 為近四季低點。
- **債務與回購並行**：總債務由 FY25 24.57B 升至 2026-07 34.47B，TTM 口徑 38.56B；FY26 淨舉債 6.48B 支應回購與股利。
- **內部人大額減持、零買入**：Silver Lake 相關主體約 0.96B USD 占賣出總額 94%；交易文字成交價至少 USD 379，高於現價 300.8。
- **股價走弱**：單日 -8.8%，較 52 週高點 -49.5%，跌破 50 日與 200 日均線。
- **治理風險分數高**：yfinance 的 `auditRisk`、`boardRisk`、`compensationRisk`、`shareHolderRightsRisk`、`overallRisk` 皆為 10（以本工具刻度為最高風險），來源與定義未驗證，僅供參考。
- **資料一致性問題（需下游注意）**：
  - EV 230.8B 與市值 + 總債務 − 現金（187.6 + 38.6 − 13.6 ≈ 212.6B）相差約 18.2B。
  - TTM FCF 5.14B 低於 FY26 FCF 8.55B，與 TTM OCF 15.44B 並存，隱含 TTM Capex 約 10.3B，與歷年 Capex 約 2.6B 不符。
  - `trailingEps` 23.72 為 GAAP 口徑，季度報告 EPS 加總為 25.24，口徑可能為 non-GAAP。
  - 市值以 implied shares 623.5M 計，`sharesOutstanding` 欄位為 305.6M；流通股數口徑需確認。
  - 分析師人數 25 與評級分布 29 不一致。

## 資料缺口（DATA_UNAVAILABLE）
- 產業中位數估值（sector median）與同業比較。
- ISG / CSG 部門營收與獲利。
- 管理層財測與指引數字。
- 下次財報正式日期（僅有晚於 as-of 之估計值，已忽略）。
- 2026-07 季應付帳款。
- 2025 年同期季度資料（Jan / Apr 2026 季之 YoY 無基期）。

FUNDAMENTALS REPORT COMPLETE
