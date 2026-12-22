# Sentiment — SNDK as of 2026-12-23

資料來源狀態: yf 工具的 Yahoo cookie/crumb 取得失敗（proxy 對 Yahoo 多個 host 回 403），回傳值可能來自快取，analyst 快照無明確日期。內部人交易最新一筆為 2026-12-04，早於截止日，未見截止日後資料。Reddit 與 StockTwits 依指示未以 WebFetch 直接抓取，改以 WebSearch 取得間接資料，未取得 Reddit 討論串原文樣本，X 亦無可用結果。

## Analyst consensus

25 家分析師: 4 strong buy / 17 buy / 4 hold / 0 sell / 0 strong sell（買方 21 家，占 84%，無賣方評等）。

近月變化（對照 -1m 快照）: strong buy 5→4、hold 3→4、strong sell 0（前前月為 1，-2m 與 -3m 為 1、latest 為 0）。整體為 buy 評等穩定，hold 微增，賣方評等已清空。

`recommendations` 工具回傳的是月度彙總，與 rec_summary 相同，並非個別券商升降評等事件，因此無法列出具名 upgrade / downgrade。目標價變動資料不可得。WebSearch 另見的零散訊息（Barclays 升評、Jefferies 首次給予買進、Citigroup 目標價 $480、Benzinga 平均目標價約 $1,637）日期不明，且 $1,637 疑似未經拆股調整，不採信為現況。第三方彙總另有 13 buy / 5 hold / 1 sell 的數字，與 Yahoo 口徑不一致，以 Yahoo 25 家為主。

最近一筆偏空的分析師論點: 2026-12-14 Bernstein 示警 NAND 與 DRAM 價格可能在 6 到 12 個月內見頂，當日股價因此承壓（來源: unusualwhales 週報）。

## Retail social

- Reddit: WebSearch 未取得 r/wallstreetbets 或 r/stocks 的近期討論串。間接資料: AltIndex 綜合評分 65/100 偏多（方法未驗證）；一則 2026-07 的 247wallst 文章稱 Reddit 討論量低、情緒中性（58 分）；另一聚合頁載有 7 日提及 2,013 次、+24%，但日期不一致。傾向: 資料陳舊，無法判斷 12 月的 Reddit 傾向。
- StockTwits / X: 可見的 StockTwits 讀數多為偏多。最近一筆有日期者為 2026-10-30，拆股公告後散戶情緒轉為 "extremely bullish"，即使股價當日下跌約 9.6%。12 月另有一則 "bullish" 讀數，但日期不明確。拆股前後曾出現 35% 三日急跌的文章，情緒曾短暫轉為 bearish 後又回到偏多，時間點不明。X 無可用資料。
- 聲量: 2026 年上半年（4 月、6 月）討論熱度高；7 月起偏淡；12 月的報導以價格走勢為主，散戶專屬內容少。整體聲量以定性判斷為中等偏低，無法量化。
- 主要主題: AI 記憶體與 NAND 需求、記憶體景氣見頂疑慮（Bernstein）、Micron 財報連動、拆股後估值、納入 Nasdaq-100 後的追價意願、高 beta（TradingView 標示 3.78）。Benzinga 選擇權資料顯示近期 put 交易情緒偏空。
- 散戶代表性標題（短引）: "Retail Traders Debate Whether $1,000 Will Hold"（此文價位與 12 月報導不符，判定為較早期間，不採信為現況）。
- 12 月價格脈絡（僅作情緒背景）: 12/2 約 $87 至 $94；12/7 盤中跌約 12.7%、年初至今仍約 +201%；12/14 單週跌 16.5% 後反彈約 7.7%；12/16 上漲 8.7%；12/18 盤前跌約 5.9%。

## Insider activity

窗口: 2026-06-23 至 2026-12-23（6 個月）。

| 內部人 | 職稱 | 日期 | 性質 | 金額 (USD M) |
|---|---|---|---|---|
| GOECKELER DAVID V | CEO | 2026-09-14 / 09-17 | 賣出（約 67,679 股） | 105.0 |
| ILKBAHAR ALPER | CTO | 2026-09-03 / 11-23 / 11-27 | 賣出 | 8.3 |
| SHEK BERNARD | Officer | 2026-07-01 至 11-02（5 筆） | 賣出 | 7.6 |
| POKORNY MICHAEL | Officer | 2026-11-23 | 賣出 | 2.4 |
| VISOSO LOMELIN LUIS FELIPE | CFO | 2026-09-15 | 賣出 | 1.6 |
| 合計 | | | 賣出 | 124.8 |

Net 6mo: 買入 0 USD M（無公開市場買入）；賣出約 124.8 USD M。其餘為 Stock Award / Grant、Gift 等零現金交易，已排除。ILKBAHAR 2026-08-20 另有一筆 276 股賣出但未提供金額，未計入。

Notable: CEO 於 2026-09-14 與 09-17 合計賣出約 67,679 股，金額約 105.0 USD M，為本窗口最大單一事件。CFO 同月亦有小額賣出。資料未註明是否屬 10b5-1 計畫，無法判斷為預定或自主。

資料核對: 以 2026-09-17 一筆為例，33,841 股 × 區間均價約 1,575 ≈ 53.3 USD M，與回傳值 53.27 USD M 一致。

單位與拆股註記: 工具回傳的股數與價格為拆股前口徑（WebSearch 指稱 2026-10-30 宣布 8-for-1 拆股）。例如 11-02 價格 $1,158 對應拆股後約 $145；11-23 起的價格（約 $78 至 $98）為拆股後口徑。金額欄為現金值，不受影響。

## Ownership shifts

- insidersPercentHeld: 1.08%
- institutionsPercentHeld: 76.97%（float 口徑 77.81%）
- institutionsCount: 2,465
- 最大持股人: Western Digital Corporation，持有 29,863,251 股（>10% 受益人，申報日 2025-02-13，屬舊資料）
- 本工具僅提供單一快照，無歷史持股變動序列，因此無法判斷機構集中度趨勢。

## Net sentiment score

- 分析師: 偏多（信心: 中高）。買方評等占 84%，無賣方評等；近月 hold 增 1 家，賣方評等清空；有 Bernstein 見頂示警。
- 內部人: 偏空（信心: 中）。6 個月內約 124.8 USD M 賣出、無買入，CEO 單次大額賣出；若為 10b5-1 預定計畫則訊號強度下降。
- 散戶: 偏多但資料陳舊（信心: 低）。可用 StockTwits 讀數多為偏多，最新有日期者為 10 月底，12 月無可靠讀數；Reddit 與 X 無法評估。
- 綜合: 中性偏多，信心中低。分析師與散戶方向一致偏多，但內部人淨賣出與之背離，且散戶面資料缺口大。

背離旗標: 否（散戶與分析師方向皆偏多，但散戶資料不足）。另注意: 內部人淨賣出與分析師偏多評等方向相反，此為本報告值得留意的背離。

## 摘要表

| 面向 | 數據（USD 以 M 計） | 傾向 | 信心 |
|---|---|---|---|
| Analyst consensus | 25 家: 4 SB / 17 B / 4 H / 0 S / 0 SS；近月 hold +1、SS 清零；無具名升降評等事件 | 偏多 | 中高 |
| Institutional flow | 機構持股 76.97%（2,465 家）；內部人 1.08%；無歷史趨勢資料；WDC >10% 為 2025 年舊申報 | 中性（無法判斷變動） | 低 |
| Retail sentiment | StockTwits 最新有日期讀數 2026-10-30 為極度偏多；12 月無可靠讀數；Reddit/X 無可用資料；主題為記憶體景氣見頂與估值 | 偏多（資料陳舊） | 低 |
| Insider flow（補充） | 6 個月買入 0 / 賣出 124.8 USD M；CEO 105.0 USD M | 偏空 | 中 |

SENTIMENT REPORT COMPLETE
