# Fundamentals — 3260.TW 威剛 ADATA as of 2026-12-10

## Executive summary
本次基本面資料嚴重缺漏：yfinance 快取中 info、損益表、資產負債表、現金流量表、內部人交易、股東結構與法人持股皆為空值（快取 `_misses` 亦未列出補抓成功項目），且 WebSearch 工具在本環境不可用，無法以外部來源補足。因此無法判定財務健康度，也無法計算 P/E、EV/EBITDA、P/FCF、P/S、P/B 等估值倍數，所有相關欄位皆標為 DATA_UNAVAILABLE。唯一可用的是價格面資料：最新收盤 269.0 TWD（12/9），位於 50 日均線 316.53 與 200 日均線 375.94 之下，且較區間高點 525.0 TWD 回落約 49%，估值吸引力只能以價格趨勢間接描述，無法下結論。

## 資料來源與時效
- 來源：`pipeline/tools/yf 3260.TW <subcommand>` 全數回傳 source=cache（快取時間 2026-12-09T20:33:57Z）。info 僅有 `trailingPegRatio: null`；financials、quarterly_fin、balance_sheet、quarterly_bs、cashflow、quarterly_cf、insider、major_holders、inst_holders、recommendations、rec_summary 皆為空陣列；earnings_dates 為 null。
- `fast_info` 報價來源為 cnyes 快取：last 269.0、previous_close 272.0、day high 277.5、day low 267.0，currency TWD。
- 價格歷史來源：`prices/3260.TW.csv`，共 333 根日 K，最後一根為 2026-12-09（收 269.0）。資料截止為前一完整交易日，符合本次 as-of 2026-12-10 的情境，無超出日期之資料。
- 均線與區間為本報告自行由 CSV 收盤價計算：50 日均線 316.53、200 日均線 375.94；近 252 根收盤區間 高 525.0 / 低 174.5。
- 資料缺口：無法取得市值、流通股數、EPS、營收、毛利、營業利益、淨利、ROE、ROIC、負債、現金、CAPEX、股利與買回資料。未引用任何其他 daily/<date> 報告的數字。

## Revenue & profitability
- 營收與獲利趨勢：DATA_UNAVAILABLE（年度與季度損益表皆為空）。無法計算 3-5 年 CAGR、YoY、季增率。
- 毛利率 / 營業利益率 / 淨利率：DATA_UNAVAILABLE。
- ROE / ROIC：DATA_UNAVAILABLE。
- 營收結構（產品別）：本次未取得；ADATA 為記憶體模組與儲存產品廠（依任務描述），產品組合數字 DATA_UNAVAILABLE。

## Cashflow & balance sheet
- FCF 與 FCF/淨利比：DATA_UNAVAILABLE（現金流量表為空）。無法判斷是否達 0.9 以上的健康門檻。
- 負債、流動比率、負債權益比、淨負債 / EBITDA：DATA_UNAVAILABLE。
- 現金部位：DATA_UNAVAILABLE。

## Capital allocation & insider signal
- CAPEX 趨勢：DATA_UNAVAILABLE。
- 股利與股利覆蓋率、買回：DATA_UNAVAILABLE。
- 內部人持股比例與近 6 個月內部人交易：DATA_UNAVAILABLE。insider 快取為空陣列，依規定不推論為零交易，不得解讀為無內部人買賣。
- 機構持股比例與家數：DATA_UNAVAILABLE（inst_holders 與 major_holders 皆為空）。

## Valuation
- 本次無 trailing / forward EPS、市值與流通股數，無法計算 P/E、EV/EBITDA、P/FCF、P/S、P/B，與同業或產業中位數比較皆為 n/a。
- 唯一可觀察的是價格相對均線位置：收盤 269.0 低於 50 日均線（316.53）約 15.0%，低於 200 日均線（375.94）約 28.5%。這是技術面與價格動能的描述，不代表估值便宜或昂貴，不能視為基本面估值結論。
- 近 5 個交易日收盤：12/3 282.0、12/4 276.5、12/7 269.0、12/8 272.0、12/9 269.0，短線在 269 至 282 區間整理。

## Key catalysts
- 下次財報日期：DATA_UNAVAILABLE（earnings_dates 為 null）。
- 近期指引（guidance）與業務區段變化：DATA_UNAVAILABLE。WebSearch 工具在本環境不可用，未能補充外部新聞或法說內容。
- 分析師評等與目標價：DATA_UNAVAILABLE（rec_summary、recommendations 為空）。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價（TWD） | 269.0（2026-12-09） | n/a | n/a | 資料可用，來源 cache |
| 50 日均線（TWD，自算） | 316.53 | n/a | n/a | 價格低於均線，趨勢偏弱 |
| 200 日均線（TWD，自算） | 375.94 | n/a | n/a | 價格低於均線，長期趨勢偏弱 |
| 52 週收盤區間（TWD，自算） | 高 525.0 / 低 174.5 | n/a | n/a | 距高點約 -49% |
| 營收（TWD 億） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 毛利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 營業利益率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| FCF / 淨利 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估（健康門檻 >0.9） |
| 流動比率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 負債權益比 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 淨負債 / EBITDA | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| P/E（trailing / forward） | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| EV/EBITDA | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| P/S、P/B、P/FCF | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 股利 / 買回 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 內部人 6 個月交易 | DATA_UNAVAILABLE | n/a | n/a | 不可推論為零 |
| 機構持股比例 / 家數 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |

## Red flags
- 基本面資料完全缺漏（損益、資產負債、現金流、股東、內部人、評等皆為空），本報告無法完成財務健康與估值判斷，下游研究者應將基本面視為未知，而非正面或負面。
- 價格距 52 週高點回落約 49%，且位於 50 日與 200 日均線之下，趨勢偏弱；但這只是價格訊號，不能替代財務驗證。
- 下次財報日與近期指引皆不可得，無法評估財報事件風險。
- 近期收盤在 269 至 282 區間震盪，前一日收 272、當日收 269，缺乏可由基本面支撐的方向判斷。
- 本次無法以 WebSearch 補抓外部資料；若要完成完整基本面，需於資料恢復後重新抓取 yfinance 報表與法說資訊。

FUNDAMENTALS REPORT COMPLETE
