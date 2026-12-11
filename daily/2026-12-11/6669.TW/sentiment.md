# Sentiment — 6669.TW (緯穎 Wiwynn) as of 2026-12-11

Reddit 與 StockTwits 皆無法取得，散戶面為空白，本報告只能提供分析師與基本面面向的判讀。

## Analyst consensus
目前 20 位分析師: 6 strongBuy / 14 buy / 0 hold / 0 sell (yf rec_summary，四個期間 0m 至 -3m 皆同)。買進比例 100%。

近期變化 (yf 只給月度彙總，無法逐筆列出升降評):
- strongBuy 在 -3m 為 5 家，-2m 起為 6 家，即一家由 buy 升為 strongBuy，之後無變動。
- 目標價: 網路新聞提到一家美系外資將目標價由 7,147 元上調至 10,000 元並維持買進，理由為 AI 伺服器需求與美國 CSP 客戶擴張 (時報)。上調日期未能確認。
- Investing.com 顯示平均 12 個月目標價約 7,526 元 (16 位分析師)。另一頁面則顯示 2,679.92 元 (19 位)，兩者差異大，應為除權前後價格未統一所致，不宜直接比較。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法取得 (WebFetch 被拒，domain 不在允許清單內)。
- StockTwits: 無法取得 (api.stocktwits.com DNS 解析失敗，需於 session 網路設定中允許)。
- X / 新聞媒體 (WebSearch): 無社群貼文可引用，只能看到新聞標題。例如「緯穎明年獲利 挑戰新高」(UDN)，以及 TechNews 的 11 月財報報導。這些是媒體觀點，不代表散戶情緒。
- 聲量 (buzz volume): 無資料，無法判斷相對於平常的水準。
- 散戶傾向: 無法判斷。
- 主要主題 (取自新聞，非散戶原文):
  1. AI 伺服器需求與美國 CSP 客戶擴張，支撐獲利預期。
  2. 9 月除權後的股價走勢: 短線最大跌幅接近三成，一度跌破 2,000 元 (時報)。這可能是市場最在意的敘事。
  3. 客戶集中度風險: 前三大客戶營收占比超過九成，受雲端業者資本支出循環影響大 (statementdog)。

## Insider activity
yf insider 回傳空陣列，無法判斷 6 個月內的內部人買賣。空值可能代表沒有申報，也可能是資料來源缺漏，因此不能視為「無內部人交易」。

## Ownership shifts
- 內部人持股 42.1%，法人持股 29.2% (占流通股約 50.5%)，法人家數 355 家。
- 此為單一時點快照，無法判斷 1 至 2 季的變化趨勢。

## 基本面補充 (供判讀情緒用)
- 2026 年 11 月營收約 1,715.66 億元 TWD，月增 3.9%，年增 77.1%；今年前 11 月累計年增 56.7% (TechNews)。
- 前三季營收年增 50.3%；高盛預估第四季營收年增 60% 以上 (statementdog)。
- 數字換算檢核: 營收單位已為億 TWD，未混用 B。

## Net sentiment score
- 分析師面: **偏多 (強)**。20 家全數買進或強力買進，目標價方向向上。信心度: 高 (方向)。但共識可能偏向 AI 題材，且資料時效不明。
- 散戶面: **無法判定**。Reddit、StockTwits 皆失敗。
- 綜合: **偏多 (信心: 中低)**。偏多來自分析師與基本面，散戶面的缺口拉低了整體信心。

Divergence flag: **無法判定**。散戶傾向缺資料，無法比較是否與分析師相反。若後續補齊 Reddit 或 StockTwits 資料，須重新評估。

## 資料缺口與來源狀態
- Yahoo Finance (guce / query1 / query2 / fc.yahoo.com) 在本 session 被代理 403 拒絕，cookie/crumb 也失敗。yf 工具仍回傳部分資料，但 recommendations 與 rec_summary 內容相同，為月度彙總。
- Reddit: WebFetch 拒絕 www.reddit.com。
- StockTwits: DNS 失敗，需於 session 網路設定允許 api.stocktwits.com，目前不重試。
- 股價數據互相矛盾 (1,510 至 5,925 元不等，含除權前後)，本報告不引用任何單一股價。需以 TWSE 或券商行情確認現價。

## 參考來源
- [Investing.com Wiwynn 共識頁](https://hk.investing.com/equities/wiwynn-consensus-estimates)
- [UDN: 緯穎明年獲利 挑戰新高](https://udn.com/news/story/7253/9217520)
- [TechNews: Wiwynn 6669 202611 財報](https://finance.technews.tw/2026/12/08/wiwynn-6669-202611-financial-report/)
- [Statementdog: 6669 分析](https://statementdog.com/analysis/6669)
- [中時: 外資目標價上調報導](https://wantrich.chinatimes.com/news/20261021900004-420101)
- [Nasdaq: Wiwynn 目標價上調](https://www.nasdaq.com/articles/wiwynn-twse-6669-price-target-increased-1678-545275)

SENTIMENT REPORT COMPLETE
