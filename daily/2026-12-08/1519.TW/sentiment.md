# Sentiment — 1519.TW (華城 Fortune Electric) as of 2026-12-08

資料來源有明顯缺口, 見各節標示。

## Analyst consensus

8 buy / 0 hold / 0 sell (3 strongBuy + 5 buy)。來源: yf rec_summary, 本期與前 1、前 2 個月的計數完全相同, 代表近三個月無評等變動。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m (本期) | 3 | 5 | 0 | 0 | 0 |
| -1m | 3 | 5 | 0 | 0 | 0 |
| -2m | 3 | 5 | 0 | 0 | 0 |

- 近期升降評: yf recommendations 只回傳月度計數, 沒有個別券商的升降評紀錄, 無法確認具體 upgrade / downgrade 事件。
- 目標價: 工具未提供。網路搜尋摘要提到平均目標價約 963.6 TWD 與約 857 TWD 兩種說法, 且其中一份摘要寫 6 buy, 與工具的 8 家數不一致。另一則摘要提到 Citi 於 2026-04-20 升級為 Buy、目標 1,150 TWD, 未經獨立驗證。以上數字互相矛盾, 本報告不採用。
- 結論: 分析師評等全數偏多, 但沒有近期升降評動作, 也無可靠目標價趨勢。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com", 此來源失效, 未能判斷散戶傾向。
- StockTwits: 無法取得。api.stocktwits.com 解析失敗 (ENOTFOUND), 需在工作階段網路設定中允許該網域後才能再試。
- X / 新聞: 網路搜尋只回傳財經聚合頁 (investing.com、goodinfo、Yahoo 股市、nstock), 沒有可引用的個人觀點貼文。
- 聲量: 無法估計, 不提供數量判斷。
- 主題: 無法萃取。
- 網路搜尋的股價數據彼此矛盾: 一則報價為 421.5 (2026-11-20 跌 9.93%), 另一則為 532 (11/26 漲 9.92%), 而同一摘要引用的 52 週區間為 526.00 至 1,115.00。421.5 低於 52 週低點, 這些價位不可信, 本報告不以其作為判斷依據。
- 散戶傾向: 無資料, 無法判定 bullish / bearish / mixed。

## Insider activity

Net 6mo: 無資料。yf insider 回傳空陣列, 這代表工具沒有取到資料, 並非確認期間無內部人交易。台股董監持股申報 (公開資訊觀測站) 未納入此工具, 需另行查證。
- Notable: 無法列出。

Ownership (yf major_holders, 單一時點快照, 無趨勢):
- 內部人持股 (insidersPercentHeld): 46.4%
- 機構持股 (institutionsPercentHeld): 13.2%
- 機構持股占流通股 (institutionsFloatPercentHeld): 24.5%
- 機構家數 (institutionsCount): 169
- 內部人持股比例高, 流通股 (float) 相對有限, 這使股價對少數大股東的動向更敏感。機構持股的月度變化趨勢無法判斷。

## Net sentiment score

Composite: **bullish (低信心)**。
- 分析師面: 8 buy / 0 sell, 偏多, 信心中等 (家數少, 且無近期升降評動作, 目標價資料不可靠)。
- 散戶面: 無資料。
- 內部人面: 無資料。
- 信心偏低的原因: 兩個社群來源與內部人交易資料全數缺失, 只剩分析師一個維度。

Divergence flag: **無法判定 (no)**。缺少散戶傾向, 無法比較散戶與分析師方向是否相反。

### 資料缺口與後續建議
1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. Reddit 來源失效, 需替代方式 (例如其他可存取的論壇或新聞來源)。
3. 內部人交易需改查公開資訊觀測站的董監持股申報。
4. 目標價與股價需以台股來源 (如鉅亨網、MoneyDJ、公開資訊觀測站) 交叉驗證, 網路搜尋的數字不可直接採用。

SENTIMENT REPORT COMPLETE
