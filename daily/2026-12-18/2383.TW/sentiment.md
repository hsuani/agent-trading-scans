# Sentiment — 2383.TW (臺光電 Elite Material) as of 2026-12-18

資料可信度提醒: Reddit、StockTwits 無法取得,yfinance 的 cookie/crumb 也失敗,部分數據可能是快取值。以下結論偏向分析師端,散戶端只能依新聞與財經媒體推估,信心較低。

## Analyst consensus
目前 19 家 (6 Strong Buy / 13 Buy / 0 Hold / 0 Sell),全部為正向評等。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 目前 (0m) | 6 | 13 | 0 | 0 | 0 |
| -1m | 6 | 13 | 0 | 0 | 0 |
| -2m | 6 | 12 | 0 | 0 | 0 |
| -3m | 6 | 11 | 0 | 0 | 0 |

- 近三個月的變化是 Buy 由 11 增至 13,Strong Buy 持平,沒有降評紀錄。
- 工具只提供評等計數,沒有個別券商的升降評與目標價變動,無法判斷目標價方向。
- 網路搜尋中有一筆 "14 analysts / Strong Buy" 的快照 (StockAnalysis,標示為 2026-06),與工具的 19 家不同,可能來自不同日期或不同樣本。
- 一則搜尋結果的平均目標價標示為 "$5,189",單位與幣別明顯錯誤,不採用。目前沒有可靠的目標價數據。
- 同一批搜尋結果顯示 Morningstar 的 normalized P/E 約 48 倍,估值偏高。

## Retail social
- Reddit (r/wallstreetbets、r/stocks): 無法取得,WebFetch 回傳 "unable to fetch",為 soft-fail。
- StockTwits: DNS 解析失敗 (api.stocktwits.com 不在允許網域內),無法取得。需在 session 網路設定允許該網域後才能補抓。
- PTT / Dcard: 單次搜尋未找到實際討論串,未能評估。
- 聲量: 無法量化,只能定性判斷為中低。搜尋結果以財經媒體與數據網站為主,缺少散戶論壇內容。
- Tilt (依新聞語氣推估,非直接散戶情緒): 偏正面,但對現金流與估值有保留。

主要主題 (來自財經媒體,不是散戶原話):
- AI 伺服器需求帶動營收高速成長。TechNews 報導 2026 年 11 月營收約 265.12 億元 (TWD),月增 8.3%、年增 226.1%,前 11 月累計年增約 124.7%。
- 現金流落差: my-finance 個股分析指出,2026 前三季簡化自由現金流約 -45.86 億元 (TWD),與高獲利形成對比。第三季基本 EPS 40.47 元 (TWD),毛利率 37.7%。
- 擴產與資本支出: 今年資本支出預計約 130 億元 (TWD),黃石廠與馬來西亞廠進度超前。
- 估值: Goodinfo 與 histock 顯示本益比在 2026 年多數月份落在約 38 至 117 倍,12 月約 38.5 倍,數字波動大。

## Insider activity
Net 6mo: 無法判定。insider 工具回傳空陣列,但 yfinance 認證失敗,無法確認這是真的沒有交易紀錄還是抓取失敗。未找到 CEO/CFO 或其他董監事的買賣紀錄。內部人持股比例約 19.0% (見 Ownership)。

## Ownership shifts
- 內部人持股: 約 19.0%
- 機構持股: 約 46.6% (佔流通股約 57.5%)
- 機構家數: 388
- 工具只提供單一時點快照,無法判斷近幾季的集中度趨勢。

## Net sentiment score
Composite: **偏多 (bullish)**,信心 **低-中**。
- 分析師面: 強烈偏多 (19 家全部正評,Buy 數近三個月增加)。信心高。
- 散戶面: 無法直接量測,以新聞語氣推估偏正面,但有現金流與估值疑慮。信心低。
- 內部人面: 無資料,不計入評分。

Divergence flag: **無法判定**。分析師端偏多,但散戶端沒有可靠資料可比對,因此無法確認是否背離。若之後能取得 PTT 或 StockTwits 資料,應重新評估這一項。

## 資料缺口與後續
1. StockTwits 與 Reddit 需在 session 網路設定允許後再補抓。
2. yfinance 的 query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com 被 proxy 拒絕,insider 與 rec 數據可能為快取,建議確認日期。
3. 目前沒有可用的即時股價,價格快照來源彼此矛盾 (TWD 580 至 4,885 不等),本報告未依賴股價。
4. 營收與 EPS 數字取自媒體報導,未與公司公告逐一核對。

## Sources (搜尋結果)
- [TechNews 2026-12-04 11 月財報](https://finance.technews.tw/2026/12/04/emc-2383-202611-financial-report/)
- [my-finance 台光電個股分析](https://my-finance.com.tw/tw/News_Detail/2401)
- [histock 本益比](https://histock.tw/stock/2383/本益比)
- [Goodinfo 個股資料](https://goodinfo.tw/StockInfo/StockDetail.asp?STOCK_ID=2383)
- [StockAnalysis 分析師預測](https://stockanalysis.com/quote/tpe/2383/forecast/)

SENTIMENT REPORT COMPLETE
