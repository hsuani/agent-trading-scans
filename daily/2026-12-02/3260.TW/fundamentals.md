# Fundamentals — 3260.TW 威剛 (ADATA Technology) as of 2026-12-02

## Executive summary
今日（2026-12-02）yfinance 財務報表、資產負債表、現金流量表、財報日、內部人交易、股東結構與 `info` 欄位仍全數為空（live 呼叫因 Yahoo 連線失敗，repo 快取 `prices/yf/3260.TW.json` 對應欄位亦為空陣列），與 2026-11-26、11-27、12-01 的狀況相同，因此財務健康度、現金流品質、資本配置與估值吸引力**全部無法判定（DATA_UNAVAILABLE）**。今日價格面已恢復：cnyes 快取報 285.5 TWD（前收 286.0，日內高 296.0、低 283.0），但此為 2026-12-02 09:58（台北時間）的盤中快照，並非收盤價。本報告不做財務結論，也不給交易建議；基本面需待財報與 yfinance 資料恢復後重新評估。

## Data status
- 資料截止：as-of 2026-12-02，今日未見晚於本日的資料。
- 價格（可用，但為快取盤中快照）：`fast_info` 來源 cnyes，`source: cache`，`cached_at` 2026-12-02T01:58:37+00:00（台北 09:58:37）。`last_price` 285.5、`previous_close` 286.0、`day_high` 296.0、`day_low` 283.0。`as_of` 欄位為 null，無法確認是否為收盤價。`prices/3260.TW.csv` 2026-12-02 列為 開 296 / 高 296 / 低 283 / 收 285.5 / 量 2,249（盤中未完成的數字，不可當作當日收盤）。
- 基本面（DATA_UNAVAILABLE）：以下指令 live 與 cache 皆為空：
  - `info`：僅回傳 `trailingPegRatio: null`，無 sector、市值、P/E、beta、longBusinessSummary。
  - `financials`、`quarterly_fin`、`balance_sheet`、`quarterly_bs`、`cashflow`、`quarterly_cf`：皆為 `[]`。
  - `earnings_dates`：null。
  - `insider`、`major_holders`、`inst_holders`、`recommendations`、`rec_summary`：皆為 `[]`。
  - `fast_info` 的 `market_cap`、`shares`、`fifty_day_average`、`two_hundred_day_average`、`year_high`、`year_low` 皆為 null 或 NaN。
- 指令對應說明：任務書所列 `statements`、`holders` 並非 `yf.py` 的 kind 名稱，本次改用 `financials`、`quarterly_fin`、`balance_sheet`、`cashflow`、`earnings_dates`、`insider`、`major_holders`、`inst_holders`，結果同上。
- 快取狀態：`prices/yf/3260.TW.json` 的 `_refreshed_at` 為 2026-12-02T01:59:32+00:00，`_misses` 為空，但各欄位內容為空。快取更新時間很新，卻沒有資料，表示 refresh 流程沒有把 Yahoo 失敗記入 `_misses`。
- 空陣列不等於「無交易」或「無財報」。內部人交易為空，不能解讀為內部人零買賣。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、3-5 年 CAGR、YoY、毛利率 / 營業利益率 / 淨利率趨勢、ROE、ROIC：DATA_UNAVAILABLE（financials 與 quarterly_fin 皆為空）。
- 業務組成（產品別、通路別、區域別）：`info.longBusinessSummary` 無內容，無法確認。
- 產業定性背景：威剛為台灣記憶體模組與 SSD 廠，屬 tw_memory 族群，獲利對 DRAM / NAND 報價循環敏感。這是產業常識，本報告未取得任何數字驗證，不做量化推論。
- 未引用過往報告的數字：2026-11-26 的 `sentiment.md` 曾引用新聞中的玉山投顧預估（毛利率 28.64%、2027 EPS 84.15 元），但該數字屬於 11-26 的新聞彙整，未經財報驗證，且已超過一週，本報告不採用。

## Cashflow & balance sheet
- 營運現金流、資本支出、FCF、FCF ÷ 淨利（門檻 > 0.9）、總負債、淨負債、流動比率、負債權益比、現金部位：全部 DATA_UNAVAILABLE（cashflow、balance_sheet、quarterly_cf、quarterly_bs 皆為空）。
- 因此無法判斷現金流品質是否健康，也無法判斷財務槓桿與短期償債能力。

## Capital allocation & insider signal
- 資本支出趨勢、庫藏股、股利與股利覆蓋率：DATA_UNAVAILABLE。
- 內部人交易（近 6 個月）：`insider` 回傳 `[]`，無法判定淨買賣方向與規模，也無法與市值比較（市值為 null）。
- 股東集中度（`major_holders`）與法人持股（`inst_holders`）：DATA_UNAVAILABLE。

## Valuation
- Trailing / forward P/E、EV/EBITDA、P/FCF、P/S、與同業（sector median）的比較：全部 DATA_UNAVAILABLE（info 無 P/E、市值、EBITDA，financials 為空）。
- 無法判定估值是否具吸引力。
- 非估值的價格位置參考：今日盤中 285.5 TWD，前收 286.0，日內區間 283.0 – 296.0。52 週高低點與 MA50、MA200 在今日 `fast_info` 中為 null，本報告不自行推算或沿用前一日數字。

## Key catalysts
- 下次財報日與 EPS 歷史（surprise）：`earnings_dates` 為 null，DATA_UNAVAILABLE。
- 近期法說會指引、月營收、DRAM / NAND 報價變動：本工具無資料，無法列出具體可驗證的基本面催化劑。
- 可觀察的價格事件（技術面，非基本面）：2026-11-30 收 282，12-01 收 286，12-02 盤中 285.5。價格自 2026-11-26 收盤 244.0 回升，目前已站回 11-26 前收 271 之上。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價（TWD，盤中快照） | 285.5（前收 286.0；2026-12-02 09:58 台北） | n/a | n/a | 可用，非收盤價 |
| 日內高 / 低（TWD） | 296.0 / 283.0 | n/a | n/a | 波動偏大 |
| 52 週高 / 低（TWD） | DATA_UNAVAILABLE（year_high / year_low 為 NaN） | n/a | n/a | 無法評估 |
| MA50 / MA200（TWD） | DATA_UNAVAILABLE（fifty_day / two_hundred_day 為 null） | n/a | n/a | 無法評估 |
| 市值（TWD 億） | DATA_UNAVAILABLE（market_cap、shares 為 null） | n/a | n/a | 無法評估 |
| 營收（TWD 億） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 毛利率 / 營業利益率 / 淨利率 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| ROE / ROIC | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| FCF / FCF ÷ NI | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 淨負債（TWD 億）/ 流動比率 / D/E | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 資本支出 / 股利 / 庫藏股 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| P/E（trailing / forward） | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| EV/EBITDA、P/FCF、P/S | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 內部人淨買賣（6 個月） | DATA_UNAVAILABLE（insider 為 []） | n/a | n/a | 無法評估 |
| 股東集中度 / 法人持股 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 分析師評等 | DATA_UNAVAILABLE（recommendations、rec_summary 為 []） | n/a | n/a | 無法評估 |
| 下次財報日 | DATA_UNAVAILABLE（earnings_dates 為 null） | n/a | n/a | 無法評估 |

註：金額單位若日後取得資料，TWD 以 億 標示，不與 B 混用。目前沒有任何可換算的金額數字。

## Red flags
- 基本面資料連續多日缺失（2026-11-26、11-27、12-01、12-02 皆同），財務健康度無法評估。空值不可解讀為健康或不健康。
- 快取 refresh 的時間戳記是最新的，`_misses` 為空，但內容仍為空。這表示資料管線會把失敗的 refresh 當成成功，需要檢查 `refresh-cache` 流程。
- 今日價格為盤中快照（09:58 台北），`as_of` 為 null，不可當作 2026-12-02 收盤價使用。
- 價格來源為 cache（cnyes），非 live，時效性需注意。
- 近期價格波動大（12-02 日內振幅 296 至 283，以高點計約 4.4%），且 2026-11-26 單日跌約 10%，風險控制需留意。
- 內部人交易無法驗證，無法排除大股東或經營層減持的風險。

FUNDAMENTALS REPORT COMPLETE
