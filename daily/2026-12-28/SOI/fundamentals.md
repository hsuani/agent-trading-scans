# Fundamentals — SOI as of 2026-12-28

## Executive summary
DATA_UNAVAILABLE. `pipeline/tools/yf SOI` 所有子命令（info、fast_info、financials、balance_sheet、cashflow）皆無可用財務資料，沙箱代理對 Yahoo Finance 網域回傳 HTTP 403，且 info 僅回傳 `quoteType: NONE`、`symbol: SOI`，無公司名稱、交易所、市值或價格。因此本報告無法評估財務健康度與估值，不提供任何數字。

## 標的識別
- `serenity/serenity.json`（generated_at 2026-12-27T13:06:48+00:00）中，SOI 出現 3 次提及、最後提及 2026-12-23 01:52，情緒標記為 bull（pos 2 / neg 0 / neu 1），`in_universe: false`，列於 `new_picks`。
- 該 JSON 擷取到的推文內容中，未見 SOI 的 cashtag 原文，因此「SOI = Soitec（Euronext SOI.PA）」僅為任務提示的推測，**未經資料驗證**。
- 任務提示提及的 US 上市 SOI 亦無法由 yf 確認（yf 回傳 `possibly delisted; no price data found`）。
- 若要確認標的，需由 Serenity 原始推文或其他可用來源確認交易所代號（例如 SOI.PA），再重新抓取 yf 資料。本報告未使用任何記憶或網路資料補值。

## 收入與獲利能力
DATA_UNAVAILABLE（financials 回傳空陣列 `[]`）。

## 現金流與資產負債表
DATA_UNAVAILABLE（cashflow、balance_sheet 回傳空陣列 `[]`）。

## 資本配置與內部人訊號
DATA_UNAVAILABLE（insider 等資料未在本次查詢範圍內取得；info 與 share count 皆失敗）。

## 估值
DATA_UNAVAILABLE（info 無 P/E、市值、EV/EBITDA；fast_info 無價格與 50/200 日均線）。

## 近期催化劑
DATA_UNAVAILABLE（earnings_dates 未查詢成功）。

## Metrics table
| Metric | Latest (USD B/M) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 毛利率 / 營業利益率 / 淨利率 | n/a | n/a | n/a | DATA_UNAVAILABLE |
| ROE / ROIC | n/a | n/a | n/a | DATA_UNAVAILABLE |
| FCF / FCF÷NI | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 淨負債 / 流動比率 / D/E | n/a | n/a | n/a | DATA_UNAVAILABLE |
| P/E (trailing / forward) | n/a | n/a | n/a | DATA_UNAVAILABLE |
| EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | DATA_UNAVAILABLE |
| 市值 | n/a | n/a | n/a | DATA_UNAVAILABLE |

註：本標的報價幣別未知（financialCurrency 為 USD 但無法確認上市地），若確認為 Euronext 上市，財務單位需改以 EUR 計價並依規則換算為億/B/M 標示。

## Red flags
- 資料源完全失效：沙箱代理拒絕 Yahoo Finance 網域（query1/query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com，HTTP 403），非標的本身問題，需由維運端修復代理白名單。
- 標的識別未確認：SOI 可能指 Soitec（SOI.PA），亦可能為其他代號；yf 回傳 `possibly delisted`，不可假設資料正常。
- 任何下游研究不應以本檔作為財務健康或估值依據。

FUNDAMENTALS REPORT COMPLETE
