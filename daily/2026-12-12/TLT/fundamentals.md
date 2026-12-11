# Fundamentals — TLT as of 2026-12-12

> 資料說明：即時 Yahoo / cnyes 端點於本次執行全數遭 proxy 封鎖（403），以下數據取自 repo 快取（`prices/TLT.csv`、快取 info、`ta` 快取輸出，cached_at 2026-12-11）。最新收盤為 **2026-12-10**，屬於 as-of 2026-12-12 之前的最新可得資料，未見超出 as-of 日期的資料。ETF 無公司財報、無內部人交易，相關章節以 DATA_UNAVAILABLE 或 n/a 標示。

## Executive summary
TLT（iShares 20+ Year Treasury Bond ETF）以 2026-12-10 收盤 81.55 USD 收盤，淨資產約 490.6 億 USD（totalAssets），費用率 0.15%，屬於長天期美國公債被動追蹤型商品，沒有財務健康度概念，重點在於利率敏感度與價格趨勢。價格站上 MA20（80.60）與 MA50（80.25），但仍低於 MA200（83.59）約 2.4%，RSI14 為 56.7、MACD 柱狀體為正，趨勢呈現短中期轉強、長期仍弱的格局。52 週區間 76.43–90.86，目前位於低點上方約 6.7%、高點下方約 10.2%；12 個月報酬約 -8.1%，5 年年化約 -8.2%，顯示長期持有者承受明顯的利率下行損失。

## Revenue & profitability
本節不適用於 ETF。改列基金層級指標：

- 追蹤指數：Bloomberg 型態的長天期美國公債指數（剩餘到期日 > 20 年、面額 ≥ 3 億 USD、扣除 Fed 持有部分）。
- 基金成立日：2002-07-30（fundInceptionDate 1027296000）。
- 績效（info 快取）：YTD -2.89%；3 年平均年化報酬 -0.81%；5 年平均年化報酬 -8.16%；3 個月報酬 -0.52%。
- 技術面動能（ta）：1 個月 +0.83%、3 個月 +0.84%、6 個月 -5.15%、12 個月 -7.30%。
- 歷史最高 179.70、歷史最低 76.43（即目前 52 週低點，代表價格已回到歷史低檔區域附近）。
- 持有明細、加權平均存續期間（duration）、殖利率曲線分布：DATA_UNAVAILABLE（快取中無 holdings 或 duration 欄位）。
- 指數成分的平均票息與殖利率：DATA_UNAVAILABLE。

## Cashflow & balance sheet
本節不適用於 ETF，無自由現金流或資產負債表。改列基金結構指標：

- 淨資產（totalAssets）：490.64 億 USD（4.906 × 10^10 USD，即約 49.06 B USD）。
- 每股淨值 NAV：81.51 USD（navPrice 81.5134）。
- 每股帳面價值（bookValue）：148.87 USD，與 NAV 不一致（NAV 81.51），此欄位不可用於估值，列為資料異常。
- 價格相對 NAV 溢價：約 +0.05%（81.55 / 81.5134 − 1），折溢價幅度極小。
- 流通股數：info 快取的 sharesOutstanding 為 109.7M，與 totalAssets ÷ NAV 反推的約 6.02 億股差距很大，判定為資料異常，**未採用**。
- 交易量：2026-12-10 成交量 49.07M 股（CSV）；10 日平均 35.09M 股；3 個月平均 41.38M 股。
- 波動度：20 日年化波動 13.3%（ta vol_20d_annualized）；ATR14 0.80 USD（約 0.98% 價格）。
- Beta（3 年）：2.28（info beta3Year）。對長債 ETF 而言數值偏高，取決於基準定義，應以 duration 與利率敏感度為準，不宜直接解讀為股市 beta。

## Capital allocation & insider signal
- 內部人交易：ETF 無內部人（insider 與 holders 查詢皆為空或被封鎖），DATA_UNAVAILABLE。
- 機構持股（inst_holders / major_holders）：DATA_UNAVAILABLE（端點 403）。
- 基金流入流出（fund flows）與 AUM 歷史趨勢：DATA_UNAVAILABLE。目前僅有單一時點 AUM（49.06 B USD），無法計算 AUM 趨勢。
- 配息：trailingAnnualDividendRate 2.152 USD；以 81.55 計算的trailing 殖利率約 2.64%。info 中 `yield` 為 4.8%、`dividendYield` 為 4.8%，與 trailing 殖利率衝突，判定為資料異常，**以 2.64% 為準**（2.152 ÷ 81.55）。dividendDate 欄位為 2017 年的時間戳，不代表近期配息日。
- 費用率：netExpenseRatio 0.15%。

## Valuation
- P/E（trailing）、forward P/E、EV/EBITDA、P/FCF、P/S：不適用於 ETF。info 中 forwardPE 為 -4077.5、epsTrailingTwelveMonths 為 -12.586、epsForward 為 -0.02，皆為無意義的數值，不作為估值依據。
- 價格 / 帳面價值（priceToBook）：0.55，因 bookValue 欄位異常，不採用。
- 相對 NAV 的折溢價：+0.05%，屬於正常範圍。
- 殖利率估值參考：trailing 殖利率約 2.64%，與 2026-12-10 的 52 週低點相比，價格上漲空間已大幅壓縮（同期高點 90.86）。
- 相對同類（長債 ETF）中位數的估值比較：n/a（快取中無同類基準資料）。

## Key catalysts
- 下次財報：不適用（ETF）。
- 下一個重要事件（推定，非資料來源）：美國公債拍賣、FOMC 會議、CPI 與非農等利率相關數據。快取中無具體日期，標示為 DATA_UNAVAILABLE。
- 殖利率曲線變化：長端殖利率上行會使價格下跌，下行則推升價格；本快取無殖利率數據，無法量化。
- 技術位（ta levels）：
  - 壓力：83.60（2026-08-28）、82.42（2026-11-06）、82.81（2026-11-25）。
  - 支撐：81.17（2026-08-18）、79.11（2026-11-13）、76.43（2026-10-07，52 週低點）。
- ta 技術指標：MA20 80.60、MA50 80.25、MA200 83.59；布林通道 %B 0.77（上軌 82.35、下軌 78.84）；mom_1m +0.83%。

## Metrics table
| Metric | Latest (2026-12-10) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價 (USD) | 81.55 | 52 週 -8.07% | n/a | 中段偏低，接近 MA20/50 |
| 淨資產 totalAssets (B USD) | 49.06 | DATA_UNAVAILABLE（無歷史） | n/a | 規模大、流動性佳 |
| 費用率 netExpenseRatio | 0.15% | n/a | n/a | 低費率 |
| NAV (USD) | 81.51 | n/a | n/a | 價格相對 NAV 溢價 +0.05%，正常 |
| 折溢價 (price vs NAV) | +0.05% | n/a | n/a | 正常 |
| 3 年平均年化報酬 | -0.81% | n/a | n/a | 弱 |
| 5 年平均年化報酬 | -8.16% | n/a | n/a | 長期負報酬 |
| YTD 報酬 | -2.89% | n/a | n/a | 弱 |
| 12M 動能 (ta mom_12m) | -7.30% | n/a | n/a | 弱 |
| 6M 動能 (ta mom_6m) | -5.15% | n/a | n/a | 偏弱 |
| 1M 動能 (ta mom_1m) | +0.83% | n/a | n/a | 短期轉強 |
| 相對 MA200 | -2.44% | n/a | n/a | 仍在長期均線下方 |
| 相對 MA50 | +1.62% | n/a | n/a | 中期偏多 |
| 相對 MA20 | +1.18% | n/a | n/a | 短期偏多 |
| RSI14 | 56.7 | n/a | n/a | 中性偏多 |
| MACD 柱狀 (hist) | +0.030 | n/a | n/a | 多方動能 |
| 布林 %B | 0.77 | n/a | n/a | 接近上軌 |
| 20 日年化波動 | 13.3% | n/a | n/a | 中等 |
| ATR14 (USD) | 0.80 | n/a | n/a | 日內波動約 1% |
| 52 週位置 | 距高點 -10.2%、距低點 +6.7% | n/a | n/a | 中低段 |
| Trailing 殖利率 | 2.64% | n/a | n/a | 合理 |
| 3 年 Beta | 2.28 | n/a | n/a | 數值偏高，需以 duration 解讀 |
| 有效存續期間 (duration) | DATA_UNAVAILABLE | n/a | n/a | 無資料 |
| 基金流入流出 | DATA_UNAVAILABLE | n/a | n/a | 無資料 |
| 內部人交易 | n/a（ETF 無內部人） | n/a | n/a | 不適用 |

## Red flags
- 長期趨勢仍弱：價格低於 MA200（-2.44%），5 年年化 -8.16%，長債持有者承受大幅資本損失。
- 價格接近 52 週低點區間（距低點僅 +6.7%），若長端利率再升，下方支撐 76.43 為歷史低點，跌破風險仍存在。
- 資料異常需注意：sharesOutstanding（109.7M）與 totalAssets / NAV 不一致；bookValue（148.87）與 NAV（81.51）不一致；yield 4.8% 與 trailing 殖利率 2.64% 不一致；forwardPE、epsTrailingTwelveMonths 為無意義值。下游勿直接引用。
- 即時資料全數 403 被封鎖，本報告僅依快取資料，數據時點為 2026-12-10 收盤，非 as-of 2026-12-12 當日盤中價。
- 缺漏：無 duration、holdings、AUM 歷史、fund flows，無法評估利率敏感度的具體數值與資金動向。

FUNDAMENTALS REPORT COMPLETE
