FINAL TRANSACTION PROPOSAL: **BUY**

# Final decision — 000660.KS as of 2026-12-16

## FINAL TRANSACTION PROPOSAL: **BUY**

## Verdict
MODIFY

（新倉：000660.KS 不在 held_tickers.txt，採 A 框架。）

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | KRW 1,163,000 – 1,191,000 |
| Stop | KRW 1,158,000（收盤確認）；災難硬停損 KRW 1,089,000（盤中） |
| Target 1 | KRW 1,246,000 |
| Target 2 | KRW 1,298,920 |
| Size | Small（上限 0.5% NAV；事件前 0.25%，事件後 0.25%） |
| Horizon | 1–4 週 |
| Conviction | L |
| R:R to T1 | 1.7（以 1,191,000 進場、1,158,000 停損計；對硬停損僅約 0.5） |

修改重點（相對 trader 原案）：
1. **首批減半**：Micron FQ1 財報前只建 0.25% NAV；財報未下修 HBM/DRAM 定價與毛利率指引、且股價收在 1,163,000 之上，才補第二批 0.25%。
2. **停損改為收盤制 + 硬停損**：1,158,000 距進場僅 2.77%，約 0.35 ATR，盤中掛單必被雜訊洗出，故以收盤確認；1,089,000 為跳空時的最終防線。
3. **取消自動加碼至 1.5%**：收復 1,246,000 後是否升級須重新送審，不預先授權。
4. **進場前核對報價**：資料中 fast_info 為 1,155,000，與 12-14 收盤 1,191,000 不符。若即時報價低於 1,163,000，等同已在進場區與停損之下，本單不執行。
5. 不採用選擇權（call spread 或指數對沖）：KRX 個股選擇權的流動性與報價未經查證，且相對 0.5% NAV 部位不成比例。

## Risk debate adjudication
- Aggressive's strongest point：trader 的停損（2.77%）與 sizing 口徑（2 ATR，15.6%）確實不一致，這是真問題。但結論應是「停損設得太窄」，不是「倉位可放大 4 倍」；2% NAV 配 0.35 ATR 停損，在二元事件前等於把跳空風險當作不存在。
- Conservative's strongest point：Micron 財報後的韓股開盤可直接跳過 1,158,000，實際虧損可達帳面的 2–3 倍；低信心卻在事件前滿額試單，邏輯不一致。
- Net：I weight neutral more here because 保留事件前的小額卡位才有事件後的加碼選擇權，而帳面風險僅約 0.014% NAV（跳空情境約 0.03–0.04%）；但採納 conservative 的跳空規則並將事件前曝險減半。Aggressive 的放大倉位與開盤追價全數不採納。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| DRAM/HBM 定價動能 | 合約價續漲至 2027 | Q4 DRAM 合約價季增 13–18%；但 NAND spot 單週 -20.46% | 成立 |
| HBM 份額與定價權 | 維持龍頭約 50% | 仍為 50%，Samsung 單季由 21% 升至 33% | 觀察中 |
| 盈餘品質 | Q3 EPS 落差屬營業外一次性 | 淨利/營業利益比 155%→47%，明細為 DATA_UNAVAILABLE；FCF/NI 0.65 | 觀察中 |
| 資產負債表與估值緩衝 | 淨現金、低倍數 | 淨現金 963,372 億 KRW；P/E 4.37x、EV/EBITDA 3.47x（P/FCF 更正為約 6.7x） | 成立 |

技術面不是支柱而是逆風：價格在 MA50/MA200 之下、死亡交叉、反彈量僅 0.72x 均量，這是信心維持 L 的主因。

## 論點失效條件
- 若 Micron FQ1 2027 下修 HBM 或 DRAM 定價展望，或毛利率指引低於前季 → 定價支柱失效 → 出場，不等停損。
- 若 TrendForce 2027 Q1 DRAM 合約價預估轉為季減 → 定價支柱失效 → 出場。
- 若下一期份額數據顯示 SK hynix HBM 份額低於 45% 或 Samsung 達 40% 以上 → 份額支柱失效 → 減碼一半。
- 若 Q4'26 財報揭露 Q3 營業外損失屬經常性項目，或淨利/營業利益比連續第二季低於 50% → 盈餘品質支柱失效 → 出場。

## Monitoring trigger
If 12-18 韓股開盤跳空低於 1,163,000，或 Micron 財報後 000660 當日量能低於 10 日均量且收黑，re-evaluate before stop is hit；第二批不得執行。持有滿 4 週仍未觸及 T1 亦重新評估。

## Catalyst calendar
- 2026-12-17 — Micron FQ1 2027 財報（美股盤後，韓股 12-18 反應）
- 2026-12 下旬 — 韓國 12 月 1–20 日半導體出口數據
- 2027-01-27（預估）— SK hynix Q4'26 財報（營業外損益拆解、HBM 營收占比）

FINAL DECISION COMPLETE
