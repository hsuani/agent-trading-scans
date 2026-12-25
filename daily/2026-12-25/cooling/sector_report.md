# Sector report — cooling as of 2026-12-25

本期 0 檔 BUY、8 檔 HOLD、1 檔 SELL。完整辯論的只有 MOD、ANET、COHR;其餘 6 檔為 Phase-1-only,沒有交易卡,HOLD 代表未深入研究,不代表看好。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | COHR | HOLD(續抱) | M | n/a | FN | 約 6 週,至 2027-02-03(估計日) | FN 財報毛利率下滑或指引轉弱;收盤跌破 $239.45 減半、$220.68 出清 |
| 2 | FN | HOLD(Phase-1-only) | n/a | n/a | AAOI(僅篩選理由,未經辯論) | n/a | 2027-02-01(估計日)營收是否達 16.0-16.5 億美元 |
| 3 | ANET | HOLD(續抱) | M | 0.7 | 無 | 數週至一季 | 收盤跌破 $226 先重審;$212.15 減半、$189.35 出清 |
| 4 | VRT | HOLD(Phase-1-only) | n/a | n/a | 無 | n/a | 2027-02-10 財報 |
| 5 | GLW | HOLD(Phase-1-only) | n/a | n/a | 無 | n/a | 2027-01-27 財報 |
| 6 | AAOI | HOLD(Phase-1-only) | n/a | n/a | 無 | n/a | 2027-02-25 財報;ATM 實際發行量 |
| 7 | IPGP | HOLD(Phase-1-only) | n/a | n/a | 無 | n/a | 2027-02-11 財報;2027-03-02 Investor Day |
| 8 | LITE | HOLD(Phase-1-only,交易情境) | n/a | n/a | 無 | n/a | MRVL 股價、交易審查與投票日 |
| 9 | MOD | SELL(減碼,交易情境) | M | 0.14 | 無 | 至預計 2027 年中交割 | 收盤跌破 $251.00,或價差擴大到 8% 以上 |

第 4-8 名沒有同業優勢證據,名次僅供閱讀,不宜當作強弱判斷。

## Consensus top pick
本期無首選。Why: 沒有 BUY。
- COHR 的證據最強:營收增速與 FN 相近(+50% 對 +51%),最新季毛利率由 36.6% 升至 39.1%,FN 約 12%。但優勢已部分反映在 1 月報酬(+31% 對 +20%),且 TTM FCF 為 -$1.84B,只支持續抱,部位上限 3% NAV。
- ANET 毛利率 63%、營益率 44% 為組內最高,但無同類同業可比,R:R 只有 0.7,不加碼。

## Pairs trade idea
無。沒有任何一檔是 SHORT_OR_AVOID;COHR 應勝過 FN 是相對判斷,FN 本身仍為 HOLD。MOD 的 SELL 是降低併購破局曝險,不是放空訊號。

## 交易情境(不與同業比營運)
- **MOD — Samsung 現金收購,每股 $267.35**
  - 現價 $252.48,剩餘上檔約 5.9%,合約價即上限。
  - 現價隱含完成機率約 88%,勝過現金報酬約需 92%。破局參考價 $143,但不是底。
  - 減至不高於 0.25% NAV;已低於此水準者不需動作。$251.00 是查證線,不是可靠停損。
  - peer_table 的 1 月報酬 +93% 含收購消息,不可解讀為營運強勢。
- **LITE — Marvell 全股票收購,每股換 4.5 股 MRVL**
  - 對價隨 MRVL 浮動,沒有固定現金價;持有 LITE 等於承擔 MRVL 股價加上交易完成風險。
  - 報告缺 MRVL 現價,無法計算價差,因此無法判斷現價是否划算。
  - peer_table 的分析師目標價空間 +59% 與 forward P/E 15.7,不宜當作獨立上檔依據。

## 被 gate 改為 HOLD
- 無。九檔的 raw_verdict 與 final_verdict 皆相同,fails 皆為空。
- 資料提醒:MOD 的 gate.json 記 rr_t1 為 10.05,final_decision.md 為 0.14。前者與以 $251.00 為停損的算法相符,後者以破局參考價 $143 計算;本報告採 0.14。

## 本次未掃描
- 無資料:提供的檔案未列出未掃描名單。本次指定的 9 檔均已納入。

## Sector-wide observations
- **Common catalyst**:財報集中在 2027-01-27 至 02-25。GLW 最先(01-27),接著 FN(02-01)、LITE(02-02)、COHR 與 MOD(02-03)、ANET(02-09)、VRT(02-10)、IPGP(02-11)、AAOI(02-25)。FN 早 COHR 兩天,是 COHR 的先行檢查點。
- **Common risk**:
  - 共同曝險是 AI 資料中心 capex;若放緩,光通訊、網通與冷卻可能同時受壓。
  - 現金流是光通訊的弱點:FCF/營收 AAOI -175%、COHR -21%、FN -5%。AAOI 另有最多 5.5 億美元 ATM。
  - 年底至 1 月初流動性偏低。COHR 12/22 單日 -12.6% 的原因仍未確認。
- **Crowding**:
  - 1 月報酬 ANET +39%、COHR +31%、FN +20%,短線漲幅已大;ANET 距 52 週高點 0.7%。
  - AAOI 空單占 float 23%,利多時可能急彈,會使 FN 應勝過 AAOI 的比較失效。
- **Correlation cluster**(依業務判斷,未計算相關係數):
  - 光通訊:COHR、FN、AAOI、GLW。
  - AI 基礎設施:ANET、VRT,與光通訊同受 capex 影響。
  - 交易主導:MOD 看交割進度;LITE 看 MRVL 與交割進度。MOD 若破局,會重新曝險於資料中心冷卻。
  - IPGP 以工業雷射為主,連動可能較低。

## Sector risk budget
Recommended sector exposure cap given correlation: 8% NAV.

- 依據:個股上限 ANET 4.5%、COHR 3%、MOD 0.25%,合計 7.75%;8% 是據此取整的判斷值,不是模型結果。
- ANET 財報前降至約 3% NAV 後,合計約 6.25%;騰出的額度不轉投同組其他個股。
- Phase-1-only 的 6 檔沒有核定部位大小,不應用此上限新增部位;若已持有,須計入 8%。

SECTOR REPORT COMPLETE
