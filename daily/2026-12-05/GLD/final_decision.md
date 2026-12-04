FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — GLD as of 2026-12-05

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

> 部位狀態: GLD 不在 `held_tickers.txt`, 依 A 框架 (新倉) 裁決。上游文件所稱「既有核心避險部位」與持倉清單不符, 本決策不以該部位存在為前提; 若實際有持倉, 請先補登清單再重跑。
> 現在不下單 (故第一行為 HOLD)。下方為條件式交易卡, 觸發前不得執行; 2026-12-18 收盤前未觸發即作廢。

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG (條件式: 12/9 FOMC 未升息, 且連兩日收盤站上 $345.22) |
| Entry zone | $345.22 – $348.97 (MA20 至 MA20+0.5 ATR, 超過不追) |
| Stop | $337.73 (MA20−1 ATR); 收盤站上 $363.73 後上移至進場成本 |
| Target 1 | $363.73 (MA50) |
| Target 2 | $380.18 (2026-11-09 local high) |
| Size | Small (正常部位 1/4 以下, 上限 1% NAV) |
| Horizon | 觸發後 2–6 週; 站穩 MA50 再以季度檢視 |
| Conviction | L |
| R:R to T1 | 1.8 (以進場區間中點 $347.10 計; 區間上緣僅 1.3) |

FOMC 前的 options 卡位不核准: $345 call 的權利金 $3.50 為假設值, 選擇權報價與 IV 皆為 PRICE_DATA_UNAVAILABLE, 無法據以定規模或計算 R:R。待下一循環取得實際報價鏈後, 上限為正常部位 1/6–1/8。

## Risk debate adjudication
- Aggressive's strongest point: $345.22 距現價 $341.60 僅 1.08%, 落在 ATR14 $7.49 的雜訊範圍內, 等確認會讓出第一段; 動能修復 (MACD hist +1.41 連四日回升、RSI14 由 23.7 至 44.86) 是可驗證的事實。
- Conservative's strongest point: FOMC 是二元跳空事件, 單日收盤站回 MA20 容易是假突破; $322.87 停損相當於 3×ATR, 對試單過寬, 且跳空時停損會滑價。
- Net: I weight conservative more here because 趨勢結構 (MA20 < MA50 < MA200, death cross 已成立, 3m −16.02%) 是已發生的事實, 轉折訊號尚未通過 MA20; 信心度僅 LOW, 且 FOMC 機率與 DFII10 均未核實。採納 neutral 的雙日確認與 $337.73 停損; Aggressive 的 options 結構方向合理, 但其不對稱算例建立在未經報價驗證的權利金上, 且未計入事件後 IV 收縮。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 動能修復 | MACD hist 維持正值, RSI14 回升 | hist +1.41, RSI14 44.86 (未過 50) | 成立 |
| 趨勢轉折確認 | 收盤站回 MA20 $345.22 | 價格 $341.60, 仍在三條均線之下 | 觀察中 |
| 實質利率順風 | FOMC 維持利率且偏鴿 | news.md 自相矛盾 (升息 25bp 與 83% 維持並存), DFII10 未核實 | 觀察中 |
| 結構性買盤 | 央行購金延續、ETF 流出止穩 | 11-20 當週流出約 10 噸, 僅一週資料 | 觀察中 |

四根支柱只有一根成立, 因此現在不進場。

## 論點失效條件
必須可證偽, 且與 Stop 分開 (Stop 是價格紀律, 這裡是論點紀律)。
- 若 12/9 FOMC 升息 25bp, 實質利率支柱失效 → 交易卡作廢, 不進場。
- 若進場前 MACD hist 重新轉負, 動能支柱失效 → 交易卡作廢。
- 若進場後 5 個交易日內 DFII10 收在 FOMC 前一日水準之上, 實質利率支柱失效 → 減碼一半。
- 若 2027-01 公布的 WGC 資料顯示 12 月 GLD 持倉續為淨流出, 或 11 月央行購金低於去年同期, 結構性買盤支柱失效 → 出場。

## Monitoring trigger
If 收盤跌破 $322.87 且 RSI14 回到 30 以下, 多方設定整體失效, 重新評估為迴避 (下檔參考 $313.96 / $311.82); if CME FedWatch 與 DFII10 核實後與現有假設明顯不符, 於觸發前重新評估。

## Catalyst calendar
- 2026-12-09 — FOMC 利率決議與點陣圖
- 2026-12-10 至 12-11 — 雙日收盤確認的最早窗口
- 2026-12-18 — 條件式交易卡到期
- 2027-01 (待定) — WGC 12 月 ETF 資金流、11 月央行購金資料

FINAL DECISION COMPLETE
