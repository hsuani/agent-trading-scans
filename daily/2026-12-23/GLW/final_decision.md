FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — GLW as of 2026-12-23

## Verdict
MODIFY

框架判定：GLW 不在 `held_tickers.txt`，屬新倉（A 框架）。現在不進場、部位 0%；下方 trade card 為條件單，僅在觸發後生效。修改之處：觸發後的上限由「半倉」降為 1/3 倉，並加上量能條件。

## Final trade card（條件單，未觸發前部位為 0%）
| Field | Value |
|---|---|
| Direction | LONG（僅在收盤站上 $122.20 且成交量高於 20 日均量時啟動） |
| Entry zone | $122.20 – $124.50 |
| Stop | $116.61（收盤跌破即出，為 12-23 的 MA50 值） |
| Target 1 | $139.25 |
| Target 2 | $170.63 |
| Size | Small（1.5% NAV）；2027-01-27 財報確認後最多加至 1/3 倉 |
| Horizon | 戰術數日至 5 週，至 2027-01-27 財報；基本面 2–4 季 |
| Conviction | L |
| R:R to T1 | 2.4（以 entry 中點 $123.35 計；現價 $110.73 直接進場僅約 1.3，不合格） |

現價 $110.73 為快取值，下單前須更新。

## Risk debate adjudication
- Aggressive's strongest point：營收年增 +18.4%、營業利益率 14.4%→18.8%、淨利 +58% 是已兌現數字；選擇權可把風險鎖在權利金，避開 86% 年化波動下停損被掃。
- Conservative's strongest point：隱藏集中度。持倉清單已有 ANET、COHR、MRVL、MOD、DLR，全是 AI capex／資料中心鏈，COHR 更同屬光通訊；GLW 進場是加碼同一因子，不是分散。
- Net: I weight neutral more here because 用 $136.5 回推 R:R 是把「EPS 4.55 USD 加上 30x 本益比」的未驗證假設當成確定性，提前卡位不採納；保守派把停損收到 $119 則與其自述的高波動矛盾，也不採納。但集中度論點成立，故 size 取中立區間下緣 1.5%，上限 1/3 倉。不採用 call spread：一張卡只放一種結構，且財報前權利金偏貴。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營運動能 | 營收雙位數成長、利潤率擴張 | Q3 營收 +18.4%，營業利益率 18.8% | 成立 |
| EPS 兌現路徑 | 全年 EPS 達 4.55 USD | 來源年度未明示；FY2026E 僅 3.37 USD | 觀察中 |
| FCF 與股利覆蓋 | 覆蓋率 >2x | 季度加總 2.46B USD（2.43x）對 info 口徑 870M USD（0.86x），未核對 | 觀察中 |
| 技術結構反轉 | 站回 MA50 並突破 $122.20 | 仍低於 MA50 與 MA200，死叉成立 | 觀察中 |

四根支柱僅一根成立，這是現在不進場的原因。

## 論點失效條件
以下門檻為我自訂的論點紀律，與 Stop 無關；條件單期間或進場後皆適用。
- 若 2027-01-27 財報 Q4 EPS 低於共識 0.98 USD，或 FY2027 EPS 指引中點低於 4.10 USD，EPS 支柱失效 → 取消條件單；已進場則出場。
- 若 10-K 核實全年 FCF 低於 1.0B USD（股利覆蓋低於 1x），FCF 支柱失效 → 出場。
- 若 Q4 營收年增低於 10% 或營業利益率跌回 16% 以下，營運支柱失效 → 出場。
- 若收盤跌破 $101.83，等待確認的立場作廢 → 取消條件單，不逢低承接，也不放空。

## Monitoring trigger
If 收盤站上 $122.20 但成交量未高於 20 日均量（假期薄量），不進場，隔日重新評估；另若公司公告再度動用 2B USD ATM，重估稀釋後再決定是否保留條件單。

## Catalyst calendar
- 2027-01-27 — Q4 財報與 FY2027 指引（EPS 共識 0.98 USD）
- 持續 — 光通訊分部營收揭露、OCF 與 Capex、ATM 剩餘額度、Meta 合約（最高 60 億 USD）認列進度

FINAL DECISION COMPLETE
