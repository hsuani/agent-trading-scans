FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — SH as of 2026-12-05

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

（新倉框架：SH 不在 held_tickers.txt。HOLD = 目前不進場；以下交易卡僅在觸發成立後生效，且限定為既有美股多頭的事件避險，非獨立方向性部位。）

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG（條件式避險；觸發前不建倉） |
| Entry zone | $33.96 – $34.10（須收盤站上 $33.96 且量能 > 10 日均量 12.0M；高於 $34.10 不追，否則 T2 R:R 低於 1.5） |
| Stop | $32.89（MA50，收盤基準） |
| Target 1 | $34.68 |
| Target 2 | $35.93 |
| Size | Small（0.5% NAV）；觸發後另有當日新鮮 VIX > 30 才可加至上限 1.0% NAV |
| Horizon | 1-4 週，最遲 12/18 quad witching 前全數了結 |
| Conviction | L |
| R:R to T1 | 0.7（T2 為 1.8；以 $33.96 進場計） |

修改重點（相對交易員提案）：
- 升級上限由 1.5% 降為 1.0%。
- Stop 由 $32.66 上移至 MA50 $32.89，風險由 $1.30 縮至 $1.07。
- T1 的 R:R 僅 0.7，不合格；本部位的合理性完全建立在 T2 與避險功能上，到 T1 減半、其餘 Stop 上移至進場價。
- 若觸發落在 12/8-9 FOMC 或 12/10 CPI 前後一個交易日內，不以現股跨越事件，改用到期 12/19 的 SH call 或 SPY put，權利金總額以 0.3% NAV 為上限。選擇權報價為 PRICE_DATA_UNAVAILABLE：風險辯論中的 $150-300 權利金與 3-5 倍回報並無 Phase-1 資料佐證，下單前須取得實際報價，不得沿用。

## Risk debate adjudication
- Aggressive's strongest point: 收盤確認等於事件過後才避險，FOMC 的尾部風險發生在盤中；選擇權可定義最大損失並保留凸性。
- Conservative's strongest point: 資料品質有缺陷（12/2 與 12/3 收盤價及 RSI 完全相同、ta $33.81 與 fast_info $33.55 落差 0.8%、12/1 後 VIX 缺失），不足以授權放大部位；現股 Stop 擋不住跳空。
- Net: I weight neutral more here because 兩方都指向同一個結論——事件窗口用選擇權、現股只在確認後小量進場。Aggressive 把資料缺口解讀成「現在就該加大」不成立；Conservative 的 $33.45 Stop 不到 1 個 ATR14（$0.577），正常波動就會被洗出。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 技術面突破 | 收盤站上 $33.96 且放量 | $33.81，卡在 MA20 $33.79 / MA200 $33.82；MACD hist -0.114 | 觀察中 |
| 指數層級避險需求 | VIX 重回 30 以上 | 11/24 約 26.6，12/1 後資料缺失；Cboe 顯示避險集中在個股 | 觀察中 |
| 鷹派事件催化 | FOMC 上修利率路徑、CPI 高於預期 | 雙向事件，結果未知 | 觀察中 |
| 中期結構 | MA50 持續上彎、價格守在其上 | MA50 $32.89，與 MA200 差距由 -4.7% 收斂至 -2.8% | 成立 |

## 論點失效條件
- 若 FOMC 與 CPI 雙雙偏鴿，且 VIX 收在 20 以下，催化支柱失效 → 取消待觸發計畫；已進場則出場，不等 Stop。
- 若收盤跌破 $33.50 且隔日未收回，突破支柱失效 → 取消進場計畫；已進場則減碼一半。
- 若進場後 5 個交易日內未曾收在 $34.68 以上，且 VIX 未站上 30，避險需求支柱失效 → 出場，避免每日重置衰減。
- 若 12/1 之後的 Cboe 週報顯示指數 put/call 比率仍低於 11 月水準，避險需求支柱失效 → 不得加至 1.0%。

## Monitoring trigger
If 12/2-12/3 重複收盤價經重新抓取後證實為快取錯誤，或 ta 與 fast_info 報價落差仍大於 0.5%，re-evaluate before stop is hit——所有價位須以修正後資料重算，在此之前不得依觸發進場。

## Catalyst calendar
- 2026-12-08/09 — FOMC 決議、點陣圖、記者會
- 2026-12-10 — CPI
- 2026-12-18 — Quad witching（部位最後了結日）

FINAL DECISION COMPLETE
