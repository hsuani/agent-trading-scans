# Sentiment — ALAB as of 2026-12-27

資料說明：Reddit（r/wallstreetbets、r/stocks）與 StockTwits 依指示視為封鎖，未重試，標記為 DATA_UNAVAILABLE。Yahoo 相關端點有部分 cookie/crumb 取得失敗與代理 403 紀錄，但 yf 工具仍回傳資料，本報告採用 yf 回傳值。新聞與社群語氣僅以 WebSearch 摘要作為代理指標，非直接散戶貼文統計。

## Analyst consensus

28 家覆蓋：**21 買進**（strongBuy 7 + buy 14）/ **7 持有** / **0 賣出**（strongSell 0）。

| 期間 | 買進（含 strongBuy） | 持有 | 賣出 |
|---|---|---|---|
| 目前（0m） | 21 | 7 | 0 |
| -1m | 18 | 7 | 0 |
| -2m | 18 | 8 | 0 |
| -3m | 19 | 7 | 0 |

Recent moves: yf `recommendations` 只回傳彙總家數，沒有逐筆日期的升評／降評紀錄，因此個別升降評 = DATA_UNAVAILABLE。目前買進家數較上月增加 3 家，持有家數穩定，四個期間皆無賣出評等。

第三方摘要（WebSearch，二手來源，未逐一核實原始日期）提及：
- Piper Sandler 首次覆蓋給予 Overweight，目標價 USD 220（摘要稱 12/15）。
- RBC Capital Markets 重申 Outperform，目標價上調至 USD 400。
- 另有 Bank of America（2025 年 12 月 Hold，目標 USD 170）與 Barclays（Equal Weight）等較舊評等，時效性低，不列入當前共識。

目標價歷史序列：DATA_UNAVAILABLE（yf 未提供）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（端點封鎖，未重試）。熱帖樣本與語氣傾向無法取得。
- StockTwits：DATA_UNAVAILABLE（端點封鎖）。
- X／新聞輿情（WebSearch 摘要）：近期新聞標題與分析文章整體偏多，多以「分析師調升／首評買進」與「股價短期大漲」為主題。另有估值與集中度的反方論述，包括約 91 倍本益比、21 倍淨值比，以及單一客戶佔營收約 53% 的集中風險（摘要引述，未核實）。
- 討論量（buzz volume）相對常態：DATA_UNAVAILABLE（缺乏社群計數來源）。
- 散戶語氣：無法直接量化。新聞端語氣偏多，但這不等同散戶情緒。

Themes（依新聞摘要歸納）：
1. AI 基礎設施與連接需求（PCIe／CXL 連接晶片題材）。
2. 分析師首評與目標價上調。
3. 估值偏高與客戶集中風險。
4. 短期大漲後的追高與獲利了結爭論。

## Insider activity

依 yf `insider` 回傳之 Form 4 紀錄，取 Start Date 落在 2026-06-27 至 2026-12-27 之區間（最新一筆為 2026-12-01）。

Net 6mo：**買進 0 筆、USD 0M；賣出合計約 USD 252.7M（16 筆）**。另有董事股票獎勵（2026-10-01，HURLSTON、BARRATT，合計約 USD 0.04M）屬非公開市場交易，不計入買賣。

| 內部人 | 職位 | 賣出筆數 | 賣出金額（USD M） | 備註 |
|---|---|---|---|---|
| ALBA MANUEL | Director（間接持有） | 4 | 132.5 | 主要賣出者，2026-07-01 集中賣出 |
| MOHAN JITENDRA | CEO | 2 | 50.7 | 11-16、08-17 各一筆，疑與 GAJENDRA 列示之交易重複，見下 |
| GAJENDRA SANJAY | President | 2 | 50.7 | 11-16、08-17 各一筆，同上 |
| DYCKERHOFF STEFAN A | Director | 4 | 15.6 | 09-02、08-06、07-01、11-05 |
| MAZZARA PHILIP | General Counsel | 2 | 3.2 | 11-16、08-17 |
| COTA GERMAINE | Officer | 2 | 0.02 | 12-01、11-16 |

Notable:
- CEO MOHAN JITENDRA：2026-11-16（USD 19.85M，約 96,089 股，價格區間 201.90–210.67）與 2026-08-17（USD 30.85M，約 90,630 股，價格區間 333.60–352.11）。
- 交易重複疑慮：yf 列示的 11-16 與 08-17 交易，CEO 與 President（GAJENDRA）的股數、金額、日期完全相同，疑為同一筆交易之聯合申報。若去除重複列示，淨賣出約 USD 202.0M。
- 金額驗算：ALBA 2026-07-01 列示 183,000 股 × 約 USD 280 ≈ USD 51.3M，與工具值 USD 51.26M 相符，金額口徑正確。
- 價格脈絡：2026-07 至 08 的賣出價格約 USD 333–468；2026-11 至 12 約 USD 201–225。賣出時點股價明顯高於近期水準，但本資料無法判斷是否屬於 10b5-1 預定計畫。
- 第三方摘要稱 6 個月內有 226 筆賣出、0 筆買進（Quiver Quantitative，二手）。yf 同期僅 16 筆賣出。兩者口徑不同（可能計入拆分列示或不同申報單位），本報告以 yf 為準，並標示此差異。

## Ownership shifts

依 yf `major_holders`（僅單一快照，無時間序列）：
- 內部人持股：10.13%
- 機構持股：74.35%（流通股口徑 82.73%）
- 機構家數：1,395
- 持股集中度趨勢：DATA_UNAVAILABLE（無歷史快照，無法判斷增減）。

## Net sentiment score

- 分析師：**偏多**（21/28 買進，0 賣出，近一月買進家數增加）。信心：中高。
- 內部人：**偏空傾向**（6 個月約 USD 252.7M 賣出，0 買進；獎勵非市場買入）。信心：中。計畫性賣出很常見，故權重低於一般買進訊號。
- 新聞／社群代理：**偏多但有估值爭議**（WebSearch 摘要）。信心：低。
- 散戶（Reddit／StockTwits）：DATA_UNAVAILABLE。

Composite: **中性偏多**（信心：中低）。分析師評等支持偏多，內部人大額賣出拉低整體，散戶訊號缺失使總分信心受限。

Divergence flag: **是**（就專業群體而言）。分析師 21 家買進、0 賣出，但內部人在同期大量賣出、0 買進，兩者方向相反。散戶與分析師是否背離：無法判定（散戶資料缺失）。

SENTIMENT REPORT COMPLETE
