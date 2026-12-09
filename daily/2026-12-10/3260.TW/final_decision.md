# Final Decision — 3260.TW 威剛 ADATA (2026-12-10)

**Phase:** Phase-1-only（未達 positive-pick 門檻，略過 Phase 2-4）

## Positive-pick 評分（5 訊號門檻 ≥3）

| 訊號 | 條件 | 結果 |
|---|---|---|
| Fundamentals | Revenue growth >15% YoY AND FCF/NI > -1 | **FAIL** — yfinance cache 幾乎全為空（income statement、balance sheet、cash flow、insider、major_holders 皆無資料），僅有價格快照可用；無法確認營收成長率或 FCF/NI，不可推論為通過 |
| Market | RSI14<72 AND MACD hist 未深度負值 AND price>MA50 | **FAIL** — RSI14 42.83（合格）、MACD hist +3.66 連四日收縮（尚非深度負值，勉強合格），但價格 $269.00 低於 MA50 $316.53（-15.0%），MA50 < MA200 死亡交叉已成立 |
| News | 淨新聞情緒偏多 | **FAIL（混合偏空）** — 10 月營收年增約 282% 強勁，但 NAND 現貨六週累計跌約 31.9%、TrendForce 下修 Q4 NAND 合約價漲幅至 8-13%、預期 2027Q1 合約價續跌，產業面轉弱蓋過公司面利多 |
| Sentiment | 分析師 ≥60% buy OR 機構持股淨流入 | **FAIL** — yf rec_summary/recommendations 快取為空，無法給出分析師共識；machine-readable 持股資料（major_holders、inst_holders）亦全為空，無法判斷機構流向 |
| Valuation | Forward P/E <35x OR EPS 成長催化劑確認 | **FAIL** — info 僅回傳 trailingPegRatio: null，無任何估值倍數可用（P/E、EV/EBITDA、P/B 皆 DATA_UNAVAILABLE），無法確認便宜或催化劑 |

**總分：0/5（未達 ≥3 門檻）** → 不列入 positive pick，Phase 2-4（bull/bear debate、trader、risk debate、portfolio manager）略過。

## 結論

威剛 (3260.TW) 本次僅完成 Phase 1（fundamentals / market / news / sentiment）與 Phase 1.5（evidence-shadow，56 claims）。
最大限制是 **yfinance repo cache 幾乎完全缺失財報、評等與持股資料**——除價格快照（收盤 $269.00、MA20/50/200、RSI、MACD、ATR 等技術指標）外，fundamentals、sentiment 兩份報告的核心欄位全部為 DATA_UNAVAILABLE，無法依工具數據確認任一基本面或情緒訊號。
技術面呈中性偏空：價格位於三條均線之下，MA50/MA200 死亡交叉已成立，11-23 低點後僅形成反彈整理，尚無結構轉強確認。新聞面雖有強勁的 10 月營收成長，但同期 NAND 現貨與合約價連續下修，產業逆風明顯。
在資料嚴重缺口與技術面偏弱的雙重限制下，本次不給出任何交易建議。

**無即時交易建議**（Phase-1-only，無進出場價位）。本決策不構成投資建議。

FINAL DECISION COMPLETE (Phase-1-only stub)
