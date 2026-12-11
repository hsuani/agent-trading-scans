# Sentiment — 6213.TW (聯茂) as of 2026-12-11

資料完整度: 低。分析師與持股資料可取得; Reddit、StockTwits、Yahoo 股市與 cnyes 無法連線, 散戶情緒部分缺漏, 整體信心偏低。

## Analyst consensus
10 位分析師 (yfinance rec_summary): 8 buy (強力買進 3 + 買進 5) / 1 hold / 1 sell / 0 strong sell。

趨勢 (近四個月買方家數): -3m 7 → -2m 7 → -1m 8 → 0m 8; hold 與 sell 家數四個月未變。
近期變動: 工具回傳的 recommendations 只有彙總計數, 沒有個別升級/降級紀錄, 無法確認是哪一家改評等。目標價變動資料本次未取得。

補充來源 (Web 搜尋, 資料截至 2026-08 前後, 已過時, 無法驗證): Investing.com 顯示 8 位分析師 (4 buy / 3 hold / 1 sell), 平均 12 個月目標價約 270.43, 與 yfinance 的 10 位家數不一致, 不以此覆蓋上表。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法取得。WebFetch 回傳 www.reddit.com 無法存取, 本次沒有貼文樣本與情緒傾向。
- StockTwits: 無法取得。api.stocktwits.com DNS 解析失敗 (網路設定未允許該網域), 需由使用者於 session 網路設定中開放後才能重試。
- X / 新聞討論: 網路搜尋未找到 2026-12 的散戶意見。最近可查到的一筆 (2026-08 前後) 顯示股價當時連續上漲 8 天, 單日漲幅約 5.7%; Investing.com 頁面另提到單日約 ±10% 的震盪。此資料已過時, 只能作為波動度參考。
- 討論量 (相對常態): 無法量化, 無資料可供判斷。
- 情緒傾向: 無法判定 (bullish / bearish / mixed 皆無樣本)。
- 主題: 無法從本次資料歸納。

## Insider activity
Net 6mo: 無資料可計算。yfinance insider 回傳空清單, 無任何近 6 個月申報交易紀錄, 因此無法判斷是真的沒有交易, 或是來源缺漏 (Yahoo 連線被 proxy 擋下, 工具出現 cookie/crumb 失敗的警告)。
Notable: 無。
持股結構參考 (yfinance major_holders): 內部人持股約 37.6%; 機構持股約 9.8% (佔流通股約 15.7%), 機構家數約 55 家。內部人持股比例高, 代表股權集中於內部人, 散戶流通股比例相對有限。
機構持股趨勢: 只有單一時點快照, 無法判斷近期增減。

## Net sentiment score
Composite: **neutral 偏多 (confidence: 低)**

依據:
- 分析師側: 8/10 為買進評等, 買方家數近四個月小幅增加, 偏多。
- 散戶側: 無資料, 不計入。
- 內部人側: 無交易紀錄, 不提供訊號。
- 外部搜尋的股價與目標價資料已過時且與工具數據不一致, 不作為評分依據。

Divergence flag: **無法判定** — 缺少散戶資料, 無法比較散戶與分析師的傾向是否相反。待 Reddit 或 StockTwits 可連線後再評估。

資料缺口與後續:
1. Reddit 與 StockTwits 網路封鎖, 需要 session 網路設定開放 www.reddit.com 與 api.stocktwits.com 後重跑。
2. Yahoo 與 cnyes 被 proxy 擋下, 無法取得內部人交易與目標價變動; 內部人空清單需以 TWSE/MOPS 內部人申報資料交叉確認。
3. 分析師評等歷史只有彙總, 需要逐筆升降級紀錄才能判斷近期評等方向。

SENTIMENT REPORT COMPLETE
