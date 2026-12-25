# Fundamentals — TLT as of 2026-12-25

## Executive summary
TLT 是追蹤 20 年以上美國公債指數的 ETF（iShares 20+ Year Treasury Bond），不具公司財報，因此「財務健康」改以基金規模（AUM 49.06B USD）、費用率（0.15%）、淨值溢價（+0.05%）與利率敏感度評估。基金報價 79.89 USD 位於 52 週低點（76.43）上方約 4.5%，但仍低於 50 日均線（80.85）與 200 日均線（83.22），YTD 報酬 -2.89%，且 beta 2.28 顯示對利率走勢高度敏感。本報告不含 flows、持倉集中度與 AUM 歷史，相關欄位均標示為 DATA_UNAVAILABLE；估值面（P/E、EV/EBITDA 等）對本標的不適用。

資料時點：yfinance 快照的 regularMarketTime 為 2026-12-23 21:00 UTC（即 12/23 收盤），cache 寫入時間為 2026-12-24 13:41 UTC，未見 2026-12-25 之後的資料。12/25 為美股休市日。

## Revenue & profitability
不適用（ETF 無營收、毛利、營業利益或淨利）。yfinance `financials` / `quarterly_fin` 回傳空陣列 `[]`，屬預期結果，非資料錯誤。

基金層面的「獲利」改以價格表現與分配代理：
- 價格報酬：YTD -2.89%；近 3 個月 -0.52%（trailingThreeMonthReturns）。
- 年化平均報酬：3 年 -2.60%、5 年 -8.45%（threeYearAverageReturn / fiveYearAverageReturn）。
- 歷史高點 179.7 USD（allTimeHigh），目前 79.89，距高點回撤約 55.5%（以 allTimeHigh 計算，未確認是否經分割調整）。
- EPS 欄位（epsTrailingTwelveMonths -12.586、epsForward -0.02）與 forwardPE -3994.5 對基金無意義，不採用。

## Cashflow & balance sheet
- `cashflow` / `balance_sheet` / `quarterly_cf` / `quarterly_bs` 均回傳 `[]`，無法計算 FCF、淨負債、流動比率等指標，標示為 n/a。
- 基金無負債結構概念；其規模以 totalAssets / netAssets 衡量：49.06B USD（netAssets 49,064,391,000 USD，與 totalAssets 一致）。
- 以淨資產與 NAV 反推流通單位：49.06B / 79.848 ≈ 614.5M 單位。此與 info 內 sharesOutstanding 109.7M 不符（見 Red flags），採信前者作為規模估計較合理。
- 分配：trailingAnnualDividendRate 2.152 USD，以目前價格計算的追蹤 12 個月分配殖利率約 2.69%（2.152 / 79.89）。

## Capital allocation & insider signal
- 資本配置：基金不做回購，無資本支出，不適用。
- 分配：近 12 個月分配合計 2.152 USD，dividendDate 欄位顯示 2017-06-07 為舊資料，不代表近期分配節奏。
- 內部人交易：ETF 無內部人，`insider` 回傳 `[]`，依 brief 規定跳過。
- 持有人集中度：`major_holders` 與 `inst_holders` 皆回傳 `[]`，持倉集中度 DATA_UNAVAILABLE。
- 資金流（fund flows）：本工具鏈無此資料，且本次無可用的 WebSearch 工具，DATA_UNAVAILABLE。
- 流動性：今日 regularMarketVolume 23.49M，10 日均量 36.64M、3 個月均量 40.80M。今日量約為 10 日均量的 64%（12/23 收盤資料）。

## Valuation
ETF 不適用公司估值指標（P/E、EV/EBITDA、P/FCF、P/S）。info 內 priceToBook 0.537 與 bookValue 148.865 與淨值 79.85 不一致，判定為資料異常，不採用。

以基金可比指標評估：
- 費用率 netExpenseRatio 0.15%。同類長天期公債 ETF 費用率估計區間約 0.03%–0.15%（估計值，非工具輸出），TLT 處於偏高端。
- 淨值溢價：價格 79.89 vs NAV 79.848，溢價約 +0.05%，折溢價幅度小，市價大致貼近淨值。
- 技術位置（以收盤價計）：較 50 日均線低約 1.2%，較 200 日均線低約 4.0%，較 52 週高點 90.86 低約 12.1%，較 52 週低點 76.43 高約 4.5%。
- 殖利率：info 的 yield 欄位為 0.048（4.8%），dividendYield 欄位為 4.8；但以追蹤分配計算僅約 2.69%。兩者差距大，判定 4.8% 應為 SEC 型或前瞻殖利率欄位，未能獨立驗證，引用時須加註。

## Key catalysts
- 下次財報：不適用（ETF 無財報）；`earnings_dates` 因連線被拒無法取得，但對本標的無意義。
- 主要驅動因子為利率與美國公債殖利率曲線（長天期端）。指數定義為剩餘年期 20 年以上、面額 300M USD 以上的美國公債（不含 Fed 持有部分），因此長端殖利率上升為直接負面因子。
- 其他驅動：Fed 政策路徑、通膨預期、財政赤字與公債供給。本工具鏈無新聞資料，本段僅列因子，不引用未驗證的新聞數字。
- beta3Year 2.28 顯示對市場波動敏感度高，需留意風險偏好轉換時的波動放大。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| AUM（totalAssets） | 49.06B USD | n/a（無歷史序列） | n/a | 規模大，流動性充足 |
| 費用率 netExpenseRatio | 0.15% | n/a | 約 0.03%–0.15%（估計） | 偏高端 |
| 價格 regularMarketPrice | 79.89 USD | YTD -2.89% | n/a | 弱勢 |
| 淨值 navPrice | 79.848 USD | n/a | n/a | 正常 |
| 價格相對淨值溢價 | +0.05% | n/a | 接近 0% | 貼近淨值 |
| 52 週區間 | 76.43–90.86 USD | 52 週報酬 -8.95% | n/a | 接近低點 |
| 距 50 日均線 | -1.2%（50 日均 80.85） | n/a | n/a | 短線偏弱 |
| 距 200 日均線 | -4.0%（200 日均 83.22） | n/a | n/a | 中期偏弱 |
| 3 年年化平均報酬 | -2.60% | n/a | n/a | 長期負報酬 |
| 5 年年化平均報酬 | -8.45% | n/a | n/a | 長期負報酬 |
| 追蹤 12 個月分配殖利率 | 2.69%（2.152 / 79.89） | n/a | n/a | 偏低於 info 的 4.8% 欄位 |
| info yield 欄位 | 4.8%（未驗證） | n/a | n/a | 待確認 |
| 10 日均量 | 36.64M 股 | 對 3 個月均量 40.80M 約 -10% | n/a | 流動性良好 |
| beta（3 年） | 2.28 | n/a | 長天期公債基金通常低於 1（估計） | 利率敏感度高 |
| 基金持倉集中度 | DATA_UNAVAILABLE | n/a | n/a | n/a |
| 資金流 fund flows | DATA_UNAVAILABLE | n/a | n/a | n/a |
| 公司財務（營收、FCF、負債） | n/a（ETF 不適用） | n/a | n/a | n/a |
| P/E、EV/EBITDA、P/FCF | n/a（ETF 不適用） | n/a | n/a | n/a |

## Red flags
- 利率風險：指數為 20 年以上長天期公債，對殖利率上行高度敏感；beta 2.28 與 3 年、5 年負報酬一致。
- 趨勢偏弱：價格低於 50 日與 200 日均線，YTD -2.89%。
- 歷史回撤大：距歷史高點 179.7 約回撤 55.5%（需確認 allTimeHigh 是否經分割調整）。
- 資料不一致：info.sharesOutstanding 109.7M 與淨資產 / NAV 反推的約 614.5M 不符；priceToBook 0.537 與 bookValue 148.865 與 NAV 不符；info.yield 4.8% 與追蹤分配殖利率 2.69% 不符。以上欄位均不採用或加註。
- 資料缺口：financials、balance_sheet、cashflow、holders、insider、earnings_dates 全部無資料或連線被拒；fund flows 與 AUM 歷史無資料，本報告無法判斷規模趨勢或資金流向。
- 快照時點：price 與 NAV 為 12/23 收盤後的資料，cache 於 12/24 寫入，非 12/25 盤中資料。
- 費用率 0.15% 偏高端，長期持有的成本拖累較同類低費用產品明顯。

FUNDAMENTALS REPORT COMPLETE
