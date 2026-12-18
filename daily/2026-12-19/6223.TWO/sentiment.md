# Sentiment — 6223.TWO (旺矽 MPI Corp) as of 2026-12-19

資料時點註記：分析日為 2026-12-19，本報告所用資料多為 yf 快取與搜尋摘要，部分來源日期早於分析日（如 2025-12、2026-02、2026-05），無法確認 2026-12 當月的最新分析師動向與散戶討論。

## Analyst consensus

yfinance 彙整（current period 0m）：4 strongBuy / 9 buy / 1 hold / 0 sell / 0 strongSell（合計 14 家）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（目前） | 4 | 9 | 1 | 0 | 0 |
| -1m | 4 | 9 | 1 | 0 | 0 |
| -2m | 4 | 9 | 1 | 0 | 0 |
| -3m | 4 | 9 | 0 | 0 | 0 |

- 近三個月內評等結構變動：-3m 至 -2m 之間新增 1 家 hold，合計家數由 13 增為 14。個別券商名稱與升降評等事件：DATA_UNAVAILABLE（yf recommendations 僅回傳期間彙總，未列出逐筆 upgrade/downgrade）。
- 目標價變動：DATA_UNAVAILABLE（yf 未提供逐筆 target price 歷史）。
- 第三方摘要（Investing.com，WebSearch 取得）：12 buy、0 hold、0 sell，12 個月平均目標價約 NT$8,180；另一頁顯示 11 位分析師平均目標價約 NT$8,135。
- 來源衝突：yf 為 14 家且含 1 hold，Investing.com 為 12 家且無 hold，兩者家數與評等分布不一致，建議以 yf 為主、Investing.com 為輔，並標示為未對齊。
- 結論性觀察：分析師整體偏多，hold 極少，賣方評等為零。

## Retail social

- Reddit（r/stocks、r/wallstreetbets）：DATA_UNAVAILABLE。WebFetch 回報無法連線 www.reddit.com（被 proxy/網路設定阻擋），無法取得討論串、分數與情緒比例。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（不在本 session 允許網域內），未嘗試重試。
- 網路論壇（WebSearch，CMoney 股市爆料同學會等）：可見討論意見分歧，偏謹慎。
  - 看空/謹慎側：擔心近期賣壓與「誰在賣」的疑慮、目標價有下修可能、提醒避免融資操作、股價大跌後焦慮。
  - 看多側：認為 AI 需求可帶動價格與獲利動能、主動式 ETF 加碼帶動走勢、下跌時可逢低布局。
  - 代表樣本：「有人擔心法人目標價偏向下調，並提醒不要使用融資。」（摘要改寫，非原文引用）
- 論壇 PTT / Dcard：搜尋未找到相關討論串，DATA_UNAVAILABLE。
- 討論量（buzz volume）：DATA_UNAVAILABLE，無法與歷史基準比較，僅能定性判斷為「有討論但樣本少」。

### 主要主題（Themes）
1. AI 需求與獲利成長（正向）
2. 近期股價與賣壓、法人動向（負向/疑慮）
3. 融資風險與波動大（負向）
4. 目標價是否下修（不確定）
5. 逢低布局 vs 等待止跌（分歧）

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列，無法區分「期間無內部人交易」與「資料缺漏」。
- Notable（CEO/CFO/其他）：DATA_UNAVAILABLE。
- 內部人持股比例（yf major_holders）：12.52%（insidersPercentHeld）。此為持股比例快照，不代表近期交易方向。

## Ownership shifts

- 機構持股（yf major_holders 快照）：51.76%（institutionsPercentHeld），流通股中機構持股 59.16%（institutionsFloatPercentHeld），機構家數 215。
- 機構持股趨勢（多期比較）：DATA_UNAVAILABLE（yf 僅單一快照）。
- 外資與投信動向（Yahoo 機構資料，WebSearch 摘要）：2025-12 中旬外資淨賣超、投信淨買超。此為 2025 年資料，不代表 2026-12 現況，僅供背景參考。
- 基本面背景（WebSearch 摘要，非本報告核心）：2025-12 營收年增約 32.6%、2025 全年營收年增約 31.5%、2026-02 營收年增約 45%；2026-03 有公司因多次觸發交易所注意股票條件而公告。
- 股利：2026 股東會議案現金股利每股 NT$22（WebSearch 摘要）。

## Net sentiment score

- 分析師面：偏多（bullish）。14 家中 13 家為 buy 以上，0 家 sell，信心中等（yf 與第三方家數不一致）。
- 散戶面：中性偏謹慎（neutral-to-bearish）。樣本僅來自單一論壇摘要，缺 Reddit、StockTwits、PTT、Dcard，信心低。
- 綜合：分析師偏多、散戶謹慎，但散戶樣本過少，綜合評分為 neutral 偏多（confidence: 中低）。

Divergence flag: yes（部分分歧）— 分析師偏多與可見散戶討論的謹慎語氣方向相反。因散戶資料不足（Reddit/StockTwits 不可得），此分歧訊號可靠度低，不宜單獨作為判斷依據。

資料缺漏清單：
- Reddit、StockTwits：連線被阻擋（DATA_UNAVAILABLE）
- Insider 6 個月買賣淨額：DATA_UNAVAILABLE（yf 空回傳）
- 逐筆分析師升降評等與目標價歷史：DATA_UNAVAILABLE
- 機構持股多期趨勢：DATA_UNAVAILABLE
- 股價來源衝突：玩股網快照 NT$4,420（標註 2026-12-10），Investing.com 頁面顯示 NT$5,280–6,245（日期不明）。本報告不採用任一價格作為現價，僅引述分析師目標價。

## Sources (WebSearch / WebFetch)

- https://tw.stock.yahoo.com/quote/6223
- https://hk.investing.com/equities/mpi-corp-consensus-estimates
- https://www.wantgoo.com/stock/6223/attention
- https://www.cmoney.tw/forum/stock/6223?tab=news
- https://stock.wearn.com/a6223.html

SENTIMENT REPORT COMPLETE
