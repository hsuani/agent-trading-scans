# Fundamentals — ISRG as of 2026-12-04

資料說明：價格取自 2026-12-02 收盤（regularMarketTime 換算），為 as-of 日前最近可得交易日；未發現 2026-12-04 之後的資料。yfinance 之 Yahoo cookie/crumb 取得失敗，部分欄位來自 repo cache（fast_info 來源為 cache）。金額單位：USD（B = 十億美元、M = 百萬美元）。ISRG 為美股，無 億 單位。

## Executive summary

ISRG 財務體質極佳：截至 2026-09-30 無借款紀錄、現金與短期投資 USD 4.04B，TTM 營收 USD 11.58B（Q3 2026 YoY +21.7%），TTM 營運現金流 USD 4.09B、FCF 約 USD 3.60B。估值仍屬偏高：以非 GAAP TTM EPS 約 10.83 計算 P/E 約 38.8x，forward P/E 33.7x，EV/EBITDA 31.7x，明顯高於醫療器材同業估計中位數，且股價較 52 週高點回落 30.4%。另需留意 Q3 2026 出現 USD 450M 未揭露原因之特殊費用、回購金額已超過 FCF，以及內部人 6 個月內淨賣出約 USD 25.0M。

## Revenue & profitability

**營收趨勢（annual, USD M）**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 | GAAP 稀釋 EPS |
|---|---|---|---|---|---|---|
| FY2022 | 6,222.2 | n/a | 67.4% | 25.3% | 21.3% | 3.65 |
| FY2023 | 7,124.1 | +14.5% | 66.4% | 24.8% | 25.2% | 5.03 |
| FY2024 | 8,352.1 | +17.2% | 67.5% | 28.1% | 27.8% | 6.42 |
| FY2025 | 10,064.7 | +20.5% | 66.0% | 29.3% | 28.4% | 7.87 |

- 3 年 CAGR（FY2022–FY2025）：營收 17.4%、淨利 29.3%、GAAP EPS 29.2%。yfinance 僅提供 4 個年度資料點，5 年 CAGR 為 DATA_UNAVAILABLE。
- 營收成長呈加速：FY2023 +14.5% → FY2025 +20.5%。

**季度趨勢（quarterly, USD M）**

| 季度 | 營收 | 毛利率 | GAAP 營業利益 | 營業利益率（GAAP） | 淨利 | GAAP 稀釋 EPS |
|---|---|---|---|---|---|---|
| 2025-Q3 | 2,505.1 | 66.4% | 759.7 | 30.3% | 704.4 | 1.95 |
| 2025-Q4 | 2,866.2 | 66.4% | 864.3 | 30.2% | 794.8 | 2.21 |
| 2026-Q1 | 2,770.8 | 66.0% | 855.3 | 30.9% | 821.5 | 2.28 |
| 2026-Q2 | 2,892.3 | 67.8% | 971.9 | 33.6% | 818.1 | 2.29 |
| 2026-Q3 | 3,048.7 | 68.4% | 592.6 | 19.4% | 522.8 | 1.49 |

- Q3 2026 營收 USD 3,048.7M，YoY +21.7%；季度資料僅涵蓋 2025-Q3 起，無法確認更早季度之成長連續性。
- Q3 2026 GAAP 營業利益 USD 592.6M，但 yfinance 同時列出 Total Unusual Items USD -450.0M（Other Special Charges +450.0M，Tax Effect -96.75M）。剔除此項後營業利益約 USD 1,042.6M（營業利益率 34.2%），與 Q2 2026 持平。**特殊費用之性質與來源 yfinance 未揭露，為 DATA_UNAVAILABLE。**
- Q3 2026 非 GAAP EPS 為 3.00（earnings_dates，Reported EPS），GAAP 稀釋 EPS 為 1.49；兩者差距（約 1.5 美元）無法僅由 USD 450M 特殊費用對帳（以 351.6M 稀釋股數推算約 1.00 美元），此差異來源 DATA_UNAVAILABLE，需於後續研究中向官方公告查核。

**TTM 指標（derived from quarterly sum，USD M）**
- TTM 營收 11,578.0（與 info totalRevenue 11,578.0 一致）。
- TTM 毛利 7,779.5（季度加總）；info grossProfits 為 7,715.8，兩者差 63.7M，毛利率分別為 67.2% 與 66.6%。
- TTM EBITDA：季度加總 4,599.0；info ebitda 為 4,470.7。兩來源定義不同，本報告 EV/EBITDA 採 info 之 31.7x。
- TTM 淨利（netIncomeToCommon）2,957.2，淨利率 25.5%。

**ROE / ROIC**
- ROE：info returnOnEquity 17.9%；FY2025 以淨利 / 期末股東權益推算 16.0%（2,856.0 / 17,824.0）。FY2024 同口徑為 14.1%。
- ROIC（derived, FY2025）：NOPAT = EBIT 2,945.5 × (1 - 稅率 13.1%) ≈ 2,559.7；含現金之投入資本 17,824.0 → ROIC ≈ 14.4%；扣除現金與短期投資後（17,824.0 - 5,934.9）→ ROIC ≈ 21.5%。

**業務組成**：longBusinessSummary 提及 da Vinci 手術系統、Ion 內視鏡系統、器械與耗材、服務與數位化產品，但 yfinance 未提供分部營收，**segment mix 為 DATA_UNAVAILABLE**。手術量（procedure volume）、裝機量（installed base）與管理層財測（guidance）亦不在工具輸出中，均為 DATA_UNAVAILABLE。

## Cashflow & balance sheet

**現金流（annual, USD M）**

| 年度 | 營業現金流 | 資本支出 | FCF | FCF 利潤率 | FCF / NI | SBC | SBC / 營收 |
|---|---|---|---|---|---|---|---|
| FY2022 | 1,490.8 | 532.4 | 958.4 | 15.4% | 0.72 | 513.2 | 8.2% |
| FY2023 | 1,813.8 | 1,064.2 | 749.6 | 10.5% | 0.42 | 592.8 | 8.3% |
| FY2024 | 2,415.0 | 1,111.2 | 1,303.8 | 15.6% | 0.56 | 676.8 | 8.1% |
| FY2025 | 3,030.5 | 539.8 | 2,490.7 | 24.7% | 0.87 | 788.2 | 7.8% |
| TTM（至 2026-Q3） | 4,089.5 | 491.5 | 3,598.0 | 31.1% | 1.22 | 835.3 | 7.2% |

- FCF / NI：FY2025 為 0.87，低於 0.9 健康門檻，但較 FY2022–FY2024 明顯改善；TTM 為 1.22。
- TTM FCF 扣除 SBC 後約 USD 2,762.7M，較「FCF」口徑保守。
- info freeCashflow 為 3,434.8M（Yahoo 口徑，與季度加總相差約 163M），本報告以季度加總為主。
- 營運現金流與 FCF 於 2025 年起明顯放大，主要來自營收與利潤成長；FY2025 存貨增加 1,063.4M、應收增加 301.7M，營運資金仍在吸收現金。

**資產負債表（USD M）**

| 項目 | FY2025-12-31 | 2026-Q3（09-30） | 2025-Q3（09-30） | YoY |
|---|---|---|---|---|
| 現金 + 短期投資 | 5,934.9 | 4,042.5 | 4,908.8 | -17.7% |
| 總借款 | n/a（yfinance 未列示；info totalDebt = 0） | 0（info totalDebt） | n/a | — |
| 淨現金 | 約 5,934.9 | 約 4,042.5 | 約 4,908.8 | — |
| 總資產 | 20,458.7 | 19,349.1 | 19,351.8 | 0.0% |
| 流動資產 | 9,779.5 | 8,428.3 | 8,525.3 | -1.1% |
| 流動負債 | 2,006.2 | 2,533.0 | 1,803.2 | +40.5% |
| 總負債 | 2,517.0 | 3,231.3 | 2,309.7 | +39.9% |
| 股東權益 | 17,824.0 | 15,986.2 | 16,929.7 | -5.6% |
| 存貨 | 1,840.0 | 2,128.2 | 1,781.9 | +19.4% |
| 流動比率（current ratio） | 4.87 | 3.33 | 4.73 | 下降 |

- 流動比率 Q3 2026 為 3.33（info currentRatio 3.327），速動比率 2.32（info quickRatio 2.316）。
- 負債 / 權益：0（無借款）。租賃負債等 lease 相關明細 DATA_UNAVAILABLE。
- 流動負債 YoY +40.5%，Q3 2026 單季由 Q2 1,922.9 跳升至 2,533.0，與 Q3 特殊費用認列時點可能相關，原因 DATA_UNAVAILABLE。
- 股東權益較去年同期減少 5.6%，主因回購（保留盈餘自 6,837.2 降至 4,525.1）。
- 每股淨現金約 USD 11.66（以 info sharesOutstanding 346.6M 計）。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY2022 532.4M → FY2023 1,064.2M → FY2024 1,111.2M → FY2025 539.8M；TTM 491.5M（約 4.2% 營收）。2025 年資本支出明顯下降，原因 DATA_UNAVAILABLE。
- 股票回購（Repurchase of Capital Stock）：FY2022 2,607.4M、FY2023 416.3M、FY2024 0、FY2025 2,295.3M；**2026 前三季合計 USD 4,419.2M**（Q1 1,123.2M、Q2 320.3M、Q3 2,975.7M）。
- TTM 回購合計約 USD 4,620.2M（含 2025-Q4 201.0M），為 TTM FCF（3,598.0M）的約 128%，現金與短期投資因此於 2026 年前三季減少約 USD 1.89B。
- 股利：無（dividendYield 0，payoutRatio 0）。
- 股數：稀釋加權平均股數 2025-Q3 361.8M → 2026-Q3 351.6M（-2.8%）；資產負債表 普通股股數 2025-Q3 354.9M → 2026-Q3 353.3M（-0.5%）；info sharesOutstanding 346.6M（最新）。回購金額與股數減少幅度不成比例，可能與 ASR（加速回購）或結算時點有關，**未獲資料證實**，列為待查項。

**內部人交易（最近 6 個月，2026-06-04 至 2026-12-04；insider 工具資料最晚至 2026-11-20）**

| 指標 | 數值 |
|---|---|
| 公開市場賣出筆數 | 25 筆 |
| 賣出股數 | 57,025 股 |
| 賣出金額 | USD 24.99M |
| 公開市場買進 | 0 |
| 賣出金額佔市值（USD 145.76B） | 約 0.017% |
| 選權行使（Conversion of Exercise） | 5 筆，約 12,884 股，USD 2.33M 行權價值 |

- 主要賣出者：Gary S. Guthart（董事，間接持有）USD 17.65M（40,095 股）；Fredrik Widman（VP/CAO）USD 4.62M；Craig H. Barratt（董事）USD 1.04M；Mark P. Brosius（EVP）USD 0.53M；Gary Loeb USD 0.50M；Patricia Wadors USD 0.48M；Amy Ladd USD 0.18M。
- CEO David J. Rosa 於 6 個月內無公開市場賣出紀錄（僅有 Value 為空白之獎勵或扣繳類列示）。
- 解讀：絕對金額與市值相比極小，且無內部人買進；但集中於董事會成員（Guthart）之大額賣出，方向性為偏空信號，強度屬低。

**大股東 / 機構**：機構持股 88.7%（3,145 家）；內部人持股 0.53%；前幾大持有人為 BlackRock 8.53%、Vanguard 6.67%、State Street 4.67%。空方 short interest 為 sharesShort 7.0M，佔流通股 2.03%，short ratio 2.67 日。

## Valuation

**價格與市值（info / fast_info，2026-12-02 收盤）**
- 股價 USD 420.49；market cap USD 145.76B；EV USD 141.85B。
- 52 週區間 USD 328.57–603.88；較 52 週高點 -30.4%，52 週漲跌 -26.9%。
- 50 日均線 USD 428.26（股價低於該均線 1.8%）；200 日均線 USD 425.77（股價低於該均線 1.2%）。
- beta 1.44。

**估值倍數**

| 倍數 | 數值 | 計算基礎 |
|---|---|---|
| P/E（trailing，GAAP） | 51.8x | info trailingPE；TTM GAAP EPS 8.11 |
| P/E（trailing，非 GAAP） | 38.8x | 420.49 / (2.53 + 2.50 + 2.80 + 3.00)，derived |
| P/E（FY2026E） | 37.4x | 420.49 / 11.25（epsCurrentYear，consensus） |
| P/E（forward，FY2027E） | 33.7x | info forwardPE；forwardEps 12.47 |
| EV/EBITDA（TTM） | 31.7x | info enterpriseToEbitda |
| P/FCF（TTM） | 40.5x | 145.76B / 3.60B，derived |
| P/S（TTM） | 12.6x | info priceToSalesTrailing12Months |
| P/B | 9.1x | info priceToBook |
| PEG | 4.23 | info pegRatio |

**分析師共識**：31 位分析師，平均評級 1.71（info recommendationMean，"Buy"）；目標價平均 USD 487.72、中位數 500、最高 685、最低 324。平均目標價較現價 +16.0%。此為外部共識，不構成本報告之交易建議。

**盈餘驚喜歷史（earnings_dates）**：最近 8 季 EPS 皆高於一致預估，驚喜幅度 +4.4% 至 +23.7%（2026-Q3 +13.6%、2026-Q2 +11.9%、2026-Q1 +18.7%、2025-Q4 +11.6%）。

**同業中位數（估計，非來源資料）**：以下為本研究依一般醫療器材大型股之經驗估計，非 yfinance 提供，僅供粗略比較。
- P/E（trailing）約 25–30x；forward P/E 約 20–25x；EV/EBITDA 約 18–22x；P/S 約 4–6x；P/FCF 約 25–30x；毛利率約 60–65%；營業利益率約 18–22%；ROE 約 10–15%；流動比率約 2.5–3.5x。

## Key catalysts

- **下次財報**：2027-01-21（yfinance 標示為估計值，isEarningsDateEstimate = true）。consensus Q4 2026 EPS 為 2.95（earnings_dates）。
- **前次財報**：2026-10-20（Q3 2026）；非 GAAP EPS 3.00（+13.6% vs 預估 2.64），GAAP EPS 1.49 含 USD 450M 特殊費用。
- **FY2026 / FY2027 EPS 共識**：11.25 / 12.47（info）。
- **回購節奏**：2026 年前三季回購 USD 4.42B，若持續則為股價支撐，同時消耗現金；管理層對回購之後續規劃 DATA_UNAVAILABLE。
- **管理層財測 / guidance**：DATA_UNAVAILABLE（yfinance 不提供）。
- **分部與手術量**：segment 營收與 procedure 數據 DATA_UNAVAILABLE；建議於後續研究以公司公告或 SEC 10-Q 補充。
- **Q3 特殊費用性質**：DATA_UNAVAILABLE；為本季最需查核之項目。
- **Ion 與 da Vinci 新產品 / 監管事件**：不在本工具輸出範圍內，DATA_UNAVAILABLE。

## Metrics table

金額單位：USD M 或 USD B（表頭標註）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 11.58 | Q3'26 +21.7%；FY25 +20.5% | n/a（規模不同，不比較） | 強勁 |
| 毛利率 FY2025 / TTM（info） | 66.0% / 66.6% | FY24 67.5%（-1.5pp） | 約 60–65% | 優於同業 |
| 營業利益率 FY2025（GAAP） | 29.3% | FY24 28.1%（+1.2pp） | 約 18–22% | 優 |
| 營業利益率 Q3'26（GAAP / 剔除特殊費用） | 19.4% / 34.2% | Q3'25 30.3% | — | 需查核特殊費用 |
| 淨利率 TTM | 25.5% | FY24 27.8%（FY25 28.4%） | — | 優 |
| ROE（info） | 17.9% | FY24 14.1%（推算） | 約 10–15% | 優 |
| ROIC FY2025（含現金 / 扣現金） | 14.4% / 21.5%（derived） | — | 約 10–12% | 優 |
| FCF 利潤率 TTM | 31.1%（derived） | FY25 24.7%；FY24 15.6% | 約 15–20% | 優 |
| FCF / NI FY2025 | 0.87 | FY24 0.56 | > 0.9 為健康 | 略低於門檻 |
| FCF / NI TTM | 1.22 | — | > 0.9 為健康 | 健康 |
| 流動比率 | 3.33 | Q3'25 4.73（下降） | 約 2.5–3.5x | 健康，但下降 |
| 速動比率 | 2.32 | — | 約 1.5–2.5x | 健康 |
| 負債 / 權益 | 0（無借款） | — | 約 0.2–0.4x | 極佳 |
| 現金 + 短期投資（USD B） | 4.04 | -17.7% | — | 充裕，但下降 |
| 股東權益（USD B） | 15.99 | -5.6% | — | 因回購下降 |
| SBC / 營收 FY2025 | 7.8% | FY24 8.1% | 約 3–6% | 偏高 |
| 資本支出 / 營收 TTM | 4.2% | FY24 13.3% | 約 3–5% | 低 |
| 股利殖利率 | 0% | — | 約 0.5–1.5% | 不配息 |
| 回購 TTM（USD B）/ 佔 FCF | 4.62 / 128% | FY25 2.30 | — | 超過 FCF，留意 |
| 內部人 6 個月淨賣出（USD M） | 24.99（僅賣出，無買進） | — | — | 偏空，強度低 |
| 空方持股（% float） | 2.03% | — | 約 2–4% | 低 |
| P/E（trailing，GAAP） | 51.8x | — | 約 25–30x | 偏高 |
| P/E（trailing，非 GAAP） | 38.8x（derived） | — | 約 25–30x | 偏高 |
| P/E（forward FY2027E） | 33.7x | — | 約 20–25x | 偏高 |
| EV/EBITDA（TTM） | 31.7x | — | 約 18–22x | 偏高 |
| P/FCF（TTM） | 40.5x（derived） | — | 約 25–30x | 偏高 |
| P/S（TTM） | 12.6x | — | 約 4–6x | 偏高 |
| PEG | 4.23 | — | 約 1.5–2.0x | 偏高 |
| 分析師平均目標價 / 現價 | USD 487.72 / +16.0% | — | — | 共識正向 |
| EPS 驚喜（最近 8 季） | +4.4% 至 +23.7%，皆為正 | — | — | 穩定超標 |
| Beta | 1.44 | — | 約 1.0 | 波動偏高 |

## Red flags

- **Q3 2026 特殊費用未揭露**：Other Special Charges USD 450.0M（稅效 -96.75M），GAAP 營業利益率由剔除後 34.2% 降至 19.4%；性質 DATA_UNAVAILABLE。
- **GAAP 與非 GAAP EPS 差距大**：Q3 GAAP 稀釋 EPS 1.49 vs 非 GAAP 3.00，無法僅由特殊費用對帳，需查核。
- **回購超過 FCF 且現金下降**：2026 前三季回購 USD 4.42B，TTM 回購為 FCF 之約 128%；現金與短期投資自 FY2025 末的 5.93B 降至 4.04B（-31.9%），Q3 單季由 5.22B 降至 4.04B（-22.5%）。
- **股數減少幅度與回購金額不成比例**：資產負債表股數僅減 0.5%（YoY），需確認 ASR 或結算時點。
- **流動負債與存貨同步膨脹**：流動負債 YoY +40.5%；存貨 YoY +19.4%（Q3 2026 USD 2.13B）；FY2025 應收 YoY +24.6%，營運資金吸收現金。
- **FCF / NI 於 FY2025 仍低於 0.9**（0.87）；TTM 雖達 1.22，但 FY2025 存貨與應收合計吸收現金約 USD 1.37B，營運資金效率仍需持續觀察。
- **估值偏高**：TTM 非 GAAP P/E 38.8x、EV/EBITDA 31.7x、PEG 4.23，遠高於同業估計中位數；股價低於 50 日與 200 日均線，52 週跌幅 -26.9%。
- **內部人淨賣出**：6 個月 USD 24.99M，以董事 Guthart 為主（USD 17.65M），無內部人買進。金額佔市值比例低，但方向一致偏賣。
- **資料品質**：yfinance Yahoo cookie/crumb 取得失敗，fast_info 來源為 cache；info sharesOutstanding（346.6M）與資產負債表股數（353.3M）不一致；TTM 毛利、EBITDA、FCF 於 info 與季度加總間有差異（已於正文標註）；segment、guidance、procedure 數據為 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
