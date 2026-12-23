# Sentiment — 3231.TW (緯創 Wistron) as of 2026-12-24

> 資料說明: 系統日期為 2026-12-23，本報告依任務指定之分析日 2026-12-24 撰寫。yfinance 相關端點因代理 (agent-proxy) 403 而改用快取或回傳空值，部分欄位標示為 DATA_UNAVAILABLE。Reddit 與 StockTwits 依任務指定未抓取，散戶情緒改以 WebSearch 結果代替，樣本不足。

## Analyst consensus

| 指標 | 數值 |
|---|---|
| 目前評等 (0m) | Strong Buy 5 / Buy 11 / Hold 1 / Sell 0 / Strong Sell 0 (合計 17) |
| %BUY (Strong Buy + Buy) | 16 / 17 ≈ 94.1% |
| 一個月前 (-1m) | 5 SB / 11 B / 0 H / 0 S (合計 16)，%BUY 100% |
| 三個月前 (-3m) | 6 SB / 11 B / 0 H / 0 S (合計 17)，%BUY 100% |

近期變化: 過去三個月評等分布幾乎未變。%BUY 由 100% 降至約 94%，原因是 1 家分析師由 Buy 或 Strong Buy 轉為 Hold (-3m 的 Strong Buy 6 家降為 5 家，0m 出現 1 家 Hold)。未取得個別升降評等紀錄 (`recommendations` 本次未回傳)，無法判斷是升評或降評。

目標價 (WebSearch 聚合頁，日期不一，僅供參考，未經交叉驗證):
- 平均 12 個月目標價約 217 TWD，最高 400 TWD、最低 145 TWD (某一快照)
- 另一頁平均目標價約 254 TWD
- Nasdaq 報導目標價上調 12.89% 至約 200.94 TWD (日期不明)

目標價各來源差異大，不能作為單一基準。

## Institutional flow

- 機構持股比例 (institutionsPercentHeld): 34.45%
- 流通股機構持股比例 (institutionsFloatPercentHeld): 36.18%
- 機構持有人數: 260
- 內部人持股比例 (insidersPercentHeld): 4.77%

inst_holders 明細表回傳空值，無法判斷前十大機構名單與增減。本次只有單期快照，**無法判斷機構持股趨勢是增加或減少**，標示為 DATA_UNAVAILABLE (趨勢)。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 任務指定以 WebSearch 取代，未抓取原始貼文。DATA_UNAVAILABLE
- StockTwits: 未抓取。DATA_UNAVAILABLE
- X / 新聞聊天 (WebSearch): 搜尋結果以行情與分析師頁面為主，缺少可辨識的散戶貼文。聲量高低無法量化，DATA_UNAVAILABLE (聲量)
- 技術面頁面 (investing.com 均線訊號) 多數顯示 Sell，一頁為 Strong Sell，另一頁為 Neutral。各頁日期不同，不能當成同一時點的情緒證據。
- 股價報價不一致: 不同頁面顯示約 134.5 至 189.5 TWD，無法確認當前價位。

散戶語氣: **無法判定** (資料不足)。

Themes (由 WebSearch 聚合頁面推得，樣本極少):
- 基本面預估上修: Simply Wall St 頁面顯示 2026 年營收預估由 NT$2.88 兆上修至 NT$3.30 兆 (約 33,000 億)，EPS 預估由 NT$12.82 上修至 NT$13.53
- 財報時程: Quartr 列出 Q3 2026 財報摘要 (日期 2026-12-03)，但內容未能取得。investing.com 另列 2026-11-18 為下次財報，已早於分析日，該頁資料過時

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`insider` 端點回傳空陣列 (且 cookie/crumb 取得失敗)，無法區分「過去六個月無申報交易」與「資料未取得」，本報告不以零交易作結論。

Notable: 無可用資料。

## Net sentiment score

**Composite: 偏多 (bullish)，信心低。**

- 分析師面: 偏多，信心中。%BUY 約 94%，評等幾乎全數為買入，但目標價區間分散，且近期有 1 家降為 Hold。
- 散戶面: 無法判定 (DATA_UNAVAILABLE)。
- 內部人面: 無法判定 (DATA_UNAVAILABLE)。
- 機構面: 僅有靜態持股比例，無趨勢資料，中性。
- 技術面 (非本報告範圍，僅作為對照): 均線多數為 Sell，與分析師偏多方向不一致。

**Divergence flag: 無法判定 (no)。** 散戶語氣資料不足，無法比較其與分析師傾向是否相反。若後續取得可靠的散戶資料，應再檢查分歧。

## 資料缺口與後續建議

1. yfinance 的 `recommendations` (逐筆評等變化)、`insider` 與 `inst_holders` 在代理環境下無法取得，需於可連線環境重跑以確認升降評與內部人交易。
2. 散戶情緒缺 Reddit / StockTwits 原始資料，建議於允許的環境補抓。
3. 股價與目標價來源不一致，需以證交所或券商報價核對。

Sources (WebSearch 聚合頁，僅作線索):
- https://stockanalysis.com/quote/tpe/3231/forecast/
- https://www.nasdaq.com/articles/wistron-twse-3231-price-target-increased-1289-20094
- https://simplywall.st/ja/stocks/tw/tech/twse-3231/wistron-shares
- https://quartr.com/events/wistron-corporation-3231-q3-2026_F9KMRuOx
- https://uk.investing.com/equities/wistron-corp-technical

---

摘要: 3231.TW 分析師 %BUY 約 94% (16/17)，近三個月僅 1 家降為 Hold，綜合情緒偏多但信心低；散戶與內部人資料 DATA_UNAVAILABLE，機構持股趨勢無法判斷。

SENTIMENT REPORT COMPLETE
