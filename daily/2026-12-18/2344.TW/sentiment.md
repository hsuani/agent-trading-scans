# Sentiment — 2344.TW (華邦電 Winbond Electronics) as of 2026-12-18

注意: 本次有多個來源失效 (Reddit、StockTwits 被封鎖, 內部部件資料為空), 散戶情緒與內部人交易部分無法完成, 整體信心偏低。

## Analyst consensus

單位: 家數 (analysts)

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 目前 (0m) | 3 | 4 | 1 | 0 | 0 | 8 |
| -1m | 3 | 4 | 1 | 0 | 0 | 8 |
| -2m | 4 | 4 | 0 | 0 | 0 | 8 |
| -3m | 4 | 4 | 0 | 0 | 0 | 8 |

目前共 8 家: 7 Buy 或以上, 1 Hold, 0 Sell。

Recent moves: 約一個月前有一家 Strong Buy 降為 Hold (-2m 到 -1m 之間, 4/4/0 變為 3/4/1), 這是近期唯一可見的評級變動。yf recommendations 回傳的仍是彙總數字, 沒有個別券商的升降級紀錄, 因此無法指認是哪家機構。

目標價: 網路搜尋結果互相矛盾。Nasdaq/Fintel 標題為 "Price Target Increased by 41.40% to 97.54" (NT$/股, 日期不明)。另一份 Investing.com 快照顯示平均目標價 NT$140.90, 股價 NT$105.50。兩者差距過大, 無法確認目前平均目標價, 不應作為依據。

## Retail social

- Reddit: 無資料。r/wallstreetbets 與 r/stocks 的搜尋請求皆被拒絕 (WebFetch 無法存取 reddit.com)。
- StockTwits / X: StockTwits 因主機無法解析而失敗 (api.stocktwits.com 需在 session 網路設定中允許)。X 或新聞側的搜尋只找到報價頁與 Investing.com 技術頁面, 沒有可用的散戶貼文或投票數字。
- 聲量 (buzz volume): 無法量化, 無法與常態比較。
- 傾向 (tilt): 無法判斷 (bullish / bearish / mixed 皆無依據)。
- Themes: 無法萃取。Investing.com 技術頁面 (引用日期 18/11/2026) 的日線技術訊號標示為 Strong Sell, 但這是技術指標而非散戶情緒, 且日期與其他快照不一致, 僅供參考, 不計入情緒分數。

## Insider activity

Net 6mo: 無法判斷。yf insider 回傳空陣列 `[]`, 這可能代表過去 6 個月無申報交易, 也可能是資料來源缺漏 (台股內部人申報資料未必經由 yfinance 提供)。不應解讀為零交易。

## Ownership shifts

快照 (無時間序列, 無法判斷趨勢):
- 內部人持股 (insidersPercentHeld): 28.8%
- 機構持股 (institutionsPercentHeld): 23.3%
- 機構浮動股持股 (institutionsFloatPercentHeld): 32.7%
- 機構家數 (institutionsCount): 232

內部人持股比例偏高, 代表股權集中度高, 但這個數字未區分董監事、大股東或一般內部人。機構持股變化方向 (增加或減少) 需另外取得季報資料確認。

## Net sentiment score

Composite: **偏多 (bullish-leaning), 信心低 (low)**

依據: 分析師面 7/8 家 Buy 或以上, 0 家 Sell, 且近三個月無評級上調, 僅一家降至 Hold。散戶面與內部人面皆無有效資料, 因此綜合分數只反映分析師面, 不代表市場整體情緒。

Divergence flag: **無法判斷 (N/A)**。缺少散戶傾向資料, 無法確認散戶與分析師是否方向相反。

## 資料缺口與後續建議

1. Reddit 與 StockTwits 需在 session 網路設定中放行後重試。
2. 內部人交易需改用台灣公開資訊觀測站 (MOPS) 的董監事持股申報資料交叉確認。
3. 目標價需取得券商原始報告或彭博/FactSet 等可靠來源, 確認日期與數字。
4. 機構持股趨勢需要連續季度的持股資料。

SENTIMENT REPORT COMPLETE
