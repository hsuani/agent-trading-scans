# Fundamentals — 3260.TW 威剛 (ADATA Technology) as of 2026-12-01

## Executive summary
本次 yfinance 財務報表、資產負債表、現金流量表、分析師評等、內部人交易、股東結構與 `info` 欄位全數為空（DATA_UNAVAILABLE；cache 與 live 皆無內容，`info` 僅回傳 trailingPegRatio=null），因此無法判定公司財務健康度與估值是否合理。價格面可用（cnyes feed，cache 來源）：收盤 286.0 TWD，仍低於 MA50（330.63）與 MA200（377.63），較 52 週高點 525.0 回落 45.5%，但 RSI14 為 47.2、MACD 柱狀體轉正，短期呈現止跌回穩跡象。基本面評估待財務資料恢復後補做。

## Data status
- 價格資料：可用。`fast_info` 來源 cnyes，source=cache，cached_at 2026-12-01T10:12:21+00:00；`ta snapshot` as_of 2026-12-01，與 `prices/3260.TW.csv` 最後一筆 2026-12-01 收盤 286 一致。
- 基本面資料：DATA_UNAVAILABLE。以下 `yf` 指令 live 與 cache 皆回傳空陣列或空值：`info`（僅 trailingPegRatio: null）、`statements`/`financials`、`quarterly_fin`、`balance_sheet`、`quarterly_bs`、`cashflow`、`quarterly_cf`、`earnings_dates`（空）、`recommendations`、`rec_summary`、`insider`（[]）、`major_holders`、`inst_holders`。`prices/yf/3260.TW.json` 的 `_misses` 為空，`_refreshed_at` 為 2026-12-01T10:13:16+00:00，但各欄位內容為空，代表 refresh 時未取得資料。
- `fast_info` 的 `market_cap`、`shares`、`fifty_day_average`、`two_hundred_day_average` 皆為 null，因此市值與股本無法由工具取得。
- 無任何資料晚於 2026-12-01。
- 未引用任何過往 daily/ 報告的數字。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、三年至五年 CAGR、毛利率 / 營業利益率 / 淨利率趨勢、ROE、ROIC：DATA_UNAVAILABLE（financials / quarterly_fin 皆為空）。
- 業務組成：`info.longBusinessSummary` 無內容，無法確認產品別或區域別組成。
- 產業背景僅能定性描述：威剛為台灣記憶體模組廠，與同類群組 2408.TW（南亞科）、2344.TW（華邦電）、8299.TWO（群聯）同屬 tw_memory 族群。DRAM/NAND 價格循環對其獲利影響通常較大，但本報告未取得任何數字驗證，不做量化推論。

## Cashflow & balance sheet
- FCF、FCF/NI、營運現金流、負債比、淨負債、流動比率、現金部位：DATA_UNAVAILABLE（cashflow、balance_sheet 皆為空）。
- 無法驗證現金流品質是否達到 FCF/NI > 0.9 的健康門檻。

## Capital allocation & insider signal
- 資本支出趨勢、庫藏股、股利覆蓋率：DATA_UNAVAILABLE。
- 內部人交易（近 6 個月）：`insider` 回傳 []，無法判定淨買賣方向與規模。注意：空陣列可能代表資料缺失，而非確認無交易，不應解讀為「內部人零交易」。
- 股東集中度（major_holders）與法人持股（inst_holders）：DATA_UNAVAILABLE。

## Valuation
- Trailing / forward P/E、EV/EBITDA、P/FCF、P/S：DATA_UNAVAILABLE（info 無 P/E、市值、EBITDA 等欄位；financials 為空）。
- 無法與同業中位數比較估值是否合理。
- 可用的價格相對位置（非估值指標）：收盤 286.0 TWD；MA20 280.725、MA50 330.63、MA200 377.63；52 週區間 171.5 至 525.0 TWD，目前位於區間中段偏低（距低點 +66.8%，距高點 -45.5%）。12 個月動能 +34.0%，但 3 個月 -31.2%、6 個月 -29.3%，中期趨勢偏弱。

## Key catalysts
- 下次財報日期與 EPS 預估 / 實際歷史（earnings_dates）：DATA_UNAVAILABLE。
- 近期法說會指引、營收月報、產業價格變動：本次工具無資料，無法列出具體催化劑。
- 技術面可觀察事件：價格於 2026-11-26 至 2026-12-01 間由 246 回升至 286（+16.3%），12/1 單日跳漲 +1.4%（相對前收 282），日內高點 296、低點 280；20 日均量約 8,911 單位（csv 原始成交量）。此為技術面現象，非基本面催化劑。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價（TWD） | 286.0（2026-12-01） | n/a | n/a | 可用 |
| 52 週區間（TWD） | 171.5 – 525.0 | n/a | n/a | 位於中段偏低 |
| MA20 / MA50 / MA200（TWD） | 280.725 / 330.63 / 377.63 | n/a | n/a | 股價低於 MA50、MA200 |
| RSI14 | 47.2 | n/a | n/a | 中性 |
| MACD 柱狀體 | +4.35（MACD -17.97，訊號線 -22.31） | n/a | n/a | 柱狀體轉正 |
| 20 日年化波動率 | 83.8% | n/a | n/a | 波動極高 |
| ATR14（TWD） | 19.66 | n/a | n/a | 日內波動大 |
| 12 個月動能 / 3 個月動能 | +34.0% / -31.2% | n/a | n/a | 中期轉弱 |
| 營收（TWD 億） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 毛利率 / 營業利益率 / 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| FCF / FCF÷NI | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 淨負債（TWD 億）/ 流動比率 / D/E | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 市值（TWD 億） | DATA_UNAVAILABLE（market_cap、shares 為 null） | n/a | n/a | 無法評估 |
| P/E（trailing / forward） | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| EV/EBITDA、P/FCF、P/S | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 內部人淨買賣（6 個月） | DATA_UNAVAILABLE（insider 為空） | n/a | n/a | 無法評估 |
| 分析師評等 | DATA_UNAVAILABLE（recommendations、rec_summary 為空） | n/a | n/a | 無法評估 |
| 下次財報日 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |

註：本表金額單位若日後取得資料，TWD 以億為單位標示，不與 B 混用。目前無任何金額數字可換算。

## Red flags
- 基本面資料全數缺失（財報、資產負債、現金流、估值、內部人、評等皆為空），本報告無法完成財務健康度評估，不可將空值解讀為健康或不健康。
- `prices/yf/3260.TW.json` 的 refresh 時間雖為 2026-12-01，但內容為空，表示 yfinance 快取更新失敗但未記錄於 `_misses`，資料管線需要檢查。
- 前一日（2026-11-30）因價格資料中斷而 PRICE_DATA_UNAVAILABLE，今日價格已恢復，但 fast_info 來源為 cache 而非 live，需注意時效。
- 價格仍低於 MA50 與 MA200，3 個月與 6 個月動能為負，中期趨勢偏弱。
- 20 日年化波動率 83.8%，風險控制需留意。
- 內部人交易無法驗證，無法排除大股東或經營層減持的風險。

FUNDAMENTALS REPORT COMPLETE
