# Fundamentals — ANT (Anthropic, PBC Class A) as of 2026-12-28

資料來源: 僅使用 `pipeline/tools/yf` 輸出 (info / fast_info / financials / quarterly_fin / balance_sheet / quarterly_bs / cashflow / quarterly_cf / insider / major_holders / inst_holders)。earnings_dates 指令執行失敗 (exit 1)，相關欄位標為 DATA_UNAVAILABLE。Yahoo cookie / crumb 與部分 Yahoo 端點被 proxy 拒絕 (403)，資料多來自 cache (fast_info `source=cache`, `feed=cnyes`; info `source=cache`, `cached_at=2026-12-27T13:03:04+00:00`)。

單位: USD。B = 十億美元，M = 百萬美元。股價為 USD/股。未出現 post-date 資料: 最新財報季為 2026-09-30，最新收盤時間戳 (regularMarketTime) 為 2026-12-24。

## Executive summary

ANT 目前仍是營運與淨利大幅虧損的成長型公司: TTM 營收 35.28B USD、TTM 淨利 -120.9B USD (-342.7% 淨利率)，股東權益為負 (-149.9B USD)，且 2026-09-30 總負債 133.3B USD 較 2025-12-31 的 41.8B USD 快速攀升。估值面 P/S 約 59.5x、P/OCF 約 352x，遠高於任何可用的獲利型基準，且 yfinance 未提供同業中位數，無法做相對估值比較。整體財務健康度評為弱，估值吸引力評為低；但資料內部有多處無法勾稽的異常 (見 Red flags)，結論需在使用前核實原始 filing。

## Revenue & profitability

**營收 (USD M):**

| 期間 | 營收 | 毛利 | 營業利益 | 淨利 (歸屬普通股) |
|---|---|---|---|---|
| FY2023 | 41 | 15 | -551 | -1,531 |
| FY2024 | 386 | -366 | -2,980 | -8,309 |
| FY2025 | 4,585 | 1,812 | -6,560 | -32,132 (Net Income -41,965) |
| Q3'25 (2025-09-30) | 1,382 | 605 | -1,589 | -12,138 |
| Q4'25 (2025-12-31) | 2,040 | 1,063 | -2,836 | -7,025 (Net Income -16,858) |
| Q3'26 (2026-09-30) | 16,956 | 14,524 | -567 | -15,237 (Net Income -23,291) |
| TTM (info) | 35,282 | 7,854 | n/a | -120,897 (netIncomeToCommon) |

- **成長**: FY2023 至 FY2025 營收 CAGR 約 957% (2 年期，因資料只有 FY2023–FY2025 三個年度，無法計算 3–5 年 CAGR)。YoY: FY2024 約 +841%，FY2025 約 +1,088%。
- **季度趨勢**: Q3'26 營收 16,956M，較 Q4'25 的 2,040M 增加約 731% QoQ，較 Q3'25 的 1,382M 增加約 1,127% YoY。此幅度與 FY2025 全年營收 4,585M 相比，單季即為全年的 3.7 倍，屬異常值，需以 filing 核實。
- **分部**: info.longBusinessSummary 列出 Claude Platform (API / 企業平台)、Claude Code、Claude Cowork、Claude.ai、Claude Security、Claude Duet、Claude Tag、Claude Design、Claude Science 等產品線，但 yfinance 未提供分部營收數字，分部組合為 DATA_UNAVAILABLE。
- **毛利率**: FY2025 約 39.5%，Q3'26 約 85.7%，TTM 為 22.26% (info.grossMargins)。TTM 毛利 7,854M 與季度數字無法勾稽: Q4'25 (1,063) + Q3'26 (14,524) = 15,587 已大於 TTM 毛利，推算 H1'26 毛利需為約 -7,733M，與 H1'26 營收約 16,286M (由 TTM 反推) 的組合不合常理。
- **營業利益率**: FY2025 約 -143.1%，Q3'26 約 -3.3%，TTM -11.6% (info.operatingMargins)。Q3'26 營業虧損 -567M 與 R&D 9,499M + SG&A 5,592M 與毛利 14,524M 勾稽一致。
- **淨利率**: FY2025 約 -915%，TTM 約 -342.7%。Q3'26 淨損 -23,291M 中，yfinance 標示 Total Unusual Items / Gain On Sale Of Security 為 -21,877M，為非營業項目，主導本季虧損；標籤與性質 (已實現或未實現) 需核實。profitMargins 欄位為 0.0，判定為無效欄位，未採用。
- **ROE / ROIC**: 股東權益為負，ROE 為 n/m。ROIC 所需 NOPAT 與 Invested Capital 之計算，因 Invested Capital 為負 (2026-09-30 為 -19,371M)，判定為 n/m。
- **EPS**: trailingEps -9.49，epsForward -0.417，epsCurrentYear 0.430 (info)。EPS 驗算: TTM 淨利 -120,897M / implied shares 13,367M = 約 -9.04，與 trailingEps -9.49 相差約 5%，屬可接受範圍。

## Cashflow & balance sheet

**現金流 (USD M):**

| 期間 | 營業現金流 (OCF) | 資本支出 (Capex) | FCF | FCF / 淨利 |
|---|---|---|---|---|
| FY2023 | -1,627 | -2 | -1,629 | n/m (淨利為負) |
| FY2024 | -5,692 | -15 | -5,707 | n/m |
| FY2025 | -2,637 | -185 | -2,822 | n/m |
| Q3'25 | -511 | -144 | -655 | n/m |
| Q4'25 | -613 | -23 | -636 | n/m |
| Q3'26 | 2,640 | -2,398 | 242 | n/m |
| TTM (info) | 5,956 | n/a (TTM capex 無法完整加總) | n/a | n/m |

- **FCF margin**: FY2025 約 -61.5%；Q3'26 FCF 242M / 營收 16,956M = 約 +1.4%。
- **FCF 品質**: 所有可用年度 FCF 為負，FCF / 淨利比率為 n/m。Q3'26 首次出現正 FCF，但單季數字，且 Q3'26 資本支出 2,398M 為 FY2025 全年 185M 的 13 倍，持續性未知。
- **SBC**: FY2025 股份基礎報酬 1,158M (FY2024 192M)，佔 FY2025 營收約 25.3%，對稀釋的影響需追蹤。

**資產負債表 (USD M):**

| 項目 | 2024-12-31 | 2025-12-31 | 2026-06-30 | 2026-09-30 |
|---|---|---|---|---|
| 現金及約當現金 | 3,141 | 17,388 | 112,389 | 95,562 |
| 現金 + 短期投資 | 3,141 | 20,277 | 131,651 | 131,845 |
| 總負債 (帶息) | 14,168 | 41,794 | 109,645 | 133,312 |
| 長期負債 | n/a | 41,677 | 108,566 | 130,502 |
| 優先股 (股權外，列於負債) | 2,874 | 29,769 | 157,510 | 157,510 |
| 股東權益 (普通股) | -9,801 | -50,505 | -127,619 | -149,873 |
| 總資產 | 7,752 | 24,661 | 147,358 | 154,320 |
| 總負債 (含優先股) | 17,553 | 75,166 | 274,977 | 304,193 |
| 流動資產 | 5,312 | 23,746 | 137,980 | 141,020 |
| 流動負債 | 374 | 2,817 | 7,220 | 11,671 |

- **淨負債**: 2026-09-30 yfinance Net Debt 欄位為 34,940M，但與 總負債 - 現金及約當現金 (133,312 - 95,562 = 37,750M) 及 總負債 - 現金+STI (133,312 - 131,845 = 1,467M) 皆不吻合，數字來源與定義需核實。info.totalDebt 為 134,986M，與季報 133,312M 亦有差異。
- **流動比率**: 12.08 (info.currentRatio)；速動比率 11.97 (info.quickRatio)。以 2026-09-30 計算: 141,020 / 11,671 = 12.08，與 info 一致。
- **負債 / 股東權益**: info.debtToEquity 1,767.5%，因股東權益為負，比率 n/m。
- **有形帳面價值**: -150,468M (2026-09-30)。BVPS -68.14 (info.bookValue)。
- **現金**: 2026-09-30 現金 + STI 131,845M，較 2025-12-31 的 20,277M 增加約 6.5 倍。現金增加主要來自優先股發行 (FY2025 Preferred Stock Issuance 16,548M) 及 2026 年資本市場籌資，但 2026 年 Q3 的 Financing Cash Flow 僅 -39M，故 2026 年前三季的大部分籌資應來自 H1'26，需於季報核實。
- **債務增速**: 總負債由 2025-12-31 41,794M 升至 2026-09-30 133,312M (9 個月增加約 91,518M，約 3.2 倍)。Q3'26 單季借款淨額為 -84M (償還)，而 Q3'26 投資活動現金流出 -19,365M (主要為購買投資 -21,346M)。

## Capital allocation & insider signal

**資本配置:**

- **資本支出**: FY2023 -2M → FY2024 -15M → FY2025 -185M → Q3'26 -2,398M，單季已超過 FY2025 全年 13 倍，為最明顯的趨勢轉變。
- **股票回購**: FY2025 -149M；FY2024、FY2023 為 0。Q3'26 為 0。
- **股利**: 無。info.dividendYield 0.0，trailingAnnualDividendRate 0.0。
- **股本融資**: FY2025 Issuance of Capital Stock 16,659M (其中 Preferred 16,548M)；FY2024 1,198M；Q3'25 Preferred 12,999M。
- **股數**: 普通股 Ordinary Shares Number 13,086.7M (2024-12-31 至 2026-09-30 未變)。info.sharesOutstanding 7,730.1M，info.impliedSharesOutstanding 13,366.6M，兩者不一致；市值以 implied 股數計算 (157.05 × 13,366.6M = 2,099.2B USD，與 info.marketCap 吻合)。
- **股權結構**: insidersPercentHeld 21.69%；institutionsPercentHeld 1.69% (98 家機構，institutionsFloatPercentHeld 2.16%)。機構持股比例異常偏低，inst_holders 指令回傳空陣列，需核實。
- **流通股 / 空方**: floatShares 224.0M；sharesShort 196.3M，shortPercentOfFloat 2.71%，shortRatio 0.85 天。10 日平均成交量 196.9M 股，與 floatShares 接近，流動性與資料一致性需核實。

**內部人交易 (6 個月):**

- insider 指令回傳空陣列 []。無法計算淨買入 / 淨賣出，判定為 DATA_UNAVAILABLE。注意空陣列不等同於「無交易」，因 yfinance 對新上市公司的 Form 4 覆蓋可能不完整。
- 高管薪酬: CEO Dario Amodei FY2025 totalPay 4,664,808 USD；President Daniela Amodei 3,115,508 USD；CFO Krishna Rao 720,250 USD (exercisedValue 385,285 USD)。非交易資料，僅供參考。

## Valuation

**市場價格 (USD):**

- 收盤 / regularMarketPrice: 157.05 (2026-12-24 正常盤)；前收 152.91；日內 154.52–161.87；盤後 postMarketPrice 157.861。
- 52 週區間: 73.85–161.87；52 週漲幅 +61.6%；現價距 52 週高 -3.0%、距 52 週低 +112.7%。
- 50 日均線 118.71；200 日均線 118.71。兩者數值完全相同，判定為資料異常，技術面結論不採用。
- 市值: 2,099.2B USD。企業價值 (info.enterpriseValue): 506.1B USD；但依 市值 + totalDebt - totalCash = 2,099.2 + 135.0 - 131.8 = 2,102.4B USD 推算，與 info 數字相差約 4.2 倍，EV 欄位不可信，需核實。

**估值倍數:**

| 倍數 | 數值 | 說明 |
|---|---|---|
| P/E (TTM) | n/a | EPS 為負，yfinance 未提供 trailingPE |
| P/E (current-year EPS 0.430) | 365.6x | priceEpsCurrentYear |
| Forward P/E | -376.7x | forwardEps 為負，n/m |
| P/S (TTM) | 59.5x | priceToSalesTrailing12Months，與 市值 / TTM 營收 吻合 |
| P/OCF (TTM) | 約 352x | 市值 / TTM OCF 5,956M |
| P/FCF | n/a | TTM capex 無法完整加總 |
| P/B | -2.30x | 股東權益為負，n/m |
| EV/EBITDA | -131.5x | TTM EBITDA -3,848M，n/m |
| EV/Revenue | 14.3x (info 報告值) / 約 59.6x (依勾稽重算) | 兩者不一致 |

- **同業比較**: yfinance 不提供同業中位數，sector median 全部為 DATA_UNAVAILABLE。sector 標籤為 Technology / Software - Application。不以記憶中的數字替代。

**分析師預期 (45 位):**

- 平均目標價 149.08 (較現價 -5.1%)；中位數 150.0；最高 300.0 (+91.0%)；最低 90.0 (-42.7%)。
- recommendationMean 1.47 (strong_buy)。注意: 分析師評級屬於卖方觀點，不取代獨立估值。

## Key catalysts

- **上市**: info.firstTradeDateMilliseconds 與 ipoExpectedDate 皆指向 2026-11-19，表示 ANT 於 2026-11-19 首次交易 (NasdaqGS)。52 週價格歷史僅約 1 個月，無法計算 3–5 年股價統計。
- **下一次財報日**: earnings_dates 指令失敗，DATA_UNAVAILABLE。最近已公布的財季為 2026-09-30；下一個財年結束日為 2026-12-31 (nextFiscalYearEnd)，FY2026 年報披露時點未知。
- **近期營運 / 指引**: yfinance 未提供管理層指引，DATA_UNAVAILABLE。可觀察的轉折為 Q3'26 營收、資本支出、債務大幅增加，以及 Q3'26 首次出現正營業現金流 (2,640M)。
- **產品線**: Claude Code、Claude Cowork、Claude Security、Claude Duet、Claude Tag、Claude Design、Claude Science 等，若後續季報揭露分部營收，將是判斷營收組合的關鍵。
- **資本市場**: 2026-09-30 後的融資、債務與優先股變動未在資料中，需追蹤 8-K / 10-Q。

## Metrics table

單位: 金額 USD (B = 十億，M = 百萬)；比率為 %、x。Sector median 欄全部為 DATA_UNAVAILABLE (yfinance 無同業資料)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 35.28 | n/a (TTM 對前 TTM 無資料) | DATA_UNAVAILABLE | 規模快速擴張，但來源需核實 |
| 營收 FY2025 (USD M) | 4,585 | +1,088% | DATA_UNAVAILABLE | 高速成長 |
| 毛利率 TTM (%) | 22.26 | n/a | DATA_UNAVAILABLE | 偏低，毛利數字不一致 |
| 營業利益率 TTM (%) | -11.6 | n/a | DATA_UNAVAILABLE | 虧損 |
| 淨利率 TTM (%) | -342.7 | n/a | DATA_UNAVAILABLE | 極度虧損 |
| EBITDA TTM (USD M) | -3,848 | n/a | DATA_UNAVAILABLE | 虧損 |
| ROE | n/m (股東權益為負) | n/a | DATA_UNAVAILABLE | n/m |
| OCF TTM (USD M) | 5,956 | n/a | DATA_UNAVAILABLE | 轉正 (僅 Q3'26 單季明確) |
| FCF FY2025 (USD M) | -2,822 | 較 FY2024 -5,707 改善 | DATA_UNAVAILABLE | 負 |
| FCF 利潤率 FY2025 (%) | -61.5 | n/a | DATA_UNAVAILABLE | 負 |
| FCF / 淨利 | n/m | n/a | DATA_UNAVAILABLE | n/m (淨利為負) |
| 資本支出 Q3'26 (USD M) | 2,398 | 約 +1,566% vs Q3'25 144 | DATA_UNAVAILABLE | 大幅擴張，需追蹤 |
| 現金 + STI (USD B) | 131.85 | +550% vs 2025-12-31 (20.28) | DATA_UNAVAILABLE | 現金充足，但來源為融資 |
| 總負債 (USD B) | 133.31 | +219% vs 2025-12-31 (41.79) | DATA_UNAVAILABLE | 快速增加，風險上升 |
| 淨負債 (USD B, yfinance 欄位) | 34.94 | 與 2025-12-31 24.29 比較 +44% | DATA_UNAVAILABLE | 定義與數字不一致，需核實 |
| 流動比率 | 12.08 | n/a | DATA_UNAVAILABLE | 短期流動性強 |
| 負債 / 股東權益 (%) | 1,767.5 | n/a | DATA_UNAVAILABLE | n/m (權益為負) |
| 股東權益 (USD B) | -149.87 | 較 2025-12-31 (-50.51) 惡化 | DATA_UNAVAILABLE | 負值，弱 |
| 股利殖利率 | 0.0% | n/a | DATA_UNAVAILABLE | 無股利 |
| 股票回購 FY2025 (USD M) | 149 | n/a (FY2024 為 0) | DATA_UNAVAILABLE | 數額小 |
| 內部人淨買賣 (6 個月) | DATA_UNAVAILABLE (空陣列) | n/a | DATA_UNAVAILABLE | 無法判定 |
| P/E TTM | n/a | n/a | DATA_UNAVAILABLE | 無獲利 |
| Forward P/E | -376.7x | n/a | DATA_UNAVAILABLE | n/m |
| P/S TTM | 59.5x | n/a | DATA_UNAVAILABLE | 極高 |
| P/OCF TTM | 約 352x | n/a | DATA_UNAVAILABLE | 極高 |
| EV/EBITDA | -131.5x | n/a | DATA_UNAVAILABLE | n/m |
| 分析師平均目標價 (USD) | 149.08 (較現價 -5.1%) | n/a | DATA_UNAVAILABLE | 接近現價 |
| 機構持股比例 (%) | 1.69 | n/a | DATA_UNAVAILABLE | 異常低，需核實 |
| 空方比例 (% of float) | 2.71 | n/a | DATA_UNAVAILABLE | 偏低 |

## Red flags

- **營收跳升需核實**: Q3'26 營收 16,956M，為 Q4'25 的 8.3 倍，並已達 FY2025 全年的 3.7 倍。單季數字無法與歷史季度平滑銜接。
- **毛利 TTM 無法勾稽**: TTM 毛利 7,854M 小於 Q4'25 + Q3'26 的毛利合計 15,587M，暗示 H1'26 毛利為負，數字來源與口徑需核實。
- **企業價值數字不一致**: info.enterpriseValue 506.1B 與 市值 + 債務 - 現金 (約 2,102B) 差距約 4 倍。EV/EBITDA 與 EV/Revenue 皆依賴此欄位，不可直接採用。
- **股權為負且優先股留在股權外**: 2026-09-30 股東權益 -149.9B，優先股 157.5B 列於股權外。普通股股東的資產負債關係需於 filing 中確認清償順位。
- **負債快速攀升**: 總負債 41.8B (2025-12-31) → 109.6B (2026-06-30) → 133.3B (2026-09-30)，9 個月約 3.2 倍。利息支出在 Q3'26 的 Net Interest Income 為正 1,248M，但與債務規模的對應關係需確認。
- **淨損失大幅依賴非營業項目**: Q3'26 淨損 -23,291M 中，Total Unusual Items -21,877M 為主要來源，營業虧損僅 -567M。yfinance 將此項標為 Gain On Sale Of Security，性質不明。
- **資本支出激增**: Q3'26 資本支出 2,398M，對比 FY2025 全年 185M。Q3'26 FCF 242M 為正，但 TTM 資本支出無法完整加總，TTM FCF 不可得。
- **估值極端**: P/S 59.5x、P/OCF 約 352x、current-year P/E 365.6x。分析師平均目標 149.08 USD 略低於現價 157.05 USD，最高目標 300 USD 與最低目標 90 USD 分歧極大 (離散度高)。
- **流動性 / 股權資料不一致**: sharesOutstanding 7,730M 與 impliedSharesOutstanding 13,367M 不同，float 224M 僅約為 implied 股數的 1.7%，10 日平均量 196.9M 股接近 float，需核實實際流通股數。
- **50 日與 200 日均線數值相同 (118.71)**: 判定為資料異常，技術面需以原始價格序列重算。
- **資料完整度**: earnings_dates 失敗；insider 與 inst_holders 為空；sector median 無資料；Yahoo cookie / crumb 被 proxy 拒絕，多數欄位取自 cache。
- **歷史長度不足**: 上市於 2026-11-19，年度財務僅 FY2023–FY2025 三個年度，3–5 年 CAGR 與長期 ROIC 無法計算。
- **代號與上市身分**: info 顯示 shortName = Anthropic, PBC，longName = Anthropic, PBC Class A Common Stock，exchange NMS (NasdaqGS)，quoteType EQUITY。tradeable 欄位為 False，使用前需確認此為正式交易標的。

FUNDAMENTALS REPORT COMPLETE
