# Technical — SOI as of 2026-12-28

## Snapshot
PRICE_DATA_UNAVAILABLE. `ta SOI snapshot`、`yf SOI fast_info`、`yf SOI history` 均無法取得真實價格資料（Yahoo Finance 連線遭 agent proxy 以 HTTP 403 拒絕，yfinance 回報 "no history for SOI"）。因此 Price、MA20、MA50、MA200、RSI14、MACD hist 等指標皆無數值，不做推算。

## Trend
無法判定。缺乏價格序列，無法評估價格相對 MA20 / MA50 / MA200 的位置、均線排列或黃金交叉 / 死亡交叉的接近程度。

## Momentum
無法判定。MACD posture、RSI14 水準及 1m / 3m / 6m / 12m 報酬均無資料。

## Key levels
- Resistance: 無（PRICE_DATA_UNAVAILABLE，未執行 `ta SOI levels`，不提供任何價位）
- Support: 無（同上）
- Stop-loss suggestion: 無法提供（缺乏支撐位資料）

## Volatility profile
無法計算。ATR14 與 20 日年化波動率均因缺乏價格資料而無法取得。

## Setup
無法判定（PRICE_DATA_UNAVAILABLE）。不給出多方、空方或中性結論。

## Indicators table
| Indicator | Value | Reading |
|---|---|---|
| Last price | null | PRICE_DATA_UNAVAILABLE |
| MA20 / MA50 / MA200 | null | 資料不足或無法取得 |
| RSI14 | null | 無資料 |
| MACD hist | null | 無資料 |
| BB %B | null | 無資料 |
| ATR14 | null | 無資料 |
| 20d annualized vol | null | 無資料 |
| 1m / 3m / 6m / 12m return | null | 無資料 |
| 52w high / low | NaN | 無資料 |
| 10d avg volume | null | 無資料 |

## 資料來源狀態
- `pipeline/tools/ta SOI snapshot --period 2y`: 失敗（yfinance 無法連線 Yahoo Finance）
- `pipeline/tools/ta SOI levels --period 1y`: 未取得有效結果（同一資料來源失敗）
- `pipeline/tools/yf SOI fast_info`: 全部欄位為 null
- `pipeline/tools/yf SOI history --period 1y`: "no history for SOI"，另有 "possibly delisted" 警示，無法確認是否為下市或僅為網路問題
- 需要修復網路設定（見 /root/.ccr/README.md）並重新執行後，才能產出技術分析。

MARKET REPORT COMPLETE
