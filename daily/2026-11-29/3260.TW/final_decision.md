# Final Decision — 3260.TW (威剛科技 ADATA) as of 2026-11-29

**狀態：Phase-1-only stub（未通過 positive-pick 篩選，未進入 Phase 2-4）**

## Positive-pick criteria 檢核（≥3/5 才進入全流程）

| Signal | 結果 | 說明 |
|---|---|---|
| Fundamentals（營收 YoY >15% 且 FCF 無崩潰） | 未通過 | yfinance 快取三表（損益、資產負債、現金流）全數為空，無法計算營收成長或 FCF/NI；僅有收盤價快照 |
| Market（RSI14<72 且 MACD 柱非深度負值且價格>MA50） | 未通過 | 價格 275.50 低於 MA50 335.00（-17.8%），未滿足 price>MA50 條件 |
| News（淨頭條正面） | 未通過 | 淨情緒判定 NEUTRAL（略偏空）：Q4 營收指引季減、同業創見表示模組獲利回歸常態、NAND 合約價最快 2027Q1 轉跌 |
| Sentiment（分析師共識 ≥60% BUY 或法人淨流入） | 未通過 | 分析師共識 DATA_UNAVAILABLE（yf ratings/holders 全空），僅見單一來源（玉山投顧增持），樣本不足無法判定共識 |
| Valuation（Forward P/E<35x 或顯著 EPS 成長催化劑確認） | 通過 | 新聞證實 10 月營收年增 282.3%、1-10 月累計年增 222.7%，屬顯著成長催化劑 |

**總計：1/5 訊號通過，未達 ≥3 門檻 → 非 positive pick。**

## 結論

依 plan_all 模式規則，本股僅完成 Phase 1（四份分析師報告）與 Phase 1.5（evidence shadow），不進入 Phase 2 辯論、Phase 3 交易提案與 Phase 4 風險委員會。主因為 yfinance 快取對本股的財務報表、分析師評等、法人持股等欄位大面積缺失（DATA_UNAVAILABLE），無法建立足夠信心的基本面與籌碼面判斷；技術面亦呈現價格仍在 MA50 之下的中期弱勢結構。

**無進出場價位建議（無 Phase 3-4 交易提案）。**

若後續快取資料補齊（尤其 yfinance ratings/holders/financials），建議於下次排程重新掃描以評估是否轉為 positive pick。

FINAL DECISION: PHASE-1-ONLY (near-threshold skip, insufficient data confidence)
