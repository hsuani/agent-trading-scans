# Fundamentals — 3260.TW (威剛) as of 2026-12-25

## Executive summary
本次 pipeline 資料嚴重缺漏：yfinance 的財務報表（損益表、資產負債表、現金流量表，年度與季度）、info 基本面欄位、內部人交易與股東結構均回傳空值或連線失敗（proxy 403），無法計算營收 CAGR、利潤率、FCF、負債結構、估值倍數或內部人淨買賣。唯一可用數據為 fast_info 快取的最新價 338.0 TWD（日高 348.0、日低 326.5）。因此本報告無法對財務健康度與估值吸引力給出可靠結論，所有基本面指標標記為 DATA_UNAVAILABLE，下游研究應以技術面與其他來源補足，並待資料恢復後重跑。

## Revenue & profitability
DATA_UNAVAILABLE。`financials` 與 `quarterly_fin` 皆回傳空陣列 `[]`，無法計算營收 3-5 年 CAGR、YoY、毛利率、營業利益率、淨利率、ROE 或 ROIC。`info.longBusinessSummary` 未取得，無法確認業務分部結構。

## Cashflow & balance sheet
DATA_UNAVAILABLE。`cashflow`、`quarterly_cf`、`balance_sheet`、`quarterly_bs` 皆回傳空陣列，無法計算 FCF margin、FCF/NI、淨負債、流動比率、負債權益比或現金部位。

## Capital allocation & insider signal
DATA_UNAVAILABLE。
- 資本支出、買回、股利覆蓋率：無現金流量表資料，無法評估。
- 內部人交易（`insider`）：回傳空陣列，無法判斷近 6 個月淨買賣方向與規模。
- 股東結構（`major_holders`）：連線失敗（CONNECT tunnel 403）。
- 機構持股（`inst_holders`）：回傳空陣列。

## Valuation
部分缺漏。
- 最新價：338.0 TWD（fast_info，來源 cnyes 快取，cached_at 2026-12-25T01:50:38+00:00）。
- 市值 `market_cap`、股本 `shares`、50/200 日均線、52 週高低（year_high/year_low 為 NaN）：均為 null 或 NaN。
- trailing / forward P/E、EV/EBITDA、P/FCF、P/S、PEG：info 欄位空白（僅 trailingPegRatio 為 null），全部 DATA_UNAVAILABLE。
- 同業中位數估計：不產生，因無公司自身倍數可比。

## Key catalysts
- 下次財報日（`earnings_dates`）：連線失敗，DATA_UNAVAILABLE。
- 近期法說或財測指引：未取得。
- 分部結構變化：未取得。
- 注意：本報告不引用舊日期的 daily/ 報告作為替代來源，故此段無資料。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 最新價 (TWD) | 338.0 | n/a | n/a | 僅供參考 |
| 日高 / 日低 (TWD) | 348.0 / 326.5 | n/a | n/a | 僅供參考 |
| 市值 (億 TWD) | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 營收 (億 TWD) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 毛利率 / 營業利益率 / 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| FCF margin / FCF÷NI | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 淨負債 (億 TWD) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 流動比率 / 負債權益比 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| Trailing / Forward P/E | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| EV/EBITDA, P/FCF, P/S | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 內部人 6 個月淨買賣 | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 下次財報日 | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |

## Red flags
- 財務報表全部缺漏（年度與季度，損益、資產負債、現金流量），無法做任何基本面健康度判斷，屬資料可用性風險。
- info 估值欄位與市值、股本皆為空，無法確認市場規模與估值水準。
- 內部人交易與股東結構無法取得，無法評估籌碼面與內部人訊號。
- 最新價來自 cnyes 快取，非 yfinance 即時報價，且市值與均線未配合，價格資料完整性僅為部分。
- 資料來源為 Yahoo Finance 與 TWSE 的連線被 proxy 拒絕（HTTP 403），非本報告可修復範圍；建議由 orchestrator 確認網路設定後重跑。

FUNDAMENTALS REPORT COMPLETE
