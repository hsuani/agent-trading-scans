# Final Decision — 3260.TW (威剛 ADATA Technology) as of 2026-12-01

FINAL TRANSACTION PROPOSAL: **HOLD**

---

## Phase-1-only Stub

**訊號評分：0/5 — 不符合正向選股門檻（≥3/5），不進入 Phase 2-4 完整辯論。**

| 訊號 | 結果 | 說明 |
|---|---|---|
| 基本面 | FAIL | yfinance 財報、現金流、資產負債表全數 DATA_UNAVAILABLE（live 與快取皆為空值），無法確認營收 YoY 成長或 FCF 品質 |
| 市場技術 | FAIL | 價格資料可用（收盤 NT$286.00，非 PRICE_DATA_UNAVAILABLE），但 RSI14=47.2 中性、價格仍低於 MA50 ($330.63，-13.5%)，未同時滿足三項條件 |
| 新聞 | FAIL | 混合 (mixed) — 基本面消息偏多（10 月營收年增 282.3%，法說看好 2027 DRAM 吃緊），但 NAND 合約價下修（TrendForce 11/19 由 15–20% 下修至 8–13%）與同業目標價遭大幅調降，淨讀數中性偏空 |
| 情緒 | FAIL | 分析師共識 DATA_UNAVAILABLE（yf rec_summary/recommendations 快取為空），僅有單一未驗證來源（1 位分析師 Buy），信心過低不採計；內部人與機構持股資料亦缺失 |
| 估值 | FAIL | DATA_UNAVAILABLE — 無財報數字可計算 P/E、EV/EBITDA 等估值指標 |

**訊號合計：0/5 PASS**

## 結論

3260.TW 本次掃描的核心問題為資料缺口：yfinance 快取在 fundamentals 與 sentiment 兩個維度均為空值（非價格問題，價格與技術面資料正常取得），導致無法完成財務健康度與估值評估。可用的技術面與新聞面呈現中性偏弱：價格仍在 MA50/MA200 之下（空頭排列），但短線已從 11 月低點反彈並站上 MA20；新聞面基本面消息偏多（10 月營收年增 282.3%）但產業價格動能轉弱（NAND 現貨下跌、合約價漲幅下修）。在分析師共識、內部人動向與估值指標全數缺失的情況下，不具備進場依據。

**建議：不進場，維持觀察。待下游資料管線修復 3260.TW 的 yfinance info/statements/insider/holders 快取後，於下次掃描重新評估基本面與估值。**

## Conviction
**VERY LOW** (0/5 signals, 關鍵基本面與情緒資料缺失)

Score: **3/100**
Score formula: verdict_weight(HOLD=0.3) × conviction_pct(0.05) × (1 + min(R:R=0,5)/5) × phase_modifier(Phase 1 = 0.35) ≈ 0.0053 → 3 (scaled)

---

FINAL DECISION COMPLETE (Phase-1-only)
