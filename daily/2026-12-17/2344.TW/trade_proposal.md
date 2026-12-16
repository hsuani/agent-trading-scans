FINAL TRANSACTION PROPOSAL: **HOLD**

# Trade proposal — 2344.TW (華邦電) as of 2026-12-17

## Direction
AVOID（不建立新方向性部位；若既有持股，則 HOLD 並考慮降至中性權重，詳見下方 Sizing）

## Setup
不提供進場區間、停損、Target 1／Target 2 與 R:R。

理由：market.md 標註資料狀態為 PRICE_DATA_UNAVAILABLE——2026-12-16 這根 K 線 Volume 為 0、Open = High = Close = 102.5、Low = 88.8，結構不完整，判定為未完成或錯誤的快取 bar；即時行情來源（Yahoo Finance、TWSE、cnyes）皆被拒絕連線。在價格資料完整性未確認前，任何支撐／壓力、進場價或停損價都會建立在不可驗證的基礎上，故依規則不設價位，不以快取數值推導結論。

## Sizing
不適用（無新倉）。

若為既有持股：investment_plan.md 的 Position-sizing guidance 建議「不建立新方向性部位，或僅以觀察倉（遠低於半倉）追蹤；既有持股可考慮降低至中性權重」。conviction：LOW。波動度參考（快取、未經即時驗證）：ATR14 約 9.70（約占快取價位 9.5%），20 日年化波動率 110.6%，屬極高波動，任何既有部位的規模都應以此極高波動度為由偏保守處理。

## Time horizon
數週至一季——與 investment_plan.md 一致，主要驗證點落在 2026-12 下旬（Micron、TrendForce 1Q27 合約價）、2027-01 上旬（12 月營收公布）與 2027-02-11（Q4 財報 EPS 對 consensus 10.38）。

## Trigger
Wait for：
1. 價格資料完整性確認——取得 2026-12-17 收盤後的即時或官方（TWSE）OHLCV 資料，重新執行 `ta snapshot`／`ta levels`，補上可信的 S/R 與停損參考後，才可評估重新建倉。
2. 基本面 Crux 2 釐清——Q3'26 完整季報的權益變動表與流通股數（MOPS）資料，確認約 395 億 TWD 權益增加是否來自 OCI／非稀釋性項目，或為可轉債轉換／增資造成的稀釋。

在上述兩項確認之前，不啟動進場；目前「Enter now」條件不成立。

## Invalidation
本提案的前提（資料不足以判斷方向）本身會因下列任一情況而改變，屆時應重新評估而非維持 AVOID：
- 價格資料來源恢復正常、且 2026-12-16／17 的 bar 結構確認完整 → 可重新評估方向與價位。
- Upside trigger（依 investment_plan.md）：395 億 缺口證實為 OCI 或非稀釋性項目且股數未明顯增加；12 月營收維持 300 億 以上；Micron FY27 Q1 指引與 TrendForce 確認 DRAM／NOR 1Q27 仍上漲 → 轉為 LONG（MEDIUM 信心）評估。
- Downside trigger：缺口證實為大幅可轉債轉換或增資（稀釋 EPS）；12 月營收明顯月減；TrendForce 將 DRAM 1Q27 下修至持平或下跌；應收帳款續增而 OCF 轉弱 → 轉為 SHORT_OR_AVOID 評估（若轉 SHORT 需 R:R ≥ 2 方可執行）。

## Catalyst calendar
- 2026-12 下旬 — Micron FY27 Q1 財報指引；TrendForce 公布 1Q27 DRAM／NAND／NOR 合約價觀察
- 2027-01 上旬 — 2344.TW 2026 年 12 月營收公布
- 2027-02-11 — 2344.TW Q4'26 財報，驗證 EPS 是否達 consensus 10.38

TRADE PROPOSAL COMPLETE
