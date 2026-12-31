# Sector report — security as of 2027-01-01

五檔全數 HOLD,沒有 BUY,也沒有 SELL。CRWD、PANW 走完整辯論;ZS、S、OKTA 僅完成 Phase 1,沒有 Conviction、R:R 與投資立場。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | CRWD | HOLD(REJECT,不建倉) | MEDIUM(NEUTRAL) | 不適用 | S | 1–3 個月 | 2027-03-02(估計)季營收 ≥$1.67B、GAAP 營業利益轉正、併購貢獻可拆分,且 S 營收 YoY ≤22%(S 於 03-11 估計公布)→ 重新評估 |
| 2 | PANW | HOLD(REJECT,不建倉) | MEDIUM(NEUTRAL) | 不適用 | 無(候選 OKTA 未成立) | 數週,至 2027-02-16 財報 | 2027-02-16(估計)營收 ≥3.55B、NGS ARR 指引上修至 11.175B 以上、全年營收指引上修、營益率 ≥5.0%,四項同時成立 → 重新評估 |
| 3(並列) | ZS | HOLD(Phase-1-only) | 無 | 無 | 無 | 未設定 | 未設定;留意股東投票日與監管進度(日期未公布) |
| 3(並列) | S | HOLD(Phase-1-only) | 無 | 無 | 無 | 未設定 | 未設定;下次財報 2027-03-11(估計) |
| 3(並列) | OKTA | HOLD(Phase-1-only) | 無 | 無 | 無 | 未設定 | 未設定;下次財報 2027-03-03(估計) |

排序說明: 判定相同,故依同業優勢的證據強度排列。CRWD 對 S 有可查證的差距(營收 YoY +28% 對 +22%,營益率 -1% 對 -22%),但 forward P/E 163.9 對 85.5,優勢可能多已計價,且只有一季。PANW 對 OKTA 的論點在辯論後不成立。其餘三檔沒有同業優勢主張,不分先後。

## Consensus top pick
本期無首選。Why: 沒有任何 BUY。CRWD 與 PANW 的立場都是 NEUTRAL,第 1 名只代表同業證據相對完整,不是買進建議。

## Pairs trade idea
無。沒有任何一檔為 LONG 或 SHORT_OR_AVOID。CRWD 對 S 的營運差距也不宜直接做成配對,因為估值溢價可能已反映差距。

## 被 gate 改為 HOLD
- 無。五檔的 gate.json 中 `fails` 皆為空,原始判定即為 HOLD。

## 本次未掃描
- 無。peer_table.md 所列五檔均已掃描。

## ZS 併購案的資料衝突
- ZS 新聞報告引用 8-K 與 Form 425:CRWD 於 2026-11-23 宣布全股票收購 ZS,每股 ZS 換 1.135 股 CRWD,預計 CRWD FY2028 下半年完成。
- CRWD 新聞報告只找到單一標題,列為「未驗證」。CRWD 的 investment_plan 已認定這是誤列,final_decision 也把併購納入支柱。PANW 的計畫則因說法不一而未採用。
- 本報告依 ZS 報告引用的一手來源,視併購公告為屬實;本階段未重新查證原始文件。交易尚未完成,仍待 ZS 股東投票與監管核准。
- 影響: CRWD 股數約增 18%,綜效未量化。ZS 股價綁定 CRWD,且已撤回全年指引,不宜視為獨立標的。

## Sector-wide observations
- **Common catalyst**: 財報依序為 PANW 2027-02-16(估計)、ZS 02-25(估計)、CRWD 03-02(估計)、OKTA 03-03(估計)、S 03-11(估計)。ZS 於併購期間可能不召開電話會議。PANW 是第一個檢查點:若營收達標並上修 NGS ARR 指引,CRWD 的相對溢價支柱即失效。
- **Common risk**: 估值偏高,forward P/E 介於 53.5 至 163.9 倍,五檔的分析師目標價空間全為負值(-5% 至 -17%)。FOMC 於 2027-01-26/27 開會,對高倍數成長股是雙向風險。CRWD 與 PANW 都未揭露併購與有機成長的拆分。
- **Crowding**: 五檔 1 月報酬為 +16% 至 +52%,S 最高(+52%),PANW 次之(+29%)。PANW 的 RSI14 為 76.09。近期漲幅含板塊 beta,不能當作個股優勢的證據。
- **Correlation cluster**: CRWD 與 ZS 因換股比連動最緊,應視為同一曝險。CRWD 的決策另要求將 CRWD、PANW、ZS、S 合併計算上限。OKTA 1 月報酬 +18%,與 CRWD(+16%)、ZS(+17%)相近,但報告沒有相關係數,僅能視為同向。
- **資料限制**: S 的 ARR 在報告間互相矛盾,同業表 FCF/營收 +26% 也與財報推算的約 2.8% 衝突,均未採用。PANW 全年指引版本為 2026-09-01,可能偏舊。

## Sector risk budget
Recommended sector exposure cap given correlation: 5% NAV。

此上限是考量高連動與高估值的主觀判斷,不是模型計算結果,且 CRWD 與 ZS 合併視為一個部位。本期沒有 BUY,新增曝險為 0% NAV;上限只供日後重新評估時使用。

SECTOR REPORT COMPLETE
