# Fundamentals — ABBNY (ABB Ltd ADR) as of 2026-12-25

資料說明：財報為 USD（yfinance `financialCurrency` = USD），金額以 USD B / USD M 標示。最新已公布季度為 2026-09-30（FY26 Q3）；最新年報為 FY2025（2025-12-31）。股價為快取值，`regularMarketTime` 約為 2026-12-23 收盤，`cached_at` 為 2026-12-24。未見 2026-12-25 之後的資料。FY26 Q4 財報尚未公布。股票於 OTC Markets（PNK）掛牌，`tradeable: false`。

## Executive summary
ABB 的獲利與現金流品質良好：FY25 ROE 約 31%、TTM 自由現金流約 USD 4.91B（FCF / 淨利約 0.98），淨負債（自算）約 USD 2.18B、約 0.28x TTM EBITDA，財務體質穩健。估值以 trailing 計偏高（P/E 29.5x、P/FCF 約 30x、P/S 3.97x），以 consensus forward P/E 19.9x 計則接近中性，但 forward EPS 基礎與季度實績不一致，可信度低。Consensus 6 位分析師 recommendationMean 3.17（Hold），平均目標價 USD 92.12，較現價約 +13%。

## Revenue & profitability

**營收成長**
- 年度營收（USD B）：FY22 29.45 → FY23 32.24 → FY24 30.58 → FY25 33.22。
- 2022–2025 3 年 CAGR 約 4.1%。2021 年資料為 null，無法計算 4–5 年 CAGR。
- YoY：FY25 +8.6%；FY24 −5.1%；FY23 +9.5%。
- 最新季 FY26 Q3 營收 USD 9.70B，YoY +14.3%（Q3 FY25 為 USD 8.49B）。TTM 營收 USD 36.96B，與 info `totalRevenue` 一致。
- 分部營收：info 僅列出 Electrification / Motion / Automation 三大部門的文字描述，無分部營收數字，**分部組合 DATA_UNAVAILABLE**。

**獲利能力（年度）**

| 年度 | 毛利率 | 營業利益率 | 淨利率（歸屬普通股） | 標準化 EBITDA 利潤率 |
|---|---|---|---|---|
| FY22 | 33.0% | 11.6% | 8.4% | 16.2% |
| FY23 | 34.8% | 13.5% | 11.6% | 17.6% |
| FY24 | 39.2% | 15.5% | 12.9% | 19.0% |
| FY25 | 41.1% | 17.2% | 14.3% | 20.8% |

- 毛利率與營業利益率連續三年擴張，FY25 較 FY24 分別提升約 +1.8pp 與 +1.7pp。
- 營業利益 FY22 3.41B → FY25 5.73B，3 年 CAGR 約 18.9%；淨利（歸屬普通股）FY22 2.48B → FY25 4.73B，3 年 CAGR 約 24.2%（FY22 基期受非經常項目影響）。
- 最新季 FY26 Q3：毛利率 40.6%（Q3 FY25 為 41.2%，YoY −0.6pp）；營業利益 USD 1.86B（YoY +19.5%），營業利益率 19.1%（Q3 FY25 為 18.3%）。
- 淨利未跟上營業利益：Q3 FY26 歸屬普通股淨利 USD 1.18B，財報中 `Net Non Operating Interest Income Expense` 為 −USD 127M，`Interest Expense` 為 USD 168M（前後幾季僅 9–29M，且 Q3 FY25 為 24M），屬異常值，需追查。
- 季度 EPS（Yahoo 口徑）：Q4 FY25 0.70 → Q1 FY26 0.73 → Q2 FY26 0.68 → Q3 FY26 0.65，連續三季下滑；Q3 YoY 為 0.65 vs 0.69（−5.8%）。info `earningsGrowth` 為 −1.3%。

**ROE / ROIC**
- ROE：info `returnOnEquity` 31.3%；自算 FY25 淨利 4.73B / 平均權益 15.25B ≈ 31.0%。
- ROA（info）8.97%。
- ROIC（自算）：NOPAT = EBIT × (1 − 稅率)。FY25 EBIT 5.73B × (1 − 25.2%) ≈ 4.29B，除以平均 invested capital 22.88B，約 18.7%。FY24 約 16.9%，FY23 約 16.8%，呈上升趨勢。

## Cashflow & balance sheet

**現金流品質（USD B）**

| 項目 | FY22 | FY23 | FY24 | FY25 | TTM（至 FY26 Q3） |
|---|---|---|---|---|---|
| 營業現金流 | 1.29 | 4.29 | 4.68 | 5.47 | 5.99 |
| 資本支出（PPE） | 0.76 | 0.77 | 0.80 | 1.00 | 1.08 |
| 自由現金流 | 0.53 | 3.52 | 3.88 | 4.47 | 4.91 |
| FCF 利潤率 | 1.8% | 10.9% | 12.7% | 13.5% | 13.3% |
| FCF / 淨利（歸屬普通股） | 0.21 | 0.94 | 0.99 | 0.94 | 0.98 |

- FY22 OCF 與 FCF 極低，主因營運資金大幅流出（應收 −0.83B、存貨 −1.60B 等）。FY23 起恢復，FY23–FY25 FCF / 淨利均 ≥ 0.94，符合 > 0.9 的健康標準。
- info 的 `freeCashflow` 為 USD 2.04B，與季度加總（USD 4.91B）及年報（USD 4.47B）不一致，已以季度與年報自算值為準（見紅旗）。
- 營業現金流 / 淨利 FY25 約 1.16x。

**資產負債（USD B，除非標示）**

| 項目 | FY25（2025-12-31） | FY26 Q3（2026-09-30） |
|---|---|---|
| 現金與短期投資 | 6.62 | 6.29（現金 3.81 + 其他短期投資 2.48） |
| 總債務（含租賃） | 9.09 | 8.47（LT 7.06 + ST 1.42） |
| 淨負債（自算：債務 − 現金與短投） | 2.47 | 2.18 |
| 股東權益（歸屬母公司） | 16.09 | 16.59 |
| 總資產 | 44.89 | 47.44 |
| 流動比率 | 1.56 | 1.43 |
| 負債 / 權益 | 0.57 | 0.51 |
| 商譽＋無形資產 | 10.76 | 10.86 |
| 有形淨值（TBV） | 5.33 | 5.73 |
| 持有待售資產（current） | 3.56 | 4.03 |

- 淨負債約 USD 2.18B，TTM 標準化 EBITDA USD 7.80B（季度加總），淨負債 / EBITDA 約 0.28x。
- info `quickRatio` 0.81，`currentRatio` 1.427（可由 Q3 FY26 流動資產 27.69 / 流動負債 19.40 核對）。
- 利息保障倍數（FY25）：EBIT 5.73B / 利息費用 0.086B ≈ 67x。但 Q3 FY26 利息費用突增至 0.168B，需留意。
- 股東權益中商譽＋無形資產佔約 65%，有形淨值僅 USD 5.73B。
- 退休金負債（debt-like，FY25）：流動 1.71B + 非流動 0.55B；Q3 FY26 僅有非流動 0.60B 可得，流動部分 DATA_UNAVAILABLE。
- 持有待售資產由 FY25 的 3.56B 增至 Q3 FY26 的 4.03B，同期 Goodwill 由 9.64B 降至 9.76B（Q2 FY25 為 11.35B），顯示組合調整中。

## Capital allocation & insider signal

**資本配置（USD B）**
- 股利：FY22 1.70 → FY23 1.71 → FY24 1.77 → FY25 1.91（YoY +7.8%）。FY25 股利佔淨利約 40%，FCF 覆蓋倍數約 2.3x。
- info `dividendRate` 1.19（USD，ADR 每股），`payoutRatio` 0.432，`dividendYield` 1.51%（依 1.19 ÷ 現價 81.38 自算約 1.46%，兩者有差異）。`exDividendDate` 2026-03-24 已過，下一除息日 DATA_UNAVAILABLE。
- 買回：FY22 3.55（含大規模回購）→ FY23 1.26 → FY24 1.25 → FY25 1.50（YoY +20.2%）。FY26 前三季合計約 1.05（Q1 0.25、Q2 0.23、Q3 0.57）。
- FY25 股利＋買回合計 3.41B，約為 FCF 的 76%。
- 流通股數：普通股由 FY25 1,818.1M 減至 FY26 Q3 1,808.3M（約 −0.5%）。
- 資本支出：FY25 1.00B（佔營收 3.0%），YoY +25%；3 年 CAGR 約 9.5%。
- 併購 / 處置：FY25 收購支出 0.75B、出售事業 0.06B；Q3 FY26 收購 0.21B。

**內部人與機構持股**
- `insider`（近 6 個月）回傳空陣列，**無可用內部人交易資料，不視為零交易已確認**。
- info `heldPercentInsiders` 0.0%；`companyOfficers` 未列持股。
- `heldPercentInstitutions` 0.149%，institutionsCount 82。持股數字與一般大型權值股不符，應視為 OTC 掛牌 ADR 的資料偏差，代表性低。
- 前十大機構（2026-09-30）以 Northeast Investment Management 680,799 股最大，多數持股占比 < 0.001%。
- 空單：`sharesShort` 1.81M（資料日期為較早期），shortRatio 1.04。
- 市值相對內部人交易規模無法評估（無資料）。

## Valuation

以現價 USD 81.38（regularMarketPrice，快取值）與 1.802B 股（info `sharesOutstanding`）計算市值 USD 146.67B（與 info `marketCap` 一致）。

**自算企業價值（EV）**：市值 146.67 + 總債務 8.47 − 現金與短投 6.29 + 少數股東權益 0.48 ≈ **USD 149.3B**。

| 指標 | 數值 | 來源 / 備註 |
|---|---|---|
| Trailing P/E | 29.5x | info `trailingPE`；自算 146.67 / TTM 淨利 5.01 = 29.3x，一致 |
| Forward P/E | 19.9x | info `forwardPE`（forwardEps 4.08）；見紅旗，可信度低 |
| PEG | 1.3 | info `pegRatio` |
| EV / TTM 標準化 EBITDA | 約 19.1x | 自算 149.3 / 7.80；FY25 標準化 EBITDA 6.93 → 約 21.6x |
| EV / 營收（TTM） | 約 4.0x | 自算；info `enterpriseToRevenue` 16.0 不可用 |
| P / FCF（TTM） | 約 29.9x | 146.67 / 4.91；FCF 殖利率約 3.3% |
| P / S（TTM） | 3.97x | info `priceToSalesTrailing12Months` |
| P / B | 約 8.8x | 市值 146.67 / 權益 16.59；info `priceToBook` 35.5 不可用 |
| 股利殖利率 | 約 1.5% | 見上 |

**分析師共識**（info，6 位）：recommendationKey hold，recommendationMean 3.17；目標價平均 USD 92.12、中位 93.15、最高 114.94、最低 68.50，對現價分別為 +13.2%、+14.5%、+41.2%、−15.8%。52 週區間 USD 73.21–110.20，現價位於區間約 22% 位置（自算）；50 日均 82.90、200 日均 94.27。

**與產業中位數比較（估計值，非工具數據）**：電機設備大型股估計區間 — trailing P/E 約 25–30x、forward P/E 約 18–22x、EV/EBITDA 約 15–20x、P/FCF 約 25–30x、P/S 約 2–3x、P/B 約 3–5x。ABB 整體估值落在區間上緣，但基本面（ROE、毛利率、槓桿）優於估計中位數。

## Key catalysts
- **下一次財報**：yfinance 未提供下一次財報日期（`earningsTimestampStart` 為 2025-07-17，屬過期值）。**DATA_UNAVAILABLE**。以歷史公布時點推估，FY26 Q4 財報可能落在 2027 年 1 月底至 2 月初（2026-01-29、2025-01-30、2024-02-01 為歷史日期），僅為推估，非官方日期。
- **最近一次財報**：FY26 Q3，2026-10-20（盤前）。EPS 報 0.65，Yahoo 列示估計為 1.40（−53.7% surprise）。1.40 的估計值與同期其他季度（0.68–0.78）差距過大，疑為口徑不一致（GAAP 與 adjusted 混用），本報告不以此作為結論依據。
- **EPS surprise 歷史**：近 8 季 4 勝 4 負；最近 3 季（Q1 FY26 −6.6%、Q2 FY26 −4.9%、Q3 FY26 −53.7%）皆為負向 surprise。Q4 FY25 為 +14.3%。
- **公司指引（guidance）**：工具未提供，**DATA_UNAVAILABLE**。
- **組合調整**：持有待售資產增加、商譽下降，`info` 與財報未說明處置項目。外部背景（未經工具驗證）：ABB 曾於 2025 年 10 月宣布出售機器人事業（Robotics）予 SoftBank，若屬實，可能與本季持有待售資產與非持續營運損益相關，需以官方公告確認。此點對 robotics 題材判讀重要。
- **股利**：目前年化 USD 1.19 / ADR；下一次除息日 DATA_UNAVAILABLE。

## Metrics table

金額單位：USD B（除非標示 USD M）。「Sector median」為估計值，非工具數據。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY25，USD B） | 33.22 | +8.6% | 無估計 | 成長溫和，3Y CAGR 4.1% |
| 營收（TTM，USD B） | 36.96 | Q3 +14.3% | 無估計 | 近期加速 |
| 毛利率（FY25） | 41.1% | +1.8pp | 30–35% | 優於 |
| 營業利益率（FY25） | 17.2% | +1.7pp | 12–15% | 優於 |
| 淨利率（TTM，歸屬普通股） | 13.6% | — | 8–12% | 優於 |
| ROE（info） | 31.3% | — | 12–15% | 優於（槓桿因素需留意） |
| ROIC（自算，FY25） | 18.7% | +1.8pp | 10–12% | 優於 |
| 營業現金流（FY25，USD B） | 5.47 | +17.0% | 無估計 | 成長良好 |
| 自由現金流（TTM，USD B） | 4.91 | — | 無估計 | 強 |
| FCF 利潤率（TTM） | 13.3% | — | 8–10% | 優於 |
| FCF / 淨利（FY25） | 0.94 | — | ≥0.9 健康 | 合格，邊緣 |
| 資本支出（FY25，USD B） | 1.00 | +25.3% | 佔營收 2–4% | 中性（投資上升） |
| 淨負債（Q3 FY26，USD B，自算） | 2.18 | 較 FY25 −0.29 | 無估計 | 穩健 |
| 淨負債 / TTM EBITDA | 0.28x | — | 1.0–1.5x | 優於 |
| 流動比率（Q3 FY26） | 1.43 | FY25 1.56 | 約 1.5x | 中性 |
| 負債 / 權益（Q3 FY26） | 0.51 | FY25 0.57 | 0.5–0.8x | 中性 |
| 有形淨值（Q3 FY26，USD B） | 5.73 | FY25 5.33 | 無估計 | 商譽佔權益約 65%，偏弱 |
| 股利（FY25，USD B） | 1.91 | +7.8% | 無估計 | 覆蓋良好（FCF 約 2.3x） |
| 股利殖利率 | 約 1.5% | — | 約 1.5–2% | 中性 |
| 買回（FY25，USD B） | 1.50 | +20.2% | 無估計 | 股數微降（約 −0.5%） |
| Trailing P/E | 29.5x | — | 25–30x | 中性偏高 |
| Forward P/E（consensus） | 19.9x | — | 18–22x | 中性（可信度低） |
| EV / TTM EBITDA（自算） | 約 19.1x | — | 15–20x | 中性偏高 |
| P / FCF（TTM） | 約 29.9x | — | 25–30x | 中性偏高 |
| P / S（TTM） | 3.97x | — | 2–3x | 偏高 |
| P / B（自算） | 約 8.8x | — | 3–5x | 偏高 |
| 分析師平均目標價 | USD 92.12（+13.2%） | — | 無估計 | Hold 共識 |
| 內部人交易（6 個月） | DATA_UNAVAILABLE（空陣列） | — | 無估計 | 無法判讀 |
| 最近季 EPS（Q3 FY26） | 0.65 | −5.8% | 無估計 | 連續三季下滑 |

## Red flags
- **info 企業價值異常**：`enterpriseValue` USD 591.4B 約為市值 4 倍，`enterpriseToEbitda` 80.2x 與 `enterpriseToRevenue` 16.0x 均不合理。本報告改以自算 EV（約 149.3B）計算，info 數值不採用。
- **info 股價淨值比異常**：`priceToBook` 35.5、`bookValue` USD 2.29，與權益 / 股數（16.59 / 1.81 ≈ USD 9.17）不符。P/B 以自算 8.8x 為準。
- **info 自由現金流不一致**：`freeCashflow` USD 2.04B 與季度加總 4.91B、年報 4.47B 不符。
- **info 淨負債不一致**：`Net Debt` 行列示 3.81B（2026-09-30），與總債務 8.47B 減現金 6.29B（2.18B）不符。
- **floatShares 異常**：`floatShares` 7.23B 高於 `sharesOutstanding` 1.80B，不合理。`totalCashPerShare` 0.869 亦由此推算，不可用。
- **Forward EPS 與季度實績不一致**：`forwardEps` 4.08、`epsCurrentYear` 3.92，但 FY26 前三季報告 EPS 合計僅 2.06（0.73 + 0.68 + 0.65），隱含 Q4 需約 1.86，與近季 0.65–0.73 水準不符。可能為 consensus 與報告 EPS 的口徑差異（GAAP 與 adjusted）。Forward P/E 19.9x 僅供參考。
- **財報利息費用異常**：Q3 FY26 利息費用 168M，為 Q1 + Q2 FY26 合計（38M）的 4 倍以上，亦較 Q3 FY25 的 24M 高出約 7 倍；同期 Q3 淨利較 Q1 下滑約 11%，需追查原因。
- **季度欄位對齊疑慮**：季度資產負債表與現金流表有大量 null 位移（例如 2025-09-30 與 2025-06-30 欄位錯位），部分季度數字取自其他欄位，已以加總檢核，但仍有不確定性。
- **商譽與無形資產佔權益約 65%**，有形淨值薄，若發生減損，權益會明顯縮減。
- **持有待售資產增加**（3.56B → 4.03B）且處置細節工具未提供，需以官方公告確認。
- **OTC 掛牌與流動性**：ABBNY 為 OTC Markets（PNK）報價，`tradeable: false`，平均日成交量約 30.6 萬股（3 個月）。ADR 與 Swiss 本地股之價差與流動性風險需由交易員自行評估。
- **機構與內部人持股資料不可用**：機構持股 0.15%、內部人 0%，與權值股不符，不應用於判斷籌碼結構。
- **價格為快取值**：`quote_source` 為 cache，價格時點約 2026-12-23，非即時報價。
- **無分部營收與指引資料**：無法驗證 robotics 相關業務的營收占比與成長貢獻，DATA_UNAVAILABLE。
- 本報告未執行 `pipeline/tools/ta`（技術分析不在本階段範圍）。

FUNDAMENTALS REPORT COMPLETE
