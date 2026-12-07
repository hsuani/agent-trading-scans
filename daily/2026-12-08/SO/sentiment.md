# Sentiment — SO (The Southern Company) as of 2026-12-08

> 資料時點注意: 系統當日為 2026-12-07, 本報告依指定日期 2026-12-08 命名。分析師評等為 2026-12-07 當下 yf 快照; 內部人交易最新至 2026-12-01; 外部搜尋結果多為 2025 至 2026 年中的舊資料。

## Analyst consensus

rec_summary (覆蓋 23 位分析師, 單位: 家數):

| 分類 | 目前 (0m) | 1 個月前 | 2 個月前 | 3 個月前 |
|---|---|---|---|---|
| Strong Buy | 1 | 1 | 1 | 1 |
| Buy | 7 | 7 | 7 | 6 |
| Hold | 12 | 12 | 13 | 14 |
| Sell | 2 | 2 | 2 | 2 |
| Strong Sell | 1 | 1 | 1 | 0 |

目前為 **8 buy / 12 hold / 3 sell** (買方 = Strong Buy + Buy; 賣方 = Sell + Strong Sell)。

Recent moves: 過去三個月 Hold 由 14 減至 12, 買方由 7 增至 8, 賣方由 2 增至 3 (新增 1 個 Strong Sell)。整體分布為分歧但略偏多, 近期評等有小幅往兩端移動的跡象。yf 工具未提供逐筆升降評事件, 以下為網路搜尋所得的零散紀錄, 日期與內容未經一手來源核實:
- Evercore ISI 由 In-Line 升至 Outperform (約 2026-03-05)
- Mizuho 維持 Buy (約 2026-07-31)
- Morgan Stanley 降至 Underweight, 目標價 81 (2025 年 12 月, 舊資料)
- Jefferies、UBS、JP Morgan 維持 Neutral (時間不明, 多為舊資料)

Target price: 搜尋結果中 Investing.com 的 12 個月平均目標價約 100.88 USD (約 2026-07 快照); StockAnalysis 於 2026 年 3 月的平均目標約 98.78 USD。近期內部人成交價約 91 至 95 USD, 目標價與現價距離不大。目標價為第三方快照, 未能以 2026-12-07 當日數據確認。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 JSON 端點 WebFetch 被工具拒絕 (Claude Code 無法存取 www.reddit.com), 依規定軟性略過, 未取得討論串樣本與情緒傾向。
- StockTwits / X: api.stocktwits.com 無法解析 (DNS ENOTFOUND, 疑為 session 網路白名單未開放), 未直接取得訊息流。需在 session 網路設定中允許該網域後再重試。
- 第三方聚合 (AltIndex, 非一手資料): StockTwits 每日提及約 11 次, 較三個月前大增約 10 倍; AltIndex 之 StockTwits 情緒分數 0/100 (標示偏空); 其綜合社群情緒分數 85/100 (含論壇, 百分位 93)。兩者方法與日期不同, 僅作參考。
- Tilt: 無法以一手貼文判定。第三方指標呈現矛盾 (綜合偏多、StockTwits 單一指標偏空), 因此 retail tilt 標示為 **資料不足 / 分歧**。
- 注意: 搜尋結果未包含可引用之 Reddit 或 X 貼文樣本, 故不引用任何貼文內容。
- Themes (由聚合與新聞標題歸納, 非貼文): 資料中心 (data-center) 電力需求為主要多方敘事; 估值偏高與股息/防禦性為常見的保守論點。

## Insider activity

Window: 2026-06-07 至 2026-12-07 (近 6 個月)。

- 公開市場買入 (open-market buys): **0 筆, 0 USD**。
- 公開市場賣出 (open-market sales, 有金額者): 約 **1.18 M USD** (10 筆)。
- 另有 1 筆 Sena Peter P III 2026-06-26 的 712 股交易, 工具未回報金額, 未計入。
- 窗口外但值得核實: CEO Womack 2026-05-22 的 7,662 股交易 (工具未標示交易類型與金額); COO Connally 2026-03-18 賣出 12,500 股 (約 1.21 M USD); Greene 2026-03-30 賣出 25,000 股 (約 2.42 M USD)。以上皆不計入 6 個月淨額。
- Stock Award (授予) 與 Stock Gift (贈與) 不計入買賣淨額。

Notable (金額單位: USD):

| 日期 | 內部人 | 職稱 | 股數 | 金額 (USD K) | 性質 |
|---|---|---|---|---|---|
| 2026-09-03 | Sena Peter P III | Officer | 4,266 | 378 | 賣出 |
| 2026-08-06 | Spainhour Sterling A. Jr. | Officer | 3,333 | 313 | 賣出 |
| 2026-11-06 | Spainhour Sterling A. Jr. | Officer | 3,333 | 306 | 賣出 |
| 2026-09-03 | Kim Matthew M. | Officer | 1,400 | 124 | 賣出 |
| 2026-07/08/09/10/11/12 | Kim Matthew M. | Officer | 每月約 100 股 | 每筆約 8 至 10 | 賣出 (規律小額, 疑似 10b5-1 計畫, 屬推論) |

重點:
- CEO Christopher Womack 在 6 個月窗口內無公開市場賣出。
- 最大金額的賣出來自 Officer 層級 (Sena、Spainhour), 而非 CEO 或 CFO。CFO David Poroch 與 COO Stanley Connally 在窗口內無公開市場交易 (僅有 2026-02 的授予)。
- 內部人持股比例約 0.095% (insidersPercentHeld 0.00095), 比例本身很低, 金額訊號的解讀空間有限。
- 2026 年 2 月為年度授予 (CEO 授予約 17.96 萬股), 屬例行薪酬, 不計入情緒。

淨 6 個月: 約 **0 USD 買入 / 約 1.18 M USD 賣出**, 淨賣出。以金額與規律性來看, 偏向例行或計畫性減持, 而非因重大利空的集中出貨 (此為判讀, 非事實認定)。

## Ownership shifts

- 機構持股比例 (institutionsPercentHeld): 73.6%, 流通股占比 73.7%。
- 機構家數 (institutionsCount): 2,795。
- 歷史季度變化: 本次工具未提供時間序列, 無法判定集中度趨勢。
- 內部人持股 0.095%。

## Net sentiment score

Composite: **中性 (neutral)**, 信心: **低**。

依據:
- 分析師: 8 買 / 12 持有 / 3 賣, 偏中性略偏多, 三個月內賣方增加一家 (Strong Sell)。
- 內部人: 6 個月淨賣約 1.18 M USD, 無公開市場買入, 但多為小額規律減持, 偏中性偏空。
- 零售: 無法以一手資料判定。第三方指標分歧 (綜合偏多, StockTwits 單項偏空)。
- 資料缺口: Reddit 與 StockTwits 皆未取得, 零售面證據薄弱, 因此信心低。

Divergence flag: **無法判定 (資料不足)**。若零售端在 StockTwits 之外呈偏多, 則與分析師偏多略偏向一致; 目前無足夠的一手零售資料來確認是否背離。

Data gaps:
- Reddit (r/wallstreetbets, r/stocks): 403 / 工具拒絕, 未取得。
- StockTwits: 網域無法解析, 未取得。
- 逐筆分析師升降評與目標價變動: 工具未提供, 僅由網路搜尋零散取得, 未經核實。
- 2026-12-07 當日股價未取得, 以內部人 2026-12-01 成交價 94.54 USD 為參考。

SENTIMENT REPORT COMPLETE
