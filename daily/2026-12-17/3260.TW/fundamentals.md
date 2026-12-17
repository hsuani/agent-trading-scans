# Fundamentals — 3260.TW (威剛 ADATA) as of 2026-12-17

**狀態：DATA_UNAVAILABLE**

## Executive summary
本次重掃（RE-SCAN）仍無法取得 3260.TW 的財務基本面資料。Yahoo Finance 相關端點（info、financials、balance_sheet、cashflow、insider、major_holders、inst_holders、rec_summary 等）全數遭 agent proxy 以 HTTP 403 阻擋，快取檔 `prices/yf/3260.TW.json` 內所有財報、內部人、持股與分析師欄位皆為空陣列或 null。因此無法判斷財務健康度與估值是否具吸引力，本報告不產生任何數字推估。僅能提供價格面背景（收盤 313.0 TWD），供下游參考。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、ROE、ROIC 均無資料（financials / quarterly_fin 回傳空陣列）。
- 無法計算 3-5 年 CAGR、YoY 趨勢、毛利率/營益率/淨利率走勢。
- 產業段落（segment mix）需要 info.longBusinessSummary，但 info 端點同樣失效，無法取得。

## Cashflow & balance sheet
- cashflow / quarterly_cf 回傳空陣列，FCF、FCF/NI 無法計算。
- balance_sheet / quarterly_bs 回傳空陣列，淨負債、流動比率、負債權益比、現金部位均無法計算。
- 注意：實際數字需以台灣財報（公開資訊觀測站）取得，但本工具鏈不允許直接抓取財經頁面，故不採用。

## Capital allocation & insider signal
- insider 回傳空陣列（最近 6 個月內部人交易無資料），無法判斷淨買賣方向與規模。
- major_holders、inst_holders 回傳空陣列，無股權集中度與法人持股資料。
- 資本支出、買回、股利覆蓋率均無資料。

## Valuation
- info 端點無 P/E、forward P/E、市值、EV/EBITDA、P/FCF、P/S 資料，全部列為 n/a。
- 價格面（非基本面）：fast_info（cnyes feed）顯示 last_price 313.0 TWD，previous_close 290.5 TWD，day_high 315.0，day_low 295.5。本地價格 CSV（`prices/3260.TW.csv`，2026-12-17 收盤 313，當日量 20152）顯示當日 +7.7%（相對 290.5）。
- 近 5 個交易日收盤（CSV）：12-11 256.5、12-14 250.5、12-15 264.5、12-16 290.5、12-17 313。
- 估值相對 tw_memory 同業中位數無法比較（缺基本面，無法估算）。

## Key catalysts
- earnings_dates 回傳失敗（ConnectionError / 403），下次財報日期與歷史 EPS surprise 無資料，標示 n/a。
- 分析師評等（rec_summary / recommendations）無資料。
- 近兩日價格動能（12-16 自 264.5 上漲至 290.5，約 +9.8%；12-17 再漲 +7.7%）屬技術面範疇，本報告不做判斷，請參考 `technical` 相關報告。
- 產業面催化劑（DRAM / NAND 報價、記憶體週期）不在本報告範圍內，請參考同日 `news.md` 與 `market.md`。

## 資料取得紀錄
- 執行 `pipeline/tools/yf 3260.TW <kind>`，13 個端點重試一次（yf.py 無 `fresh` 旗標，live 失敗時自動退回快取）。
- live 呼叫結果：fast_info 回傳快取（source: cache, cached_at 2026-12-17T12:49:02+00:00）；其餘端點多數回傳 ConnectionError（curl 7，CONNECT tunnel failed, response 403），proxy 訊息指出 query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com、finance.yahoo.com 被此 session 網路設定禁止。
- 快取 `prices/yf/3260.TW.json`（refreshed 2026-12-17T12:50:08+00:00）：所有財務與股權欄位為空，`_misses` 為空陣列，info 僅含 trailingPegRatio: null。
- 未使用任何 WebFetch 或繞過 proxy 的手段。
- 資料時效：本報告 as-of 2026-12-17，無超出日期的資料。

## Metrics table
單位說明：本表無任何可量化的財務金額，故不涉及 億 / B 換算；待資料恢復後，TWD 金額將以億元表示，USD 以 B/M 表示，兩者不混用。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（TWD 億） | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 毛利率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 營業利益率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 淨利率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| ROE | n/a | n/a | n/a | DATA_UNAVAILABLE |
| ROIC | n/a | n/a | n/a | DATA_UNAVAILABLE |
| FCF margin | n/a | n/a | n/a | DATA_UNAVAILABLE |
| FCF / NI | n/a | n/a | >0.9 健康 | DATA_UNAVAILABLE |
| 淨負債（TWD 億） | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 流動比率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 負債權益比 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 資本支出（TWD 億） | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 內部人淨買賣（6 個月） | n/a | n/a | n/a | DATA_UNAVAILABLE |
| Trailing P/E | n/a | n/a | n/a | DATA_UNAVAILABLE |
| Forward P/E | n/a | n/a | n/a | DATA_UNAVAILABLE |
| EV/EBITDA | n/a | n/a | n/a | DATA_UNAVAILABLE |
| P/FCF | n/a | n/a | n/a | DATA_UNAVAILABLE |
| P/S | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 收盤價（TWD，價格面） | 313.0 | 前收 290.5（+7.7%） | n/a | 價格資料有效（cnyes / CSV） |
| 下次財報日 | n/a | n/a | n/a | DATA_UNAVAILABLE |

## Red flags
- 基本面資料完全缺失（yfinance 財報、資產負債、現金流、內部人、股權、分析師皆無），無法排除財務風險。
- 無法確認 P/E、EV/EBITDA 等估值指標，估值是否具吸引力無從判斷。
- 下次財報日未知，無法評估財報事件風險。
- 近兩日股價大幅上漲（12-16 收 290.5、12-17 收 313），在缺乏基本面支撐的情況下，單純依價格動能解讀需審慎。
- 本報告僅為資料缺口紀錄，不構成任何交易建議；交易決策由 trader 負責。

FUNDAMENTALS REPORT COMPLETE
