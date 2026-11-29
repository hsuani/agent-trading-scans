# Watchlist digest — tw_unassigned as of 2026-11-30

來源說明: 這兩檔屬於「未分組」theme-tag bucket，各自只有 2-3 檔同業候選、尚不足以組成可比的同業群組（universe.py `--group` 查詢均回報無 primary group），因此以觀察清單形式單獨呈現，而非同業比較報告。
本表**不排名**，標的之間不是同業。

| Ticker | 入選原因 / 訊號 | 我方結論 | Conviction | 關鍵催化劑 | 關鍵風險 | 既有 primary group |
|--------|----------------|----------|-----------|-----------|---------|-------------------|
| 8021.TW | theme tag `pcb_consumables`（PCB 鑽針耗材），僅完成 Phase 1 | UNKNOWN（無進出場建議） | 不適用（2/5 訊號未達門檻） | 不適用 — Phase 1-only，未產生催化劑清單 | FCF 崩壞（TTM FCF -17.1 億 / NI 10.48 億 ≈ -1.63）、股價遠低於 MA50（-39.3%） | none |
| 6438.TW | theme tag `automation_equipment`（自動化設備），完成 Phase 1-4 | HOLD（新倉 REJECT，空手不動作） | 不適用（新倉 0% NAV） | 2026-12-10 11月營收申報、除息日 | R:R 僅約 0.3-0.6（遠低於 1.5 門檻）、TTM FCF 為負、存貨年增 63% 遠快於營收 +16.7%、有息負債年增 98% | none |

## 逐檔摘要

### 8021.TW
- 為何入選: 屬 `pcb_consumables` theme tag，今日依排程納入 tw_unassigned bucket 掃描，但 Phase 1 positive-pick 評分僅 2/5 通過（門檻 ≥3），依 plan_all 模式規則跳過 Phase 2-4，故無 investment_plan.md。
- 我方 final_decision 要點: Fundamentals FAIL（營收 YoY +99.4% 達標，但 TTM FCF/NI ≈ -1.63，低於 -1 門檻）；Market FAIL（價格 $257.50 遠低於 MA50 $424.49）；News PASS（淨傾向偏多但與股價背離）；Sentiment FAIL（分析師資料全缺漏 0/0/0，僅一則過時買進評等）；Valuation PASS（forward P/E 13.8x <35x 門檻）。無進場條件、無失效條件、無價位建議——這是研究備忘而非交易提案。
- 若已在 primary group: 不適用，universe.py 查詢確認目前無 primary peer group（舊版 v1 的 `tw_pkg` 分組已於 1A 拆分，此處僅作歷史目錄的 legacy fallback）。

### 6438.TW
- 為何入選: 屬 `automation_equipment` theme tag，完成完整 Phase 1-4 流程，最終判定 REJECT（新倉不進場），第一行 HOLD 僅代表空手不動作，非續抱既有部位。
- 我方 final_decision 要點: Dealbreaker 為 R:R 不成立——現價 134.0 元，結構性停損在 112.5 元下方（下檔約 16%），最近壓力 139.5-146 元（上檔約 4-9%），R:R 約 0.3-0.6，遠低於 1.5 門檻，且 ATR14 達 6.6% 使停損無法收緊。估值折價未驗證：forward P/E 11.0x 依賴 forward EPS 12.17 元，但 Q3'26 單季年化僅約 9.3 元，近四季 3 季低於預估。現金流紅旗：TTM FCF 為負、存貨年增 63%（營收僅 +16.7%）、有息負債年增 98%。重啟監控條件：11 月營收年增維持雙位數、收盤站上 139.5 元且量能回升至 10 日均量 0.6x 以上，屆時試單上限 1/8 標準部位、硬性停損 112.5 元下方；反之跌破 118 元則取消觀察。
- 若已在 primary group: 不適用，universe.py 查詢確認目前無 primary peer group（同樣曾屬舊版 `tw_pkg`，現為 legacy fallback，非現行分組）。

## 觀察
- 兩檔皆為 PCB/自動化設備供應鏈下游的台股未分組標的，彼此業務內容不同（鑽針耗材 vs. 自動化設備），不構成同業曝險，亦無共同宏觀敘事可歸納。
- 共同的資料缺口：8021.TW 因 Phase-1-only 未產生投資計畫、無法確認分析師共識（yf 資料 0/0/0），需人工確認最新機構評等與股價大幅偏離 MA50 的原因；6438.TW 的 TTM FCF 口徑在 final_decision 與 investment_plan 間有兩個版本（-0.38 億與 -2.5 億）、除息金額亦有 2 元與 3 元兩個版本，待 MOPS 公告確認。

WATCHLIST DIGEST COMPLETE
