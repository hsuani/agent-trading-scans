# Technical — SOI as of 2026-12-14

## Status
PRICE_DATA_UNAVAILABLE

行情資料無法取得，本次技術分析未完成。未產生任何價位、指標或技術結論。

## 失敗原因
- `pipeline/tools/ta SOI snapshot --period 2y`、`levels --period 1y`、`series --period 1y` 皆失敗，錯誤為 yfinance 無法連線 (curl 7, CONNECT tunnel failed, response 403)。
- `pipeline/tools/yf SOI fast_info` 回傳所有欄位為 null。
- agent proxy 記錄 query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com、ws.api.cnyes.com、query1.finance.yahoo.com 被拒 (HTTP 403, 本 session 網路設定不允許)。
- 依 proxy 說明，403 屬政策拒絕，不重試、不測試其他主機。已重試 2 次 (含一次間隔 5 秒)，皆失敗。

## 所需動作
- 需由維運端確認 pipeline 行情來源主機是否已加入 session 允許清單，或提供替代行情來源。
- 資料恢復後重新執行本分析。

## Snapshot
Price N/A, MA20 N/A, MA50 N/A, MA200 N/A, RSI14 N/A, MACD hist N/A

## Trend
無資料，無法判斷趨勢。

## Momentum
無資料，無法評估 MACD、RSI 或多期間報酬。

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
| Price | N/A | 資料不可得 |
| RSI14 | N/A | 資料不可得 |
| MACD hist | N/A | 資料不可得 |
| % from MA200 | N/A | 資料不可得 |
| BB %B | N/A | 資料不可得 |
| Volume vs 10d avg | N/A | 資料不可得 |

MARKET REPORT COMPLETE
