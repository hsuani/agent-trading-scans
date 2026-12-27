# Sentiment — ANT (Anthropic, PBC) as of 2026-12-28

> 資料註記：ANT 為 Anthropic 於 2026 年上市後的代號。yf 工具回傳的分析師數據與新聞報導的家數不一致（見下方），本報告以 yf 原始數字為準並標註差異。Reddit、StockTwits 直連失敗，散戶面以二手報導為主，信心較低。

## Analyst consensus

單位：家數（yf rec_summary，期間 0m 即當期快照）

| 評級 | 家數 | 上月 (-1m) | 變化 |
|---|---|---|---|
| Strong Buy | 11 | 3 | +8 |
| Buy | 31 | 12 | +19 |
| Hold | 4 | 3 | +1 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 1 | 0 | +1 |
| 合計 | 47 | 18 | +29 |

判讀：當期買進側（Strong Buy + Buy）共 42 家，佔 47 家的約 89%。
- 數據差異：二手新聞引用的家數為 33 Buy / 4 Hold / 0 Sell，與 yf 的 42 Buy-side / 4 Hold / 1 Strong Sell 不一致。yf 的 Strong Sell 1 家在新聞中未出現，無法核對其來源，需人工確認。
- 近期動作：上月快照 18 家，本期 47 家，增加約 29 家，多為上市後 quiet period 結束（12 月 14 日前後）後的首次覆蓋。新聞提及 Jefferies 於 12 月 23 日重申 Top Pick。
- 目標價變動：DATA_UNAVAILABLE（yf 未回傳個別目標價與個別評級異動）。
- 個別升降評：DATA_UNAVAILABLE（yf 僅提供彙總計數）。

## Retail social

- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 search.json 直連被拒（WebFetch 無法連線）。WebSearch 未找到 ANT 專屬的 Reddit 討論串。
- StockTwits / X：
  - StockTwits 直連 api.stocktwits.com 解析失敗（DNS，該網域未在本 session 允許清單內），DATA_UNAVAILABLE。需在 session 網路設定中允許 api.stocktwits.com 後才能重試。
  - 二手報導（WebSearch，截至 12 月 21 日）指出 StockTwits 散戶情緒維持「偏空」，訊息量「高」，早期 12 月的討論較為正面。
  - X 方面：Michael Burry 表示做空 Anthropic「越來越接近」，但截至 12 月 22 日尚未建立空單（二手報導）。
- 訊息量：定性判斷為高於一般水準（依二手報導 "high message volume"），無法取得精確提及次數。
- 情緒傾向：散戶偏空（低至中信心，僅來自二手報導）。
- 主要主題（依報導歸納）：
  1. 解禁（lockup）賣壓：報導提及 12 月 15 日起內部人持股陸續解禁，數字說法不一（一說 12 月 15 日約 3.03 億股，另一說至 2 月 2 日約 13 億股，2026 年財報公布後再釋出約 17 億股）。
  2. 估值與波動：股價 12 月 14 日創下 131.18 美元歷史高點後回檔，12 月 23 日反彈約 10%。市值一度站上 2 兆美元。
  3. 指數效應：12 月 21 日納入 Nasdaq-100，報導對首日表現說法衝突（一說約下跌 10%，另一說單日市值蒸發超過 2,000 億美元）。
  4. 分析師評級：買進評級密集出現，散戶以此作為多方論點。

代表性散戶觀點（二手報導，未直接取得原文）：「At a $2T valuation just a month after its IPO...」（Seeking Alpha 社群討論串標題，≤15 字摘要：對 2 兆美元估值與上市一個月的時點質疑）。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。
- yf insider 回傳空清單，無法確認是否真的無交易，或資料源缺漏。
- 無法辨識 CEO / CFO 等角色的買賣。
- 注意：上市後內部人解禁屬於賣出潛在來源，但並非已確認的實際賣出交易。

## Ownership shifts

yf major_holders 快照（單期，無趨勢資料）：
- 內部人持股比例：約 21.7%
- 機構持股比例：約 1.7%（佔流通股約 2.2%）
- 機構家數：98
- 趨勢判讀：DATA_UNAVAILABLE（僅單期快照，無法比較歷次變化）。
- 數據品質警示：一家市值約 2 兆美元的公司，機構持股僅 1.7% 與常態不符，疑為資料源不完整。此欄位僅供參考，不應作為集中度結論的依據。

## Net sentiment score

- 分析師面：偏多（信心：中高）。買進側占 89%，無賣出建議（僅 1 家 Strong Sell 待核對）。
- 散戶面：偏空（信心：低至中）。僅有二手報導，StockTwits 與 Reddit 直連皆失敗。
- 內部人面：DATA_UNAVAILABLE。
- 綜合：中性（信心：低）。分析師面與散戶面方向相反，且缺少內部人與 Reddit 原始資料，綜合判斷只能視為中性。

Divergence flag：是。散戶偏空、分析師偏多，兩者方向相反。此類背離在本數據下值得注意，但因散戶面僅來自二手報導，此旗標的可靠度有限。

SENTIMENT REPORT COMPLETE
