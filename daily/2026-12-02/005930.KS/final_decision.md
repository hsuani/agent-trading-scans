FINAL TRANSACTION PROPOSAL: **BUY**

# Final decision — 005930.KS as of 2026-12-02

## Verdict
MODIFY

部位狀態:新倉(不在 `held_tickers.txt`),走 A 框架。

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | KRW 188,000 – 193,000 |
| Stop | KRW 169,000(收盤確認,次日以限價單出清) |
| Target 1 | KRW 223,500 |
| Target 2 | KRW 243,000 |
| Size | Small(上限 0.5% NAV;首批 0.3%) |
| Horizon | 1–4 週戰術倉,最長延至 2027-01-27 財報 |
| Conviction | L |
| R:R to T1 | 1.5(以 190,500 計) |

相對原提案的修改:
1. **刪除 189,200 / 179,200 的向下加碼。** 原提案與 investment_plan 的「MA50 下方不攤平」互相矛盾,以後者為準。
2. **剩餘 0.2% 只在 Micron 12-17 展望確認後、且價格仍在進場區間內才補。** 區間外不追,否則 R:R 到 T1 低於 1.5。
3. **停損改為收盤確認加限價出清。** 跳空時實際損失估 0.08–0.1% NAV,可接受。
4. **不做衍生品。** call spread 與指數 put 都不採用,這筆交易只有一張現貨卡。
5. **到 T1 先出一半,** 其餘停損上移至成本價。

## Risk debate adjudication
- Aggressive 最強的一點:下檔金額很小(停損約 0.057% NAV),淨現金 1,976,317 億 KRW 與 9M26 買回 257,786 億是硬數字。
- Conservative 最強的一點:三個 crux 都未驗證就往下攤平,等於在 FOMC 與 Micron 之前把部位吃滿;FOMC 12-10 先到,而且與記憶體基本面無關。
- Net:我偏重 conservative 的執行節奏,但採 neutral 的規模(首批 0.3%,不砍到 0.2%)。
- 不採 aggressive 的 1.0–1.5%:Q3 EPS 落差會直接動搖「便宜」這個前提,是方向問題,不只是時機問題。
- 分析師最低目標價不算下檔錨。股數口徑還有約 14% 誤差,估值安全邊際要打折。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 估值與資產負債表 | EV/EBITDA 低於同業,淨現金擴大 | 3.3x(同業中位數 4.6x),總債務減 31.9% | 成立 |
| 獲利品質與股東回饋 | FCF/淨利 > 0.8,買回持續 | 0.95;9M26 買回為 FY2025 全年的三倍以上 | 成立 |
| 記憶體供給偏緊 | 伺服器 DRAM/eSSD 合約價續漲 | 合約價仍漲,但 NAND 現貨跌約 20%,行動 DRAM 談判停滯 | 觀察中 |
| 一致預期 EPS 可信 | FY2026 EPS 47,566 KRW | Q3 低於預期 16.4%,原因不明 | 觀察中 |

HBM4E 沒有 NVIDIA 官方確認,也沒有長約,不列為支柱,只算上行選擇權。

## 論點失效條件
與 Stop 分開;論點先壞就先動作,不等價格。
- 若 TrendForce 12 月或 1Q27 報告顯示伺服器 DRAM 合約價季比持平或下跌,供給支柱失效 → 出場。
- 若 DART 或 01-27 財報證實 Q3 EPS 落差來自持續性費用或稅務因素,EPS 支柱失效 → 出場。
- 若 Micron 12-17 下季營收指引中值低於市場共識,或下修 DRAM 價格展望 → 減碼至 0.15%,且不再補倉。
- 若三星宣布停止或縮減買回計畫,回饋支柱失效 → 減碼一半。

## Monitoring trigger
若收盤跌破 KRW 179,200,或外資 12 月前兩週累計淨賣超逾 3 兆 KRW,在觸及停損前重新評估。FOMC 12-09 當日不新增曝險。

## Catalyst calendar
- 2026-12-10 — FOMC 利率決議(KST)
- 2026-12-17 — Micron 財報與展望
- 2026-12 月底 — TrendForce 12 月及 1Q27 合約價
- 2027-01-27 — 三星 FY2026 Q4 財報

FINAL DECISION COMPLETE
