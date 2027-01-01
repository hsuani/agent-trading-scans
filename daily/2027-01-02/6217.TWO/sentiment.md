# Sentiment — 6217.TWO (中探針) as of 2027-01-02

資料可得性總覽：本次僅 yf rec_summary / recommendations / insider 回傳空值，Yahoo 連線被代理拒絕（403），分析師與內部人資料皆無法取得。Reddit / StockTwits 依任務限制未抓取（僅允許 pipeline/tools/yf 與 WebSearch）。以下以 DATA_UNAVAILABLE 標示，不以舊資料替代。

## Analyst consensus
DATA_UNAVAILABLE：rec_summary 與 recommendations 皆回傳空陣列，無法得出 buy / hold / sell 分布，亦無升降評等或目標價變動紀錄。

## Retail social
- Reddit: DATA_UNAVAILABLE（本次未抓取，依限制不使用 WebFetch）
- StockTwits: DATA_UNAVAILABLE（同上）
- X / 新聞搜尋: 以 WebSearch 查詢 2027 年 1 月相關討論，未找到任何 2027 年 1 月的討論內容。搜尋結果中最新資料約為 2026 年 10 月（櫃買中心注意股處置報導，當日收盤價 194 元）。論壇（CMoney、PoorStock 等）可見的留言稀少，多為數年前的零星發言。
- 聲量（相對基準）: 無法量化。近期可查報導有限，屬低能見度標的，但 2026 年 10 月曾因當沖比例與週轉率偏高被列為注意股，顯示該時點市場關注度高。
- Themes: 以下為可查到的報導主題，非社群原文統計：
  - 半導體測試探針營收占比提升（報導指 2026 年約由 20% 走向 30%）
  - 外資與自營商買超（2026 年 1 月報導）
  - 營收持續成長（2025 年 12 月營收年增約 18%，全年約 19%）
  - 注意股處置與高週轉率（2026 年 10 月）

## Insider activity
DATA_UNAVAILABLE：yf insider 回傳空值，無法計算 6 個月內淨買賣金額，亦無法判定 CEO / CFO 或其他人員之交易。

## Ownership shifts
- 內部人持股比例（insidersPercentHeld）: 13.39%
- 機構持股比例（institutionsPercentHeld）: 3.74%；流通股內機構持股（institutionsFloatPercentHeld）: 4.31%
- 機構家數（institutionsCount）: 8
- 趨勢: DATA_UNAVAILABLE（僅單一時點快照，無歷史比較，無法判斷集中度變化方向）

## Net sentiment score
Composite: 無法評級（insufficient data），信心度低。
- 分析師面：無資料
- 散戶面：無 2027 年資料，僅有 2026 年 10 月前後的零散報導，傾向無法判定
- 內部人面：無資料
- 附註：網路搜尋結果中 Yahoo 頁面的股價數字彼此不一致（2026 年 2 月約 62.2 元，另一頁顯示 2026 年 8 月約 154 元），未能核實，本報告不採用任何價格數字作為情緒判斷依據。

Divergence flag: 無法判定（缺少分析師與散戶其中一方或雙方的可靠資料）。

## 資料缺口與待補項目
1. 分析師評等與目標價：需 Yahoo 連線恢復後重新執行 yf rec_summary / recommendations。
2. 內部人交易：需 yf insider 可用後計算 6 個月淨額。
3. Reddit / StockTwits：依任務限制未抓取，需另行授權後補充。
4. 2027-01-02 前後的新聞與論壇貼文：搜尋未找到，需以 TWSE / TPEx 公告與論壇直接確認。

SENTIMENT REPORT COMPLETE
