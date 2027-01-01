# Sentiment — 6515.TW (穎崴) as of 2027-01-02

> 資料說明:本報告依 `pipeline/tools/yf` 與 WebSearch 整理。Reddit、StockTwits 依指示未以 WebFetch 存取,視為 DATA_UNAVAILABLE。內部人交易資料為 DATA_UNAVAILABLE。2027-01-02 之後的資料未知,未納入。WebSearch 第二組查詢誤中 2368(Gold Circuit Electronics),已排除,不作為 6515.TW 依據。

## Analyst consensus

| 評等 | 家數 |
|---|---|
| Strong Buy | 4 |
| Buy | 8 |
| Hold | 0 |
| Sell | 0 |
| Strong Sell | 0 |

合計 12 家,全數為買進或強力買入(yf rec_summary 與 recommendations 回傳相同數字,三個月份(0m/-1m/-2m)數字完全一致,疑為快照未更新,非逐月變化)。

- 最近升降評等:yf `recommendations` 僅回傳彙總計數,無逐筆升降評事件。DATA_UNAVAILABLE(升降評明細)。
- 目標價(WebSearch 彙整,資料多為 2026 年中前後):
  - 高盛:買進,目標價 15,000 元,由前次調高逾一倍。預估 EPS 2026/2027/2028 為 103.68 / 224.1 / 426.09 元。
  - 花旗:首次給予買進,目標價 10,000 元(由 6,000 元上調),預估測試座營收 2026、2027 年分別年增 146%、87%。
  - investing.com 彙整:12 個月平均目標價約 12,112 元,高點 15,000 元,低點 8,315 元。
  - 另一美系券商以 30 倍本益比估值,EPS 預估 2025–2027 年為 51.4 / 89.2 / 130 元,與高盛假設差異很大。
- 目標價與 EPS 數字來自不同時點與不同機構,未能統一換算驗算。

## Retail social

- Reddit:DATA_UNAVAILABLE(依指示未以 WebFetch 存取 r/wallstreetbets、r/stocks)。
- StockTwits / X:StockTwits DATA_UNAVAILABLE(未以 WebFetch 存取)。X 端以 WebSearch 查詢,未取得可驗證的 2027 年初貼文;僅找到 2026 年中的新聞與券商觀點,無法判斷近期散戶聲量。
- 聲量(相對典型):無法量化,DATA_UNAVAILABLE。
- 新聞面語氣:偏多。媒體報導以「股后」「獲利大噴發」「法人圈最高目標價」等正面標題為主,屬媒體語氣,不等同散戶情緒。
- Themes(依 WebSearch 新聞與法說會摘要,非散戶貼文):
  - AI 測試需求與 SLT 市占提升。
  - 訂單能見度約半年,管理層預期營收續創新高。
  - 自製 pin 產能由 2025 年底每月約 350 萬 pin,預計 2026 年底提升至約 1,000 萬 pin。
  - 2027 年底前陸續開出新產能。
- 風險主題(新聞面):股價波動大、估值偏高、AI 景氣循環與客戶需求集中。
- 代表性語句(新聞標題,≤15 字):「股后穎崴目標價喊到15K」。

## Insider activity

Net 6mo: DATA_UNAVAILABLE(yf `insider` 回傳空陣列,且同次呼叫出現多個 Yahoo 與 cnyes 端點 HTTP 403,無法確認是否真為無交易或資料未取得,故不視為「零交易」)。

Notable: DATA_UNAVAILABLE

## Ownership shifts

- 內部人持股比例:29.35%(yf major_holders,單一快照)。
- 機構持股比例:22.05%;機構占流通股比例:31.21%;機構家數:126。
- 趨勢:DATA_UNAVAILABLE(僅單一時點,無歷史比較,無法判斷集中度變化方向)。

## Net sentiment score

Composite: **偏多(bullish)**,信心中低。

- 分析師面:強烈偏多(12 家全數買進以上,目標價多在現價之上,依 2026 年中資料)。
- 新聞面:偏多。
- 散戶面:DATA_UNAVAILABLE,無法納入評分。
- 內部人面:DATA_UNAVAILABLE,無法納入評分。
- 信心中低的原因:(1) 分析師資料與目標價多為 2026 年中前後,距 DATE 可能已過時;(2) 散戶與內部人資料缺失,評分僅以分析師與新聞為主;(3) 各家 EPS 假設差距大。

Divergence flag: **無法判定**。散戶傾向資料缺失,無法確認是否與分析師傾向相反。

SENTIMENT REPORT COMPLETE
