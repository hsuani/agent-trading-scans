# Sentiment — 2383.TW (台光電) as of 2026-12-17

資料限制：Reddit 與 StockTwits 無法存取（yfinance 與 Reddit/StockTwits 端點經 proxy 回 403 或連線失敗），本報告的散戶情緒以 WebSearch 取得的台灣論壇與新聞摘要替代。Yahoo Finance 的 cookie/crumb 取得失敗，insider 與 inst_holders 回傳空陣列，屬資料缺口。所有最新可取得資料止於 2026-11-25 左右，未找到 12 月的分析師或散戶內容。

## Analyst consensus

- rec_summary（yf，當期）：19 家（strongBuy 6 / buy 13 / hold 0 / sell 0 / strongSell 0）。**BUY 比例 100%（19/19）**，無 hold 或 sell。
- 近 3 個月趨勢：家數由 17（-3m）→ 17（-2m）→ 18（-1m）→ 19（當期），評等結構未變，僅增加覆蓋家數。
- 目標價（WebSearch 取得，來源不一致）：
  - KGI（2026-07-29）：目標價 NT$7,625，由 NT$6,860 上修，評等 add/maintain，依 2027E EPS 約 40 倍估值。
  - Investing.com 平均目標價：約 NT$7,570（16 家 buy，近三個月）；另一頁顯示約 NT$6,845（14 家 buy）。兩頁口徑不同，**平均目標價區間 NT$6,845–7,570，DATA_UNAVAILABLE 於單一權威數字**。
  - 較早期：3 月 Goldman Sachs 目標價 NT$3,200、Macquarie NT$2,840；4 月六家外資上修，最高 NT$6,000。
- 近期動作：Investing.com 列出 Macquarie、Nomura、JPMorgan、CLSA 於 2026-07 至 09 維持 buy。
- 盈餘預估（cnyes 引用，2026-10-14 更新）：2026E / 2027E / 2028E EPS 分別為 NT$130.62 / 280.89 / 482.78。這些數字在 10 月後被上修，但未附新目標價。
- 價格對照（來源不一致，需謹慎）：2026-07-29 收 NT$4,100；2026-09-14 快照 NT$5,345；2026-11-25 Investing.com 顯示 NT$3,355，52 週區間 NT$1,405–6,470。以 NT$3,355 與 2026E EPS NT$130.62 估算約 25.7 倍 forward P/E；與 KGI 目標價相比尚有明顯上行空間，但 11 月價格與 9 月快照之間的落差需要以即時報價核對。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 端點 proxy 封鎖）。
- StockTwits：DATA_UNAVAILABLE（端點未取得資料）。
- PTT / Dcard：WebSearch 未能讀取內文。僅找到 nStock 的 PTT 股票版索引條目，標題為「[情報] 2383 台光電 8月營收」（2026-09-04），內文未取得。
- CMoney 股市討論區：搜尋結果頁顯示目前沒有任何討論（擷取時間不明），不足以判斷 12 月的散戶聲量。
- 聲量：DATA_UNAVAILABLE。無法取得 12 月提及次數，也無法與基準比較。
- 散戶論述方向（由新聞與股市平台間接推斷，非直接讀取論壇）：近期話題集中於營收創高（2026-05 自結營收約 NT$156.2億）、2026-06 被證交所列為注意股（最近 90 個營業日收盤漲幅 200.61%）、以及高估值爭議（Statementdog 只通過 17% 排除地雷股檢查項目，並指出財務體質風險偏高）。

## Retail tilt

整體傾向：**偏多但有分歧**。依據為 (a) 營收與 EPS 上修的正面新聞持續，(b) 股價仍高於年初低點，但 (c) 基本面評分與估值爭議偏空。由於缺少直接論壇內文，此判讀信心中等偏低。

主要重複主題（間接來源）：
1. AI 伺服器與高速運算帶動 CCL（銅箔基板）需求，營收創高。
2. 估值過高與 P/E 爭議（玩股網快照 forward P/E 約 95，與分析師目標價差距大）。
3. 注意股與短期波動風險（2026-06 處置事件）。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列，無法確認是否為真的沒有內部人交易，或 Yahoo 端資料缺漏。未發現可引用的 CEO / CFO 或其他高階主管買賣紀錄。

## Ownership shifts

- insidersPercentHeld：19.02%
- institutionsPercentHeld：46.54%（institutionsFloatPercentHeld：57.47%）
- institutionsCount：388
- 趨勢：DATA_UNAVAILABLE。inst_holders 回傳空陣列，只有單一時點快照，無法判斷機構持股是增加或減少。

## Net sentiment score

Composite：**偏多（bullish），信心中等**。
- 分析師面：強烈偏多（19/19 BUY，目標價遠高於 11 月價格，覆蓋家數持續增加）。
- 散戶面：偏多但證據薄弱（僅間接資料，缺乏 12 月論壇內容與聲量）。
- 內部人面：DATA_UNAVAILABLE，不計入權重。
- 機構面：持股 46.5%、家數 388，但無趨勢資料，不計入方向判斷。

Divergence flag：**否（無明顯背離）**。分析師與間接可得的散戶論述方向一致偏多。但若以估值衡量，市場價格與分析師目標之間的大幅折價，以及 Statementdog 的財務風險提示，可能指向一種「分析師樂觀、市場保留」的分歧，需由其他模組（技術面、估值面）進一步確認。

## 資料來源與欄位一覽

| dimension | reading | source |
|---|---|---|
| 分析師評等分布 | 19 家：6 strongBuy / 13 buy / 0 hold / 0 sell，BUY 100% | yf rec_summary（yfinance，2026-12-17 快照） |
| 評等趨勢 | 覆蓋家數 17 → 19（3 個月），結構未變 | yf recommendations |
| 平均目標價 | 約 NT$6,845–7,570（來源口徑不同） | WebSearch：Investing.com consensus 頁 |
| 個別券商目標價 | KGI NT$7,625（2026-07-29）；Goldman NT$3,200、Macquarie NT$2,840（3 月）；外資最高 NT$6,000（4 月） | WebSearch：KGI 報告；ctee；udn；ltn；statementdog |
| 盈餘預估 | 2026E EPS NT$130.62；2027E NT$280.89；2028E NT$482.78（2026-10-14 更新） | WebSearch：uanalyze；cnyes |
| 股價參考 | NT$3,355（2026-11-25，Investing.com）；NT$5,345（2026-09-14）；NT$4,100（2026-07-29） | WebSearch：Investing.com；nStock；KGI |
| Reddit 聲量與傾向 | DATA_UNAVAILABLE（403 封鎖） | Reddit public JSON（blocked） |
| StockTwits | DATA_UNAVAILABLE | api.stocktwits.com（未取得） |
| PTT / Dcard | 僅找到 2026-09-04 PTT 索引條目，內文未取得 | WebSearch：nStock |
| CMoney 討論區 | 頁面顯示無討論，擷取時間不明 | WebSearch：CMoney |
| 散戶聲量（mention 數） | DATA_UNAVAILABLE | 無來源 |
| 注意股事件 | 2026-06 被列注意股，90 營業日漲幅 200.61% | WebSearch：時報 |
| 基本面評分 | Statementdog 排除地雷股檢查僅通過 17% | WebSearch：statementdog |
| 內部人交易（6mo） | DATA_UNAVAILABLE（空陣列） | yf insider |
| 大股東持股 | insiders 19.02%，institutions 46.54%（float 57.47%） | yf major_holders |
| 機構家數 | 388 | yf major_holders |
| 機構持股趨勢 | DATA_UNAVAILABLE（inst_holders 空陣列） | yf inst_holders |
| 綜合情緒 | 偏多，信心中等；背離：否 | 本報告綜合判讀 |

SENTIMENT REPORT COMPLETE
