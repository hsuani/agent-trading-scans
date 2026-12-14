FINAL TRANSACTION PROPOSAL: **BUY**

# Final decision — ETN as of 2026-12-15

持倉狀態：ETN 不在 `held_tickers.txt`，屬新倉，適用 A 框架（該不該進）。

## Verdict
MODIFY

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | $316.00 – $321.00 |
| Stop | $301.43（收盤跌破即出場，不另等量能確認） |
| Target 1 | $333.67 |
| Target 2 | $358.13 |
| Size | Small（目標 0.5% NAV；首批 0.25% NAV） |
| Horizon | 1–2 季，核心驗證點 2027-02-02 財報 |
| Conviction | L |
| R:R to T1 | 0.9（至 T2 為 2.3） |

執行修改：
- 總部位維持 0.5% NAV，首批由三分之一提高到一半（0.25% NAV），只在進場區間內成交。開盤高於 $321 不追價，低於 $316 當日不進場並重新評估。
- 第二批（補足至 0.5%）須同時滿足收盤站回 $324.27 且成交量 ≥1.3x 均量。
- 財報前部位上限 0.5% NAV，財報後才評估是否再加。
- 到 T1 減碼一半，其餘停損上移至成本價。T1 的 R:R 不足 1，只是風控檢查點；這筆交易的報酬來自 T2。
- 不採用 Call Spread，一張交易卡只做現股。

## Risk debate adjudication
- Aggressive's strongest point：現價區就是計畫自訂的理想進場區，首批只有 0.17% NAV 的曝險小到無法反映 2.3 的 R:R，等站回 $324.27 才進場等於放棄最佳價位。
- Conservative's strongest point：$301.43 以下沒有歷史支撐，而且財報跳空會讓停損失效，真實尾部損失大於帳面的 5.36%。能控制這項風險的是名目部位大小，不是停損價位。
- Net：I weight neutral more here because 進場時機採積極派（現價承接）、加碼條件採保守派（價量雙確認），兩者並不衝突。但我不接受 neutral 把部位放大到 0.7% 與加掛選擇權：三個 crux 都要等 2027-02-02 才有答案，低信心加上跳空風險，總部位應維持 0.5%。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 訂單與 backlog 動能 | book-to-bill >1.0，有機成長雙位數 | backlog +46%、book-to-bill 1.2x、有機成長 +19%，2026 指引上修至 13–15% | 成立 |
| 現金轉換品質 | FCF/NI 接近 1 | FCF/NI 0.97，TTM FCF 3.80B | 成立 |
| 利潤率下滑屬過渡性 | 併購稀釋消化後毛利率回升 | 毛利率 38.3% → 34.7%，ROIC 約 14.6% → 約 11%，回升尚無數據佐證 | 觀察中 |
| 評價與去槓桿 | forward EPS 16.47 兌現，淨負債/EBITDA 回到 2x 附近 | forward P/E 19.5x，槓桿 2.8x，沒有去槓桿時程 | 觀察中 |

四根支柱中兩根成立、兩根尚待驗證，沒有失效的。這足以支持試探性部位，不足以支持中型以上部位。

## 論點失效條件
以下是論點紀律，與 Stop 分開；任何一項發生，不必等價格觸及 $301.43。
- 若 Q4 2026 毛利率低於 34.0%，「利潤率過渡性」支柱失效 → 出場
- 若 Q4 電氣分部 book-to-bill 低於 1.0，或 FY2027 有機成長指引中值低於 10%，「訂單動能」支柱失效 → 出場
- 若 Q4 book-to-bill 介於 1.0–1.1，且毛利率未較 34.7% 回升 → 減碼一半，不再加碼
- 若 Q4 淨負債/EBITDA 仍 ≥2.8x，且管理層未提出去槓桿時程 → 減碼一半
- 若 FY2027 調整後 EPS 指引中值低於 $15.50（對照市場預期 16.47）→ 出場

## Monitoring trigger
If ETN 收盤跌破 BB 下軌 $308.03 且成交量 ≥1.5x 均量，或 FOMC 釋出比「2027 年再升兩次」更鷹派的路徑，re-evaluate before stop is hit；屆時暫停所有加碼，並評估是否在財報前先減至 0.25% NAV 以下。

## Catalyst calendar
- 2027-02-02 — ETN Q4 2026 財報（電氣分部 book-to-bill、毛利率、淨負債/EBITDA、FY2027 指引）
- 2027 年初 FOMC 會議（日期待確認）— 升息路徑對 AI 資料中心 capex 與電力設備板塊評價的影響
- 2027Q1 — COL Group 併購案預計完成（槓桿與利潤率稀釋的追蹤點）

FINAL DECISION COMPLETE
