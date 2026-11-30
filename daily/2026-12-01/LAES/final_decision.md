FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — LAES as of 2026-12-01

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
REJECT

## 部位狀態
LAES 不在 `held_tickers.txt` 內,屬新倉,走 A 框架。問題是「該不該進」,答案是現在不進。HOLD 在此代表空手觀望,不是續抱。

## Final trade card
REJECT,不開交易卡。

**Dealbreaker:** 現價 $1.76 找不到同時滿足「停損不被噪音掃掉」與「R:R ≥ 1.5」的設置。
- 停損放 $1.37(結構位):風險 $0.39,到 T1 $2.06 的報酬 $0.30,R:R 約 0.8。
- 停損放 $1.60(Aggressive 版):距離 $0.16,不到 1 個 ATR14($0.186),在年化波動率 187.5% 的股票上等於排隊被掃。Aggressive 的 4.6:1 是拿 $2.50 當目標算出來的,中間還隔著 $2.06 與 $2.15–$2.22 兩層壓力。
- 11-30 的噴量沒有可識別催化劑,investment_plan 信心度為 LOW,沒有理由為不明原因的漲幅付出追價成本。

## Risk debate adjudication
- Aggressive's strongest point: 「等回測 $1.37」可能永遠等不到;淨現金 $2.09/股高於股價,空方的深度下檔情境確實高估。用 call spread 把虧損鎖在權利金,是三方中唯一能處理跳空風險的結構。
- Conservative's strongest point: 淨現金保護已被市場證偽一次(11-25 跌至 $0.881,約為每股現金的四成)。跳空到該位時實際虧損約 50%,是帳面停損的 2.25 倍,任何停損價都只是紙上數字。
- Net: I weight conservative more here because 三方一致承認 $1.37 停損過寬、現金不是硬底,而 Neutral 的折衷方案(站穩 MA50 進場、$1.60 減半、$1.50 全出)首段停損只有 $0.11,比 Aggressive 的還緊,並沒有解決被掃損的問題。Aggressive 的 call spread 想法保留為日後重啟時的首選工具,但現在缺少流動性與報價資料,不納入本次決策。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 淨現金下檔保護 | 淨現金 472.66M USD(約 $2.09/股)撐住估值底 | 數字屬實,但 11-25 股價跌至 $0.881;FCF -32.5M USD 且逐年擴大 | 觀察中 |
| 營收動能與指引 | FY2026 營收 27M–36M USD | 9M 為 16.3M USD(+65%),Q3 推算僅約 5.1M USD,Q4 需 11M–20M USD;DSO 由約 120 天升至約 248 天 | 觀察中 |
| PQC 政策需求 | 聯邦 2030/2031 期限帶來多年期需求 | EO 與 OMB M-26-15 已落地,Infineon、NXP 跟進 | 成立 |
| 股本紀律 | 稀釋趨緩 | 股本 16.95M → 224.93M 股;QuintessenceLabs LOI 對價含股票 | 已失效 |

一根成立、兩根觀察中、一根已失效,不足以支撐新倉。

## 論點失效條件
以下為日後重啟評估時的論點紀律,與價格停損無關。
- 若 6-K 揭露的期末現金較 2026-06-30 的 479.8M USD 減少超過 40M USD(單一半年度),淨現金支柱失效 → 不再重啟評估。
- 若 2027-03-22 公布的 FY2026 營收低於 27M USD,或 DSO 仍高於 200 天,營收支柱失效 → 不再重啟評估。
- 若 QuintessenceLabs 定約對價中股票占比過半,或公司宣布新一輪股權增資,股本支柱確認失效 → 維持 REJECT。

## 重啟條件
需同時滿足:(1) 收盤站上 $2.06 且量能未失控,或回測 $1.37–$1.50 守穩至少 3 個交易日;(2) 6-K 確認燒錢速度未惡化。屆時以標準倉位 1/8 為上限,優先評估 2027-01 到期的 call spread。

## Monitoring trigger
If 11-30 噴量的成因被揭露(公司公告、13D/13G 申報或合約消息),或收盤跌破 $1.37,立即重新評估,不必等到財報。

## 資料註記
11-30 漲幅與量能在上游文件不一致(trade_proposal 引 market.md 為 +28%、15.8 倍均量;investment_plan 為 +25%、約 21 倍)。不影響結論,但重啟前應先核對。

## Catalyst calendar
- 2026-12-09 — FOMC 利率決議
- 2027-01-17 — QuintessenceLabs 獨家合作期屆滿
- 2027-03-22 — FY2026 財報(驗證營收指引與燒錢速度)

FINAL DECISION COMPLETE
