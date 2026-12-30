# Fundamentals — 3260.TW (威剛) as of 2026-12-31

## Executive summary
本次基本面資料嚴重缺漏: yfinance 財務報表、資產負債表、現金流量表、財報日期、內部人交易與股東結構等端點皆因 Yahoo 網域遭 proxy 政策拒絕 (HTTP 403) 而回傳空值或錯誤, 無法取得可用的營收、獲利、現金流、負債或估值倍數。唯一可用資料為 fast_info 快取的股價 (NT$302.0, 前收 NT$313.0), 無法判斷財務健康度與估值是否具吸引力。結論: 基本面判斷 DATA_UNAVAILABLE, 下游研究不應以本報告作為基本面依據。

## Revenue & profitability
- 營收、毛利率、營業利益率、淨利率、ROE、ROIC: DATA_UNAVAILABLE (financials / quarterly_fin 回傳空陣列)。
- 3-5 年 CAGR、YoY 趨勢: DATA_UNAVAILABLE。
- 產品/區域營收組成: info.longBusinessSummary 未取得 (info 端點僅回傳 trailingPegRatio: null), 無法引用。

## Cashflow & balance sheet
- FCF、FCF/NI、FCF margin: DATA_UNAVAILABLE (cashflow / quarterly_cf 回傳空陣列)。
- 淨負債、流動比率、負債權益比、現金部位: DATA_UNAVAILABLE (balance_sheet / quarterly_bs 回傳空陣列)。

## Capital allocation & insider signal
- 資本支出、買回、股利及其覆蓋率: DATA_UNAVAILABLE。
- 內部人交易 (近 6 個月): insider 端點回傳空陣列, 無法判斷淨買賣方向與規模; 亦無法與市值比較 (市值 n/a)。
- 大股東與機構持股: major_holders / inst_holders 回傳空陣列 / 連線錯誤, DATA_UNAVAILABLE。

## Valuation
- 股價 (快取, feed: cnyes): NT$302.0 (day high 306.5 / day low 299.0), 前收 NT$313.0, 日內變動約 -11.0 元 (-3.5%)。
- 流通股數、市值 (億 TWD): n/a (shares, market_cap 皆為 null)。
- 本益比 (trailing / forward)、EV/EBITDA、P/FCF、P/S: n/a。
- 50 日 / 200 日均線: n/a (fast_info 回傳 null)。
- 產業中位數 (tw_memory): 無可靠來源, 不估算。

## Key catalysts
- 下次財報日與 EPS 驚喜歷史: n/a (earnings_dates 無資料)。
- 近期法說會指引、營收月報、產業景氣 (DRAM/NAND 報價): 本報告未取得, 需由其他分析師或新聞來源補充。
- 資料時間界線: 快取時間戳 2026-12-30 14:01 UTC, 早於 DATE (2026-12-31), 無 DATE 之後的資料。

## Metrics table
| 指標 | 最新值 | 年增 (YoY) | 產業中位數 (估計) | 評等 |
|---|---|---|---|---|
| 股價 (TWD, 快取) | 302.0 | 前收 313.0 (-3.5%) | n/a | 僅供參考 |
| 營收 (億 TWD) | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 毛利率 / 營益率 / 淨利率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| ROE / ROIC | n/a | n/a | n/a | DATA_UNAVAILABLE |
| FCF / FCF 對淨利比 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 淨負債 (億 TWD) | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 流動比率 / 負債權益比 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 本益比 (trailing / forward) | n/a | n/a | n/a | DATA_UNAVAILABLE |
| EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 內部人淨買賣 (6 個月) | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 市值 (億 TWD) | n/a | n/a | n/a | DATA_UNAVAILABLE |

## Red flags
- 基本面資料全面缺漏 (財報、資產負債表、現金流、估值、內部人交易皆無), 無法排除財務風險。
- 資料來源受限: Yahoo Finance (query2 / guce / fc / finance 網域) 與 cnyes 之 WebSocket 端點遭 proxy 政策拒絕 (HTTP 403), 屬網路政策問題, 非個股資訊; 已依規定不重試。
- 台股 (.TW) 本身 yfinance 財務覆蓋較薄, 即使連線正常亦需以公開資訊觀測站 (MOPS) 財報補充, 本次未能取得。
- 股價單日下跌約 3.5%, 屬快取價格, 未能確認是否為 DATE 當日收盤。
