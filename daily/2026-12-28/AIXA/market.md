# Technical — AIXA as of 2026-12-28

PRICE_DATA_UNAVAILABLE

## Snapshot
無法取得價格資料。`pipeline/tools/ta AIXA snapshot --period 2y` 失敗（yfinance 連線遭代理 HTTP 403 拒絕），`pipeline/tools/yf AIXA fast_info` 所有欄位為 null，`history --period 1y` 回傳 "no history for AIXA"。

## Trend
無法判斷。沒有可用 bars，無法計算 MA20 / MA50 / MA200 或趨勢強度。

## Momentum
無法判斷。RSI14、MACD、多期間報酬皆無數據。

## Key levels
- 無支撐 / 壓力資料（PRICE_DATA_UNAVAILABLE，不提供任何價位）
- 停損建議：無（缺乏價格資料）

## Volatility profile
無法計算。ATR14 與 20 日年化波動度皆無數據。

## Setup
無法判定。未取得任何價格結構，不提供多空判讀。

## Indicators table
| Indicator | Value | Reading |
|---|---|---|
| Price | null | 無資料 |
| MA20 / MA50 / MA200 | null | 無資料 |
| RSI14 | null | 無資料 |
| MACD hist | null | 無資料 |
| ATR14 | null | 無資料 |
| BB %B | null | 無資料 |
| 10d avg volume | null | 無資料 |

## 資料來源狀態
- `ta AIXA snapshot`：失敗，yfinance CONNECT tunnel 403
- `yf AIXA fast_info`：全部欄位 null，year_high / year_low 為 NaN
- `yf AIXA history`：no history，ticker 可能無效或暫時無法存取
- 代理日誌顯示 query1 / query2 / guce / fc.yahoo.com 均被 403 拒絕，需依 /root/.ccr/README.md 處理網路權限後重試

MARKET REPORT COMPLETE
