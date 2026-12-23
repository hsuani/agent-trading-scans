# Sentiment — AMD as of 2026-12-23

資料限制：Reddit（www.reddit.com）與 StockTwits（api.stocktwits.com）在本 session 皆被阻擋（ENOTFOUND / 無法連線），未重試；散戶面資料僅能以 WebSearch 摘要替代，可信度低。Yahoo 相關主機經 agent proxy 回 403，`yf` 的 cookie/crumb 取得失敗，但數據仍有回傳。

## Analyst consensus

rec_summary（最新，0m）：**54 筆評等 = 5 Strong Buy + 42 Buy + 7 Hold + 0 Sell + 0 Strong Sell**，買進占比約 87%（47/54）。

| 期間 | Strong Buy | Buy | Hold | Sell | 總數 | 買進占比 |
|---|---|---|---|---|---|---|
| 0m（最新） | 5 | 42 | 7 | 0 | 54 | 87% |
| -1m | 6 | 42 | 6 | 0 | 54 | 89% |
| -2m | 5 | 39 | 11 | 0 | 55 | 80% |
| -3m | 5 | 40 | 11 | 0 | 56 | 80% |

- 趨勢：三個月來 Hold 由 11 降至 7，買進占比回升至 87%；0m 相較 -1m 有 1 筆 Hold 增加，評等總數略降。
- 工具只給月度計數，沒有逐筆升降評與目標價變動的明細，無法確認個別券商動作。
- WebSearch 找到的近期動作（日期來源可信度不一）：
  - Oppenheimer 於 2026-11-09 由 Perform 升為 Outperform。
  - William Blair 升評為 Outperform，未給目標價（日期不明）。
  - Erste Group 於 2026-11-27 由 Buy 降為 Hold，理由是估值偏高。
  - BofA 目標價來源說法互相矛盾：一說由 $650 升至 $700，另一說 12-14 降至 $550。Rosenblatt 於 12-14 維持 Buy、目標 $700。
  - 一篇 TIKR 文章稱 53 位覆蓋分析師的共識目標價約 $659，區間 $525 至 $1,250（日期與來源不明）。
- 判讀：評等結構偏多，但目標價資料互相矛盾，需以即時分析師頁面再核對。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：**無法取得**（連線遭阻擋）。WebSearch 找不到 2026-12 的 r/wallstreetbets 討論，僅有 2025 年的摘要，例如 Yahoo 稱 AMD 是 WSB 上對沖基金偏好的標的。
- StockTwits / X：**無法取得** StockTwits 串流。WebSearch 找到一則 StockTwits 文章，指 retail 情緒曾達 94/100（「extremely bullish」），但日期不明。另有 AltIndex 給出 70/100，同樣無日期。
- 聲量（定性）：無可量化的 2026-12 提及次數。
- 主要主題（依 WebSearch 摘要，多為近期或舊資料）：
  - 多頭：AI 資料中心與 AI 加速器的成長敘事，以及與 NVDA 相比的估值與市占機會。
  - 空頭：估值過高（Michael Burry 稱 AMD 是「too expensive as eternal alternative」）、AI 支出預期，以及 NVDA 相關的波動。
- 價格脈絡（單一來源，需謹慎）：Admiral Markets 稱 2026-12-08 收盤 $418.96，較 2026-10-06 盤中歷史高點 $658.52 回落約 36%。Insider 交易價格區間 $410 至 $420（12-15）與此一致。

## Insider activity

Net 6mo（2026-06-23 至 2026-12-23）：**$0 buys，約 $182.7M sells**（18 筆市場賣出，未含 $0 的 gift 與標示為 null 的行權或稅務扣繳類紀錄）。

| 人員 | 職位 | 賣出金額（M USD） | 備註 |
|---|---|---|---|
| Lisa Su | CEO | 107.3 | 2026-08-18、08-18（小計）、09-10（$48.1M，約 95,000 股）、11-16（$35.5M，70,000 股）、12-15（$16.4M，40,000 股） |
| Forrest Norrod | Officer | 35.2 | 多筆，含行權後賣出（期權 strike 84.85） |
| Mark Papermaster | CTO | 20.7 | 08-20（$13.6M）為最大單筆之一 |
| Jean Hu | CFO | 7.1 | 08-25，15,000 股 |
| Paul Grasby | Officer | 10.9 | 含 08-17 的 $7.7M |
| Ava Hahn | General Counsel | 1.5 | 小額 |
| 董事 | Director | 0 | 此期間無市場賣出（Denzel 2026-06-02 為窗口外） |

- 重點：CEO 在窗口內占賣出總額約 59%，且連續多次在 $400 至 $520 區間賣出。
- 其他：多筆以「Conversion of Exercise」行權後立即賣出，部分屬例行出售，不必然代表看空。
- 無法確認是否為 10b5-1 預設計畫，此點需以 SEC Form 4 核對。
- 公司股東結構：內部人持股 0.44%，機構持股 75.3%，機構家數 5,282。機構集中度屬高，但本次工具只提供單一時點快照，無法判讀季度趨勢。

## Net sentiment score

- **分析師面：偏多（Bullish），信心中高。** 買進占比 87%，Hold 由 11 降至 7，但目標價來源互相矛盾。
- **內部人面：偏空（Bearish），信心中。** 6 個月約 $182.7M 賣出、零買進，CEO 為主要賣方。內部人賣出的預測力通常較弱，需與股價脈絡一併看。
- **散戶面：無法判定（資料不足），信心低。** Reddit 與 StockTwits 皆不可用，僅有舊的或無日期的 WebSearch 摘要，整體偏向 AI 敘事看多但對估值分歧。
- **綜合：中性偏空（Neutral-to-Bearish），信心低至中。** 分析師偏多與內部人大量賣出並存，散戶資料缺失使綜合判讀的可靠度受限。

**Divergence flag：是（分析師與內部人方向相反）。** 分析師評等偏多，但內部人在 $400 至 $520 區間持續賣出。散戶面無法確認，故無法判定是否三方背離。

資料缺口與後續建議：
1. Reddit 與 StockTwits 需待 session 網路白名單開通後再補。
2. 需要逐筆分析師升降評與目標價明細，建議以即時分析師頁面核對 BofA 目標價矛盾。
3. 需以 SEC Form 4 確認 CEO 大額賣出是否屬 10b5-1 計畫。

本報告僅呈現情緒與共識面資料，不含交易建議。

SENTIMENT REPORT COMPLETE
