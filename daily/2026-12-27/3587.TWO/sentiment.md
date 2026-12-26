# Sentiment — 3587.TWO (閎康) as of 2026-12-27

> 資料品質警示：本次 Yahoo Finance 系列工具（recommendations、rec_summary、insider）因代理伺服器拒絕連線（HTTP 403）回傳空值，屬 DATA_UNAVAILABLE。Reddit 與 StockTwits 無法存取。以下大部分分析師與情緒資訊來自 2026 年上半年的網路報導，時效性不足，無法對應到 2026-12-27 當下狀態。

## Analyst consensus

| 項目 | 數值 | 來源 / 備註 |
|---|---|---|
| 買進 / 持有 / 賣出 | 3 買進 / 數據不足 / 數據不足 | Investing.com 同業頁面顯示共識為「買入」，持有與賣出家數未揭露。yf rec_summary：DATA_UNAVAILABLE |
| 12 個月平均目標價 | 約 365.67 元 | Investing.com，高 450 元、低 300 元 |
| 目標價中位數（FactSet） | 250 元（由 264 元下修，約 -5.3%） | 鉅亨速報引述 FactSet，6 位分析師：5 積極、1 中立、0 保守；高 320 元、低 210 元 |
| 近期升降評等 | DATA_UNAVAILABLE | yf recommendations 回傳空值，網路搜尋未找到可確認日期的升降評等紀錄 |

Recent moves: 最可確認的變動是 FactSet 調查中目標價中位數由 264 元下修至 250 元，幅度約 5%。兩組目標價（約 365 元與約 250 元）差距很大，且來源日期不明，無法判定哪一組代表當前共識。股價快照亦不一致：約 251.5 元（Investing.com，約 2026 年中至晚期），另一來源提及 175 元（日期不明）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 回應「無法從 www.reddit.com 取得」，無法取得貼文樣本與情緒傾向。
- StockTwits / X：StockTwits 回應 DNS 解析失敗（getaddrinfo ENOTFOUND），需在工作階段網路設定中允許 api.stocktwits.com 才能重試。X 側無法取得可靠的貼文樣本。
- 台灣討論區（網路搜尋找到的摘要，非原文）：poorstock.com 股票討論區有 AI 生成的籌碼與技術分析，未標示作者與發文數，僅可作為參考，不可當作散戶情緒指標。
- 聲量（相對量）：DATA_UNAVAILABLE。無法取得提及次數，無法與歷史平均比較。
- 散戶傾向：無法判定（DATA_UNAVAILABLE）。以搜尋到的間接指標看，融資餘額波動明顯，顯示短線資金參與度提高（來源為 2026/04/13 的一則籌碼分析）。
- Themes（自網路報導歸納，非散戶貼文原文）：
  - 矽光子 / CPO 光通訊測試需求：董事長表示前三大光通訊模組廠訂單已到手，預期未來三年營收將翻倍（公司說法，非散戶看法）。
  - 2 奈米與 Rapidus 客戶：報導指出台積電 2 奈米研發與日本 Rapidus 為成長動能。
  - 估值疑慮：本益比約 33 至 38 倍，市淨率約 3 倍，高於板塊中位數，部分報導以此提醒風險。
  - 技術面超賣：2026/07/20 的 AI 技術分析顯示 RSI 約 24.7，MACD 死叉（時效已過，僅供參考）。

## Insider activity

Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空值，網路搜尋未找到 2026 年董監事或大股東買賣申報；正式申報資料應查臺灣公開資訊觀測站 MOPS）。
Notable: DATA_UNAVAILABLE。
Yahoo 持股指標（major_holders，日期不明）：insidersPercentHeld 約 27.2%。此數字包含內部人持股比例，但不是交易資料，無法判斷近 6 個月淨買賣方向。

## Ownership shifts

- 機構持股比例（占總股本）：約 8.5%；占流通股約 11.7%；機構家數 16（yf major_holders，日期不明）。
- 趨勢（過去幾季的增減）：DATA_UNAVAILABLE。只有單一時點快照，無法判定集中度變化方向。
- 網路報導提到外資與投信近期持續買超（2026 年 3 月前後），但沒有可確認的持股變化序列，無法量化。
- 大戶持股：一則籌碼分析指出 1,000 張以上大戶持股約 26%，整體籌碼集中度約 38%（日期約 2026/04，來源為 AI 生成的籌碼分析，僅作參考）。

## 基本面背景（僅供理解情緒來源，非本報告評估重點）

- 2025 年營收約 55.45 億元新臺幣（5.545 十億元，來源為 UDN 報導引述）。
- 2026 年 2 月單月營收約 4.31 億元，年增約 6.4%，稅前獲利年增約 32%（ChinaTimes 報導）。
- 報導中的 5 月單月營收約 5.44 億元，並提到連續三個月創歷史新高（年份未在摘要中確認）。
- 2026 年 EPS 估值約 12 元（UDN 作者估計）；最近一季 EPS 2.24 元，高於預估 2.22 元（Investing.com）。
- 2026 年 3 月因股價達到注意交易標準，公司公告 2 月自結數字，單月 EPS 0.26 元，略低於去年同期。
- 董事會決議買回庫藏股（Goodinfo 頁面提及，日期不明）。

單位說明：營收以新臺幣億元標示。Yahoo 原始數值為新臺幣元，本報告換算為億元（1 億 = 100,000,000）。本報告未取得市值數據，故未計算。

## Net sentiment score

Composite: **偏多（低信心）**。

- 分析師面（中等信心）：偏多。Investing.com 共識為買入，FactSet 中位數目標價雖下修，但 6 位分析師中 5 位仍積極。不過目標價來源數字差距極大，且時效不明。
- 散戶面（無法判定）：Reddit 與 StockTwits 皆不可用，僅有間接資料（融資波動、AI 生成技術分析），不足以形成散戶傾向。
- 內部人面（無資料）：DATA_UNAVAILABLE，無法納入評分。
- 籌碼面（低信心）：外資與投信買超的報導支持偏多，但缺乏可驗證的時間序列。

信心程度：低。主要原因是 Yahoo 與 Reddit、StockTwits 皆無法存取，內部人交易完全缺席，且分析師目標價來源之間的數字差異大、日期不明。

Divergence flag: **無法判定（DATA_UNAVAILABLE）**。散戶傾向資料不可用，無法與分析師傾向比對。若要判斷背離，需先補齊 Reddit 或 StockTwits 資料，或在 MOPS 與 Yahoo 恢復連線後重新執行。

## 資料缺口與後續補查

1. 允許 api.stocktwits.com 與 www.reddit.com 的網路存取後，重新抓取散戶貼文樣本。
2. 恢復 query2.finance.yahoo.com 存取後，重跑 recommendations、rec_summary、insider。
3. 至 MOPS 查詢 2026 年董監事與大股東持股申報，補足內部人淨買賣。
4. 取得 2026-12 當月的 FactSet 或券商目標價，確認 365 元與 250 元哪組為當前共識。
5. 日期對齊：使用者指定 DATE 為 2026-12-27，系統日期為 2026-12-26。本報告依使用者指定日期命名，所引用的網路資料多為 2026 年上半年，需留意時效。

## 來源（WebSearch 結果，僅供參考）

- Investing.com 同業與共識頁面：https://hk.investing.com/equities/materials-analysis-technology-consensus-estimates
- 鉅亨速報 / FactSet 調查：https://tw.stock.yahoo.com/news/%E9%89%85%E4%BA%A8%E9%80%9F%E5%A0%B1-factset-%E6%9C%80%E6%96%B0%E8%AA%BF%E6%9F%A5-%E9%96%8E%E5%BA%B7-3587-041017576.html
- StatementDog 估值頁：https://statementdog.com/analysis/3587
- UDN 估值分析：https://money.udn.com/money/amp/story/5607/9376468
- UDN 2025 年營收與 2026 EPS 估計：https://money.udn.com/money/amp/story/5607/9362469
- ChinaTimes 2026 年 2 月營收報導：https://wantrich.chinatimes.com/news/20260326900647-420101
- 股市討論區（籌碼與技術，AI 生成）：https://poorstock.com/board/3587
- Goodinfo 個股頁：https://goodinfo.tw/tw/StockDetail.asp?STOCK_ID=3587

SENTIMENT REPORT COMPLETE
