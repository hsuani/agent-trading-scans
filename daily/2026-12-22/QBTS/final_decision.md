FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — QBTS as of 2026-12-22

## Verdict
MODIFY

（新倉框架：QBTS 不在 held_tickers.txt。核准交易員「現在不建倉」的結論，並把其觀察位修改為下方唯一一張條件式交易卡；觸發前曝險為 0%。）

## Final trade card（條件式，觸發前不進場）
| Field | Value |
|---|---|
| Direction | LONG（$12/$16 call spread，不持現股、不裸空） |
| Entry zone | 完整交易日收盤 ≥ $11.08 且成交量 > 10 日均量（約 18.3M 股）後次日進場；未觸發則 0% |
| Stop | 權利金即最大損失；標的收盤跌破 $8.47 即平倉（結構失效） |
| Target 1 | $15.81 |
| Target 2 | $16.03 |
| Size | Small（≤1% NAV，以權利金計） |
| Horizon | 戰術數週；到期日選 2027-02 月份，Davidson 條款與 Q4 財報揭露後重評 |
| Conviction | L |
| R:R to T1 | 價差結構約 2–3（neutral 估算，權利金未經報價驗證）；標的參考值 1.8 |

## Risk debate adjudication
- Aggressive's strongest point: 空單占流通股 28%，催化劑出現時可能直接跳空，等確認會犧牲前段漲幅；高波動正是使用選擇權的理由。
- Conservative's strongest point: Davidson 對價與發行股數未揭露，稀釋幅度未知；12-21 盤中觸及 $11.19 卻未站穩，正是假突破的樣貌。
- Net: I weight neutral more here because 研究結論為 NEUTRAL、低信心且熊方證據品質較佳，現在進場缺乏邊際；但 conservative 疊加「連兩日站穩且條款揭露」等於結構性不進場，1.5×ATR 停損又落在雜訊區。單日收盤確認加上限風險結構，是用可接受的代價換取較低的假突破機率。Aggressive 的 3–5 倍報酬只對應單一樂觀路徑，不採納。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 價格突破 | 收盤站穩 $11.08 且放量 | 12-21 報 $10.695，盤中 $11.19 未站穩 | 觀察中 |
| 軋空條件 | 空單擁擠提供上行燃料 | 空單占流通股約 28%，MACD hist +0.28 | 成立 |
| 催化劑品質 | Davidson 稀釋有限、訂單可複製 | 條款未揭露；QuantumCT 15M 美元單筆大於 TTM 營收 13.2M | 觀察中 |
| 基本面支撐 | 估值有營收或現金流支撐 | P/S 約 307x、TTM FCF -142.8M、毛利率 66%→54% | 已失效 |

基本面支柱已失效，因此本案只能是戰術交易，不得升級為中長期部位，規模上限鎖在 1% NAV。

## 論點失效條件
與 Stop 分開，論點先壞即動作，不等價格。
- 若 SEC 文件顯示 Davidson 新發股數 ≥ 現有股本 379.7M 股的 15%（約 57M 股），催化劑支柱失效 → 取消條件單；已進場則出場。
- 若公司公告新的 ATM 或增發，稀釋論點惡化 → 取消條件單；已進場則出場。
- 若突破後 3 個交易日內收盤跌回 $11.08 下方，突破支柱失效（假突破）→ 出場。
- 若 Q4 財報季毛利率低於 54% 且單季營運現金流出擴大 → 不加碼、不展期。

## Monitoring trigger
If 收盤跌破 $8.47（higher low 失效），整張條件單作廢，改以偏空或迴避情境重評（下方參考 $6.63、$6.075）。另外，12-21 價格可能為盤中快取而非收盤，執行前必須更新報價並重新確認 $11.08 是否已收盤站穩。

## Catalyst calendar
- 日期未定 — Davidson Technologies 對價與發行股數揭露（SEC 文件）
- 2027 Q1 — Davidson 收購預計完成
- 2027-02-24/25（估計）— Q4 2026 財報：營收、毛利率、現金消耗
- 持續 — 股權融資公告、空單回補變化

FINAL DECISION COMPLETE
