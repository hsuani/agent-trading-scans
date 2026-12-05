# Final Decision — 5455.TWO (預期: 英特磊 IET-KY) as of 2026-12-06

FINAL TRANSACTION PROPOSAL: **HOLD**

---

## Phase-1-only Stub

**訊號評分：0/5 — 不符合正向選股門檻（≥3/5），不進入 Phase 2-4 完整辯論。**

**⚠️ 資料完整性重大警示（優先於訊號評分）：** yfinance 對 ticker `5455.TWO` 回傳的公司資料為「盛溢開發 (Sheng Yi Development Co., Ltd)」，產業為房地產開發（新竹），與 `pipeline/tools/universe.py` 中 `tw_photonics` 族群預期標的「英特磊 (IET-KY，光磊晶上游)」完全不符。Phase 1 四份報告（fundamentals/market/news/sentiment）的所有數字皆基於此錯誤標的的資料，**不可用於評估英特磊**。

| 訊號 | 結果 | 說明 |
|---|---|---|
| 基本面 | FAIL | 標的錯誤；回傳資料為房地產開發商，TTM 獲利集中於單季一次性交屋認列，FCF/NI 僅 0.67（低於門檻），與光電半導體業務無關 |
| 市場技術 | FAIL | 同上，股價/均線數據對應錯誤標的 |
| 新聞 | FAIL | 無法確認是否有對應英特磊的新聞（搜尋得到的 TechNews 月營收數據實際對應正確公司，但 yfinance 財務面已被污染） |
| 情緒 | FAIL | 分析師與內部人資料對應錯誤標的，不可用 |
| 估值 | FAIL | 估值倍數基於錯誤標的財務數字，不具意義 |

**訊號合計：0/5 PASS（資料品質問題，非選股結論）**

## 結論

**本次無法對英特磊 (IET-KY) 做出有效評估。** 問題根源為 universe.py 中 `5455.TWO` 這個 ticker 代碼在 yfinance 上實際對應到另一家公司（盛溢開發，房地產開發商），而非台灣供應鏈分類中預期的英特磊。這可能是：(1) ticker 代碼本身有誤（需查證英特磊正確的 TWSE/TPEx 代碼），或 (2) 曾發生代碼重新分配。

**建議：**
1. 立即查證英特磊 (IET-KY) 的正確證券代碼（可能不是 5455.TWO）。
2. 修正 `pipeline/tools/universe.py` 中 `tw_photonics` 族群的 ticker 映射。
3. 本次掃描不將此標的計入任何排名或推薦；已加入 pending 以待修正後重新掃描。

## Conviction
**N/A — 資料完整性失敗，非投資結論**

Score: **0/100**（資料品質失敗，不適用 Phase-1 stub 分數公式）

---

FINAL DECISION COMPLETE (Phase-1-only, DATA INTEGRITY FAILURE)
