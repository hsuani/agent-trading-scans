# Sentiment — COHR as of 2026-12-25

資料來源註記: yf 工具的 Yahoo 端點 (fc / query1 / query2 / finance) 在本次執行中大量遭 proxy 403 拒絕, cookie/crumb 取得失敗, 但 recommendations / rec_summary / insider / major_holders 仍回傳資料 (疑為快取), 數值可用但無法確認即時性。Reddit 與 StockTwits 依任務限制 (僅 WebSearch 與 yf) 未直接抓取原始貼文, 以下零售資料全部來自第三方彙整, 標示為間接資料。

## Analyst consensus

28 位分析師: 5 strong buy / 19 buy / 4 hold / 0 sell / 0 strong sell (yf rec_summary, period 0m)。即 24 buy 類 (約 86%)、4 hold (約 14%)、0 sell。

Recent moves (yf 月度趨勢, 近 4 個月):

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| -3m | 4 | 15 | 5 | 0 | 24 |
| -2m | 4 | 16 | 6 | 0 | 26 |
| -1m | 4 | 18 | 5 | 0 | 27 |
| 0m (現在) | 5 | 19 | 4 | 0 | 28 |

趨勢: 覆蓋家數由 24 增至 28, Hold 由 6 降至 4, 共識持續偏多。

個別評等與目標價 (WebSearch, 來源彼此衝突, 未能完全核實):
- BofA: 有報導 12/14 由 Neutral 升 Buy, 目標價 $240 升至 $325; 但同時有 12/16 Hold、目標 $165 升至 $210 的記錄, 以及另一篇無日期報導稱 Neutral、目標 $400。三者不能同時成立, 目前無法確定 BofA 最新評等。
- JPMorgan: 12/14 納入 Analyst Focus List, 目標 $385 (單一來源)。
- Piper Sandler: 12/15 首次覆蓋, Overweight, 目標 $330 (單一來源)。
- Morgan Stanley: Hold, 目標 $150 升至 $180 (12/17, 單一來源)。
- 共識目標價: Benzinga 約 $314 (22 buy); Investing.com 約 $391 (17 buy / 5 hold, 無日期)。兩者差距大, 且 yf 的 28 家與兩者家數不一致, 未能統一。
- 本次未取得完整降評清單 (yf 工具僅回傳計數趨勢), 無法確認 12 月內是否有降評。

## Retail social

- Reddit: 未直接抓取 (依任務限制)。第三方彙整 (AltIndex) 顯示約 9 則/日提及, 與近期平均相近, Reddit 情緒分數 62/100 (中性)。數據窗口與日期不明, 僅作量級參考。無法引用具體討論串。
- StockTwits / X: StockTwits 相關報導多為 2026 年 8 月財報後的內容, 當時零售情緒曾升至 "extremely bullish" 區間, 但距今已有數月, 視為過時。WebSearch 未取得 12 月的 X 或 StockTwits 實際貼文。
- 綜合分數: AltIndex 彙整 (含 Reddit、StockTwits 等) 為 82/100, 高於 AMD (75) 與 Intel (70), 同為第三方估計, 方法不透明。
- 反向訊號: Quiver Quantitative 摘要提及大額看空選擇權部位, 與多數情緒相反, 來源為 AI 生成摘要, 強度不明。

Volume vs typical: 量級大致與近期平均持平 (Reddit), 無明顯放量; 因缺乏即時原始資料, 無法判斷 12 月的聲量是否高於平常。

Themes (依據 WebSearch 彙整報導, 非原始貼文):
- AI 光學 (optical) 需求與資料中心擴張, 是主要多頭論點。
- CEO 表示 2027 年產能 "基本已完全預訂"。
- 獲利預估快速上修 (報導稱 normalized EPS 由 FY2026 $5.61 增至 FY2028 $15.75)。
- 股價在 12 月約上漲 33% (一個月內), 估值與追高風險被反覆提及。
- 空方論點: AI 支出敏感度、供應限制、關稅與利率、競爭。

## Insider activity

Net 6mo (2026-06-25 至 2026-12-25, 以 yf insider 逐筆加總, USD):

- 買進合計: 約 $53.3M
- 賣出合計: 約 $10.1M
- 淨額: 約 +$43.2M (淨買入)

重點交易:
- Stephen Pagliuca (Director, 非 CEO/CFO): 11/20 至 11/25 公開市場買入約 $52.1M (合計 263,160 股, 價 $183–222)。為本期最大買方, 三筆加總約 $52.1M, 與 WebSearch 報導的 "約 $52M" 相符。
- James Robert Anderson (CEO): 11/09 買入 5,000 股, 約 $1.0M (@ $199.48)。
- Enrico DiGirolamo (Director): 11/10 買入 1,000 股, 約 $0.2M (@ $222.88)。
- CFO Sherri Luther: 6 個月內數次賣出 (7/22 約 $0.3M、8/18 約 $1.0M、12/16 約 $0.7M), 合計約 $2.0M; 其中 12/16 賣出價 $263.48。
- CTO Julie Sheridan Eng: 9/01 賣出約 $3.6M (13,077 股, 約 $270–277), 12/01 約 $0.2M。
- 其他: Robert Beard (Officer) 多次小額賣出; Enrico DiGirolamo 與 Howard Xia (Director) 於 9 月前後有賣出; 多數賣出與選擇權或股票獎勵到期有關 (Stock Award 與 Conversion 項目未計入)。

解讀注意: 本期淨買入主要來自 Pagliuca 單一人, 非高階管理層的廣泛買入。CEO 有小額買入; CFO 與 CTO 有持續賣出。12 月內的內部人賣出價 ($250–263) 高於 11 月 Pagliuca 買入價 ($183–222), 顯示內部人在股價上漲後有獲利了結跡象, 而買方為 11 月低價期間進場。

Note: 2025 年 11 月 Bain Capital 曾大量出售約 7,500,000 股 (約 $1.08B), 屬 6 個月窗口之外, 但仍為籌碼面背景。

## Ownership shifts

- 機構持股: 88.4% (流通股 92.5%), 機構數 1,785 家。
- 內部人持股: 4.4%。
- Bain Capital (>10% 持有人) 於 2025-11-07 紀錄為持有約 7.75M 股; 2025 年 11 月有大額出售。
- 機構持股趨勢: DATA_UNAVAILABLE (yf 僅回傳單一時點快照, 無歷史比較)。

## Net sentiment score

Composite: **偏多 (bullish)**, 信心中等。
- 分析師: 強偏多 (24/28 buy, 覆蓋家數上升, Hold 減少)。
- 內部人: 偏多 (淨買入約 $43M, 但集中於單一董事)。
- 零售: 中性偏多 (第三方 Reddit 62/100 中性; 綜合 82/100 偏多; 存在大額看空選擇權的反向訊號)。
- 信心受限因素: 目標價來源彼此衝突 (Benzinga $314 vs Investing.com $391 vs 單一個別目標 $165–400 不等), 零售資料為間接且有日期落差, 機構趨勢無歷史資料。

Divergence flag: **否**。分析師與零售大方向皆偏多, 未見明顯反向背離。但存在一個次級訊號: 第三方報導的大額看空選擇權部位, 若屬實則為零售以外的部分 (選擇權交易者) 與多數共識相反, 值得後續追蹤。

SENTIMENT REPORT COMPLETE
