# Sentiment — 5455.TWO (合利他) as of 2026-12-06

> 資料完整度低。分析師、散戶、內部人三大來源皆無有效資料，本報告以「資料不足」為主要結論，不做方向性判斷。

## Analyst consensus
資料不足。`yf 5455.TWO recommendations` 與 `rec_summary` 皆回傳空值（Yahoo cookie/crumb 取得失敗，連線受限）。無法得知買進 / 持有 / 賣出分布，亦無近期升降評等或目標價變動紀錄。

WebSearch 補查（鉅亨網外資評等、法人目標價關鍵字）未找到 5455 的任何評等資料。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：抓取被拒（無法連線 www.reddit.com），無樣本可引用，無法判定散戶傾向。
- StockTwits：DNS 解析失敗（api.stocktwits.com 不在允許網域內），需在 session 網路設定中放行後才能重試。
- X / 新聞輿情：WebSearch 僅回傳與 5455 無關的 stockanalysis、investing.com、marketscreener 頁面，無 2026 年的意見或情緒內容。
- 聲量（相對一般水位）：無法量化，判定為「未知」。
- 主題（Themes）：無可靠樣本，不列。

## Insider activity
資料不足。`yf 5455.TWO insider` 回傳空陣列，無法計算近 6 個月淨買賣金額，亦無法確認 CEO / CFO / 其他董監的交易明細。

注意：台灣董監持股申報需至公開資訊觀測站（MOPS）核對，WebSearch 未找到合利他的申報資料。

Net 6mo: 資料不足（買入 / 賣出金額均無法取得）。Notable: 無。

## Ownership shifts
- `yf major_holders`：insidersPercentHeld = 70.34%（內部人持股比例，偏高，流通股數相對少）。
- institutionsPercentHeld / institutionsCount 回傳 0.0，應視為「資料缺漏」而非「無法人持股」，不可直接解讀。
- 機構持股趨勢：無資料，無法判斷集中度是升或降。
- 另一來源（stockanalysis，快照日期偏舊，約 2025 年）給出內部人持股 52.41%，與 yfinance 的 70.34% 不一致，兩者口徑或時點可能不同，需以 MOPS 年報前十大股東資料為準。

### 參考：過時快照（stockanalysis，非當期資料）
以下數據來自日期偏舊的 stockanalysis 快照，僅供背景參考，不可作為 2026-12-06 的依據：
- 市值約 TWD 24.7 億（即 2.47B TWD）
- 近 52 週股價跌幅 -44.58%
- RSI 31.64（偏弱或接近超賣）
- ROE 39.83%，Debt / Equity 1.44
- 流通股數約 9.65M 股

## Net sentiment score
Composite: **neutral（信心：低）**。三大來源皆無有效資料，無法形成多空判斷；「neutral」僅代表「未見明確偏向」，不代表市場中性共識。

Divergence flag: **無法判定**。缺乏分析師與散戶的任一方向，無法判斷兩者是否背離。

### 後續補件建議
1. 在 session 網路設定中放行 api.stocktwits.com，以取得 StockTwits 樣本。
2. 確認 Yahoo Finance cookie/crumb 連線，重跑 recommendations / rec_summary / insider。
3. 至 MOPS 查詢 5455 董監持股申報與近 6 個月內部人交易。
4. 至鉅亨網（cnyes）查詢 5455 外資評等頁面，補齊分析師分布與目標價。

SENTIMENT REPORT COMPLETE
