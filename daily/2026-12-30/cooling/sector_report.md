# Sector report — cooling as of 2026-12-30

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | COHR | HOLD(續抱) | M | 不適用 | FN | 約 5 週,至 2027-02-03(估計) | 收盤跌破 $242.13 減半、$232.04 全出;FQ2 OCF 仍為負則減碼至半數以下 |
| 2 | ANET | HOLD(續抱) | M | 0.8 | 無 | 數週,至 2027-02-09(估計) | 收盤跌破 $217.41 出場;盤中觸及 $208.63 即出場 |
| 3 | VRT | HOLD(REJECT,不建倉) | M | 不適用 | 無 | 至 2027-02-10(估計)財報 | 2027 指引支持 EPS 約 $9.87、流動負債增加主要來自客戶預付款、可指名同業,三項同時成立才重評 |
| 4 | GLW | HOLD(REJECT,不建倉) | M | 不適用 | 無 | 4–6 週,涵蓋約 2027-01-27 財報 | core EPS >$1.00 且 core sales >$5.3B、2027 指引支持 EPS 約 4.55、連兩日收在 MA50 之上、可指名同業,四項同時成立才重評 |
| 5 | LITE | HOLD(Phase-1-only) | 未評 | 未評 | 無 | 未設定 | 未設定;股價主要跟隨 MRVL |
| 6 | IPGP | HOLD(Phase-1-only) | 未評 | 未評 | 無 | 未設定 | 未設定;財報 2027-02-11(估計) |
| 7 | FN | HOLD(Phase-1-only) | 未評 | 未評 | 無(弱於 COHR) | 未設定 | 未設定;財報 2027-02-01(估計) |
| 8 | AAOI | HOLD(REJECT,避開) | M | 不適用 | 無(弱於 COHR) | 至 2027-02-25(估計)財報 | EPS ≥$0.51 且 800G 長約開始認列、單季 capex <$250M、無大額增發,三項同時成立才重評 |
| 9 | MOD | SELL(出場) | M | 0.41 | 無(弱於 VRT) | 下一個正常交易時段 | 限價 $252.00–$254.36;收盤低於 $252.00 或出現監管公告,當日改市價出場 |

HOLD 之間依同業優勢的證據強弱排列;明確弱於具名同業者排在後面。VRT、GLW、AAOI 的 Conviction 取自 investment_plan。HOLD 不等於建議買進:VRT、GLW、AAOI 都是新倉否決。

## Consensus top pick
本期無首選。Why: 九檔中沒有 BUY。COHR 是唯一指得出應勝過同業的標的:營益率由 10.9% 升至 16.3%,FN 淨利率由 9.8% 降至 7.0%,營收增速相近(+50% 對 +51%)。但此優勢自 11-04 起已公開,forward P/E 16.0x 也已高於 FN 的 14.4x,只支持續抱。COHR 最弱的一環是現金流,TTM FCF 為 -$1.84B。

## Pairs trade idea
無。MOD 與 AAOI 為 SHORT_OR_AVOID,但沒有任何標的為 LONG;兩者的意思也是避開或出場,不是放空。

## 被 gate 改為 HOLD
- 無。九檔的 gate.json 均無 fails,原始結論與最終結論一致。

## 本次未掃描
- 無。同業表九檔全數掃描;其中 LITE、FN、IPGP 未入選辯論,只有 Phase-1 報告。

## Sector-wide observations
- **Common catalyst**: 財報集中在四週多之內:GLW 約 01-27(公司未確認)、FN 02-01、LITE 02-02、COHR 與 MOD 02-03、ANET 02-09、VRT 02-10、IPGP 02-11、AAOI 02-25,多為估計日。1 月下旬至 2 月上旬的 hyperscaler 2027 capex 指引會先給出方向。FOMC 日期各報告不一致(01-26 至 01-27,或約 01-27 至 01-28),須先確認。
- **Common risk**: 2027 年雲端 capex 成長可能降溫。擴產吃緊現金流的是 COHR(FCF/營收 -21%)與 AAOI(-175%),兩者都有再融資或稀釋風險。停損擋不住財報或監管消息造成的跳空。
- **Crowding**: 1 個月報酬 MOD +80%、ANET +35%。MOD 的漲幅已把收購溢價大半兌現,ANET 平均目標價空間僅約 +6%。AAOI 空單占流通股 21.4%,軋空風險高。
- **Correlation cluster**: 以下按曝險歸類,未計算相關係數。
  - 光通訊:COHR、AAOI、GLW、FN。GLW 雖列在 cooling,實際是光通訊曝險。
  - 併購股:MOD 看 Samsung 現金收購(每股 $267.35)能否完成;LITE 看 MRVL 股價(每股換 4.500 股)。
  - AI capex:ANET、VRT 與光通訊組受同一因子影響,帳戶另持有 MRVL,須合併計算。
  - IPGP 以工業雷射為主,與上述各組業務不同。

## Sector risk budget
Recommended sector exposure cap given correlation: 3% NAV.

- 組成:COHR 上限 2% NAV、ANET 上限 1% NAV,超過的部分先減;MOD 出清後為 0%;新部位 0%。
- 3% 是兩檔個別上限的加總,不是相關性模型的結果。實際部位大小為 DATA_UNAVAILABLE。
- MRVL 不在本組,未計入 3%,但屬同一 AI capex 因子,檢視總風險時須一併計入。

## 資料限制
- COHR、ANET、AAOI 的 12-29 bar 可能不完整,下單前以正式收盤價複核。
- MOD 的 R:R 採 final_decision.md 的 0.41;gate.json 為 0.43,差異不影響結論。

SECTOR REPORT COMPLETE
