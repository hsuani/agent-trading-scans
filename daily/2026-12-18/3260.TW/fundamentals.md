# Fundamentals — 3260.TW as of 2026-12-18

## Executive summary
本次無法完成 3260.TW 的基本面評估。yfinance 的財報、資產負債表、現金流量、內部人交易、股東結構與財報日曆等端點全部回傳空值或錯誤，原因是本 session 的網路政策拒絕連到 Yahoo Finance 相關主機 (HTTP 403)，且 info 僅回傳快取中的空欄位。目前僅能取得快取的股價報價 (318.0 TWD，前收 313.0 TWD)，財務健康度與估值吸引力均無法判斷，結論為**資料不足，無法評等**。建議待資料來源恢復或改用可達的台股財報來源 (如 MOPS 公開資訊觀測站) 後重新產出本報告。

## Revenue & profitability
- 營收、毛利、營業利益、淨利的年度與季度財報 (financials / quarterly_fin) 均回傳空陣列 `[]`，無法計算 3-5 年 CAGR、YoY 趨勢或各率 (毛利率 / 營益率 / 淨利率)。
- ROE、ROIC: n/a。
- 公司業務與分部組成: info.longBusinessSummary 未取得，無法確認產業與營收結構。依股票代號推測為記憶體模組相關公司，此點屬未經驗證的推論，需以官方資料核對。

## Cashflow & balance sheet
- 現金流量表 (cashflow / quarterly_cf) 回傳 `[]`，FCF、FCF/NI 均為 n/a。
- 資產負債表 (balance_sheet / quarterly_bs) 回傳 `[]`，淨負債、流動比率、負債權益比、現金部位均為 n/a。

## Capital allocation & insider signal
- 資本支出、買回、股利: 無資料，n/a。
- 內部人交易 (insider, 近 6 個月): 回傳 `[]`，無法判斷淨買或淨賣，也無法換算相對市值的規模。
- 大股東與機構持股 (major_holders / inst_holders): 回傳 `[]`，集中度 n/a。

## Valuation
- 本次可取得的價格資料僅有快取報價: 最新價 318.0 TWD、前收 313.0 TWD (單日約 +1.6%)、當日高 318.0 / 低 301.0 TWD，來源為 cnyes 快取 (cached_at 2026-12-18T12:27 UTC)。此為當日資料，未晚於 DATE，但屬快取、未經即時驗證。
- 市值 (market_cap)、股本 (shares)、50 / 200 日均線、52 週高低: 皆為 null 或 NaN，n/a。
- P/E (trailing / forward)、EV/EBITDA、P/FCF、P/S 與產業中位數: 全部 n/a，無法與同業比較。

## Key catalysts
- 下次財報日與歷史 EPS 驚喜 (earnings_dates): 請求失敗 (ConnectionError, 403)，n/a。
- 近期法說或財測指引: 本工具無法取得，需另行查證公司重訊或法說會資料。
- 目前可確認的事件僅有 DATE 當日的股價波動 (單日範圍 301-318 TWD)，成因未知。

## Metrics table
單位說明: 本表無任何可換算金額，故未使用 億 或 B/M。日後取得台股財報後，TWD 金額一律以 億 表示。

| 指標 | 最新值 | YoY | 產業中位數 (估計) | 評等 |
|---|---|---|---|---|
| 最新股價 (TWD) | 318.0 | 前收 313.0 (日變動約 +1.6%) | n/a | 僅快取，未驗證 |
| 當日區間 (TWD) | 301.0 - 318.0 | n/a | n/a | n/a |
| 市值 (億 TWD) | n/a | n/a | n/a | 無資料 |
| 營收 (億 TWD) | n/a | n/a | n/a | 無資料 |
| 毛利率 / 營益率 / 淨利率 | n/a | n/a | n/a | 無資料 |
| ROE / ROIC | n/a | n/a | n/a | 無資料 |
| FCF 與 FCF/NI | n/a | n/a | n/a | 無資料 |
| 淨負債 (億 TWD) | n/a | n/a | n/a | 無資料 |
| 流動比率 / 負債權益比 | n/a | n/a | n/a | 無資料 |
| P/E (trailing / forward) | n/a | n/a | n/a | 無資料 |
| EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | 無資料 |
| 內部人淨買賣 (6 個月) | n/a | n/a | n/a | 無資料 |
| 下次財報日 | n/a | n/a | n/a | 無資料 |

## Red flags
- 資料完全缺失: 所有財報、估值、內部人與股東端點皆失敗，基本面無法評估，這本身就是最大的風險，不能將缺資料解讀為健康或不健康。
- 網路政策阻擋: 本 session 對 query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com、ws.api.cnyes.com 與 mis.twse.com.tw 均回傳 403，屬政策拒絕，未嘗試繞過。
- 報價來源為快取: 股價未經即時驗證，不宜作為估值計算的依據。
- 股票代號與公司身分未經驗證: 無 longBusinessSummary，產業與業務判斷只能依代號推測。

FUNDAMENTALS REPORT COMPLETE
