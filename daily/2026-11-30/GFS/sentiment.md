# Sentiment — GFS (GlobalFoundries) as of 2026-11-30

資料說明：yf 工具取得分析師評等、內部人交易、持股結構資料（cookie/crumb 取得失敗，工具已依規則續行，資料時效未能逐筆驗證）。散戶與社群資料僅以 WebSearch 取得，依任務要求未對財經網站直接 WebFetch。Reddit 與 StockTwits 未取得當期可用資料，視為 soft-fail。

## 關鍵指標

| 指標 | 數值 | 說明 |
|---|---|---|
| Analyst consensus % BUY | 56.5%（13 / 23，strongBuy 3 + buy 10） | 0m 快照，yf rec_summary |
| Analyst 平均評等分數 | 3.61 / 5（0m）；3.70（2 個月前） | strongBuy=5 … strongSell=1，加權平均，下滑 0.09 |
| Institutional flow direction | 無法定論（偏中性，低可信度） | 聚合網站數據互相矛盾，無可靠淨流向 |
| Insider 6mo 淨額（USD） | 淨賣出 約 $1.29M（賣 $1.67M / 買 $0.38M） | 2026-05-30 至 2026-11-30，不含贈與與股票獎勵 |
| Retail 散戶情緒 | 無當期可靠數據（低可信度） | 最近快照為 2026-03 偏多，之後股價大幅回落 |
| 綜合情緒 | 中性偏空（信心：中低） | 見下方「Net sentiment score」 |

## Analyst consensus

yf rec_summary（0m）：23 家機構，strongBuy 3、buy 10、hold 9、sell 0、strongSell 1，即 13 買 / 9 持有 / 1 賣。

近 4 個月趨勢（yf recommendations，僅有各期計數，無逐筆日期）：

| 期間 | strongBuy | buy | hold | sell | strongSell | 總家數 | %BUY | 平均分數 |
|---|---|---|---|---|---|---|---|---|
| -3m | 4 | 9 | 8 | 0 | 1 | 22 | 59.1% | 3.68 |
| -2m | 4 | 10 | 8 | 0 | 1 | 23 | 60.9% | 3.70 |
| -1m | 3 | 10 | 9 | 0 | 1 | 23 | 56.5% | 3.61 |
| 0m | 3 | 10 | 9 | 0 | 1 | 23 | 56.5% | 3.61 |

解讀：約 1 至 2 個月前有一家 strongBuy 降為 hold，其餘結構穩定。整體仍以買進為主，但買進比例有小幅回落。

近期評等動態（WebSearch 結果，日期與來源不一，僅供參考，未能逐一核實）：
- Susquehanna 於 2026-05-06 由 Neutral 升為 Positive（Fintel 記錄）。
- Citi 於 2026-02 由 Buy 降為 Neutral；BofA 降為 Neutral，目標價 $65（前值 $70）。
- Wedbush 於 2025 年末降為 Neutral，目標價 $40。
- 有聚合頁面顯示 Arete 曾升為 Neutral（目標 $37）或 Buy（目標 $95），兩者衝突，日期不明，未採信。
- TipRanks 記錄 Neutral、目標 $58（2026-07）。
- Investing.com 共識為 12 Buy / 9 Hold / 1 Sell，與 yf 家數略有差異，屬不同來源口徑。
- 未找到 2026-11 月內確認的分析師評等變動。

## Retail social

- Reddit：WebSearch 未回傳 r/wallstreetbets 或 r/stocks 相關討論串，無法取樣，tilt 無法判定（soft-fail）。
- StockTwits：最近可得快照為 2026-03，情緒指數約 81/100（極度偏多），訊息量極高，當時與摩根士丹利長期成長評論相關。另有一則日期不明（標示 8 月）的快照顯示偏空，樣本僅 28 則，可信度低。當期 StockTwits 數據未能取得，WebFetch 未使用（財經網站限制）。
- X / 新聞社群：未找到可用的 X 貼文樣本。
- 選擇權與空頭部位（Benzinga 快照，日期不明）：Put/Call 約 0.36（偏多標示）、空單比率約 15%（偏空標示），兩者方向相反，不足以判定。
- Buzz 量：無法與歷史基準定量比較。2026-03 為極高，當期無數據。

Themes（從新聞與快照歸納）：
1. 2027 資本支出指引：2026-11 財報（EPS $0.53 優於 $0.512 預估，營收 $1.899B 優於 $1.89B 預估）後股價下跌超過 8%，市場聚焦於資本支出大幅提高。
2. 紐約 Malta 新廠計畫：獲選營運兩座新晶圓廠，計畫總額最高 $21B，為多頭敘事核心。
3. 半導體族群拋售：2026-11-13 指數約跌 5%，GFS 跌 4.57%，屬族群性波動。
4. 52 週高點回落：股價自 2026-05-26 的 $92.55 高點大幅回落，11-19 內部人賣出價為 $40.81，論者關注估值與趨勢修正。

## Insider activity

視窗：2026-05-30 至 2026-11-30。金額單位 USD（M）。

| 日期 | 內部人 | 職位 | 交易 | 股數 | 價格（USD） | 金額（USD M） |
|---|---|---|---|---|---|---|
| 2026-11-06 | LAZAR JACK R | Director | 公開市場買進 | 10,000 | 38.00 | +0.38 |
| 2026-11-19 | AZAR SAMAK L | Officer | 賣出 | 335 | 40.81 | -0.01 |
| 2026-09-28 | RAMAN PRADHEEPA | Officer | 賣出 | 2,145 | 48.83 | -0.10 |
| 2026-08-18 | RAMAN PRADHEEPA | Officer | 賣出 | 6,760 | 51.12 | -0.35 |
| 2026-07-20 | DORCHAK GLENDA MARY | Director | 賣出 | 4,000 | 58.22 | -0.23 |
| 2026-07-22 | HOGAN MICHAEL JAMES | Officer | 賣出 | 707 | 57.81 | -0.04 |
| 2026-07-09 | HOGAN MICHAEL JAMES | Officer | 賣出 | 2,700 | 65.90–70.90 | -0.18 |
| 2026-06-24 | HOGAN MICHAEL JAMES | Officer | 賣出 | 2,800 | 83.53 | -0.23 |
| 2026-06-10 | HOGAN MICHAEL JAMES | Officer | 賣出 | 2,800 | 75.17 | -0.21 |
| 2026-06-25 | AZAR SAMAK L | Officer | 賣出（代表性小額週期性賣出） | 335 | 87.02 | -0.03 |

以上為代表性交易。AZAR SAMAK L 在視窗內另有約 20 筆 335 至 500 股的小額賣出，頻率接近每週，形態符合預先安排的賣出計畫，但資料未標示 10b5-1 旗標，無法確認。HOGAN MICHAEL JAMES 另有多筆 150 股的贈與（金額 0），不計入金額。VICARI SAMUEL 於 2026-05-11 賣出 8,692 股（$0.66M），位於視窗之外。

彙總：
- 賣出：23 筆，合計約 $1.67M（USD M：1.67）。主要賣方為 Officer 群（AZAR SAMAK L、HOGAN MICHAEL JAMES、RAMAN PRADHEEPA）與 Director DORCHAK GLENDA MARY。
- 買進：1 筆，合計 $0.38M（USD M：0.38），為 Director LAZAR JACK R 於 $38.00 公開市場買進，為視窗內唯一公開市場買進。
- 淨額：約 -$1.29M（USD M：-1.29），淨賣出。
- 解讀：賣出集中於 6 月至 7 月股價 $58 至 $87 區間，之後股價回落，11 月的賣出價約 $40 至 $41，買進價位則為 $38。CEO 與 CFO 在 yf 清單中未見買進，賣出者以 Officer 為主。

## Ownership shifts

yf major_holders（快照，無時間序列）：
- 內部人持股：0.12%
- 機構持股：97.15%（浮動籌碼 97.27%）
- 機構家數：606

聚合網站（WebSearch，數據互相矛盾，僅供參考）：
- Mubadala 被多個來源列為最大持股人，一來源記載約 4.23 億股、價值約 $18.8B（2026-Q1）。
- 2026-Q2 13F 合計數字各站差異極大，一來源記載 444 家、$45.1B，另一來源顯示機構持股比率 100.9%，明顯為計算錯誤。
- 新建倉與清倉家數互相矛盾（Q1 為 87 新建 / 65 清倉；另一來源 Q2 為 109 新建 / 1 清倉）。

判定：yf 無時間序列，無法確認機構持股是增加或減少。聚合來源衝突，不宜採信其淨流向。結論為流向無法定論，偏中性，低可信度。建議以 EDGAR 13F-HR 原始申報核實 Mubadala 及其他大型持股人。

## Net sentiment score

- 分析師面：中等偏多。買進比例 56.5%，平均分數 3.61 / 5，無賣出評等（僅 1 家 strongSell）。但分數近兩個月小幅下滑。
- 內部人面：偏空。6 個月淨賣出約 $1.29M，主要為 Officer 的重複賣出。唯一公開市場買進來自 Director，價位 $38，可視為反向訊號，但規模相對小。
- 散戶面：無當期可靠數據。最近快照（2026-03）為極度偏多，但之後股價大幅回落，情緒是否已逆轉無法確認。
- 綜合：中性偏空（信心：中低）。分析師仍偏多但動能減弱，內部人淨賣出，散戶資料不足。

Divergence flag：部分分歧。分析師偏多與內部人淨賣出方向相反，但散戶 tilt 無法確認，因此無法判定散戶是否與分析師相反。待補充當期 StockTwits 或 Reddit 樣本後再確認。

## 資料缺口與限制

1. Reddit 無可用結果；StockTwits 當期數據缺失（soft-fail）；X 無樣本。
2. yf recommendations 只提供各期計數，無逐筆升降評日期，近期評等變動依賴 WebSearch，日期不一。
3. 聚合網站的機構持股與 13F 數據互相矛盾，流向結論低可信度。
4. 內部人交易未標示 10b5-1 旗標，賣出是否為預定計畫無法確認。
5. 本報告為情緒觀察，不含交易建議。

SENTIMENT REPORT COMPLETE
