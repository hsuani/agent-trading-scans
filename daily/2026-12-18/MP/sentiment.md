# Sentiment — MP as of 2026-12-18

資料說明：Yahoo 端點本次連線失敗（ConnectionError、proxy 403），`recommendations` / `rec_summary` 很可能是快取資料，日期不明。Reddit 與 StockTwits 依指示未重試（proxy 封鎖）。所有以 WebSearch 取得的社群數字都是未標日期的快照，無法確認是否落在 2026-12-18 當週。2026-12-18 之後的資料一律視為未知。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Strong Buy | 5 | yf rec_summary，期別 0m |
| Buy | 13 | 同上 |
| Hold | 0 | 0m 期別；-2m、-3m 期別各有 1 Hold |
| Sell / Strong Sell | 0 / 0 | 各期別皆為 0 |
| 合計 | 18 家 | 與 WebSearch 引用的 "19 家" 有 1 家差異，來源日期不同 |

rec_summary 與 recommendations 的 0m 數值完全相同，無法確認是否為即時資料，視為快取。

近期目標價與評等變化（WebSearch，無法完全核實）：

| 日期 | 券商 | 動作 | 目標價（USD） |
|---|---|---|---|
| 2026-12-10 | Morgan Stanley | 維持 Overweight，目標價下修 | 66 → 58 |
| 2026-12-11 | D.A. Davidson | 維持 Buy | 65 |
| 2026-05-08 | Goldman Sachs | 上修 | 71 → 80 |
| 2026-05-11 | Morgan Stanley | 上修（分析師 Carlos De Alba） | 62 → 70 |
| 日期不明 | Freedom Broker | 升評 Buy（前 Hold），目標下修 | 57 → 51 |
| 日期不明 | Canaccord | 目標下修 | 82 → 70 |
| 日期不明 | Barclays | 目標下修 | 65 → 54 |
| 日期不明 | Deutsche Bank | 升評 Hold → Buy，目標上修 | 68 → 71 |

整體：目標價中位數由 2026 年 5 月約 80 USD 一帶回落到 2026 年 12 月的 50 至 65 USD 區間。Morgan Stanley、D.A. Davidson 仍維持買進評等，沒有看到新的賣出評等。

價格基準不一致：一篇文章寫 12-11 股價 33.17 USD，另一篇寫 12-10 收盤 36.29 USD。兩者需以行情來源核對，本報告不採用其中任一作為精確現價。

## Retail social

- Reddit：DATA_UNAVAILABLE。proxy 封鎖 reddit.com 直接存取，未取得 r/wallstreetbets 或 r/stocks 的 2026-12 串文。間接資料：AltIndex 顯示約每日 5 則 Reddit 提及、情緒分數 80/100（偏多），快照日期不明。未找到可引用的 wallstreetbets 串文摘要。
- StockTwits：DATA_UNAVAILABLE（API 未取得）。間接來源為 StockTwits 新聞文章，描述散戶情緒「由偏空轉為偏多」，訊息量週增約 140%，文章日期不明，可能是較早的時段。
- X / 其他：LunarCrush 頁面列出約 87% 正面情緒（X、Reddit、StockTwits、YouTube 合計，24 小時 401 則貼文、250 位創作者），快照日期不明。
- 討論量（buzz volume）：無法與常態基準比較，記為「未知」。上述數字都是單點快照，沒有時間序列。
- 主題（來自新聞標題與分析文章，非直接抓取的串文）：
  - 中國稀土出口管制與貿易談判的波動，市場把 MP 當作美國稀土供應鏈的代理標的。
  - 國防需求與美國政府支持（價格底線、政府合約）是常見的多方論點。
  - 股價受情緒驅動明顯，貿易新聞一出現即大幅波動。
  - 高空單比例：Benzinga 頁面顯示約 19.6% 浮動股數被放空，但該數字來自 2026 年 9 月左右的快照，已過時。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`yf MP insider` 回傳空陣列 `[]`。空陣列無法區分「6 個月內無內部人交易」與「資料源失敗」，本報告不推定為零交易。未取得具名的 CEO / CFO 交易紀錄，因此不列出 notable 項目。

## Ownership shifts

- 內部人持股比例：約 19.7%（yf major_holders，單一快照）
- 機構持股比例：約 79.2%；浮動股中機構比例約 98.6%
- 機構家數：966
- 趨勢：DATA_UNAVAILABLE。目前只有單一時點快照，無法判斷機構集中度是上升或下降。

## Net sentiment score

- 分析師面：偏多（18 家中 18 家為買進，0 家賣出；但目標價在 2026 年下半年明顯下修）。
- 散戶面：偏多的間接訊號（AltIndex 情緒 80/100、LunarCrush 正面 87%），但均為未標日期快照，且 Reddit 與 StockTwits 直接資料缺失。
- 內部人面：DATA_UNAVAILABLE。
- 綜合：**偏多（信心：低）**。主要原因是資料時效性不足，不代表強烈方向訊號。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。分析師與散戶兩側都偏多，因此沒有出現反向分歧。但散戶端資料不是 2026-12 的即時資料，不能據此確認沒有背離。

## 資料缺口與後續查核建議

1. Yahoo 評等資料（recommendations / rec_summary）應在 proxy 恢復後重抓，確認 0m 期別是否為 2026-12-18 當日數值。
2. 內部人交易需用 SEC Form 4 來源補查最近 6 個月，確認空陣列是否正確。
3. 股價基準（33.17 對 36.29 USD）需以行情來源核對。
4. 散戶社群資料需在可連線的環境中直接查 Reddit 與 StockTwits，並記錄抓取時間。

SENTIMENT REPORT COMPLETE
