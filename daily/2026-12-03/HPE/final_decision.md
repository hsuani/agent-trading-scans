FINAL TRANSACTION PROPOSAL: **BUY**

# Final decision — HPE as of 2026-12-03

## FINAL TRANSACTION PROPOSAL: **BUY**

## Verdict
MODIFY

（HPE 不在 `held_tickers.txt`，屬新倉，採 A 框架。）

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | $44.50 – $46.50 |
| Stop | $43.00（僅以收盤價觸發，次日開盤執行） |
| Target 1 | $51.00 |
| Target 2 | $55.59 |
| Size | Small（0.5% NAV；現在先建 0.25%，FOMC 後補足） |
| Horizon | 1–3 個月 |
| Conviction | L |
| R:R to T1 | 2.2（以進場中值 $45.50 計） |

修改之處：
1. Stop 改為收盤價觸發。$2.50 的距離只有 0.67 倍 ATR14，盤中觸發容易在 FOMC 週被雜訊洗出。
2. 第二批 0.25% 須等 12/10 FOMC 結果出爐、無升息且股價仍收在 $43.38 之上才補足，不在事件前補。
3. 升級至 Medium（合計 1.0% NAV）只認 FY26 10-K 數據確認。單憑股價站穩 $51 不加碼：屆時距 Stop 達 $8，到 Target 2 僅剩 $4.59，R:R 不到 0.6。
4. 不採用選擇權或配對避險，0.5% NAV 的部位不值得增加複雜度。

## Risk debate adjudication
- Aggressive's strongest point: Stop 相對 ATR 過緊，論點還沒驗證就可能先被洗出。這點成立，但解法是改收盤觸發，不是放寬到缺乏結構依據的 $41，更不是在 LOW conviction 下把部位放大到 1.5%。
- Conservative's strongest point: 跳空會使實際虧損達模型的 2–3 倍，而且在 $51 加碼是追價。後者我採納；但收緊 Stop 到 $44 會提高雜訊掃損機率，與其目的相反，不採納。
- Net: I weight neutral more here because 爭點在幅度而非方向，而 investment_plan 的 LOW conviction 來自尚未驗證的 forward EPS 與存貨性質，這只有 10-K 能解。加碼條件上我比 neutral 更偏 conservative。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 毛利率與營業利益率擴張 | 毛利率維持 ≥38% | 連四季上升，29.2% 至 40.1%；GAAP 營業利益率 4.7% 至 12.0% | 成立 |
| 現金流與去槓桿 | TTM FCF 約 4B 以上，淨負債續降 | TTM FCF 約 4.2B；淨負債 16.59B 降至 14.03B | 成立 |
| 存貨為 AI 訂單備貨而非減值風險 | Q4 起存貨回落、營運資本釋放 | 三季增加 86% 至 11.82B；Q4 反推 FCF 約 1.96B，未經 10-K 證實 | 觀察中 |
| Networking 利潤池抵銷伺服器毛利壓力 | 分部營業利益率 mid-to-high 20s% | 11-23 上修指引、Juniper 節省目標升至 800M；分部數據尚未揭露 | 觀察中 |

## 論點失效條件
- 若 FY26 10-K 顯示 Q4 GAAP 毛利率低於 38%，毛利率支柱失效 → 出場。
- 若 10-K 認列存貨減值，或期末存貨高於 11.82B 且 Q4 營業現金流為負，存貨支柱失效 → 出場。
- 若 10-K 揭露 Server 分部營業虧損，或 Networking 分部營業利益率低於 20%，利潤池支柱失效 → 出場。
- 若公司下修 FY27 整體指引，或 Q1 FY27 調整後 EPS 低於 $1.20（一致預期 $1.36）→ 出場。

以上任一成立即動作，不必等價格打到 Stop。

## Monitoring trigger
If 12/10 FOMC 升息，或 DELL／SMCI 單日同步下跌超過 8%，re-evaluate before stop is hit：第二批取消，第一批是否保留當日重新評估。10-K 公布當日亦須逐條對照上列失效條件。

## Catalyst calendar
- 2026-12-08 — Barclays Global Technology Conference（策略長出席）
- 2026-12-09 — 除息日，$0.17
- 2026-12-09～10 — FOMC 利率決議
- 2026-12（日期未定）— FY2026 10-K，本倉位最重要的驗證點
- 2027-03-02（估）— Q1 FY27 財報

FINAL DECISION COMPLETE
