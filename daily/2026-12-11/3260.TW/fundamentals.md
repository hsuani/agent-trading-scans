# Fundamentals — 3260.TW as of 2026-12-11

## Executive summary
本次無法取得 3260.TW 的財務報表、估值倍數與內部人交易等基本面資料：yfinance 的 info、financials、balance_sheet、cashflow、季報、earnings_dates、insider、holders 全部回傳空值或連線被拒（proxy 回報 query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com、finance.yahoo.com 皆為 HTTP 403，屬本 session 網路政策限制）。目前僅能確認股價資料：最新價 256.5 TWD，前收 276.0 TWD，單日跌幅約 -7.1%，當日區間 254.5–264.5 TWD（來源為 cnyes 快取，cached_at 2026-12-11 11:12 UTC）。財務健康度與估值吸引力均無法判定，本報告不做基本面結論。

## Revenue & profitability
- 營收、毛利、營業利益、淨利、ROE、ROIC：n/a（財務報表端點無資料）。
- 3–5 年 CAGR、YoY 趨勢、產品/地區別營收組合：n/a。info.longBusinessSummary 亦未取得，無法確認業務組成。
- 無法驗證的項目不做推論。

## Cashflow & balance sheet
- FCF、FCF/NI、經營現金流、資本支出：n/a。
- 淨負債、流動比率、負債權益比、現金部位：n/a。
- 季度與年度財報皆未取得，因此無法做 Q-on-Q 或 Y-on-Y 比較。

## Capital allocation & insider signal
- 資本支出趨勢、庫藏股、股利及股利覆蓋率：n/a。
- 內部人交易（近 6 個月）：insider 端點回傳空陣列，無法判定淨買或淨賣；不可解讀為「無內部人交易」，僅代表資料未取得。
- 大股東與機構持股：major_holders / inst_holders 皆無資料（inst_holders 回傳空陣列，major_holders 連線失敗）。

## Valuation
- 本地股價：256.5 TWD（cnyes 快取）。市值、股本（shares）、流通股數皆為 null，無法計算市值。
- Trailing / forward P/E、EV/EBITDA、P/FCF、P/S：n/a。
- 50 日 / 200 日均線（fast_info 欄位）：null，無法判斷股價相對均線位置。
- 52 週高低點：NaN，無法判斷股價相對年度區間位置。
- 與產業中位數比較：無法進行。

## Key catalysts
- 下次財報日期與 EPS surprise 歷史：earnings_dates 回傳空陣列，n/a。
- 近期法說或財測指引：無資料，n/a。
- 股價層面：前收 276.0 → 最新 256.5 TWD，單日下跌約 -7.1%，成因需以新聞或公告確認；本基本面報告無法解釋原因。

## Metrics table
單位：股價為 TWD；市值與財報金額若取得應以「億 TWD」表示（本次無資料，故無金額欄位）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 最新股價 (TWD) | 256.5 | n/a（前收 276.0，單日 -7.1%） | n/a | 僅供參考 |
| 日內區間 (TWD) | 254.5–264.5 | n/a | n/a | 僅供參考 |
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
| 下次財報日 | n/a | n/a | n/a | 無法判定 |

## Red flags
- 資料缺口：全部財務報表與估值端點無資料，屬於本報告最大限制；無法確認公司財務健康度。
- 資料來源受阻：Yahoo Finance 相關主機被 proxy 以 403 拒絕，依 proxy 規範不應重試或繞行，需由政策或工具端修復後重跑。
- 單日跌幅 -7.1%（276.0 → 256.5 TWD）且快取來源為 cnyes，未與官方公告核對，價格本身亦需確認。
- 內部人交易與機構持股空值不代表沒有交易或持股，不可當作正面或負面訊號。
- 本報告未產生任何交易建議，交易判斷留待 trader。

FUNDAMENTALS REPORT COMPLETE
