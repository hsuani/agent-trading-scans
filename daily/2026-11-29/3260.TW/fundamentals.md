# Fundamentals — 3260.TW（威剛科技）as of 2026-11-29

## Executive summary
本次工具輸出（`prices/yf/3260.TW.json`，cache，refreshed 2026-11-29T02:40:14+00:00）僅含價格快照，財務報表、資產負債表、現金流量表、分析師評等、內部人交易與股東結構全部為空陣列或 null，無法做出財務健康度或估值判斷。目前可確認的只有收盤價 275.5 TWD（前收 263.0 TWD，當日約 +4.75%）。基本面結論為 DATA_UNAVAILABLE，本報告不提供估值結論，建議下游以技術面或其他來源為主，並待財務資料補齊後重跑本分析。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、三至五年 CAGR、YoY、分部結構：DATA_UNAVAILABLE（`financials` / `quarterly_fin` 回傳空陣列）。
- ROE、ROIC：DATA_UNAVAILABLE。
- `info` 僅回傳 `trailingPegRatio: null`，`longBusinessSummary` 與產業別欄位缺漏，無法確認公司業務分部組成。

## Cashflow & balance sheet
- FCF、FCF/NI、經營現金流、資本支出：DATA_UNAVAILABLE（`cashflow` / `quarterly_cf` 為空）。
- 淨負債、流動比率、負債/權益比、現金部位：DATA_UNAVAILABLE（`balance_sheet` / `quarterly_bs` 為空）。

## Capital allocation & insider signal
- 股利、買回、資本支出趨勢：DATA_UNAVAILABLE。
- 內部人交易（近六個月）：`insider` 回傳空陣列，無法計算淨買賣金額或其占市值比例，DATA_UNAVAILABLE。
- 大股東與機構持股：`major_holders` / `inst_holders` 為空陣列，DATA_UNAVAILABLE。

## Valuation
- 市值、流通股數：`fast_info` 中 `market_cap` 與 `shares` 皆為 null，DATA_UNAVAILABLE。
- Trailing / forward P/E、EV/EBITDA、P/FCF、P/S 與產業中位數比較：全部 DATA_UNAVAILABLE。
- 可引用的價格資訊：`last_price` 275.5 TWD，`previous_close` 263.0 TWD，當日高低 275.5 / 258.5 TWD，`fifty_day_average` 與 `two_hundred_day_average` 皆為 null，無法判斷相對均線位置。52 週高低（`year_high` / `year_low`）為 NaN。
- 估值吸引力：無法評估。

## Key catalysts
- 下次財報日期：`earnings_dates` 回傳 null，DATA_UNAVAILABLE。
- 歷史 EPS 驚喜紀錄：DATA_UNAVAILABLE。
- 近期法人評等與目標價：`recommendations` / `rec_summary` / `ratings` 皆無資料（`ratings` 子命令在本工具版本不存在），DATA_UNAVAILABLE。
- 本次未能以 WebSearch 補充公司公告或法說會資訊（本代理環境未提供 WebSearch 工具）。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價（TWD） | 275.5 | 前收 263.0（日變動 +4.75%） | n/a | 僅價格資料，無基本面判斷 |
| 52 週高 / 低（TWD） | NaN / NaN | n/a | n/a | DATA_UNAVAILABLE |
| 50 日 / 200 日均線（TWD） | null / null | n/a | n/a | DATA_UNAVAILABLE |
| 市值（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 營收成長 YoY（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 淨利率 Net margin | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 毛利率 / 營益率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| FCF / NI | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 0.9 以上為健康 | DATA_UNAVAILABLE |
| Debt / Equity | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Current ratio | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Net debt（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Trailing P/E | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| Forward P/E | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| EV/EBITDA | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| P/FCF | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| 6 個月內部人淨買賣 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| 下次財報日 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |

## Red flags
- 財務報表完全缺漏（損益、資產負債、現金流三表皆空），無法驗證獲利與現金流品質。
- 市值與流通股數為 null，無法換算估值或以億 TWD 表示規模。
- 52 週高低與均線為空，技術面與基本面的交叉驗證無法進行。
- 無下次財報日與 EPS 驚喜紀錄，無法規劃催化劑時程。
- 快取內容疑似為部分刷新（`_misses` 為空但各欄位皆空），資料來源可靠性存疑；建議確認 cache 刷新流程是否完整，不應將 2026-11-28 的舊報告內容回填本報告。
- 資料時效：快取時間戳為 2026-11-29 02:40 UTC，在分析日當天，未見事後資料。

FUNDAMENTALS REPORT COMPLETE
