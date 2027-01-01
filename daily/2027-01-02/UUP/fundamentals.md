# Fundamentals — UUP as of 2027-01-02

資料說明：UUP 為 ETF（金融工具），不是公司，沒有營收、獲利、資產負債表或內部人交易可分析。本報告改以基金結構、費用率、淨資產、價格與 NAV 關係、績效與交易量作為替代檢視。最新可得價格為 2026-12-31 收盤（技術指標 as_of 2026-12-31）；2027-01-02 當日資料視為未知，未納入。yfinance 的部分端點（fast_info、holders、financials、balance_sheet、cashflow）因代理層 403 或快取為空而無資料，均標示為 DATA_UNAVAILABLE。

## Executive summary
UUP 為 Invesco DB US Dollar Index Bullish Fund，以期貨合約追蹤美元指數多頭，不適用公司層級的財務健康度與 P/E、EV/EBITDA 估值框架。截至 2026-12-31 收盤，價格 30.12 USD、NAV 30.09 USD（溢價約 0.10%）、淨資產 486,067,616 USD（約 486.07 M USD），費用率 0.75%，RSI14 為 57.12、股價高於 MA200 約 5.81%，技術面偏多但 MACD 低於訊號線。基金結構、持股權重與資金流向資料不可得，本報告無法評估持倉集中度與 AUM 趨勢。

## Revenue & profitability
不適用（ETF 無營收與獲利）。yfinance financials 回傳空陣列 `[]`，屬資料缺口，非「零營收」。

替代觀察：
- 基金性質：info.longBusinessSummary 顯示「The fund invests in futures contracts in an attempt to track its index... long positions in DX Contracts」，即以 DX 期貨多頭複製美元指數報酬，報酬來源為美元指數漲跌，而非公司經營。
- 績效（info 欄位）：ytdReturn 10.16%（2026 年至今）、trailingThreeMonthReturns 6.08%、fiftyTwoWeekChangePercent 11.10%、threeYearAverageReturn 6.13%、fiveYearAverageReturn 6.19%。

## Cashflow & balance sheet
不適用（ETF 無自由現金流與資產負債表）。balance_sheet、cashflow、quarterly_bs、quarterly_cf 均回傳空陣列，DATA_UNAVAILABLE。

基金層級可得數據：
- 淨資產（netAssets / totalAssets）：486,067,616 USD（約 486.07 M USD）。
- 流動性：2026-12-31 成交量 2,824,235 股，為 3 個月平均量 1,886,390 股的約 1.50 倍；10 日平均量 1,912,780 股。
- 買賣價差：info 的 bid / ask 皆為 0.0，無法計算即時價差，標示 DATA_UNAVAILABLE。

## Capital allocation & insider signal
- 股利：info.yield 為 0.0311（3.11%），但 trailingAnnualDividendRate 為 0.0、trailingAnnualDividendYield 為 0.0，兩者互相矛盾，無法確認近期配息，標示為未驗證。
- 買回：不適用（ETF 無庫藏股）。
- 內部人交易：insider 端點未回傳資料，且 ETF 不適用 Form 4 內部人框架，標示 n/a。
- 機構持股：inst_holders 與 major_holders 皆回傳空陣列，DATA_UNAVAILABLE。
- 資金流向（fund flows / creation-redemption）：工具未提供，DATA_UNAVAILABLE。
- AUM 趨勢：僅有單一時點淨資產，無歷史序列，無法判斷 AUM 是擴張或萎縮，DATA_UNAVAILABLE。

## Valuation
ETF 不適用 P/E、EV/EBITDA、P/FCF、P/S。可得的替代估值相關數據如下：
- trailingPE / forwardPE：n/a（info 中未提供，屬 ETF 不適用）。
- 價格與 NAV：價格 30.12 USD、NAV 30.09 USD，溢價約 0.10%（30.12 / 30.09 − 1），屬於極小幅度，未顯示明顯折溢價失真。
- 費用率：netExpenseRatio 0.75%，為持有成本的主要結構性拖累。
- 與 52 週區間的位置：52 週高 30.53、低 26.40，現價距高點 −1.34%、距低點 +14.09%；歷史高點 allTimeHigh 30.76、歷史低點 allTimeLow 20.84。
- 與均線的位置：MA20 30.038、MA50 29.6096、MA200 28.46745，現價分別高於 +0.27%、+1.72%、+5.81%。

## Key catalysts
- 財報：不適用（UUP 無財報）。
- 總體事件：美元走勢主要受美國與主要貿易夥伴的利率預期、央行政策與經濟數據驅動。本工具未提供這些事件的日曆，標示 DATA_UNAVAILABLE；此處不作具體事件預測。
- 基金結構變動：持股權重、基金管理事件、配息公告均無資料（DATA_UNAVAILABLE）。
- 技術面參考：ATR14 為 0.1648（約佔價格 0.55%），BB 上軌 30.558、下軌 29.518，%B 為 0.579；MACD 0.0740、訊號線 0.1178、柱狀體 −0.0437。

## Metrics table
| Metric | Latest (2026-12-31) | YoY / 對比 | 同類中位數（估計） | Verdict |
|---|---|---|---|---|
| 價格 (USD) | 30.12 | 52 週變動 +11.10% | n/a | 資訊 |
| NAV (USD) | 30.09 | n/a | n/a | 資訊 |
| 價格對 NAV 溢價 | +0.10% | n/a | n/a | 正常 |
| 淨資產 (USD M) | 486.07 | 無歷史序列，YoY DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 費用率 (%) | 0.75 | n/a | n/a | 資訊（持有成本） |
| 殖利率 (%) | 3.11（未驗證） | n/a | n/a | 未驗證 |
| 年初至今報酬 (%) | 10.16 | n/a | n/a | 資訊 |
| 3 年平均年報酬 (%) | 6.13 | n/a | n/a | 資訊 |
| 5 年平均年報酬 (%) | 6.19 | n/a | n/a | 資訊 |
| 3 個月報酬 (%) | 6.08 | n/a | n/a | 資訊 |
| 3 年 Beta | −13.21（數據異常） | n/a | n/a | DATA_UNAVAILABLE |
| 成交量 vs 3 個月均量 | 1.50x | n/a | n/a | 偏高 |
| 20 日年化波動率 (%) | 11.86 | n/a | n/a | 資訊 |
| RSI14 | 57.12 | n/a | n/a | 中性偏多 |
| MACD 柱狀體 | −0.0437 | n/a | n/a | 動能偏弱（短期） |
| BB %B | 0.579 | n/a | n/a | 中性 |
| 持股權重 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| 資金流向 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| P/E、EV/EBITDA、P/FCF、P/S | n/a（ETF 不適用） | n/a | n/a | 不適用 |

## Red flags
- info.beta3Year 為 −13.21，明顯超出合理範圍，判定為資料錯誤，不可用於風險計算。
- 殖利率欄位互相矛盾（yield 3.11%、dividendYield 3.11、trailingAnnualDividendRate 0.0），配息資料未驗證。
- 持股權重、機構持股、資金流向與 AUM 歷史皆不可得，無法評估集中度、籌碼或資金進出。
- yfinance 多個端點（fast_info、financials、balance_sheet、cashflow、holders、insider）回傳 403 或空值，本報告部分數據來自快取，請注意 cached_at 為 2027-01-01 14:56 UTC。
- 費用率 0.75% 為持有期間的固定拖累，長期持有需納入計算。
- 2027-01-02 之後的價格與資料視為未知，未納入本報告。

FUNDAMENTALS REPORT COMPLETE
