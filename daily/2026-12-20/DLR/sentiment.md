# Sentiment — DLR as of 2026-12-20

> 資料限制: Reddit (r/wallstreetbets, r/stocks) 與 api.stocktwits.com 皆無法存取 (Reddit 回傳無法抓取; StockTwits 為 DNS 解析失敗, 需於 session 網路設定放行)。零售情緒只能用 WebSearch 間接推估, 信心偏低。另, 分析師評等趨勢資料由 yf 取得, 但 yf 的 recommendations 與 rec_summary 回傳同一組彙總數字, 無個別評等變動事件紀錄。

## Analyst consensus

34 家覆蓋: 7 Strong Buy / 24 Buy / 3 Hold / 0 Sell / 0 Strong Sell (yf rec_summary, 當期)。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 當期 (0m) | 7 | 24 | 3 | 0 | 0 |
| -1m | 6 | 24 | 4 | 0 | 0 |
| -2m | 5 | 24 | 5 | 0 | 0 |
| -3m | 5 | 24 | 5 | 0 | 0 |

近三個月趨勢: Strong Buy 由 5 增至 7, Hold 由 5 降至 3, 買方評等數持平, 無賣方評等。方向為輕微偏多 (Hold 轉向 Strong Buy)。

Recent moves: yf 工具未提供個別升降評等與目標價變動明細。搜尋結果彙整的目標價資料如下, 但日期皆早於 2026 年底, 僅供參考:
- 平均目標價約 US$218.7–218.9 (stockanalysis / TipRanks, 資料截至 2026 年 6 月, 當時股價約 US$187)。
- Goldman Sachs 目標價 US$210 (維持); Truist 2025 年底 Buy, 目標價 US$200。
- Barchart 報導評等由 "Moderate Buy" 升至 "Strong Buy" (時點不明, 2026 年中)。
- 2026 年 FFO/股 預估年增約 9%; 過去四季皆優於一致預期。

## Retail social

- Reddit: 無法取得 (r/wallstreetbets 與 r/stocks 搜尋皆被擋)。WebSearch 以 "reddit wallstreetbets DLR" 查詢亦未找到相關討論串, 無法判斷零售提及量與情緒。
- StockTwits / X: StockTwits 無法連線。X / 新聞端的 WebSearch 結果以財經資料站與分析師覆蓋為主, 未找到 2026 年 12 月的零售貼文。多數搜尋結果為評等摘要, 並非散戶觀點。
- 聲量: 無法量化 (資料源缺失), 定性判斷為低可見度, 與分析師覆蓋相比聲量不明顯。
- 零售傾向: 無法判定 (不足以評為偏多或偏空)。
- 間接可得的多空論述 (來自搜尋結果的第三方文章, 非散戶貼文):
  - 多方: AI 資料中心需求、租約與定價強勁、2026 年股價表現優於大盤 (約 +24.5% YTD, 報導來源 Barchart)、股息殖利率約 3.3%。
  - 空方: 本益比偏高 (Simply Wall St 2025 年底分析認為高於公允比率)、Seeking Alpha 文章指出股價相對公允價值溢價約 10%、前瞻 P/AFFO 超過 28x、股權稀釋疑慮、營收指引曾低於預期。
  - 偏好: 部分分析認為特別股相對普通股更有吸引力。
- Themes (由次級來源歸納): AI 資料中心需求 / 估值偏高 / 股權稀釋 / 股息。

## Insider activity

Net 6mo (2026-06-20 至 2026-12-20): 約 $0.04M 賣出, $0M 買入。
- 唯一的 6 個月內交易: 董事 Mark R. Patterson, 2026-08-27, 出售 200 股, 價格 US$193.96, 金額約 US$0.04M。
- 無 CEO / CFO 之市場交易紀錄於該期間內。
- 其他紀錄 (超出 6 個月窗口, 僅供背景): CEO Andrew P. Power 於 2025-09-15 出售 58,000 股 (約 US$10.2M, 價格 US$175.10–175.16), 為近一年最大單筆賣出; 董事 Mary Hogan Preusse 於 2025-12-01 出售 4,166 股 (約 US$0.66M); 其餘為董事與高管的例行股票獎勵 (grant), 非市場買入。
- 解讀: 窗口內無內部人買入, 僅一筆小額董事賣出, 而大額賣出發生於窗口之外 (2025 年)。整體內部人情緒偏中性至微偏空, 金額不大。

## Ownership shifts

- 內部人持股: 約 0.03% (yf major_holders)。
- 機構持股: 工具回傳 institutionsPercentHeld 為 100.27%, 超過 100%, 屬資料異常 (可能為重複計算), 不應直接採用。
- 機構數量: 1,831 家 (yf institutionsCount)。
- 機構持股趨勢: 工具未提供歷史季度變化, 無法判斷集中度是否上升或下降。

## Net sentiment score

Composite: **偏多 (bullish lean)**, 信心 **低**。

依據:
- 分析師面 (權重最高, 資料可靠度中): 偏多。34 家中 31 家為買方評等, 無賣方, 近三個月趨勢微幅上修。
- 內部人面: 中性偏空, 窗口內僅一筆小額賣出, 但 2025 年有 CEO 大額賣出。
- 零售面: 無法評估 (Reddit / StockTwits 無資料)。
- 資料時效: 目標價與股價資料多為 2026 年中以前, 與 2026-12-20 有明顯落差; 內部人最新交易為 2026-08-27。

Divergence flag: **無法判定**。分析師傾向為偏多, 但零售傾向未取得, 因此無法確認是否背離。若後續取得零售數據且呈偏空, 則為值得注意的背離訊號。

Next data needs (供後續補抓): Reddit 或 StockTwits 放行後重抓; 近 90 日個別評等變動與目標價修正明細 (需非 yf 來源); 2026 年 Q3 之機構 13F 持股變化。

SENTIMENT REPORT COMPLETE
