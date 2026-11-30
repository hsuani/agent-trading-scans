# Sentiment — 2301.TW (光寶科 Lite-On Technology) as of 2026-12-01

資料說明: 即時 Yahoo 端點被沙箱擋下 (cookie/crumb 失敗), 分析師評等與股東數據取自 `prices/yf/2301.TW.json` 快取 (refreshed 2026-11-30 18:57 UTC, misses 為空)。台灣財經論壇 (PTT、Mobile01、Dcard 等) 與 Reddit/StockTwits 在本沙箱無法取得, 零售情緒部分為不完整結果。依指示僅以 WebSearch 取得公開報導與聚合頁, 未使用 WebFetch。

## Analyst consensus

快取評等分布 (rec_summary, 0m 期, 共 12 家):

| 評等 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 目前 (0m) | 4 | 6 | 2 | 0 | 0 |
| 1 個月前 | 4 | 6 | 2 | 0 | 0 |
| 2 個月前 | 4 | 6 | 2 | 0 | 0 |
| 3 個月前 | 4 | 5 | 2 | 0 | 0 |

結論: 12 家中 10 家 Buy 或以上, 2 家 Hold, 0 家 Sell。近 3 個月唯一變動是 Buy 由 5 增為 6 (Hold 不變), 未見降評計數。

目標價 (快取 info, 單位 TWD/股): 平均 313.1, 最高 400.0, 最低 242.0。現價 (快取 currentPrice) 210.5, 前收 195.5, 52 週區間 139.5 – 328.0。快取 info 的 recommendationKey 為 `none`, 與 rec_summary 多數 Buy 不一致, 以分布表為準。

近期公開報導 (WebSearch):
- 2026-11-02 本土投顧維持 Buy, 目標價由 370 調為 350 TWD; 其預估 2026/2027 EPS 為 11.55 / 17.93 TWD; 提及供應鏈風險與消費性產品需求偏弱。
- 2026-08 元大投顧 Buy, 目標價 370 TWD; 合庫投顧「區間操作」, 區間 158 – 236 TWD。
- 聚合頁 (日期不明) 列 Nomura 買進目標價 338 TWD (2026-08-03)、Morgan Stanley 持有目標價 176 TWD (2026-04-29)。
- 聚合頁共 9 買進 / 2 持有 / 0 賣出, 平均目標 281 TWD, 範圍 176 – 370 TWD。與快取的 313 平均目標價有明顯差距, 來源多為不同截止日, 數字需保留區間解讀。
- FactSet 中位數 EPS 8.5 TWD、目標 225 TWD (日期不明, 參考價值低)。

目標價動向: 最新公開目標調整是 370 → 350 (下修), 與 Morgan Stanley 較低目標並存; 整體評等仍偏多, 但目標價中樞有往下移動的跡象。

## Retail social

- Reddit (r/wallstreetbets、r/stocks): 以 WebSearch 查詢, 未找到與 2301 相關的討論串。無法判斷零售傾向。
- StockTwits / X: 未取得可用內容。X 上的 WebSearch 未回傳個人貼文, 僅有行情與評等聚合頁。
- 台灣論壇 (PTT、Mobile01、Dcard): 沙箱封鎖, DATA_UNAVAILABLE。
- 聲量 (buzz volume): 無可量化數據。以公開新聞量估計, 近期僅有投顧報告與行情頁, 屬低到中等聲量, 但這是間接推論, 非社群計數。
- 技術面聚合訊號 (非零售, 僅作旁證): Investing.com 頁面顯示日線買賣訊號為 Strong Sell, RSI(14) 約 37, 股價自 9 月高點 328 回落至 11 月中約 207。
- Themes (公開報導中反覆出現的論點): AI 資料中心與伺服器電源需求 (多家買進論點的核心); 消費性產品需求偏弱 (11/02 報導的風險點); 供應鏈風險; 估值由高點回落後的修正。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。快取 insider 為空陣列 `[]`, 無法區分「無交易」與「資料缺漏」, 不推論為零交易。CEO/CFO 買賣資訊無法取得, Notable: 無。

## Ownership shifts

快取 major_holders 單一快照 (無時間序列, 無法判斷趨勢):
- 內部人持股比例 14.16%
- 機構持股比例 38.55% (占流通股 44.90%)
- 機構家數 277
- inst_holders (前十大機構明細) 為空, 無法評估集中度變化。

## Net sentiment score

Composite: **中性偏多 (neutral-to-bullish), 信心: 低**。
- 分析師面: 偏多 (10/12 Buy 以上, 0 Sell), 信心中等 (計數穩定但目標價分散, 且來源日期不一)。
- 價格與技術面: 偏弱 (自高點回落約 37%, 日線 Strong Sell 訊號), 與分析師面背離。
- 零售面: 無有效資料, 不計入加權。
- 內部人與籌碼面: 資料不足, 不計入加權。

Divergence flag: **無法判定** — 分析師傾向偏多, 但零售傾向 DATA_UNAVAILABLE, 無法確認是否背離。若以分析師評等與價格走勢比較, 兩者方向相反 (評等偏多、股價弱勢), 這本身是值得留意的訊號, 但不應解讀為零售背離。

注意事項:
- 不構成交易建議。
- 快取目標價 (平均 313) 與聚合頁 (平均 281) 差距大, 數字來源與截止日不一致, 下游引用時應標註來源。
- 所有數字以 TWD 計價。市值為快取 marketCap 477,786,996,736 TWD ≈ 4,778 億 TWD (以 2,269,772,000 股 × 210.5 TWD 手算驗證, 結果一致)。

SENTIMENT REPORT COMPLETE
