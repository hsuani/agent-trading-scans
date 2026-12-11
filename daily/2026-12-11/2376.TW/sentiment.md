# Sentiment — 2376.TW (技嘉 Gigabyte) as of 2026-12-11

> 資料完整度警示: Reddit 與 StockTwits 本次無法取得 (見下方), Yahoo 系列資料經 proxy 403, 散户情緒部分無有效樣本。本報告的情緒判讀主要依賴分析師評等數據, 可信度較低。

## Analyst consensus
目前 (rec_summary, 0m) 為 3 strongBuy / 6 buy / 3 hold / 0 sell / 0 strongSell, 共 12 家, 買進評等占 75%, 無賣出評等。近 1 個月、近 2 個月的分布與本期完全相同 (皆為 3/6/3/0/0), 表示期間內無評等變動。

近期升降級: recommendations 歷史紀錄與 rec_summary 數值一致, 未見升級或降級事件。注意: yf 工具本次回傳的 recommendations 三期數值完全相同, 可能是快取或資料源未更新, 不宜視為「期間完全無動作」的確證。

目標價: 工具未提供直接的目標價欄位。網路搜尋結果 (investing.com 等聚合頁面, 時點不一致) 顯示平均 12 個月目標價約 410–473 TWD, 其中 Citi 目標價 595 TWD (Buy), Nomura 目標價 448 TWD (Buy)。各頁面快照時間不同, 數字僅供參考, 需以券商原始報告核對。

## Retail social
- Reddit: 無法取得。WebFetch 回報 "unable to fetch from www.reddit.com"; 另嘗試以 curl 重試時權限被拒絕, 未繞過。r/wallstreetbets 與 r/stocks 本次皆無樣本, 散户 tilt 無法判定。
- StockTwits / X: StockTwits 回報 DNS 解析失敗 (api.stocktwits.com 不在本次 session 允許網域內), 需在 session 網路設定中允許後才能重試。X 端無直接資料, 僅有網路搜尋:
  - 搜尋結果未出現 2026 年 12 月的散户討論或新聞情緒, 無法引用具體貼文。
- 聲量 (buzz volume): 無法量化, 無樣本可比較 (定性: 無法判定)。
- Themes: 無可靠主題樣本。依搜尋結果中的公開券商評論, 反覆出現的敘述為「估值偏低 (前瞻 P/E 約 6.6x, 部分頁面)」與「股息殖利率高」, 但這些數字來自時點不明的頁面, 不屬於散户討論。

## Insider activity
Net 6mo: 無資料 (insider 工具回傳空陣列 []). 此結果無法區分「近 6 個月確實無內部人交易」與「資料源連線失敗導致空值」, 因 yf 的 Yahoo 端點本次多數回傳 403。
- Notable: 無。
- 結構性參考 (major_holders): 內部人持股約 17.6%, 機構持股約 33.6%, 機構持股佔浮動股比約 40.8%, 機構家數約 181 家。

## Ownership shifts
機構持股比例快照顯示 33.6% (全體流通股), 機構家數 181 家。工具未提供歷史時間序列, 無法判定近期增減趨勢, 故「機構集中度趨勢」: 無法判定。內部人持股 17.6% 屬高位, 與大股東或管理層結構性持股相符, 但此為單一時點數字。

## Net sentiment score
Composite: **偏多 (bullish), 信心低 (low)**。
- 分析師端: 偏多, 75% 買進評等、0% 賣出、近 2 個月無評等變動。這是本次唯一有效的情緒訊號。
- 散户端: 無資料, 不計入。
- 內部人端: 無資料, 不計入。
- 信心下調原因: 散户與內部人兩個維度缺失, 分析師數據疑似未更新 (三期完全相同), 目標價來源時點不一致。

Divergence flag: **無法判定 (no)**。因散户端無有效樣本, 無法確認「散户與分析師方向是否相反」。若未來補齊 Reddit / StockTwits 資料, 需重新評估此旗標。

## Data gaps and follow-up
1. Reddit (r/wallstreetbets, r/stocks): WebFetch 失敗; curl 重試遭權限拒絕。需 session 允許 reddit.com 或由使用者確認可用方式。
2. StockTwits: api.stocktwits.com DNS 失敗, 需於 session 網路設定允許。
3. Yahoo Finance 相關端點 (query1/query2, fc.yahoo.com, guce.yahoo.com) 經 proxy 回傳 403, yf 工具的 insider 與 recommendations 資料可能是快取或不完整, 建議以 TWSE / MOPS 公開資訊觀測站的內部人申報資料核對 (近 6 個月董監持股異動)。
4. 目標價來源為聚合網站, 時點不一致, 應以券商原始報告為準。

SENTIMENT REPORT COMPLETE
