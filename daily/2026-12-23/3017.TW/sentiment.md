# Sentiment — 3017.TW (奇鋐科技) as of 2026-12-23

## Analyst consensus
目前 19 家評等：Strong Buy 6 / Buy 13 / Hold 0 / Sell 0 / Strong Sell 0，無任何持中立或賣出評等。
近 3 個月趨勢：Buy 家數由 11 增至 13（-3m 為 11、-2m 為 11、-1m 為 12、0m 為 13），Strong Buy 維持 6 家。
近期變動：評等數量呈小幅上修，但 yfinance 的 recommendations 端點只提供月度彙總，無法取得個別券商的升降評等日期與目標價變動明細，因此無法確認具體的 target price 調整。
限制：yfinance 對台股覆蓋有限，19 家的來源與計算口徑未知，僅作為方向性參考。

## Retail social
- Reddit: 本次無法存取。r/wallstreetbets 與 r/stocks 的 search.json 請求被拒（www.reddit.com 無法連線），未取得任何樣本，無法評估討論量與多空傾向。
- StockTwits / X: StockTwits 因 api.stocktwits.com 無法解析（DNS 失敗，屬於 session 網路白名單外）而略過。X 平台無直接存取，改以網頁搜尋替代。
- 網頁搜尋替代樣本（非即時、日期不明，搜尋結果最新僅到 2026 年 7 月，未找到 12 月的討論）：
  - CMoney 股市爬蟲論壇：意見分歧，有人關注外資進出與 ETF 動向，也有人認為短線風險偏高、偏向觀望，整體偏保守。
  - Dcard 投資討論串：有持有者表示長期持有、股價已遠離成本，認為回檔後是否 V 轉或築 W 底需觀察籌碼；該文提及 2026 年第一季營收年增 110%、單季 EPS 20.2 元（為作者引述，未經本次驗證）。
  - 英為財情（Investing.com）投票與觀點板：多數已結束的歷史看多或看空紀錄為虧損，樣本少，參考價值有限。
- 聲量（qualitative）：無法與歷史基準比較，無法給出提及次數。搜尋結果顯示的討論量偏低，但這不能代表實際聲量。
- Themes（由搜尋結果歸納）：
  1. 外資與 ETF 買賣對股價的影響
  2. 回檔後的技術型態（V 轉 / W 底）與籌碼流向
  3. 基本面高成長（營收與 EPS 大幅成長）是否已反映在股價
  4. 短線風險與追高顧慮

## Insider activity
Net 6mo: 無法判定。yfinance insider 端點回傳空陣列，無法確認是零交易，或資料缺漏（台股內部人申報通常不在此來源中）。
Notable: 無可引用的 CEO / CFO / 董監事買賣紀錄。
持股背景（major_holders 快照）：內部人持股 17.1%、機構持股 46.3%（占流通股 55.9%）、機構家數 379。

## Ownership shifts
major_holders 僅提供單一時點快照，無歷史序列，無法判斷機構集中度是上升或下降。
機構持股占比 46.3%，占流通股 55.9%，顯示機構為主要持有群體；但無法從本次資料推論近期的增減碼方向。

## Net sentiment score
Composite: 偏多（bullish-leaning），信心：中低。
- 分析師面（權重最高，資料最完整）：偏多，信心中高。19 家皆為買進以上評等，無持有或賣出。
- 內部人面：無法判定（資料為空）。
- 散戶面：分歧偏保守，但樣本來自非即時網頁搜尋，且無 Reddit / StockTwits 資料，信心低。
- 機構流向：僅有持股快照，無法判定方向。

Divergence flag: 可能（證據弱）。分析師一致偏多，而搜尋到的散戶討論偏保守、分歧。由於散戶樣本不足且日期不明，此分歧不宜作為強訊號，需待 Reddit / StockTwits 或 PTT 等可存取來源補充後再評估。

資料缺口與建議補充來源：
1. api.stocktwits.com 與 www.reddit.com 需於 session 網路設定中加入白名單，才能補上社群樣本。
2. 台股內部人申報（MOPS 公開資訊觀測站）與三大法人買賣超（TWSE / TPEx）未在本次工具覆蓋範圍，需另行取得，才能評估 institutional flow 與 insider 面向。
3. 缺乏 2026 年 12 月的近期新聞與散戶討論，搜尋結果截至 2026 年 7 月，時效性不足。

## Summary table

| 面向 (Dimension) | 狀態 (Status) | 判讀 (Read) | 信心 (Confidence) |
|---|---|---|---|
| Analyst consensus | 19 Buy-or-better, 0 Hold, 0 Sell；Buy 近 3 月由 11 增至 13 | 偏多 | 中高 |
| Institutional flow | 僅持股快照：institutions 46.3%，379 家；無歷史增減資料 | 無法判定 | 低 |
| Insider activity | yfinance 回傳空陣列，無法確認 | 無法判定 | 低 |
| Retail sentiment | Reddit / StockTwits 無法存取；網頁搜尋樣本少且日期不明，偏保守、分歧 | 分歧偏保守 | 低 |
| Composite | 以分析師面為主的偏多傾向 | 偏多 | 中低 |
| Divergence | 分析師偏多 vs 散戶偏保守（樣本弱） | 可能，待驗證 | 低 |

SENTIMENT REPORT COMPLETE
