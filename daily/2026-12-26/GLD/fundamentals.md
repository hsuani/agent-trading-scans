# Fundamentals — GLD as of 2026-12-26

## Executive summary
GLD 為 SPDR Gold Shares 實物黃金信託 (ETF)，不是營運公司，沒有營收、獲利或資產負債表可評估；本報告改以基金結構、費用率、AUM 與淨值折溢價為主。截至資料時點 (價格日期 2026-12-24，為聖誕前夕半日交易)，股價 332.44 USD，NAV 333.71 USD，折價約 0.38%；年初至今 -15.51%，較 52 週高點 509.70 USD 回落約 34.8%，且低於 50 日均線與 200 日均線。費用率 0.40%，AUM 約 121.2B USD，但持股噸數與基金申贖資金流向資料無法取得 (DATA_UNAVAILABLE)，無法判斷資金面趨勢。

## Revenue & profitability
- 營收、毛利、營業利益、淨利：DATA_UNAVAILABLE。yfinance 回傳 financials / quarterly_fin 皆為空陣列 []，且信託本身不認列營運損益。
- EPS：info 欄位 epsTrailingTwelveMonths = -9.394 USD，但這是信託會計下已實現與未實現損益波動的產物，不代表營運獲利能力，不應用於估值或與公司比較，標示為不具意義。
- 報酬面向：trailing 3 個月報酬 -20.02%；YTD -15.51%；52 週報酬 -20.23%；3 年平均年化報酬 0.20%；5 年平均年化報酬 0.14% (欄位來源為 info，單位依 yfinance 百分比慣例)。
- 收益率：trailingAnnualDividendYield = 0.0，信託不配息。

## Cashflow & balance sheet
- 現金流量表與資產負債表：DATA_UNAVAILABLE (yfinance 回傳 []); 信託結構上通常無借款，但本次資料無法驗證。
- 資產規模 (netAssets / totalAssets)：121.2B USD (原始值 121,222,177,000 USD)。
- 資料一致性問題：sharesOutstanding = 260.3M 股，乘上 NAV 333.71 約得 86.9B USD，與 netAssets 121.2B USD 相差約 39%；由 netAssets 反推流通股數約 363.2M 股。兩者不一致，無法確認哪個欄位為最新，AUM 數字需以 121.2B USD 標示並加註不確定性。
- bookValue 170.017 USD 與 NAV 333.71 USD 不一致 (priceToBook 1.96 由 bookValue 計算)，對信託不具參考價值，不採用。
- 黃金現貨價格、持有金條噸數：本次工具組無此資料，DATA_UNAVAILABLE。

## Capital allocation & insider signal
- 費用率 (netExpenseRatio)：0.40%，為年度管理費，持續從信託資產中扣除，是持有者的主要持續成本。
- 申購 / 贖回 (creation / redemption) 與基金資金流向 (fund flows)：DATA_UNAVAILABLE。WebSearch 工具在本次執行環境中不可用，無法取得近期淨流入 / 流出數據。
- 股東結構 (major_holders / inst_holders)：空陣列，DATA_UNAVAILABLE。持股集中度無法評估。
- 內部人交易 (insider)：空陣列。信託不設管理層持股交易的一般概念，此欄位不適用，視為 n/a。
- 股利 / 買回：不適用 (信託不配息、不買回股份)。

## Valuation
- 本標的為黃金信託，估值應以「NAV 與市價之折溢價」及「相對黃金現貨價格的追蹤誤差」為主，傳統 P/E、EV/EBITDA、P/FCF、P/S 均不適用，不與板塊中位數比較。
- 折溢價：市價 332.44 vs NAV 333.71，折價 -0.38%。bid 332.80 / ask 333.19，價差約 0.39 USD (約 0.12%)，流動性充足。
- 技術位置 (價格)：
  - 相對 50 日均線 351.67 USD：-5.47%
  - 相對 200 日均線 390.58 USD：-14.89%
  - 52 週區間 313.96 - 509.70 USD，目前位於區間約 9% 位置 (接近 52 週低點)
  - 相對歷史高點 (allTimeHigh 509.70 USD)：-34.8%
- 波動性：beta (3Y) = 0.53，對股市相關性低，但對黃金價格本身的敏感度無法由本資料量化。
- 成交量：當日成交量 2.93M 股 (半日交易)，10 日平均 6.82M，3 個月平均 9.20M；量能低於近期均值，但因為半日交易且資料時點為聖誕前夕，不宜過度解讀。

## Key catalysts
- 下次財報 / 盈餘日期：不適用 (信託不發布 EPS 盈餘報告，earnings_dates 無資料)。
- 信託公告 (每月持有量、申贖與費用公告)：本次無法取得內容，DATA_UNAVAILABLE。
- 宏觀催化劑：黃金價格驅動因素 (實質利率、美元、央行買盤、地緣風險) 不在本基本面工具範圍內，應由宏觀 / 市場研究團隊補充。
- 資料時點：所有數據為 2026-12-25 cache (13:34 UTC)，價格時點為 2026-12-24；未發現晚於 2026-12-26 的資料。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (USD) | 332.44 (2026-12-24) | 52 週 -20.23% | n/a | 處於弱勢，低於 50D / 200D 均線 |
| NAV (USD) | 333.71 | n/a | n/a | 與股價接近 |
| 折溢價 | -0.38% (折價) | n/a | n/a | 正常範圍，無明顯套利失衡 |
| 資產規模 AUM (B USD) | 121.2 | n/a | n/a | 規模大，流動性佳；但與 shares × NAV 不一致，需留意 |
| 流通股數 (M 股) | 260.3 (sharesOutstanding) | n/a | n/a | 與 netAssets 反推值 363.2M 不一致 |
| 費用率 | 0.40% | n/a | n/a (黃金 ETF 同類常見區間未驗證) | 費率本身為數據值；與同類比較未驗證，大型流動 ETF |
| 3Y 平均年化報酬 | 0.20% | n/a | n/a | 長期報酬低，持有成本高於收益 |
| 5Y 平均年化報酬 | 0.14% | n/a | n/a | 同上 |
| 股價 vs 50D MA | -5.47% | n/a | n/a | 短期偏弱 |
| 股價 vs 200D MA | -14.89% | n/a | n/a | 中期趨勢偏弱 |
| 52 週區間位置 | 約 9% | n/a | n/a | 接近年低 |
| Beta (3Y) | 0.53 | n/a | n/a | 與股市低相關 |
| EPS (TTM) | -9.394 | n/a | n/a | 不適用 (信託會計) |
| 持股噸數 / 申贖流量 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 股東集中度 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |

## Red flags
- 財務資料全部缺失：financials、balance_sheet、cashflow 與季報皆為空，本報告僅能依 info 欄位與價格資料。
- AUM 與流通股數不一致：netAssets 121.2B USD 與 sharesOutstanding × NAV 約 86.9B USD 差距約 39%，需由下游確認正確資料來源。
- 持股噸數、申贖流量與基金資金流向無法取得 (WebSearch 不可用)，無法判斷資金面是否為黃金下跌的推手。
- 價格持續弱於 50D / 200D 均線，年度報酬 -20%，且距歷史高點約 -35%。
- 費用率 0.40% 為持續性成本；3Y / 5Y 年化報酬接近零，長期持有報酬偏低。
- 資料時點涵蓋聖誕前夕半日交易，當日量價參考性較低。

FUNDAMENTALS REPORT COMPLETE
