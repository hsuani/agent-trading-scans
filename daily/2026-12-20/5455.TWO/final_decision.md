# Final Decision — 5455.TWO as of 2026-12-20

**Phase-1-only stub（非 positive pick，未進入 Phase 2-4）**

**重大資料警示：ticker 對照錯誤。** 本 sector 的台灣供應鏈對照表將 5455.TWO 標示為「英特磊」，但 market/news/sentiment 三份 Phase-1 報告均獨立確認 5455.TWO 實際上是**昇益開發股份有限公司**（上櫃建設/不動產開發商，約 20 名員工），與矽光子供應鏈完全無關。英特磊 (IET-KY) 的正確代號是 4971.TW，不是 5455.TWO。此為 universe 對照表的錯誤，建議下次維護 pipeline/tools/universe.py 時修正（本次掃描不更動原始碼，僅如實報告昇益開發自身的基本面）。

## Positive-pick 5 訊號檢核（依昇益開發自身數據，非英特磊）

| Signal | 條件 | 結果 |
|---|---|---|
| Fundamentals | Revenue growth >15% YoY AND FCF/NI > -1 | **FAIL** — 2025 年營收 YoY -43.6%，獲利高度集中於單一結算季（2026 Q3 佔 1-9 月營收約 99%），代表性不足 |
| Market (technical) | RSI14<72 AND MACD hist 未深度負值 AND price>MA50 | **PASS** — RSI14=53.2、MACD hist +0.11、價格 $30.50 高於 MA50 $30.19（+1.0%），惟流動性極差（日均量僅約 1.9 萬股），指標可靠度有限 |
| News | 淨新聞偏多 | **FAIL** — 查無公司專屬新聞，僅總經背景（央行升息 vs 信用管制鬆綁互相抵銷） |
| Sentiment | 分析師共識 ≥60% BUY 或機構資金流淨流入 | **FAIL** — 無分析師覆蓋（recommendationKey=none），機構持股資料不完整 |
| Valuation | Forward P/E<35x 或明確 EPS 成長催化 | **FAIL** — 無 forward P/E 資料，無已確認成長催化 |

通過訊號數：1/5。未達 ≥3/5 門檻，不列入 Phase 2-4 debate/trader/risk pipeline。

## FINAL TRANSACTION PROPOSAL: HOLD

無即時進出場價位建議（Phase-1-only，無 trader/risk 分析）。摘要依據：5455.TWO 實際為建設業公司昇益開發，與本 sector（矽光子供應鏈）主題無關，基本面亦呈現獲利不連續（2025 營收年減 43.6%、現金流為負、流動性極差，日均成交僅約 57 萬 TWD）。建議上游盤後檢視並修正 tw_photonics universe 對照表中 5455.TWO 的標的身分；在對照表修正前，此檔不應被計入矽光子族群排名或曝險計算。

FINAL DECISION COMPLETE (Phase-1-only stub)
