# Fundamentals — SH as of 2026-12-25

> 注意: SH 為 ETF 標的 (ProShares Short S&P500, 日度反向 -1x), 非公司。本報告依 brief 改為基金面向: 持倉集中度、費用率、AUM 趨勢、資金流向, 不含營收 / 毛利 / 淨利 / 負債表。資料來源為 repo cache (cached_at 2026-12-24), 盤後資料截至 2026-12-23 收盤。

## Executive summary
SH 為標準日度反向 S&P 500 ETF, 管理規模約 $924.7M, 費用率 0.88%, beta(3Y) -0.92, 1 年區間 31.64–39.20 之間, 目前 $33.37 位於區間下半部。本工具無法取得持倉明細、機構持股與資金流資料 (DATA_UNAVAILABLE), 因此基本面 / 估值面無法像公司一樣評估; 其價值完全取決於對 S&P 500 的短期方向判斷與日度再平衡造成的路徑損耗 (decay)。

## Revenue & profitability
本節不適用 (ETF 無營收、毛利、淨利)。改列基金績效:
- YTD 報酬: -3.93% (info.ytdReturn = -3.9255)
- 近 3 個月報酬: +5.21% (trailingThreeMonthReturns = 5.21258)
- 3 年平均年化報酬: -9.61% (threeYearAverageReturn = -0.0961)
- 5 年平均年化報酬: -6.04% (fiveYearAverageReturn = -0.0604)
- 長期負報酬反映: 反向 ETF 在多頭市場中持續承受損耗, 且日度再平衡造成的複利偏離。

## Cashflow & balance sheet
不適用 (ETF 無自由現金流與資產負債表)。基金層級資料:
- 淨資產 (netAssets): $924.65M
- NAV: $33.3652; 市價 regularMarketPrice $33.37, 折溢價約 +0.02% (由 NAV 與市價推算)
- 盤中 bid/ask: 33.29 / 33.30
- 流動性: 近 10 日平均量 7.03M 股, 3 個月平均量 10.14M 股; 最近一日成交量 4.02M 股 (低於均量)。

## Capital allocation & insider signal
- 配息: info.yield = 0.0376 / dividendYield = 3.76 (欄位單位不一致, 且反向 ETF 通常無實質配息, 視為待確認, 不採信)。
- 內部人交易: 不適用 (ETF 無內部人)。
- 機構持股 / 大股東: major_holders 與 inst_holders 皆回傳空陣列, 記為 DATA_UNAVAILABLE。
- 資金流 (creation / redemption): DATA_UNAVAILABLE。
- 最近一日成交量 4.02M 股 vs 3 個月均量 10.14M 股 (約 40%), 顯示近期交易熱度偏低。

## Valuation
不適用 (ETF 無 P/E、EV/EBITDA、P/FCF、P/S)。替代指標:
- 費用率 (netExpenseRatio): 0.88%, 高於一般被動指數型 ETF; 反向日度產品的持有成本偏高。
- 價格位置: 52 週區間 31.64 – 39.20, 現價距低點 +5.47%, 距高點 -14.87%。
- 均線: 50 日均 33.58 (現價略低於均線約 -0.6%); 200 日均 33.72 (現價約 -1.0%)。
- 歷史高點 allTimeHigh 843.52 為早期未調整價格 (拆分前), 不具比較意義。
- beta(3Y): -0.92, 表示與 S&P 500 大致反向相關。

## Key catalysts
- 無公司財報; 主要驅動為 S&P 500 指數走勢、美國利率與 VIX 變化 (由 news / sentiment 報告負責)。
- 基金 AUM 與費用率變動、ProShares 產品調整屬次要事件; 本工具未提供相關公告。
- 資料缺口: earnings_dates 查詢失敗 (非公司, 不適用)。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 現價 (USD) | 33.37 | n/a | n/a | 中性 |
| 淨資產 AUM (USD M) | 924.7 | n/a | n/a | 中等規模, 流動性足夠 |
| 費用率 (%) | 0.88 | n/a | 約 0.03–0.10 (被動 ETF 估計) | 偏高 |
| YTD 報酬 (%) | -3.93 | n/a | n/a | 偏弱 |
| 3 個月報酬 (%) | +5.21 | n/a | n/a | 近期反彈 |
| 3Y 平均年化報酬 (%) | -9.61 | n/a | n/a | 長期負報酬 (decay) |
| beta (3Y) | -0.92 | n/a | n/a | 反向 S&P 500 |
| 52 週位置 | 距低點 +5.5% / 距高點 -14.9% | n/a | n/a | 區間中下段 |
| 50 日均 / 200 日均 (USD) | 33.58 / 33.72 | n/a | n/a | 現價略低於兩均線 |
| 10 日均量 (M 股) | 7.03 | n/a | n/a | 低於 3 個月均量 |
| 持倉集中度 / 資金流 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |

## Red flags
- 日度反向 (-1x) 設計: 長期持有有路徑損耗, 3 年平均年化報酬 -9.61%。
- 費用率 0.88% 偏高。
- 持倉明細、機構持股、資金流皆 DATA_UNAVAILABLE, 無法驗證基金實際對沖與槓桿部位。
- 欄位不一致: fast_info.previous_close 33.96 與 info.previousClose 33.63 不同; dividendYield / yield 單位與實際配息存疑。
- 資料為 repo cache (cached_at 2026-12-24), 非即時報價; 50/200 日均於 fast_info 為 null, 改採 info 欄位。

FUNDAMENTALS REPORT COMPLETE
