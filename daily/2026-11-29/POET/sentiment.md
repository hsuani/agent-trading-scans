# Sentiment — POET as of 2026-11-29

**資料完整度: 低。** 本次只取得一則二手網路搜尋摘要,其餘來源皆失敗。以下結論信心很低,不宜單獨作為決策依據。

## 來源狀態

| 來源 | 狀態 |
|---|---|
| yf rec_summary / recommendations | 失敗: Yahoo cookie/crumb 取得時 ConnectionError,回傳空陣列(重試一次仍失敗) |
| yf insider | 失敗: 同上,回傳空陣列 |
| yf major_holders | 失敗: 同上,回傳空陣列 |
| Reddit r/wallstreetbets | 失敗: WebFetch 無法連線 www.reddit.com |
| Reddit r/stocks | 失敗: 同上 |
| StockTwits API | 失敗: api.stocktwits.com DNS 無法解析(session 網路白名單未允許此網域) |
| WebSearch 摘要 | 成功但為二手摘要,未逐一核對原始頁面,來源日期不一 |

## Analyst consensus
無法取得 buy/hold/sell 分布,yf 來源皆為空。

二手摘要提到的訊號(未經核實):
- Stockchase 列出過去一年 1 buy、1 sell,最新評等標示 "DON'T BUY"。
- Benzinga 共識目標價 $6.25。
- 摘要稱 11 月初股價約 $5.07(2026-11-06 收盤),目標價高於現價。
- 一則 StockTwits 新聞標題提到 POET 在 Q3 財報後股價大跌,CEO 提出產能擴增 10 倍目標。
- Earnings Whispers 預覽(11-09)提到股價自上次財報已下跌約 42%。

Recent moves: 無法確認近期升降評等與目標價變動的具體日期與券商。

## Retail social
- Reddit: 無資料(來源被擋)。
- StockTwits / X: StockTwits API 無資料。二手摘要稱 11-16 StockTwits 散戶情緒仍偏多、訊息量大,但此與同一摘要中的股價大跌與情緒「幾乎蒸發」描述互相矛盾,無法判定。
- 散戶聲量相對一般水準: 無法量化。
- Themes(僅能從二手標題推斷): 財報後下跌、產能擴增、AI 光學/矽光子題材、估值與目標價落差。

## Insider activity
Net 6mo: 無法取得 yf 數據。二手來源(TipRanks,近 3 個月)稱內部人賣出約 $0.902M。買入金額與職稱不明,CEO/CFO 是否參與無法確認。此數字為二手資料,未與 SEC Form 4 核對。

## Ownership shifts
二手來源(TipRanks)稱避險基金持股上季減少約 38.9K 股。機構集中度與季度趨勢無法由 major_holders 確認。

## Net sentiment score
Composite: **中性偏空, 信心低**。依據僅為二手摘要中的分歧訊號: 分析師端偏弱(DON'T BUY、Crowd Wisdom 標示 "Very Negative"),股價與財報後走勢偏空,內部人淨賣出,但部分聚合站顯示 blogger 偏多 85%、散戶訊息偏多。

Divergence flag: **不確定(資料不足)**。若二手摘要屬實,散戶與部分聚合情緒偏多、分析師與內部人偏空,則為分歧訊號,但該判斷來源品質低,需以 Reddit、StockTwits、yf 數據重新驗證後才能確認。

## DATA_UNAVAILABLE 備註
yf 分析師/內部人/持股人數據與 Reddit/StockTwits 即時資料本次皆無法取得,以上二手摘要數字僅供參考,信心低。

SENTIMENT REPORT COMPLETE
