# Sentiment — 2344.TW (華邦電) as of 2026-12-31

> 資料說明：本報告以 2026-12-31 為基準日，但執行當下系統日期為 2026-12-30，部分資料可能尚未包含當日變動。Reddit、StockTwits、Yahoo 部分端點因網路限制無法取得，相關欄位已標示。

## Analyst consensus
現況 (rec_summary, 0m)：8 家券商，3 strongBuy / 4 buy / 1 hold / 0 sell / 0 strongSell，買進方向 7/8，無賣出評等。
近 3 個月走勢 (-3m → 0m)：由 8 buy (4 strongBuy + 4 buy) 變為 7 buy + 1 hold，strongBuy 由 4 降為 3，屬於小幅降溫，尚未出現 sell 評等。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m (當月) | 3 | 4 | 1 | 0 | 0 |
| -1m | 3 | 4 | 1 | 0 | 0 |
| -2m | 4 | 4 | 0 | 0 | 0 |
| -3m | 4 | 4 | 0 | 0 | 0 |

- 個別券商升降評與目標價變動：`recommendations` 工具僅回傳彙總計數，未提供逐家事件紀錄，**個別 upgrade/downgrade 與 target price 變動：DATA_UNAVAILABLE**。
- 第三方網路搜尋提到某官股投顧給出強力買進、目標價 285 元，且一家券商估算 2027 年 EPS 可能上看 45 元。此為搜尋摘要轉述，未經交叉驗證，且時間點約為 2026 年 7 月，不代表 12 月最新評等。

## Retail social
- Reddit (r/wallstreetbets, r/stocks)：**WebFetch 被拒絕 (無法連線 reddit.com)，DATA_UNAVAILABLE**。
- StockTwits：**api.stocktwits.com 無法解析 (DNS/網域未允許)，DATA_UNAVAILABLE**。需於 session 網路設定允許該網域後才能重試。
- X / 新聞 / PTT 聊天室 (WebSearch 替代)：搜尋結果未找到 2026 年 12 月的散戶情緒調查。可見資料的時間點分散：
  - 2026 年 7 月前後：部分投資人信心動搖、陸續調節持股，同時有人持續加碼，意見分歧。
  - 2026 年 6 月 PTT 貼文：作者表示對記憶體族群沒有信心，並提到華邦電過去被戲稱為「華崩電」。
  - 2026 年 12 月 11 日盤中跌約 7%，收 101 元 (來源為股市資訊網站頁面，未經獨立核對)。
- 聲量：無法量化與歷史基準比較，**buzz volume：DATA_UNAVAILABLE**。
- 散戶傾向：**混合 (mixed)，證據薄弱，信心低**。
- 代表性觀點 (摘要，非原文)：「記憶體週期何時見頂」「AI 資本支出是否泡沫」「過去被戲稱華崩電，對景氣循環有疑慮」。

### 主要題材 (recurring themes)
1. 記憶體價格與供給是否在 2027 年仍緊俏 (管理層表示供給仍偏緊)。
2. 價格見頂時點與 AI 資本支出是否可持續。
3. 新產能投產與折舊壓力的時程。
4. 歷史上股價循環性大、易受追價與調節影響的疑慮。

## Insider activity
Net 6mo：**DATA_UNAVAILABLE**。`insider` 工具回傳空陣列 (`[]`)，無法區分「期間無申報」與「抓取失敗」，因此不推論為零交易。CEO/CFO 買賣方向無法判定。

## Ownership shifts
快照 (major_holders，無時間序列，趨勢 DATA_UNAVAILABLE)：
- insidersPercentHeld：28.8%
- institutionsPercentHeld：23.6%
- institutionsFloatPercentHeld：33.2%
- institutionsCount：233 家

內部人持股比例高、機構占流通股比例約三分之一，集中度尚屬中等。缺少前期比較，無法判斷機構是增持或減持。

## Net sentiment score
Composite: **偏多 (bullish-leaning)，信心：低 (low)**

依據：
- 分析師面 (權重最高，資料最完整)：7/8 買進、0 賣出，偏多，但近 3 個月 strongBuy 由 4 降為 3，有小幅降溫跡象。
- 散戶面：混合，證據零散且多為 7 月以前資料，無法作為 12 月時點的可靠訊號。
- 內部人面：無資料，不納入計分。
- 機構面：快照顯示機構持股約 1/3 流通股，無趨勢可判讀，不納入計分。

Divergence flag: **無法判定 (no reliable retail read)**。分析師傾向偏多，散戶傾向混合至偏空 (以 6 月 PTT 負面貼文與 12 月跌幅為依據)，表面上可能存在分歧，但散戶樣本不足，不足以標示為明確背離。建議於 Reddit / StockTwits 恢復後重新檢視。

本報告僅呈現情緒資料，不構成交易建議。

SENTIMENT REPORT COMPLETE
