# Fundamentals — 3260.TW 威剛 (ADATA Technology) as of 2026-12-17

## Executive summary
本次無法判定 3260.TW 的財務健康度與估值吸引力。yfinance 的 info、財報（年度與季度）、資產負債表、現金流量表、內部人交易、股東結構與財報日期端點全部回傳空值或連線被 proxy 以 HTTP 403 拒絕；repo 內的 yf 快取與前一份（2026-12-11）基本面報告亦為空資料，無法替代。目前僅能取得價格資料：2026-12-16 收盤 290.5 TWD，前收 264.5 TWD，單日上漲約 +9.8%，當日區間 257.0–290.5 TWD，來源為 cnyes 快取。本報告不對公司基本面做任何結論，待資料端點恢復後需重跑。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、ROE、ROIC：n/a（financials / quarterly_fin 回傳空陣列）。
- 3–5 年 CAGR、YoY 趨勢、產品或地區別營收組合：n/a。info.longBusinessSummary 未取得，無法確認業務組成（memory module / 儲存產品比重無從驗證）。
- 無法驗證的項目不做推論。

## Cashflow & balance sheet
- 經營現金流、資本支出、FCF、FCF margin、FCF / NI：n/a（cashflow / quarterly_cf 回傳空陣列）。
- 淨負債、現金部位、流動比率、負債權益比：n/a（balance_sheet / quarterly_bs 回傳空陣列）。
- 無季度或年度財報，無法做 Q-on-Q 或 Y-on-Y 比較。

## Capital allocation & insider signal
- 資本支出趨勢、庫藏股、股利與配息覆蓋率：n/a。
- 內部人交易（近 6 個月）：insider 端點回傳空陣列，無法判定淨買或淨賣，也無法計算相對市值的規模。空資料不代表沒有交易。
- 大股東與機構持股：major_holders 回傳 CONNECT tunnel 403 錯誤，inst_holders 回傳空陣列，n/a。

## Valuation
- 市值、流通股數（shares）：null，無法計算市值。
- Trailing / Forward P/E、EV/EBITDA、P/FCF、P/S：n/a，無法與產業中位數比較。
- 50 日 / 200 日均線：fast_info 回傳 null，無法判斷股價相對均線位置。
- 52 週高低點：NaN，無法判斷股價在年度區間的位置。
- 本地價格資料（cnyes 快取，與 repo prices/3260.TW.csv 一致）：
  - 2026-12-15 收盤 264.5 TWD
  - 2026-12-16 收盤 290.5 TWD（+9.8%），當日最高 290.5、最低 257.0，成交量 20,416 股（單位依 csv 原值）。
  - 單日量價明顯放大（前一交易日量 4,848），成因需以新聞或公告確認，本基本面報告無法解釋。

## Key catalysts
- 下次財報日與 EPS surprise 歷史：earnings_dates 回傳空陣列，n/a。
- 近期法說、財測指引、營收月報：無資料，n/a。
- 股價層面：2026-12-10 至 12-16 間價格由 276.0 跌至 250.5（12-14），再反彈至 290.5（12-16），12-16 單日放量上漲為最近的價格事件。
- 資料時點：本報告以 2026-12-17 為 as-of，但最新可得價格僅到 2026-12-16（快取 cached_at 2026-12-16 17:01 UTC）。2026-12-17 之後的資料視為未知，不納入本報告。

## Metrics table
單位：股價為 TWD；市值與財報金額若取得應以「億 TWD」表示（本次無金額資料，故無金額欄位）。Sector median 為估計值，本次皆為 n/a。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價 (TWD) | 290.5 (2026-12-16) | n/a（前收 264.5，單日 +9.8%） | n/a | 僅供參考 |
| 日內區間 (TWD) | 257.0–290.5 | n/a | n/a | 僅供參考 |
| 市值 (億 TWD) | n/a | n/a | n/a | 無法判定 |
| 營收 (億 TWD) | n/a | n/a | n/a | 無法判定 |
| 毛利率 / 營益率 / 淨利率 | n/a | n/a | n/a | 無法判定 |
| ROE / ROIC | n/a | n/a | n/a | 無法判定 |
| FCF / FCF margin | n/a | n/a | n/a | 無法判定 |
| FCF / NI | n/a | n/a | n/a | 無法判定 |
| 淨負債 (億 TWD) | n/a | n/a | n/a | 無法判定 |
| 流動比率 | n/a | n/a | n/a | 無法判定 |
| 負債權益比 | n/a | n/a | n/a | 無法判定 |
| Trailing / Forward P/E | n/a | n/a | n/a | 無法判定 |
| EV/EBITDA | n/a | n/a | n/a | 無法判定 |
| P/FCF / P/S | n/a | n/a | n/a | 無法判定 |
| 股利殖利率 / 配息覆蓋 | n/a | n/a | n/a | 無法判定 |
| 內部人淨買賣（6 個月） | n/a（空資料） | n/a | n/a | 無法判定 |
| 50日 / 200日均線 | n/a | n/a | n/a | 無法判定 |
| 下次財報日 | n/a | n/a | n/a | 無法判定 |

## Red flags
- 資料缺口：全部財務報表、估值、內部人與股東端點無資料，是本報告最大限制，無法確認公司財務健康度或估值水準。
- 資料來源受阻：Yahoo Finance 相關主機（query1/query2、guce、fc、finance）與 ws.api.cnyes.com 被 proxy 以 403 拒絕。依 proxy 規範不應繞行，需由網路政策或工具端修復後重跑。
- 快取無法替代：repo 內 prices/yf/3260.TW.json 與前一份報告的基本面欄位皆為空，不能用於回填。
- 單日 +9.8% 的價格變動未經官方公告核對，且來源為 cnyes 快取。
- 空資料不等於無交易或無持股，內部人與機構持股空值不可當作正面或負面訊號。
- 本報告未產生任何交易建議，交易判斷留待 trader。

FUNDAMENTALS REPORT COMPLETE
