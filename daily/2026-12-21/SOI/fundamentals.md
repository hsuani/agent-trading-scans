# Fundamentals — SOI as of 2026-12-21

## Executive summary
基本面資料狀態：**DATA_UNAVAILABLE**。本次 yf 工具所有財報、資產負債表、現金流、估值、內部人與機構持股欄位皆為空值，repo 快取 `prices/yf/SOI.json` 亦僅含 `quoteType: NONE` 與空陣列（`_refreshed_at` 2026-12-20T12:02:32+00:00），無任何可用財務數字。因此無法對 SOI 的財務健康度或估值吸引力給出任何判斷，本報告不提供結論性評分。另外，SOI 的代號身分尚未經過確認（見下方「代號身分」），在確認前不應套用任何同代號公司的數據。

## Revenue & profitability
- 營收與 3-5 年 CAGR：DATA_UNAVAILABLE（`financials` 回傳 `[]`）
- 營收 YoY、季度趨勢：DATA_UNAVAILABLE（`quarterly_fin` 回傳 `[]`）
- 分部結構：DATA_UNAVAILABLE（`info.longBusinessSummary` 未回傳，`info` 僅含 quoteType/symbol 等欄位）
- 毛利率 / 營業利益率 / 淨利率、ROE、ROIC：DATA_UNAVAILABLE

## Cashflow & balance sheet
- FCF margin、FCF/NI：DATA_UNAVAILABLE（`cashflow`、`quarterly_cf` 回傳 `[]`）
- 淨負債、流動比率、負債權益比、現金部位：DATA_UNAVAILABLE（`balance_sheet`、`quarterly_bs` 回傳 `[]`）

## Capital allocation & insider signal
- 資本支出趨勢、買回、股利覆蓋率：DATA_UNAVAILABLE
- 內部人交易（近 6 個月）：DATA_UNAVAILABLE（`insider` 回傳 `[]`；無法判斷淨買入或淨賣出，亦無法與市值比較）
- 機構持股集中度：DATA_UNAVAILABLE（`major_holders`、`inst_holders` 回傳 `[]`）

## Valuation
- 市價、市值、流通股數：DATA_UNAVAILABLE（`fast_info` 所有欄位為 null，`year_high`/`year_low` 為 NaN）
- trailing / forward P/E、EV/EBITDA、P/FCF、P/S：DATA_UNAVAILABLE
- 與產業中位數比較：無法進行（無 SOI 自身數據可比）

## Key catalysts
- 下次財報日與 EPS surprise 歷史：DATA_UNAVAILABLE（`earnings_dates` 回傳 yfinance 連線錯誤）
- 近期指引（guidance）：DATA_UNAVAILABLE
- 分部變化：DATA_UNAVAILABLE
- 非財務線索（僅供辨識，未驗證）：Serenity 來源貼文（`serenity/signals.json`）提到 "licenses like $SOI and others given to Chinese manufactures"，語境為中國晶片設備與供應鏈管制、wafer tracking 與終端流向可見度。此語境與 Soitec（Euronext 代號 SOI，SOI 矽晶圓）較相符，但本次無法以工具驗證，僅列為待確認線索，不作為基本面判斷依據。

## 代號身分（阻斷問題）
- `daily/2026-12-21/SOI/sentiment.md` 記錄：網路搜尋顯示 NYSE 上 Solaris Energy Infrastructure 代號為 SEI，而非 SOI；此為該報告的交叉比對結果，未經本次工具驗證。
- `serenity/serenity.json` 顯示 SOI 為 `in_universe: false`，即不在目前掃描宇宙內。
- 建議在重跑本任務前，先確認 SOI 的正確交易所與代號（例如是否指 Soitec 的 Euronext 代號，或其他 US 代號），再以正確代號取得財務數據。

## Metrics table
單位：本表無任何可用數值，故無 億 / B / M 換算需求。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD B) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 營收 CAGR 3-5y | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 毛利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 營業利益率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| ROE | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| FCF margin | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| FCF / NI | DATA_UNAVAILABLE | n/a | >0.9 健康 | 無法判斷 |
| 淨負債 (USD M) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 流動比率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 負債權益比 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| Trailing P/E | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| Forward P/E | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| EV/EBITDA | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| P/FCF | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| P/S | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 內部人淨買賣 (6mo) | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |
| 下次財報日 | DATA_UNAVAILABLE | n/a | n/a | 無法判斷 |

## Red flags
- 基本面全部缺失（DATA_UNAVAILABLE）：yf 財報、估值、內部人、機構持股欄位皆為空，無法完成任何財務健康度評估。
- 代號身分未確認：SOI 不在掃描宇宙內，且 sentiment 報告指出 SOI 與 SEI 的混淆風險；在確認前任何數據都可能對應錯誤公司。
- 資料來源受限：yfinance 相關主機於本 session 遭 proxy 拒絕（HTTP 403），repo 快取亦為空殼，無替代來源可用。
- 時間點：系統日期為 2026-12-20，as-of 日期 2026-12-21 尚未到達；本報告未使用任何晚於 2026-12-21 的資料，也未沿用任何舊數值。
- 歷史脈絡：`daily/2026-12-14/SOI/market.md` 亦為 PRICE_DATA_UNAVAILABLE，顯示此問題並非單日狀況。

FUNDAMENTALS REPORT COMPLETE
