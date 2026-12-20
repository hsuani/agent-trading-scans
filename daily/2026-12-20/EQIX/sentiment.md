# Sentiment — EQIX as of 2026-12-20

資料可得性說明: Reddit (r/wallstreetbets、r/stocks) 的 JSON 端點被封鎖 (WebFetch 回報無法連線 www.reddit.com)；StockTwits API 無法解析 (api.stocktwits.com DNS 失敗，需於 session 網路設定中允許)。本報告的散戶面資料僅來自 WebSearch 的間接結果，置信度低。

## Analyst consensus

截至 2026-12-20 (yf rec_summary，共 33 位分析師): 7 Strong Buy / 22 Buy / 4 Hold / 0 Sell / 0 Strong Sell，即 29 買進、4 持有、0 賣出。

近四個月趨勢 (yf recommendations，單位為家數):

| 期間 | Strong Buy | Buy | Hold | Sell | 買進合計 |
|---|---|---|---|---|---|
| 本期 (0m) | 7 | 22 | 4 | 0 | 29 |
| -1m | 6 | 23 | 5 | 0 | 29 |
| -2m | 6 | 24 | 5 | 0 | 30 |
| -3m | 5 | 23 | 6 | 0 | 28 |

Recent moves: 工具回傳的是評等家數彙總，沒有逐筆升降評等紀錄，因此無法列出具體 upgrade / downgrade 事件。近三個月持有評等由 6 家降至 4 家，屬於小幅向買方集中，沒有任何賣出評等出現。

目標價: yf 工具未提供目標價欄位。WebSearch 找到的 Benzinga 頁面 (日期不明) 顯示平均目標價約 $1,151、最高 $1,350，這個數字日期無法確認，僅供參考。

## Retail social

- Reddit: 無法取得 r/wallstreetbets 與 r/stocks 的貼文 (端點封鎖)。WebSearch 找到的第三方提及追蹤站點顯示 EQIX 在 Reddit 近 7 天提及約 45 次、較前 7 天增加約 96%，但樣本貼文多來自 r/datacenter，並非 wallstreetbets。此數字來源為聚合站，日期與計算方式未驗證。
- StockTwits / X: StockTwits 無法存取。WebSearch 未找到可核對日期的 X 貼文或散戶看多/看空比例。
- 提及量: 相對於歷史基準無法量化。僅有的一個追蹤站點指向近期提及上升，但樣本太少，不足以判定為散戶過熱。
- 散戶傾向: 無法可靠判定。第三方 AI 摘要提到社群情緒偏正面，主要題材為 AI 工作負載與資料中心需求，但這是聚合摘要，不是原始貼文，故不採信為散戶面證據。
- Themes: AI 基礎設施與資料中心需求 (主要正面題材)；估值與負債水準 (MarketScreener 所列的弱點，屬機構面而非散戶面)。

## Insider activity

Net 6mo (2026-06-20 至 2026-12-20): 買進 $0M，賣出約 $5.46M (9 筆、4 位內部人)。

注意: 工具輸出單位為 USD，上表以 M 表示。

Notable:
- Christopher B. Paisley (董事): 2026-08-03 賣出約 $4.08M (4,000 股，@ $1,019.28)，為期間內最大單筆。
- Kurt Pletcher (Officer): 2026-08-20、11-06、11-16、12-02 共四筆小額賣出，合計約 $0.62M。
- Michael Shane Paladin (Officer): 2026-09-02、09-04 共約 $0.52M。
- F. Abdel Raouf (Officer): 2026-12-02 賣出約 $0.16M (價格區間 $1,001.79–$1,021.17)。
- 執行長 Adaire Fox-Martin 與財務長 Keith Taylor 的最近一次賣出分別在 2026-06-02 與 2026-03-12，都在本期間之外。

脈絡: 2026-01 至 2026-03 有大規模集中賣出 (Fox-Martin、Taylor、Meyers 等多位高階主管與董事)，價格約 $800–$970；期間內 (2026-06 之後) 的賣出價格約 $1,000–$1,100。在股價走高時出脫，但期間內沒有任何買進交易。工具無法判斷這些交易是否屬於預先排定的 10b5-1 計畫。

另一來源 (Quiver Quantitative，經 WebSearch) 聲稱 6 個月內內部人交易 120 筆、全為賣出，這與 yf 逐筆資料的筆數差異很大，可能是計算定義不同 (含選擇權行權與股份贈與等)，未能核對，本報告以 yf 逐筆資料為準。

## Ownership shifts

- 內部人持股: 約 0.29% (yf major_holders)。
- 機構持股: 工具回傳 institutionsPercentHeld 為 101.0%，超過 100%，應為計算重複所致，不宜直接解讀為機構持股比例。機構家數 1,999。
- 趨勢: 工具只給單一時點快照，無法判斷機構集中度的變化方向。

## Net sentiment score

Composite: 偏多 (bullish-leaning)，置信度中低。

- 分析師面: 偏多，置信度中高 (29/33 買進、0 賣出，且持有評等近期減少)。
- 內部人面: 偏空或中性，置信度中 (6 個月賣出約 $5.46M、零買進，但集中在股價高位，且無法排除預定交易計畫)。
- 散戶面: 無法判定，置信度低 (Reddit、StockTwits 皆無資料，唯一數字來源為未驗證的聚合站)。

Divergence flag: 是 (內部人面與分析師面方向相反)。散戶面目前無足夠資料判斷，因此無法確認是否也出現散戶與分析師的背離。內部人賣出與分析師買進的背離在資料上是明確的，但其資訊價值取決於賣出是否為計畫性交易，此點無法由現有資料確認。

資料缺口: StockTwits 與 Reddit 原始貼文、目標價逐筆變動、機構持股變化趨勢、分析師逐筆升降評等紀錄。若後續 session 允許 api.stocktwits.com 與 reddit.com，建議補抓後再更新本報告。

SENTIMENT REPORT COMPLETE
