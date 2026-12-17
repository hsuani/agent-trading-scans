# Sector report — tw_memory as of 2026-12-17

本次為重新掃描：2344.TW 與 3260.TW 因今日稍早的 price-feed 中斷修復後重新執行。2344.TW 資料修復後完成完整 Phase 2-4；3260.TW 的 yf 基本面端點（financials、balance_sheet、cashflow、insider、inst_holders）仍回傳空值，維持 Phase-1-only stub，未進入排名評等。2408.TW、8299.TWO 沿用今日稍早結果，未變動。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | Size | Horizon | Trigger |
|------|--------|---------|------------|-----|------|---------|---------|
| 1 | 8299.TWO | HOLD（條件式 LONG） | L（卡）/ M（計畫，偏空傾向） | ~1.8 | 0% 現在；觸發後 0.5% NAV | 數日至數週（戰術），1–2 季驗證 | 收盤站回 MA20 $1,609 且 MACD 柱狀體翻正、量 >10 日均量 2.68M |
| 2 | 2408.TW | HOLD（條件式 LONG） | L | ~1.0 | 0% 現在；觸發後約 1/4 常規倉位 | 短線數日至 2 週，1–2 季驗證 | 收盤站回 MA20 $315.15 且 Micron 未下修指引 |
| 3 | 2344.TW | HOLD（REJECT 新倉） | L | 0.45（現價進場）／0.76（突破進場） | 0% NAV | weeks 至 1 季 | 站穩 $117 並突破 $128，或 1Q27 合約價轉漲 |
| — | 3260.TW | N/A（Phase-1-only stub，未評級） | N/A | N/A | N/A | N/A | yf 基本面端點恢復 + 收復 MA50 $305.40 |

*註：四檔今日皆無 SELL/SHORT 結論，亦無無條件 BUY；排序依條件式交易卡的 R:R 與資料完整度排列。*

## 共識首選 (Consensus top pick)
嚴格而言本輪四檔均無 BUY 訊號。若以「觸發後 R:R 最佳、營收動能最強」排序，**8299.TWO** 最接近候選：R:R≈1.8 為四檔最佳，11 月營收年增 330.3%，OCF 已連續轉正一季。但現金流品質（FCF/NI -0.16）、存貨跌價風險未經財報驗證，目前仍是 0% NAV 的條件單，並非可立即執行的首選。

## 逆向觀點 (Contrarian pick)
無標的在 peers 為 HOLD/SELL 時獨排眾議給出 BUY，故無嚴格定義下的 contrarian pick。若放寬定義，**2344.TW** 值得留意：其雖因 R:R 不足（0.45/0.76）遭 REJECT，但基本面支柱在四檔中最紮實（P/E 約 4.5x、EV/EBITDA 約 4.2x、淨現金 468.5 億），且 NOR／利基 DRAM 漲價與 NAND 現貨崩跌的脫鉤關係尚未證偽。12/17 單日放量 1.75x 上漲 9.8%（原因查無新聞）若後續被 TrendForce 1Q27 合約價證實，可能是四檔中最早出現反轉訊號者。

## 配對交易構想 (Pairs trade idea)
Long 2344.TW／Short 8299.TWO。隔離「利基 DRAM/NOR 能否與 NAND 現貨崩跌脫鉤」的相對論點：2344.TW 曝險集中於 NOR/利基 DRAM 且估值最低，8299.TWO 為純網控股、NAND 曝險最高（現貨價兩週跌 27%、存貨占營收 51%）。注意兩者目前皆為 0% NAV／HOLD，此為相對強弱假設性配對，非可立即執行的雙邊倉位，須待各自觸發條件成立後再分批建立。

## Sector-wide observations
- **共同催化劑**：Micron FQ1 FY27 財報與指引（12/17–12/18）、TrendForce 12 月／1Q27 DRAM 及 NAND 合約價更新，為四檔共同的二元事件觸發點。
- **共同風險**：NAND 現貨價格 12 月兩週累計崩跌約 27%。8299.TWO、3260.TW 直接曝險；2344.TW 以 NOR/利基 DRAM 為主、曝險較低但非零；2408.TW 為 commodity DRAM，曝險在 DRAM 合約價端而非 NAND。
- **擁擠度**：四檔目前全數 0% NAV、全數 HOLD，顯示市場在 Micron 事件前集體觀望，非單邊擁擠交易；但若 Micron 優於預期，四檔觸發條件可能同時成立，形成事件後的同向跳空擁擠。
- **相關性群組**：{2408.TW, 2344.TW} 同屬 DRAM 定價週期，與 TrendForce DRAM 合約價、Micron DRAM 指引高度連動；{8299.TWO, 3260.TW} 同屬 NAND/模組端，與 NAND 現貨及 TrendForce NAND 合約價連動（3260.TW 因資料缺口，此相關性為推論、未經量化驗證）。四檔同時持有會重複曝險於同一組 Micron/TrendForce 事件，應視為單一 sector beta，而非四個互相獨立的部位。

## Action sequencing
1. **2408.TW** 優先 — 資料品質相對最佳（股本口徑矛盾待查但價格與財務數字來源明確），R:R 雖僅 1.0，但觸發條件明確、停損距離約 1 ATR 可控，且催化劑最接近（12/17 央行決議 + Micron 財報）。
2. **8299.TWO** 次之 — R:R 最佳（1.8）但 OCF 轉正僅一季、存貨跌價風險未經財報驗證，須等 2027 年 3 月 Q4 財報確認後才宜放大，目前僅做觸發後 0.5% NAV 觀察性試單。
3. **2344.TW** 暫緩 — R:R 不足（0.45/0.76），須等突破 $117／$128 或 1Q27 合約價轉強後重新評估，目前維持 0%。
4. **3260.TW** 暫不列入 — yf 基本面端點連續兩次掃描仍失效，技術面亦在 MA50 下方，資料品質不足以形成任何交易判斷，待下次掃描資料修復後再評估。

## Sector risk budget
四檔目前皆為 0% NAV（條件式待觸發），且高度集中於同一組 Micron／TrendForce 催化劑，年化波動率約 105%–112.5%。建議整體 tw_memory sector 曝險上限（含所有條件式倉位觸發後加總）設在 **NAV 的 2% 以內**，單一標的不超過 1% NAV，以避免同一事件風險被重複計入多個「看似獨立」的倉位。

SECTOR REPORT COMPLETE
