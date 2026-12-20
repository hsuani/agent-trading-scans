# Technical — SOI as of 2026-12-21

## Status
PRICE_DATA_UNAVAILABLE

行情資料無法取得，本次技術分析未完成。未產生任何價位、指標或技術結論。

## 失敗原因
- `pipeline/tools/ta SOI snapshot --period 2y`、`series --period 1y`、`levels --period 1y` 皆失敗，錯誤為 yfinance 無法連線 (curl 7, CONNECT tunnel failed, response 403)。
- `pipeline/tools/yf SOI history --period 1y` 失敗 (no history)；`pipeline/tools/yf SOI fast_info` 所有欄位為 null，`year_high`/`year_low` 為 NaN。
- agent proxy 記錄 query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com、ws.api.cnyes.com 被拒 (HTTP 403, 本 session 網路設定不允許)。
- Repo 快取備援亦無可用資料：`prices/yf/SOI.json` 僅含空白的 info/財務欄位 (`quoteType: NONE`、`_refreshed_at` 2026-12-20T12:02:32+00:00)，無 OHLCV 歷史；`prices/` 與 `prices/quotes.json` 內無 SOI 價格紀錄。
- 依 proxy 說明屬政策拒絕，未嘗試繞過 TLS 或 proxy 設定。

## 所需動作
- 需由維運端確認行情來源主機是否已加入 session 允許清單，或提供替代行情來源 (例如可用的 SOI 日線 CSV 寫入 `prices/`)。
- 資料恢復後重新執行本分析。
- 前一份報告 (`daily/2026-12-14/SOI/market.md`) 同樣為 PRICE_DATA_UNAVAILABLE，本次未沿用任何舊價位。

## Snapshot
Price N/A, MA20 N/A, MA50 N/A, MA200 N/A, RSI14 N/A, MACD hist N/A

## Trend
無資料，無法判斷趨勢。

## Momentum
無資料，無法評估 MACD、RSI 或多期間報酬 (1m/3m/6m/12m)。

## Key levels
- Resistance: N/A
- Support: N/A
- Stop-loss suggestion: 無資料，不提供

## Volatility profile
ATR14 N/A，20d 年化波動 N/A。

## Setup
無法判定 (無資料)。

## Indicators table
| Indicator | Value | Reading |
|---|---|---|
| Price | N/A | 資料不可得 (PRICE_DATA_UNAVAILABLE) |
| RSI14 | N/A | 資料不可得 |
| MACD hist | N/A | 資料不可得 |
| % from MA200 | N/A | 資料不可得 |
| BB %B | N/A | 資料不可得 |
| Volume vs 10d avg | N/A | 資料不可得 |

MARKET REPORT COMPLETE
