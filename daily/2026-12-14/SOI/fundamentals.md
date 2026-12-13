# Fundamentals — SOI as of 2026-12-14

## Executive summary
本次無法取得 SOI 的任何財務數據：yfinance 經由 agent proxy 遭 Yahoo Finance 端點 (finance.yahoo.com、query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com) 以 HTTP 403 拒絕，所有財報、資產負債表、現金流、內部人交易與持股資料皆回傳空值或錯誤。`info` 僅返回快取殘值 (quoteType 為 NONE、無市值、無價格)，yfinance 亦回報 "possibly delisted; no price data found"，因此無法確認 SOI 目前是否仍為正常掛牌交易的證券，也無法確認公司名稱與業務。財務健全度與估值吸引力均無法判定，本報告不提供基本面結論。

## Revenue & profitability
- 營收、毛利、營業利益、淨利：n/a (financials / quarterly_fin 回傳空陣列，原因為 Yahoo 端點遭 proxy 拒絕)
- 營收 3-5 年 CAGR、YoY、業務分部組成：n/a (info.longBusinessSummary 未取得)
- ROE、ROIC：n/a

## Cashflow & balance sheet
- 自由現金流、FCF / NI：n/a (cashflow / quarterly_cf 回傳空陣列)
- 淨負債、流動比率、負債權益比、現金部位：n/a (balance_sheet / quarterly_bs 回傳空陣列)

## Capital allocation & insider signal
- 資本支出趨勢、庫藏股、股利覆蓋率：n/a
- 內部人交易 (過去 6 個月)：insider 回傳空陣列，無法判定淨買賣方向與規模；因此無法比較市值，亦無法作為訊號使用
- 主要股東與機構持股：major_holders、inst_holders 回傳空陣列，n/a

## Valuation
- trailing / forward P/E、EV/EBITDA、P/FCF、P/S：n/a (info 無市值與價格，fast_info 所有價格欄位為 null)
- 50 日 / 200 日均線：n/a
- 相對產業中位數：無法估計，因缺乏 SOI 自身數據與可確認的產業分類 (sector 欄位未取得)

## Key catalysts
- 下次財報日與 EPS 驚喜歷史：earnings_dates 回傳空陣列，n/a
- 近期指引 (guidance)、分部變化：n/a
- 資料日期檢查：本次未取得任何 2026-12-14 之後的資料，亦無法確認資料是否晚於 as-of 日期；`info` 快取時間戳為 2026-12-13T09:24:16+00:00，早於 as-of 日期

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD B) | n/a | n/a | n/a | 無法判定 |
| 毛利率 | n/a | n/a | n/a | 無法判定 |
| 營業利益率 | n/a | n/a | n/a | 無法判定 |
| 淨利率 | n/a | n/a | n/a | 無法判定 |
| ROE | n/a | n/a | n/a | 無法判定 |
| FCF 利潤率 | n/a | n/a | n/a | 無法判定 |
| FCF / NI | n/a | n/a | >0.9 為健康 | 無法判定 |
| 淨負債 (USD B) | n/a | n/a | n/a | 無法判定 |
| 流動比率 | n/a | n/a | n/a | 無法判定 |
| 負債權益比 | n/a | n/a | n/a | 無法判定 |
| Trailing P/E | n/a | n/a | n/a | 無法判定 |
| Forward P/E | n/a | n/a | n/a | 無法判定 |
| EV/EBITDA | n/a | n/a | n/a | 無法判定 |
| P/FCF | n/a | n/a | n/a | 無法判定 |
| P/S | n/a | n/a | n/a | 無法判定 |
| 內部人淨買賣 (6 個月) | n/a | n/a | n/a | 無法判定 |
| 市值 (USD B) | n/a | n/a | n/a | 無法判定 |

## Red flags
- 資料來源全面中斷：Yahoo Finance 端點遭 agent proxy 以 403 拒絕 (finance.yahoo.com、query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com)，依政策不重試，需由流程負責人處理網路政策或改用授權資料源。
- 股票狀態不明：yfinance 回報 "possibly delisted; no price data found"，且 info.quoteType 為 NONE，需先確認 SOI 代號是否仍有效、交易所與公司名稱為何。
- 本地無 SOI 歷史快取：`daily/2026-12-13/SOI` 與 `daily/2026-12-14/SOI` 目錄中僅有本報告，無可沿用的前期基本面資料。
- 不得以本報告做出多空或部位判斷；在資料恢復前，下游研究員應將基本面視為缺失而非正面或負面。

FUNDAMENTALS REPORT COMPLETE
