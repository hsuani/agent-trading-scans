# Final Decision — SOI as of 2026-12-14

## Phase-1-only stub（資料品質嚴重不足，未進入 Phase 2-4）

本 ticker 的 Phase 1 四份報告出現**標的識別衝突**：news.md 判定 SOI 為 Soitec（Euronext Paris，矽光子/SOI 晶圓廠），sentiment.md 卻引用 Solaris Oilfield Infrastructure（NYSE）的分析師評等（Piper Sandler / Stifel / Citi），fundamentals.md 與 market.md 則因 Yahoo 端點 403 完全無法取得任何數據（quoteType NONE，疑似已下市或代碼無效）。evidence-shadow 已於 JSON 中明確標記此矛盾（news-35, fundamentals-02）。在標的身分未能確認前，任何評分或交易建議皆不可靠。

| 篩選條件 | 判定 | 依據 |
|---|---|---|
| Fundamentals：營收 YoY >15% 且無 FCF 崩潰 | FAIL（無資料） | yfinance 全端點回傳空陣列或 403，info 僅剩快取殘值，無法確認財務數字。 |
| Market：RSI14<72 且 MACD 非深度負值 且 price>MA50 | FAIL（PRICE_DATA_UNAVAILABLE） | `ta` snapshot/levels/series 全部因 403 失敗，fast_info 全為 null，無任何價格或技術指標。 |
| News：淨新聞情緒偏多 | FAIL | 以 Soitec 解讀，近 14 日公司層級消息偏少，淨傾向「mixed，略偏空」（估值已反映去年 +570% 漲幅，UBS Sell / Jefferies Underperform）。 |
| Sentiment：分析師共識 ≥60% Buy 或機構流向淨正 | FAIL（信心極低） | 僅有 2023-2024 年舊快照（與何家公司對應亦不確定），無 2026 年評等變動，無法採信。 |
| Valuation：Forward P/E<35x 或確認的 EPS 成長催化劑 | FAIL（無資料） | 無市值、無 EPS，無法計算。 |

**總分：0/5**，且 Market 報告明確回報 PRICE_DATA_UNAVAILABLE——依流程規定，無真實價格時交易員與投組經理不得捏造進出場價位，本 ticker 停留 Phase 1，不進入 Phase 2-4。

## 需要人工覆核的問題
1. **標的身分衝突**：需先確認 Serenity 提及的 "SOI" 究竟指 Soitec（Euronext: SOI）或 Solaris Oilfield Infrastructure（NYSE: SOI），再決定下次掃描使用哪組基本面與情緒資料來源。
2. 若確認為 Solaris Oilfield Infrastructure，yfinance 對該代碼回報「possibly delisted; no price data found」，需查證該公司是否仍在 NYSE 掛牌、是否已更名或下市。
3. 若確認為 Soitec，應改用歐股代碼（如 SOI.PA）重新抓取價格與財務數據，而非美股 "SOI"。

Verdict: **HOLD**（無進出場價位，標的身分與資料來源待確認）

FINAL_DECISION: Phase-1-only stub — PRICE_DATA_UNAVAILABLE + ticker identity conflict (score 0/5).
