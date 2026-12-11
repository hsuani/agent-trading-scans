FINAL TRANSACTION PROPOSAL: **HOLD**

# 最終決策 — 3260.TW (威剛科技 ADATA) 截至 2026-12-11

## Verdict
**PHASE 1 ONLY — 基本面資料不可得，未達 positive-pick 門檻**

## 資料缺口 (關鍵)
fundamentals-analyst 報告：yfinance 的 info、financials、quarterly_fin、balance_sheet、quarterly_bs、cashflow、quarterly_cf、earnings_dates、insider、major_holders、inst_holders 全部回傳空值或連線失敗 (proxy 403)。market-analyst 與 news-analyst 的 ticker 代號查核顯示：威剛為 TPEx 上櫃股票，yfinance 代號慣例應為 **3260.TWO**，而非本次 universe.py 給定的 3260.TW — 這可能是基本面資料全面缺失的根本原因 (代號不符導致查無資料，而非單純連線被擋，因為同一 session 其他 .TWO 代號個股如 8299.TWO 可正常取得資料)。此為資料品質/taxonomy 問題，已記錄供後續人工核對 universe.py 的 tw_memory 清單。

## Positive-pick 訊號檢核

| 訊號 | 條件 | 結果 | 判定 |
|---|---|---|---|
| Fundamentals | 營收 YoY >15% 且 FCF/NI > -1 | 無資料可計算 | **無法判定 (FAIL)** |
| Market | RSI14<72 且 MACD hist 非深度負值 且 price>MA50 | RSI14=39.54 ✓，MACD hist +2.57 ✓，price $256.50 < MA50 $312.08 | **FAIL** |
| News | 淨頭條情緒偏多 | mixed，中期多空交雜，短期偏空 (NAND 現貨單週跌 20%、公司 Q4 展望保守) | **FAIL** |
| Sentiment | 分析師共識 ≥60% buy 或機構淨流入 | 無結構化 buy/hold/sell 統計，媒體評等分歧 (中立/增持/accumulate) | **無法判定 (FAIL)** |
| Valuation | Forward P/E <35x 或明確 EPS 成長催化劑 | 無估值資料，但新聞確認 Q3 淨利年增 +616.4%、EPS 101.47 元 (前三季) | **PASS (EPS 成長催化劑)** |

通過 1/5 (僅 valuation，依新聞確認之 EPS 成長)，遠低於門檻，且基本面無法驗證。

## 正面訊號 (新聞層面，供參考)
- Q3 2026 歸屬母公司淨利 126.1 億元，年增 +616.4%；前三季 EPS 101.47 元。
- 10 月營收 170.63 億元，年增 +282.3%。
- 董事長預期 2027 年 DRAM 缺貨比 2026 年更嚴重。

## 紅旗
- 基本面資料完全缺失，無法驗證財務健康度、估值、現金流。
- 公司自身 Q4 指引保守 (年底客戶庫存結算，12 月備貨態度保守)。
- NAND 現貨價 12 月上旬單週暴跌 20%，TrendForce 下修 2027Q1 NAND 合約價展望。
- 技術面：價格位於 MA20/MA50/MA200 之下，12/11 單日 -7.1%。

## 監控觸發 (重審條件)
- 確認正確 ticker 代號 (3260.TW 或 3260.TWO) 並重新取得完整基本面資料。
- Micron 2026-12-17 財報後重新評估記憶體族群價格展望。
- 價格重新站回 MA50 ($312.08)。

## 同 sector tw_memory 排序
tw_memory 本次 4 檔中，2408.TW / 2344.TW / 8299.TWO 達 positive-pick 門檻並進入 Phase 2-4；3260.TW 因基本面資料缺失停留 Phase-1-only，詳見 sector_report.md。

FINAL DECISION COMPLETE
