# Sentiment — VRT as of 2026-12-30

## Analyst consensus
32 家覆蓋：4 strong buy / 23 buy / 5 hold / 0 sell / 0 strong sell（買進評級占 84%，無賣出評級）。

近四個期間趨勢（yf rec_summary）：

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 0m（本期） | 4 | 23 | 5 | 0 | 32 |
| -1m | 4 | 23 | 5 | 0 | 32 |
| -2m | 3 | 23 | 4 | 0 | 30 |
| -3m | 3 | 22 | 4 | 0 | 29 |

Recent moves:
- 評級變動逐筆紀錄：DATA_UNAVAILABLE（yf recommendations 僅回傳期間彙總，無 firm / action 欄位）。
- Baird 由 Outperform 下調至 Neutral，目標價由 320 下調至 200 美元，日期約為 2026-11-23（WebSearch 來源：TIKR 報導；tool 無法獨立確認）。這筆調整與 hold 數增加的時間點大致吻合。
- 目標價平均值：約 333 美元（TIKR 引述，覆蓋家數與 Stocktwits / Koyfin 引述不一致，約 25 至 31 家，未能校驗）。
- 分析師整體仍偏多，但 Baird 的理由是 AI 資料中心需求情緒，而非本身財報，市場敘事偏空。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 JSON 端點皆無法存取（WebFetch 被擋），未取得任何討論串與樣本數。
- StockTwits / X：StockTwits API 無法解析（api.stocktwits.com 不在允許網域），未取得 bullish / bearish 標記比例。WebSearch 僅找到新聞轉載，未找到可定期日期的散戶情緒數據。
- 新聞面代表性標題（≤15 字引用）：「Wall Of Worry Is Too High」（Baird 報導標題），以及 Stocktwits 報導引述的「buyers' strike」。
- 散戶聲量（mention volume vs 基準）：DATA_UNAVAILABLE。
- 散戶傾向：無法直接判定。依新聞敘事偏謹慎（買方罷買論），但缺乏原始散戶貼文佐證，僅列為低信心參考。
- Themes（來自新聞面，非散戶原文）：
  1. AI 資料中心需求與投資人情緒是否降溫（Baird「buyers' strike」論點）。
  2. 股價自 5 月高點回落約 51%（TIKR 引述），估值與回檔幅度是討論焦點。
  3. 財報強勁（Q3 營收約 4.31B USD，年增 61%；有機訂單翻倍以上）但管理層停止揭露訂單數據，移除了多方原本仰賴的指標。
  4. 2026 EPS 指引上修。

## Insider activity
Net 6mo（2026-06-30 至 2026-12-30）：open-market 買進 0 USD；賣出約 23.5M USD（yf 逐筆加總）。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（M USD） | 備註 |
|---|---|---|---|---|---|---|
| 2026-12-23 | ANAND SANGHI | Officer | Sale 約 178.74–186.40 | 107,591 | 19.7 | 同日行使選擇權 107,591 股（12.05–20.93），屬 exercise-and-sell |
| 2026-09-01 | EDWARD MONSER | Director | Sale 約 249.43–256.36 | 15,287 | 3.9 | 同日行使選擇權 15,287 股（11.50），屬 exercise-and-sell |
| 2026-09-08 | GIORDANO ALBERTAZZI | CEO | Stock Gift | 118,523 | 0 | 贈與，非市場賣出 |
| 2026-10-05 | MICHAEL RESHA | Officer | Stock Award | 3,193 | 0.8 | 授予，非市場交易 |

Notable: CEO ALBERTAZZI 在 6 個月內無公開市場買賣，僅有贈與與獎勵股。6 個月內賣出皆來自 Director / Officer 的選擇權行使後賣出，淨持股變動近乎為零。CFO CHAMBERLIN 與 CTO 在窗口內僅有獎勵股。

判讀：賣出金額看似可觀，但兩筆主要交易皆伴隨等量選擇權行使，對淨部位影響有限，偏空訊號強度低。窗口內無內部人公開市場買進，中性偏空的弱訊號。

Ownership shifts: 機構持股 83.9%，內部人持股 0.25%，機構家數 2,675。機構持股趨勢（季度變化）：DATA_UNAVAILABLE（僅取得當期快照）。

## Net sentiment score
Composite: **中性偏多**（信心：中等偏低）

- 分析師面：偏多（信心高）。84% 買進，0 賣出，但 Baird 降評與 hold 增加顯示邊際動能轉弱。
- 內部人面：中性（信心中）。賣出多為行使後賣出，無公開市場買進。
- 散戶面：無法判定（資料缺漏，信心低）。
- 新聞敘事面：偏謹慎（AI 資料中心情緒降溫、買方罷買論），但未取得散戶原文佐證。

Divergence flag: 部分是。分析師共識（偏多）與新聞敘事（謹慎）方向不同；但因缺少散戶原始數據，無法確認散戶傾向是否與分析師相反，故無法做完整的散戶 vs 分析師背離判定。

Data gaps: Reddit、StockTwits 全數不可用；評級逐筆紀錄、機構持股趨勢、散戶聲量缺失。WebSearch 之日期多數不可驗證，對 Baird 降評日期與目標價均值僅作參考。

SENTIMENT REPORT COMPLETE
