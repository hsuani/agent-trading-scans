# Sentiment — 2382.TW (廣達) as of 2026-12-31

資料時效聲明: 可查到的最新帶日期資料點為 2026/12/27 (Investing.com 報價頁)。2026/12/28 至 12/31 未找到新資料。Reddit、StockTwits 無法取得 (見下方), 散戶面資料缺失。

## Analyst consensus

rec_summary (yf, 無明確資料日期, 視為當前快照):

| 評等 | 0m (當前) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 6 | 6 | 5 | 5 |
| Buy | 11 | 11 | 12 | 12 |
| Hold | 2 | 2 | 1 | 1 |
| Sell | 0 | 0 | 0 | 0 |
| Strong Sell | 1 | 1 | 1 | 1 |
| 合計 | 20 | 20 | 19 | 19 |

當前分布: 17 buy (含 strong buy) / 2 hold / 1 sell (含 strong sell), 約 85% 評等為買進。-3m 至 0m 之間, Hold 由 1 增至 2, Buy 類由 17 維持不變, 屬小幅降溫但未見整體轉向。

近期個別評等 (WebSearch 聚合站, 非 yf 資料):

| 券商 | 評等 | 目標價 (TWD) | 日期 |
|---|---|---|---|
| Goldman Sachs | Hold | 280 (該站另列 300) | 2026/11/18 |
| CLSA | Buy | 375 | 2026/11/13 |
| 美系外資 (另一聚合站) | 中立 | 300 | 2026/10 |
| Goldman Sachs (舊) | Hold | 299 | 2026/06/17, 已被 11/18 更新取代 |

- recommendations 歷史明細為空, 無法驗證單一券商的升降級紀錄。2026/12 月內未找到任何新的升降級。
- 目標價共識: 各聚合站平均值差距大, 約 NT$340 至 NT$428 不等。Investing.com 一頁顯示平均約 NT$391.85 (隱含上漲約 46%)。其他頁面數字不一, 且股價基準不同, 不宜直接採用。
- 財報預期: 下次財報列為 2027/03/18 (Investing.com)。

## Retail social

- Reddit (r/stocks, r/wallstreetbets): 無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com", 此來源視為缺失。
- StockTwits: 無法取得。DNS 解析失敗 (api.stocktwits.com 未在允許網域內), 需在 session 網路設定中允許後才能重試。
- X / 新聞討論: 本輪 WebSearch 未找到 2026/12 的散戶貼文或社群情緒文章。搜尋結果以聚合站與券商報告為主, 不構成散戶情緒樣本。
- 討論量: 無法量化, 視為 DATA_UNAVAILABLE。
- 主題 (由新聞與營收報導歸納, 非散戶貼文): 
  - 正面: AI 伺服器出貨與訂單能見度。2026/11 合併營收約 3,702 億元, 月增 4.8%, 年增 91.9%。11 月累計營收約 3.68 兆元 (即約 36,800 億元), 年增 99.1%。
  - 負面: 9 月營收月減 23% (AI 伺服器機種切換所致)。毛利率可能受稀釋, 筆電需求偏弱。
  - 估值面: Simply Wall St 顯示本益比約 14.6 倍, 低於台灣科技產業平均約 22.8 倍 (第三方估值頁, 日期不明)。

## Insider activity

Net 6mo: DATA_UNAVAILABLE

- yf insider 回傳空陣列。同時 yahoo 的 cookie 與 crumb 取得失敗, 並有多個 yahoo 主機被 proxy 拒絕 (HTTP 403)。空陣列可能代表沒有交易, 也可能是資料源失敗, 無法區分。
- 因此不能宣稱 "無內部人交易"。Taiwan 公開資訊觀測站 (MOPS) 的董監持股申報未在本輪查詢範圍內, 建議補查。
- 持股結構 (yf major_holders): 內部人持股約 29.7%, 機構持股約 34.3% (佔流通股約 48.9%), 機構數約 308 家。

## Ownership shifts

- 機構持股比例為單一時點快照, 無歷史序列, 無法判斷集中度趨勢。DATA_UNAVAILABLE (趨勢部分)。
- 內部人持股比例偏高 (約 30%), 但本輪無法確認其近期增減。

## Price context (供參考, 非情緒指標)

- Investing.com 2026/12/27 收盤: 296.00 TWD, 52 週區間 247.50 至 438.00 TWD。
- Simply Wall St (日期不明): 293.50 TWD, 1 年變動約 -5.3%。
- 其他聚合站報價 284.5、291.5、325.5 TWD, 日期不明, 彼此不一致。

## Technical sentiment (聚合站)

- Investing.com 日線技術訊號: Strong Sell (偏空)。
- TradingView 一個月評等: Buy (偏多)。
- 技術面意見分歧。

## Net sentiment score

**Composite: 偏多 (bullish), 信心: 低至中 (資料缺口大)**

依據:
- 分析師面偏多: 約 85% 評等為買進, 近三個月僅小幅降溫 (Hold 增 1)。權重高, 但目標價分歧大, 且個別券商最新評等與 yf 快照並非同一日期。
- 基本面與新聞面偏多: 11 月營收年增 91.9%, 且公司對 AI 伺服器訂單能見度有正面表述。但 9 月營收月減 23%, 毛利率與筆電需求為負面因素。
- 技術面分歧: 日線偏空, 月線偏多。
- 散戶面: 缺失 (Reddit、StockTwits 不可用)。
- 內部人面: 缺失 (yf 空陣列, 無法區分無交易與資料失敗)。

信心受限於兩項主要來源缺失 (散戶與內部人), 因此評為低至中。

**Divergence flag: 無法判定 (no)**
- 散戶 tilt 無資料, 無法比較與分析師 tilt 是否相反。若要判定背離, 需先補齊 Reddit 或 StockTwits 資料。

## 資料缺口與後續建議

1. Reddit (r/stocks, r/wallstreetbets): 需 session 允許 www.reddit.com 或改用其他來源。
2. StockTwits: 需允許 api.stocktwits.com 網域。
3. 內部人交易: 建議查詢台灣 MOPS 董監事持股申報, 並確認 yf insider 空陣列是否為資料源失敗。
4. yahoo 相關主機 (fc.yahoo.com, query2.finance.yahoo.com, guce.yahoo.com) 被 proxy 拒絕, 導致 yf 的 cookie 與 crumb 取得失敗。rec_summary 與 major_holders 可能是快取或未經完整驗證的資料, 需留意。

SENTIMENT REPORT COMPLETE
