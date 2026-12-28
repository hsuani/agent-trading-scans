# Sector report — power as of 2026-12-29

本期 8 檔全部為 HOLD,沒有 BUY 或 SELL。VST、GEV、PWR 經完整辯論後否決新倉;其餘 5 檔未通過同業篩選,只做 Phase 1。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | VST | HOLD | LOW | 0.7(不合格) | TLN(待驗證假設) | 數週至一季 | 扣除 Cogentrix 後 2027 仍成長,或新的具名資料中心長約 |
| 2 | GEV | HOLD | LOW | 無法計算 | 無(僅條件式指名 ETN) | 1–3 個月 | 2027-01-27 財報:新簽燃氣 ≥15 GW、營益率 ≥11.0%、設備積壓訂單利潤率高於前次,且其後收盤站上 $869.93 |
| 3 | PWR | HOLD | MEDIUM | 約 0.5(不合格) | 無 | 數週至一季 | 2027-02-18(估計日)財報:Q4 營收 ≥$12.0B、營益率高於去年同期、2027 指引顯示雙位數有機成長,且已過兩個收盤 |
| 4 | SO | HOLD | — | — | — | — | Phase-1-only |
| 5 | ETN | HOLD | — | — | — | — | Phase-1-only |
| 6 | CEG | HOLD | — | — | — | — | Phase-1-only |
| 7 | NEE | HOLD | — | — | — | — | Phase-1-only |
| 8 | TLN | HOLD | — | — | — | — | Phase-1-only |

排序說明:
- 前三名依同業優勢的證據強度。VST 是唯一在最終決策中仍指名同業者;GEV 的優勢有條件;PWR 結論為「無」。
- 第 4–8 名都沒有合格的同業優勢,順序只是依篩選理由所作的粗略判斷,差距不具意義。

## Consensus top pick
本期無首選。Why: 沒有任何 BUY。三檔完整辯論的立場都是 NEUTRAL,共同原因是優勢多已公開,無法證明尚未反映在股價:
- **VST**: 體質優於 TLN(淨債務/EBITDA 粗估 2.8–3.1x 對至少約 6.9x),但 TLN 的 forward P/E 較低(13.6x 對 14.9x),3 個月報酬也較高(+44% 對 +6%)。
- **GEV**: Q3 營益率由 3.7% 升至 11.0%,但 forward P/E 30.4x 對 ETN 約有 48% 溢價,且前三季 OCF $16.74B 小於遞延負債增加的約 $19.9B。
- **PWR**: Q3 營收 +57% 含併購,有機成長無法拆分;forward P/E 30.7x 為同組最高。

## Pairs trade idea
無。沒有任何一檔為 LONG 或 SHORT_OR_AVOID。VST 對 TLN、GEV 對 ETN 僅供財報後驗證,不是交易建議。

## 被 gate 改為 HOLD
- 無。8 檔的 raw_verdict 原本就是 HOLD,`fails` 皆為空。

## 本次未掃描
- 無。peer_table.md 所列 8 檔均已掃描(以該表為準,未另行核對觀察名單)。

## Sector-wide observations
- **Common catalyst**:
  - 2027-01-26/27 FOMC(暫定)
  - 2027-01-27 GEV 財報;NEE 同日(估計日)
  - 2027-02-02 ETN 財報(估計日),對照 GEV 的利潤率方向
  - 2027-02-18 PWR 財報(估計日)
  - 2027-02-24 至 02-25 CEG、VST、TLN、SO 財報(估計日)
  - 日期未定:德州 PUC / ERCOT 的 SB 6 與 Batch Zero、PJM 完整 BRA 報告
- **Common risk**:
  - 併購與舉債推高槓桿:CEG 淨負債由 5.35 升至 22.78 USD B,ETN 總債務由 10.53 升至 20.92 USD B,NEE 淨負債/EBITDA 約 8.1x。
  - PJM 容量價受上限約束,屬發電商共同利多,不構成個股差異。
  - 資料中心與燃氣機組需求若降溫,會同時影響設備商、承包商與發電商。
- **Crowding**: 近 1 個月 TLN +25%、VST +21%、PWR +18%、CEG +16%、GEV +13%,漲勢集中於 AI 用電題材;NEE -1%、SO 約持平。此處僅以報酬推論,沒有持倉資料佐證。
- **Correlation cluster**(依題材歸類,相關係數未量測):
  - 發電商:VST、CEG、TLN
  - 設備與工程:GEV、ETN、PWR
  - 公用事業:NEE、SO
- **資料提醒**:
  - VST 報價有出入(快取 $146.33,新聞另見約 $127.60),重新評估前須核對即時報價。
  - GEV「新簽 15–20 GW」出自二手媒體,尚未核實。
  - `gate.json` 的 `peers_named` 列出 PWR 對 GEV、ETN 及 GEV 對 ETN,但兩份最終決策的結論都是「無」,本報告以最終決策為準。

## Sector risk budget
Recommended sector exposure cap given correlation: 1.0% NAV.

- 本期新增曝險為 0% NAV;1.0% 是日後觸發條件成立時的上限,不是現在的配置建議。
- 此上限為本報告的判斷:發電商與設備工程兩個群組各以一個 Small 部位(0.5% NAV)為限,群組內合併計算。

SECTOR REPORT COMPLETE
