# Fundamentals — TLT as of 2027-01-02

> 注意：TLT 為 ETF（指數追蹤型基金），不是公司。傳統財報（營收、獲利、現金流量、資產負債表、內部人交易、EPS 估值）不適用。本報告改以基金層面資料撰寫。Yahoo Finance 連線於本次執行中大量被代理伺服器拒絕（403），財報與持股類欄位多數回傳空值，已逐項標示 DATA_UNAVAILABLE。價格與技術指標來源為 ta 工具快取（as_of 2026-12-31）。

## Executive summary
TLT 追蹤 ICE 20 年以上美國公債指數（剩餘年期 >20 年），基金規模 $49.06B，費用率 0.15%，NAV 與市價幾乎一致（折溢價約 -0.04%）。截至 2026-12-31 收盤價 77.79 USD，距 52 週高點 90.86 約 -14.4%、接近 52 週低點 76.43（+1.8%），RSI14 為 27.7 處於超賣區，MACD 低於訊號線，顯示長債價格近期承壓；基金本身無「估值便宜與否」的傳統意義，其價值判斷取決於長端利率走勢，本報告不提供交易建議。持倉久期、基金淨申購贖回（fund flows）與歷史 AUM 趨勢在本次工具資料中均無法取得。

## Revenue & profitability
不適用於 ETF。本基金無營收、毛利、營業利益或淨利。yfinance 的 financials 回傳空陣列（[]），無法取得損益表資料。
- 追蹤標的：ICE 20 年以上美國公債指數（依 longBusinessSummary）；基金至少 80% 資產投資於指數成分、至少 90% 投資於美國公債。
- 績效（基金層面，yfinance info）：
  - YTD 報酬 -2.89%（ytdReturn -2.8855）
  - 3 年平均年報酬 -3.02%（threeYearAverageReturn -0.0301833）
  - 5 年平均年報酬 -8.37%（fiveYearAverageReturn -0.0837455）
  - 近 3 個月報酬 -0.52%（trailingThreeMonthReturns -0.00518）
  - 近 1 個月 -2.62%、近 3 個月 +0.10%、近 6 個月 -9.03%、近 12 個月 -11.46%（ta mom 指標，價格報酬）
- 歷史最高價 allTimeHigh 179.7 USD，目前價格遠低於該水準（allTimeLow 76.43 與目前僅差 +1.8%）。

## Cashflow & balance sheet
不適用於 ETF。
- FCF、FCF/NI、淨負債、流動比率、負債權益比：DATA_UNAVAILABLE（ETF 無此類報表；yfinance cashflow、balance_sheet、quarterly_bs 均回傳空值）。
- 基金層面的「資產負債」近似指標：
  - 基金淨資產 netAssets $49.06B（49,064,390,656 USD）
  - 每單位 NAV 77.82298 USD（navPrice）
  - bookValue 148.865 與 priceToBook 0.52 在 ETF 上數值定義不明確，且與 NAV 不一致，不採用。
- 持有部位（持股明細、各券期限與票息分布）：DATA_UNAVAILABLE（inst_holders、major_holders 回傳空值）。
- 持倉久期（effective duration）：DATA_UNAVAILABLE。以指數定義（剩餘年期 >20 年）可推論為長久期部位，但無工具資料提供數值，不自行估算。

## Capital allocation & insider signal
- 分配政策：基金以利息收入分配，不做庫藏股、不發股息以外之資本動作。
  - 近 12 個月股利率（trailingAnnualDividendRate）2.152 USD，對前收 79.17 USD 之殖利率約 2.72%（trailingAnnualDividendYield 0.027182）。
  - 資料衝突：info 中 yield 欄位為 0.048（4.8%）、dividendYield 欄位為 4.8（%），與上述 2.72% 不一致，本報告以 trailingAnnualDividendRate 推算值為準，並標示為待核對。
  - 最近配息日 dividendDate 為 1496793600（Unix 時間，約 2017 年），資料過舊，不代表近期配息節奏；近期配息日 DATA_UNAVAILABLE。
- 內部人交易：不適用（ETF 無內部人申報）。
- 基金淨申購/贖回（fund flows）：DATA_UNAVAILABLE。
- 成交量動向（由 info 推算）：當日成交量 55,385,834 股，10 日平均 30,157,830 股，3 個月平均 37,348,957 股，當日量約為 3 個月均量的 1.48 倍。此為市場成交活動，不代表資金流向。

## Valuation
ETF 不適用公司估值指標。以下欄位明確標示：
- trailing P/E（epsTrailingTwelveMonths -12.586）：不適用，ETF 無每股盈餘概念，數值無意義。
- forward P/E（forwardPE -3889.5）：不適用，數值無經濟意義，不採用。
- EV/EBITDA、P/FCF、P/S：不適用。
- 折溢價：市價 77.79 vs NAV 77.82298，折價約 -0.04%（極小）。盤中 NAV 為 info 欄位之值，時點與市價是否同步未經確認。
- 費用率（netExpenseRatio）0.15%。與同類長債 ETF 比較之同業中位數：DATA_UNAVAILABLE（工具無同業資料；若以一般認知估計，同類指數型長債 ETF 費用率多落在低檔區間，僅供參考，非工具資料）。
- 價格位階：52 週區間 76.43–90.86，現價位於區間底部附近（區間位置約 +1.8%）；相對 50 日均線 80.79 為 -3.72%，相對 200 日均線 83.02 為 -6.30%。
- 波動：20 日年化波動率 10.36%（vol_20d_annualized）；ATR14 0.66 USD（約 0.85% 價格）。
- beta（3 年）2.28（beta3Year）：數值對一般長債 ETF 而言偏高，與指數久期特性是否一致無法由本工具確認，標示為可疑資料，勿直接用於風險預算。
- 技術指標（ta snapshot）：RSI14 27.68（超賣區）、MACD -0.51、訊號線 -0.22、柱狀 -0.29（空方動能）、布林 %B -0.085（價格低於下軌 78.17 以下一點，但 bb_lower 為 78.17，價格 77.79 略低於下軌）。

## Key catalysts
- 財報：不適用（ETF 無財報）。
- 下次配息日：DATA_UNAVAILABLE。
- 基金層面的驅動因素（定性）：長端美國公債殖利率與通膨預期、聯準會政策路徑、財政赤字與公債發行量。這些為總體變數，本報告未能取得對應的數值資料（例如 10Y/30Y 殖利率、公債拍賣結果），故僅列為觀察項目，不作量化。
- 資料截止：本報告所有價格為 2026-12-31 快取資料；DATE 為 2027-01-02，其後的資料視為未知，未納入。

## Metrics table
| 指標 | 最新值 | 同比 / 區間比較 | 同業中位數（估計） | 判讀 |
|---|---|---|---|---|
| 收盤價（USD） | 77.79 | 前收 79.17，日變動 -1.74% | n/a | 接近 52 週低點 |
| 52 週區間（USD） | 76.43–90.86 | 現價距高點 -14.4%、距低點 +1.8% | n/a | 位於區間底部 |
| 基金淨資產（USD） | 49.06B | DATA_UNAVAILABLE（無歷史 AUM） | n/a | 規模大、流動性充足 |
| 每單位 NAV（USD） | 77.82298 | 市價折價約 -0.04% | n/a | 折溢價極小 |
| 費用率 | 0.15% | n/a | 低檔（估計） | 成本合理 |
| 股利率（trailing，推算） | 2.72% | info 欄位 4.8% 與此衝突 | n/a | 待核對 |
| 近 12 個月報酬（價格） | -11.46% | 3 年平均 -3.02%/年，5 年平均 -8.37%/年 | n/a | 長期績效為負 |
| YTD 報酬 | -2.89% | n/a | n/a | 年初至今承壓 |
| RSI14 | 27.68 | n/a | 50 附近為中性（估計） | 超賣 |
| MACD 柱狀 | -0.29 | 低於訊號線 | n/a | 空方動能 |
| 20 日年化波動率 | 10.36% | n/a | n/a | 中等偏低 |
| 當日成交量 / 3M 均量 | 55.4M / 37.3M（約 1.48 倍） | n/a | n/a | 放量下跌 |
| 持倉久期 | DATA_UNAVAILABLE | n/a | n/a | 無法判讀 |
| 基金淨申購贖回 | DATA_UNAVAILABLE | n/a | n/a | 無法判讀 |
| P/E、EV/EBITDA、P/FCF、P/S | 不適用（ETF） | n/a | n/a | 不適用 |
| beta（3Y） | 2.28 | n/a | 長債 ETF 通常較低（估計） | 數據可疑 |

## Red flags
- 資料來源受限：Yahoo Finance 多個端點於本次執行遭代理伺服器拒絕（403），financials、balance_sheet、cashflow、holders 等全部回傳空值；持股、久期、AUM 歷史、資金流向無法取得。
- 股數與淨資產不一致：sharesOutstanding 109.7M 乘以 NAV 77.82 約為 8.54B USD，與 netAssets 49.06B USD 差距很大（隱含股數約 630M）。此為資料衝突，不應直接用於規模計算，AUM 數值以 netAssets 為準但需核對。
- 股利率欄位衝突：yield 0.048、dividendYield 4.8 與 trailingAnnualDividendRate 推算的 2.72% 不一致。
- beta（3Y）2.28 對長債 ETF 偏高，可疑。
- 價格位於 52 週低點附近且動能偏弱：RSI14 27.7（超賣）、MACD 空方、6 個月報酬 -9.03%、12 個月報酬 -11.46%，長債趨勢持續承壓。
- 長期績效為負：5 年平均年報酬 -8.37%，遠低於歷史最高價 179.7 USD 之水準，代表長端利率上行期間的資本損失。
- bid/ask（82.92 / 82.97）與市價 77.79 相差約 6.6%，明顯為過期或非交易時段報價，不可作為現價參考。
- 資料時點：ta 與 yf 快取 as_of 為 2026-12-31；DATE 為 2027-01-02，期間可能已有新資料，本報告未納入。

FUNDAMENTALS REPORT COMPLETE
