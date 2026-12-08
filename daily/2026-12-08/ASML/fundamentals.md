# Fundamentals — ASML as of 2026-12-08

資料說明: 價格與市值取自 `pipeline/tools/yf ASML info / fast_info` (repo cache, cached_at 2026-12-08T07:18Z, 最新收盤為 2026-12-07)。財報取自 annual / quarterly 端點, 最新季為 2026-09-30 (Q3 2026)。2026-12-08 之後的資料一律視為未知, 本次未見超出此日期之資料。幣別: 財報為 EUR (financialCurrency = EUR), 股價為 USD (NYSE/NMS 美股 ADR 行情)。本報告財務金額統一以 B EUR (十億歐元) 表示, 價格與市值以 USD 表示, 所有表格欄位已標註單位。本次 session 無 WebSearch 工具, 新聞與指引僅能引用工具資料 (財報、EPS surprise、分析師共識), 未獨立驗證的外部新聞不作為數字依據。

## Executive summary
ASML 財務體質屬於極強等級: 2025 年淨利率 29.4%、FCF/NI 1.15、Q3 2026 end 淨現金約 10.8B EUR, 且 2026 Q3 單季營收 11.66B EUR 年增 55.2%, EPS 較共識超出 9.9%。估值方面, trailing P/E 32.8x 偏高, forward P/E 21.0x 與 TTM FCF 推算 P/FCF 約 21x 相對合理, 但股價較 52 週高點 (1999.96 USD) 回落 33.3%、位於 50/200 日均線之下, 市場對 2027 年以後的成長與出口管制風險定價仍有分歧。整體結論: 財務健康度為強, 估值依 earnings 與 FCF 口徑而異, 需注意 yfinance 部分估值欄位單位錯誤 (詳見 Red flags)。

## Revenue & profitability

**年度趨勢 (B EUR)**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 | 淨利 |
|---|---|---|---|---|---|---|
| 2022 | 21.17 | n/a | 50.5% | 30.7% | 26.6% | 5.62 |
| 2023 | 27.56 | +30.2% | 51.3% | 32.8% | 28.4% | 7.84 |
| 2024 | 28.26 | +2.6% | 51.3% | 31.9% | 26.8% | 7.57 |
| 2025 | 32.67 | +15.6% | 52.8% | 34.6% | 29.4% | 9.61 |

- 3 年營收 CAGR (2022 至 2025): 15.6%。淨利 CAGR (2022 至 2025): 19.5%。yfinance 年報僅有 2022 以後資料, 無法計算 5 年 CAGR (2021 為 null)。
- 毛利率與營業利益率呈持續擴張趨勢, 2025 營業利益率 34.6% 為本次資料區間最高。研發支出 2025 為 4.70B EUR, 占營收 14.4% (2024 為 15.2%), 研發占比下降但絕對金額仍增加。

**單季趨勢 (B EUR)**

| 季度 | 營收 | 毛利率 | 營業利益率 | 淨利率 | 淨利 |
|---|---|---|---|---|---|
| Q3 2025 | 7.52 | 51.6% | 32.8% | 28.3% | 2.12 |
| Q4 2025 | 9.72 | 52.2% | 35.3% | 29.2% | 2.84 |
| Q1 2026 | 8.77 | 53.0% | 36.0% | 31.4% | 2.76 |
| Q2 2026 | 9.33 | 54.0% | 37.1% | 31.3% | 2.92 |
| Q3 2026 | 11.66 | 57.4% | 44.4% | 42.5% | 4.96 |

- Q3 2026 營收 11.66B EUR, 年增 55.2%; 淨利 4.96B EUR, 年增 133.5%。TTM (Q4 2025 至 Q3 2026) 營收 39.47B EUR, 淨利 13.47B EUR (淨利率 34.1%), 與 yfinance info 的 totalRevenue 與 netIncomeToCommon 吻合。
- Q3 2026 毛利率與淨利率單季跳升 (淨利率由 Q2 的 31.3% 升至 42.5%), 幅度明顯大於前幾季趨勢。Q3 營業外有 pretax 57.51B EUR 高於營業利益 51.73B EUR, 差額主要來自利息收入與權益法投資損益, 而 Q3 另有 operating gains/losses -6.52 (權益法投資損失)。yfinance 未提供 2026 季度的 unusual items 拆解, 此單季高點是否含一次性項目無法由工具確認。
- 2026 Q3 EPS: 實際 11.82 vs 共識 10.76, surprise +9.86% (yfinance earnings_dates; EPS 單位依 yfinance 原始資料, 未標註幣別)。

**ROE / ROIC**
- ROE 65.6%、ROA 18.3% (yfinance info, TTM 口徑)。
- ROIC (2025 年推算): NOPAT = 營業利益 11.30B × (1 − 稅率 17.7%) = 9.30B EUR; 投入資本 (ex-cash) = 股東權益 19.61B + 總負債 4.39B − 現金與短期投資 13.32B = 10.68B EUR; ROIC ≈ 8.7%。此口徑會因大量客戶預付款 (deferred revenue) 被計為負債而低估 ROIC, 實際經營資本報酬應高於此值; 因此僅作為保守參考, 不作為精確數字。

**分部與地區**: yfinance longBusinessSummary 僅列出產品線 (EUV、DUV、metrology、inspection、服務) 與營運地區, 無分部營收占比數字, 本報告 segment mix 與地區占比皆為 n/a。

## Cashflow & balance sheet

**現金流 (B EUR)**

| 年度 | OCF | 資本支出 | FCF | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| 2022 | 8.49 | 1.32 | 7.17 | 33.8% | 1.27 |
| 2023 | 5.44 | 2.20 | 3.25 | 11.8% | 0.41 |
| 2024 | 11.17 | 2.08 | 9.08 | 32.1% | 1.20 |
| 2025 | 12.66 | 1.63 | 11.03 | 33.8% | 1.15 |

- 2023 年 FCF/NI 僅 0.41, 原因是應收、存貨與預付款項目之營運資金大幅變動 (2023 年 Change In Working Capital 約 −3.66B EUR); 2024 年後回到 1.15 至 1.20 區間, 符合 >0.9 的健康標準。
- TTM FCF 有兩個口徑差異, 必須註明: (1) 由 quarterly_cf 加總 (Q4 2025 至 Q3 2026 的 FCF 為 109.40 / −26.08 / 13.17 / 113.50 億 EUR, 即 20.99B EUR), 對應 TTM FCF/NI 約 1.56; (2) yfinance info freeCashflow 為 10.37B EUR (FCF/NI 約 0.77)。兩者差距主要在 Q3 2026: 單季 OCF 11.80B EUR 中 Change In Working Capital 達 +7.01B EUR, 同期非流動 deferred revenue 由 Q2 的 3.57B 跳升至 9.30B EUR, 顯示 Q3 現金流包含大額客戶預付款 (timing 性質)。因此 TTM FCF 的品質需保守看待, 2025 年全年 FCF 11.03B 為較穩定的基準。
- FCF 利潤率 2025 為 33.8%, 與 2022 年相同水準。SBC 2025 為 0.20B EUR, 占營收 0.6%, 對 FCF 稀釋影響低。

**資產負債表**

| 項目 (B EUR) | 2025-12-31 | 2026-09-30 (Q3) | 說明 |
|---|---|---|---|
| 現金與短期投資 | 13.32 | 12.74 | Q3 含 ST investments 4.70 |
| 總負債 (有息債務) | 4.39 | 1.96 | 2026 Q3 全為長期債 |
| 淨現金 | 8.93 | 10.77 | 淨現金擴大 |
| 股東權益 | 19.61 | 22.06 | |
| 總資產 | 50.57 | 58.98 | Q3 較 Q2 (50.22) 大增 |
| 流動比率 | 1.26 | 1.49 | 流動資產 37.03 / 流動負債 24.90 (Q3) |
| D/E | 0.22 | 0.09 | 有息債務 / 股東權益 |
| 速動比率 (quick ratio) | 0.93 | n/a | yfinance info 欄位 |

- 2025 年底流動比率 1.26 由 balance_sheet 直接計算 (流動資產 30.62 / 流動負債 24.26); yfinance info 之 currentRatio 1.487 對應 2026 Q3。
- yfinance info 之 debtToEquity 為 8.897, 單位為百分比, 換算 D/E = 0.089, 與 Q3 計算一致。
- 2026 Q3 非流動 deferred revenue 9.30B EUR (2025 年底為 3.37B EUR), 是營運資金中客戶預付款增加的主要來源, 屬於負債端, 非財務性借款。

## Capital allocation & insider signal

**資本配置 (B EUR)**
- 2025 年股票回購 5.95B EUR, 現金股利 2.55B EUR, 合計 8.50B EUR, 占 2025 FCF 77%。
- 股利覆蓋: NI / 股利 = 3.8x; FCF / 股利 = 4.3x。yfinance payoutRatio 22.3%。
- 2026 年前三季 (Q1 至 Q3) 股票回購 6.15B EUR (已超過 2025 全年 5.95B), 股利 2.38B EUR, 合計 8.52B EUR; 同期 FCF 加總 10.06B EUR, 覆蓋比 1.18x (回購 + 股利 / FCF 約 85%)。
- 流通股數 Q3 2026 為 385.4M 股 (2025 年底發行股數約 388M), 年內淨減少約 0.7%。
- 資本支出趨勢: 2022 1.32B → 2023 2.20B → 2024 2.08B → 2025 1.63B, 2025 資本支出占營收 5.0% (2024 為 7.4%), 資本密集度下降。
- 股利: yfinance info 顯示 dividendYield 0.70%、dividendRate 9.31 USD, 但 trailingAnnualDividendRate 為 7.50 USD, 兩者不一致; 以 dividendYield 0.70% 為參考。最近一次除息日 2026-10-27 已過。

**內部人交易 (6 個月)**
- yfinance insider 端點回傳空陣列 (6 個月內無可見交易紀錄)。heldPercentInsiders 為 0.009%。淨買賣金額為 0, 相對市值 514.0B USD 比例為 0%。本端點資料來自 repo cache, 不確定是否涵蓋最新 Form 4 申報。
- 機構持股: yfinance heldPercentInstitutions 19.96% (institutionsCount 2,996)。最大持有人 FMR, LLC 持股 1.54% (2026-09-30 申報), 較前期增加 9.2%; Fisher Asset Management 1.25%, +2.1%; Capital World Investors 0.88%, −8.1%; Invesco 0.72%, −11.1%。
- 空單: sharesShort 1.53M 股, 占流通股 0.4%, 空單壓力低。

## Valuation

**價格基準**: 1333.57 USD (2026-12-07 收盤, regularMarketChange +10.22, +0.77%); 市值 513.98B USD; 流通股 385.4M。

| 估值指標 | yfinance 原始值 | 修正 / 推算值 | 說明 |
|---|---|---|---|
| Trailing P/E | 32.8x | 32.8x | 價格 / TTM EPS 40.64 USD |
| Forward P/E | 21.0x | 21.0x | 價格 / forward EPS 63.40 USD |
| PEG | 1.56 | 1.56 | yfinance 原始值 |
| P/S (TTM) | 13.0x | 約 11.2x | yfinance 以 USD 市值除以 EUR 營收, 單位不一致; 以 EUR/USD 約 1.16 (推算) 修正 |
| EV/EBITDA | 1753.4x | 約 26.7x | yfinance enterpriseValue 28.4 兆為錯誤單位; 修正 EV ≈ 501.5B USD, TTM EBITDA 16.18B EUR ≈ 18.8B USD |
| P/FCF (TTM) | n/a | 約 21.1x | 市值 / TTM FCF 20.99B EUR (quarterly 加總); 若用 yfinance freeCashflow 10.37B EUR 則為約 42.7x |
| P/B | 1145.1x | 約 2.0x | yfinance bookValue 1.16 與 priceToBook 無效; 以股東權益 22.06B EUR / 385.4M 股 ≈ 572 EUR/股 ≈ 666 USD 計算 |

- 分析師共識 (16 位, yfinance): recommendationMean 1.37 (strong_buy 區間)。目標價平均 2080.64 USD (較現價 +56.0%)、中位數 2157.39 USD (+61.8%)、最低 841.37 USD (−36.9%)、最高 2859.62 USD (+114.4%)。
- 股價位置: 52 週高 1999.96 USD (現價 −33.3%)、52 週低 1010.01 USD (現價 +32.0%)、50 日均線 1564.66 USD (現價 −14.8%)、200 日均線 1597.24 USD (現價 −16.5%)。52 週報酬 +18.2%, S&P 500 同期 +6.6%。
- 相對同業中位數 (估計, 本次無工具提供產業中位數): 半導體設備產業 trailing P/E 約 25x、forward P/E 約 20x、EV/EBITDA 約 18x、P/S 約 5x、P/FCF 約 25x。ASML 在 trailing P/E 與 P/S 上高於估計中位數, forward P/E 與 P/FCF 則接近或略低於中位數。

## Key catalysts

- 下次財報: 2027-01-27 (yfinance earnings_dates), 共識 EPS 15.39 (yfinance 原始單位)。屬 2025 年度後的 Q4 2026 財報。
- 上一季 (Q3 2026, 2026-10-14) 營收 11.66B EUR 創單季新高, EPS 超出共識 9.9%。近 8 季 EPS surprise: +1.6%、+3.7%、+12.4%、+2.1%、−2.7%、+8.0%、+9.1%、+9.9%, 8 季中 7 季超出共識。
- 指引與訂單: 本次工具資料未提供公司官方 guidance 數字, 無法引用具體 2027 年營收指引。同日 daily/2026-12-08/ASML/news.md (另一 agent 之 WebSearch 摘要) 提及 2026 年銷售預測上修、2027 年產能已大部分被訂購等訊息, 但本報告未能獨立驗證, 不以此作為數字依據。
- 政策風險: 同一份 news.md 提及美國 MATCH Act 相關 DUV 出口限制草案 (未確認是否通過), 若落實將影響對中國的 DUV 浸潤式機台出口。本次工具資料無中國營收占比數字, 中國占比為 n/a。
- 估值與財報間的節奏: 下一季財報前, 市場焦點將放在 Q4 2026 的 FCF 是否延續 Q3 預付款的高水位, 以及 2027 年 WFE 成長的可見度。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (B EUR, 2025 年度) | 32.67 | +15.6% | n/a | 成長穩健 |
| 營收 (B EUR, Q3 2026 單季) | 11.66 | +55.2% | n/a | 強 |
| 毛利率 (2025 年度) | 52.8% | +1.5 pt | 約 45% | 優於同業 |
| 營業利益率 (2025 年度) | 34.6% | +2.7 pt | 約 20% | 優於同業 |
| 淨利率 (TTM) | 34.1% | n/a | 約 18% | 優於同業 |
| ROE (TTM, yfinance) | 65.6% | n/a | 約 15% | 強 |
| ROIC (2025 年推算, ex-cash) | 8.7% | n/a | 約 10% | 偏低 (預付款口徑影響) |
| FCF 利潤率 (2025 年度) | 33.8% | +1.7 pt | 約 15% | 強 |
| FCF / NI (2025 年度) | 1.15 | n/a | 約 0.9 | 健康 |
| FCF (TTM, quarterly 加總, B EUR) | 20.99 | n/a | n/a | 受預付款影響, 需保守 |
| 淨現金 (2026-09-30, B EUR) | 10.77 | 2025 年底 8.93 | n/a | 強 |
| 流動比率 (2026-09-30) | 1.49 | 2025 年底 1.26 | 約 2.0 | 合格 |
| D/E (2026-09-30) | 0.09 | 2025 年底 0.22 | 約 0.3 | 強 |
| 股利覆蓋 (FCF / 股利, 2025) | 4.3x | n/a | 約 2.5x | 強 |
| 2026 年前三季回購 + 股利 / FCF | 85% | n/a | 約 60% | 中性 |
| 資本支出 / 營收 (2025) | 5.0% | −2.4 pt | 約 4% | 中性 |
| 內部人淨交易 (6 個月) | 0 | n/a | n/a | 中性 (無資料) |
| Trailing P/E | 32.8x | n/a | 約 25x | 偏高 |
| Forward P/E | 21.0x | n/a | 約 20x | 接近中位數 |
| P/S (TTM, 修正後) | 約 11.2x | n/a | 約 5x | 偏高 |
| EV/EBITDA (修正後) | 約 26.7x | n/a | 約 18x | 偏高 |
| P/FCF (TTM) | 約 21.1x | n/a | 約 25x | 合理 |
| P/B (修正後) | 約 2.0x | n/a | 約 4x | 合理 |
| 分析師平均目標價 vs 現價 | +56.0% | n/a | n/a | 共識偏多 |
| 52 週股價位置 (相對高點) | −33.3% | 52 週 +18.2% | n/a | 技術面偏弱 |

Sector median 欄位均為估計值, 無工具來源, 僅供量級比較。

## Red flags
- 單季跳升可持續性: Q3 2026 毛利率 57.4%、淨利率 42.5%, 較 Q2 同時大幅躍升。yfinance 未提供單季一次性項目拆解, 無法確認是否含非經常性收益, 後續季度是否延續需觀察。
- TTM FCF 口徑不一: quarterly 加總 20.99B EUR vs yfinance freeCashflow 10.37B EUR, 差距約 2 倍。Q3 單季 OCF 含約 7.0B EUR 營運資金貢獻與非流動 deferred revenue 由 3.57B 跳升至 9.30B EUR, 現金流品質需依賴客戶預付款節奏。
- 估值單位錯誤風險: yfinance 之 enterpriseToEbitda (1753x)、priceToBook (1145x)、bookValue (1.16)、P/S (13.0x, USD 市值除 EUR 營收) 均為資料源問題, 不應直接引用於下游決策。
- 股價技術面偏弱: 現價低於 50 日與 200 日均線, 距 52 週高點 −33.3%, 3 個月報酬 −24.4%、6 個月報酬 −23.8% (依 market.md 同日資料, 此處以 info 之均線為準)。股價與基本面背離 (財報高成長, 股價回落) 需解釋。
- 政策與地區集中風險: 出口管制草案 (DUV 浸潤式機台) 若落實, 中國營收占比 (本次工具未提供) 可能受衝擊。
- 股利欄位不一致: dividendRate 9.31 USD 與 trailingAnnualDividendRate 7.50 USD 不符, 股利殖利率以 0.70% 為參考, 但不能直接確認未來配息。
- 資料缺口: 分部營收、地區營收、客戶集中度、訂單積壓 (backlog) 與公司正式 guidance 數字在本次工具資料中皆為 n/a。內部人交易資料為空陣列, 無法判斷是否真正無交易或資料未更新。

FUNDAMENTALS REPORT COMPLETE
