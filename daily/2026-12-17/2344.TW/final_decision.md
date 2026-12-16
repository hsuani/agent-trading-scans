FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — 2344.TW (華邦電) as of 2026-12-17

## Verdict
REJECT

（部位狀態：2344.TW 不在 `held_tickers.txt`，屬新倉，走 A 框架。REJECT 指「現在不進場」；這與 trade_proposal.md 的 AVOID 結論及中性風險觀點一致，並非否決交易員的判斷。第一行 HOLD 的意思是場外觀望，不是續抱既有部位。）

## Final trade card
不提供。關鍵限制：market.md 標註 PRICE_DATA_UNAVAILABLE——2026-12-16 K 線 Volume 為 0、Open = High = Close = 102.5、Low = 88.8，結構不完整；Yahoo Finance、TWSE、cnyes 即時來源皆連線被拒。在價格資料未經驗證前，進場區間、Stop、Target、R:R 一律不設，也不以快取值推導。

| Field | Value |
|---|---|
| Direction | 無（不建立新部位） |
| Size | 0% NAV |
| Horizon | 數週至一季（觀察期） |
| Conviction | L |

## Dealbreaker
1. **價格資料不可用**：沒有可信的現價，就沒有可信的進場價、停損與部位規模。
2. **Crux 2 未解**：Q1'26–Q3'26 權益增加約 395億 TWD 無法由同期淨利解釋，且反推股數約 46.7億股高於 info 的 45億股，可能已有稀釋。釐清前，6.4x P/E 的「便宜」論述缺乏可靠的每股基礎。

## Risk debate adjudication
- Aggressive's strongest point：11 月營收 305.2億 創單月新高（年增 253.7%）、Q3 毛利率 70.6% 連續四季擴張、淨現金 +468.5億、OCF/NI 1.19，這些硬數據不受當日 K 線錯誤影響；資料問題不等於基本面問題。
- Conservative's strongest point：權益缺口與價格資料不可用是兩個獨立的不確定性來源，任何部位都是同時對兩個未知數下注；寧可不給數字，也不給假確定性。
- Net：I weight neutral more here because 積極方用來校準「極小倉」的 ATR 本身出自同一組不可信的價格序列，且三個催化劑都不在一兩日內，等資料恢復並不會錯過視窗；保守方的期貨或同業放空對沖則引入新的方向性與基差風險，其定價同樣依賴不可信資料。保守方關於既有持股降至近乎零的主張，因本帳戶未持有而不適用。我採納中性方的兩項進場前提（缺一不可），不採納「資料一恢復即進場」。

## 論點支柱
（以下為日後轉 LONG 所需的潛在支柱）

| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營運動能 | 營收與毛利率持續擴張 | 11 月營收 305.2億 創高；Q3 毛利率 70.6% | 成立 |
| 每股估值基礎可信 | 股數與權益變動可由財報解釋 | 395億 缺口未核實，股數口徑不一 | 觀察中 |
| 循環尚未見頂 | Q4 EPS 達 consensus 10.38，DRAM／NOR 1Q27 續漲 | Q3 EPS 7.49 未達 7.74；董事長 11/07 稱漲價已達極限 | 觀察中 |
| 價格與技術面可執行 | 有可信 S/R 與 ATR | PRICE_DATA_UNAVAILABLE | 已失效（暫時） |

## 論點失效條件
- 若 Q3'26 季報權益變動表／MOPS 股數證實缺口來自大幅可轉債轉換或增資，估值支柱失效 → 維持不進場，轉 SHORT_OR_AVOID 評估。
- 若 2027-01 上旬公布的 12 月營收低於 300億 且明顯月減，營運動能支柱失效 → 不進場。
- 若 TrendForce 將 DRAM 1Q27 合約價下修至持平或下跌，或 2027-02-11 Q4 EPS 未達 10.38，循環支柱失效 → 不進場。

## Monitoring trigger
若同時滿足（1）取得 TWSE 官方 OHLCV 並重跑 `ta snapshot`／`ta levels`，（2）權益缺口確認為 OCI 或非稀釋性項目且股數未明顯增加，則重新評估 LONG（MEDIUM 信心），屆時以新算的 ATR 設定價位。

## Catalyst calendar
- 2026-12 下旬 — Micron FY27 Q1 指引；TrendForce 1Q27 合約價
- 2027-01 上旬 — 2344.TW 12 月營收
- 2027-02-11 — 2344.TW Q4'26 財報（EPS 對 consensus 10.38）

本報告不構成交易建議。

FINAL DECISION COMPLETE
