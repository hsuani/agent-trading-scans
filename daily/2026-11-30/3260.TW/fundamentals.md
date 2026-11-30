# Fundamentals — 3260.TW（威剛科技）as of 2026-11-30

## Executive summary
本次 yfinance 即時抓取（`pipeline/tools/yf`）與 repo 快取（`prices/yf/3260.TW.json`）的財務三表、內部人交易、股東結構、分析師評等與財報日全部為空陣列或 null，連續多日（2026-11-22、2026-11-29 報告亦同）皆無法取得基本面資料，因此財務健全度與估值吸引力**無法判定，狀態為 DATA_UNAVAILABLE**。唯一可用資料為價格與技術指標：2026-11-30 收盤 276.0 TWD，位於 MA20（282.0）下方、MA50（332.6）與 MA200（378.0）更下方，52 週區間為 171.5–525.0 TWD，股價距 52 週高點 -47.4%。本報告不含任何推論性財務數字，下游如需基本面判斷，需待財務資料補齊後重跑。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、三至五年 CAGR、YoY、分部結構：DATA_UNAVAILABLE（`financials` / `quarterly_fin` 回傳 `[]`）。
- ROE、ROIC：DATA_UNAVAILABLE（損益與資產負債資料皆缺）。
- `info` 僅回傳 `trailingPegRatio: null`，`longBusinessSummary` 與產業別缺漏，無法確認公司業務組成與記憶體模組 / 儲存產品的營收占比。

## Cashflow & balance sheet
- 經營現金流、資本支出、FCF、FCF/NI：DATA_UNAVAILABLE（`cashflow` / `quarterly_cf` 回傳 `[]`）。健康門檻為 FCF/NI > 0.9，本次無法檢驗。
- 淨負債、流動比率、負債/權益比、現金部位：DATA_UNAVAILABLE（`balance_sheet` / `quarterly_bs` 回傳 `[]`）。

## Capital allocation & insider signal
- 股利、庫藏股買回、資本支出趨勢與股利覆蓋率：DATA_UNAVAILABLE。
- 內部人交易（近 6 個月）：DATA_UNAVAILABLE（`insider` 回傳 `[]`），無法計算淨買賣金額或占市值比例，因此不能給出內部人訊號方向。
- 大股東與機構持股：DATA_UNAVAILABLE（`major_holders` / `inst_holders` 回傳 `[]`）。

## Valuation
- 市值、流通股數：DATA_UNAVAILABLE（`fast_info` 的 `market_cap`、`shares` 為 null；`info` 無市值欄位），因此無法以億 TWD 表示規模。
- Trailing / forward P/E、EV/EBITDA、P/FCF、P/S 與產業中位數比較：全部 DATA_UNAVAILABLE，估值吸引力無法評估。
- 可引用的價格資訊（來源：`prices/3260.TW.csv` 與 `pipeline/tools/ta 3260.TW snapshot`）：
  - 2026-11-30 收盤 276.0 TWD，當日區間 269.0–280.0 TWD，成交量 10,772 張（CSV 單位）。
  - MA20 282.0 / MA50 332.6 / MA200 378.0 TWD，股價分別位於 -2.1% / -17.0% / -27.0%。
  - 1 個月動能 -20.3%、3 個月 -33.7%、6 個月 -33.1%、12 個月 +25.2%。
  - RSI(14) 43.8，MACD -21.0 / 訊號線 -23.5 / 柱狀 +2.5，BB %B 0.44，ATR(14) 19.8 TWD。
  - 20 日年化波動率 85.6%。

## Key catalysts
- 下次財報日與 EPS 驚喜歷史：DATA_UNAVAILABLE（`earnings_dates` 回傳 `ConnectionError`，快取為 null）。
- 近期法人評等與目標價：DATA_UNAVAILABLE（`recommendations` / `rec_summary` 為空）。
- 近期法說指引、月營收公告：本次工具鏈未取得，DATA_UNAVAILABLE。
- 近 3 個月股價 -33.7% 的成因（財報、產業價格、或其他）無法由基本面資料判定，需由 news / market 報告補充。

## Metrics table
單位說明：價格為 TWD；市值、營收、淨負債、現金流若可得應以 億 TWD 表示，本次全部 DATA_UNAVAILABLE。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價（TWD，2026-11-30） | 276.0 | 12M 動能 +25.2% | n/a | 僅價格資料 |
| 當日區間（TWD） | 269.0–280.0 | n/a | n/a | 參考 |
| 52 週高 / 低（TWD） | 525.0 / 171.5 | 距高點 -47.4%，距低點 +60.9% | n/a | 價格區間參考 |
| MA20 / MA50 / MA200（TWD） | 282.0 / 332.6 / 378.0 | n/a | n/a | 價格位於均線之下，短中長期偏弱 |
| RSI(14) / MACD 柱狀 | 43.8 / +2.5 | n/a | n/a | 中性偏弱，柱狀轉正 |
| 市值（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 營收（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 毛利率 / 營業利益率 / 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| FCF margin / FCF÷NI（健康 > 0.9） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 0.9 | DATA_UNAVAILABLE |
| Debt / Equity | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Current ratio | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Net debt（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| 現金部位（億 TWD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | DATA_UNAVAILABLE |
| Trailing P/E / Forward P/E | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| EV/EBITDA / P/FCF / P/S | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| 6 個月內部人淨買賣 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |
| 下次財報日 | DATA_UNAVAILABLE | n/a | n/a | DATA_UNAVAILABLE |

## Red flags
- 財務三表（損益、資產負債、現金流）與季報全部缺漏，獲利能力、現金流品質與槓桿無法驗證。這是本報告最大的資料缺口。
- 市值與流通股數缺漏，無法換算估值或規模。
- 股價距 52 週高點 -47.4%，近 3 個月 -33.7%，跌勢明顯但成因無基本面資料可佐證，不應在缺乏財報與新聞的情況下推論為基本面惡化或為短期情緒。
- 無下次財報日、無 EPS 驚喜紀錄、無法說或營收指引，催化劑時程無法規劃。
- 價格資料時點核對：`fast_info` 的 last_price 275.5 與 CSV 2026-11-27 收盤一致，CSV 2026-11-30 收盤為 276.0；兩者差異屬即時快照與日線收盤的差距，本報告以 CSV 日線 276.0 為準。
- 資料時效：本報告以 2026-11-30 為 as-of，未使用任何 2026-11-30 之後的資料。
- 快取 `prices/yf/3260.TW.json` 的 `_refreshed_at` 為 2026-11-30T02:59:50 UTC，`_misses` 為空，但財務欄位仍全為空陣列，快取完整性存疑，不應把 2026-11-22 或 2026-11-29 報告的內容回填為本次數據。

FUNDAMENTALS REPORT COMPLETE
