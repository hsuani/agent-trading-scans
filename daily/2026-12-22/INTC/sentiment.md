# Sentiment — INTC as of 2026-12-22

資料狀態：部分可用（PARTIAL）。Reddit / StockTwits 直接抓取被 egress proxy 擋下，社群面只能靠 WebSearch 摘要，多數為 2026 年初或 11 月的舊資料；yf 即時分析師與 Yahoo 端點被擋，分析師與內部人資料來自 repo cache 的 yf 工具輸出。

## Analyst consensus
目前 rec_summary（48 位分析師）：2 strong buy / 12 buy / 33 hold / 1 sell / 0 strong sell。
買進側（含 strong buy）14 位，約 29%；持有 33 位，約 69%；賣出側 1 位，約 2%。
近四個月趨勢：buy 側由 -3m 的 15 位（14 buy + 1 strong buy）降至目前 14 位，hold 由 32 位升至 33 位，sell 側從 -3m 的 2 位（1 sell + 1 strong sell）降至 1 位。整體仍是 Hold 主導，評級小幅向持有集中。

| 欄位 | 數值 | 來源 |
|---|---|---|
| 共識評等 | Hold | WebSearch（StockAnalysis / S&P Global 轉引）|
| 平均目標價 | 約 88.71 USD | WebSearch（同上，未與 yf 交叉驗證）|
| 12/04 股價參考 | 約 58.51 USD | WebSearch（Motley Fool）|
| 12/11 收盤 | 約 54.65 USD | WebSearch（StockAnalysis）|
| 12/15 股價參考 | 約 52.05 USD | WebSearch（24/7 Wall St.）|

近期評等動作：
- RBC Capital 維持 Hold，目標價 75 USD（2026-11-10，WebSearch 轉引）。
- GF Securities 將目標價由 120 下調至 103 USD，維持評等（日期不明）。
- JP Morgan 於 2026-10 升評（WebSearch 轉引 Motley Fool，未見原文）。
- Bank of America 由 Underperform 升至 Buy、目標 135 USD（日期不明，未能確認）。
- HSBC 目標價 200 USD（2026-07 轉引）與 12 月共識明顯不一致，列為待核實，未計入判斷。
- 注意：yf recommendations 工具本次只回傳四期彙總，沒有逐筆評等變動明細，因此無法逐筆核對升降評。上述動作多來自 WebSearch 摘要，日期與數字的可靠度低。

## Retail social
- Reddit：直接抓取被擋（403）。WebSearch 摘要指出一則 2026-11-02 前後的看空貼文獲得 3,184 upvotes、122 留言，是該批股票中 Reddit 討論最集中的一檔，傾向偏空。這是目前唯一接近 12 月的社群訊號，但來源為二手摘要，不是 12 月原始貼文。
- StockTwits / X：StockTwits 直接抓取被擋。WebSearch 找到的 StockTwits 文章多為 2026 年 1 至 3 月，當時散戶情緒偏多（多篇標題為「Retail Traders Feel Selloff Is Overdone」「Undervalued」），與 12 月的股價走弱脫節，時效性不足。12 月 X 與社群資料未取得。
- AltIndex 聚合情緒分數 66/100（偏多），但頁面未標示日期，且註明近期較 30 日均值轉弱。
- 討論量（buzz volume）：無法量化。只能定性判斷：11 月前後曾出現集中討論，12 月缺乏可靠樣本，無法與常態比較。
- 主題（依摘要）：
  - 「跌幅有上限」：散戶認為政府持股或政策支持使下檔受限（"capped by Uncle Sam" 類說法）。
  - 「轉型重估」：部分散戶視 Intel 為被低估的轉型標的。
  - 「懷疑派」：對 Q4 財報後的回檔與執行力存疑，認為仍需再確認。

## Insider activity
資料窗口：2026-06-22 至 2026-12-22（近 6 個月）。金額單位 USD，以 M 表示。

| 日期 | 姓名 | 職稱 | 類型 | 股數 | 金額（M USD）|
|---|---|---|---|---|---|
| 2026-08-11 | TAN LIP-BU | CEO | 公開市場買進 @ 95.00 | 105,263 | 10.00 |
| 2026-11-02 | TAN LIP-BU | CEO | 公開市場買進 @ 64.73 | 150,000 | 9.71 |
| 2026-06-01 | ZINSNER DAVID A | CFO | 無金額（D 代碼，多為稅務扣繳或歸屬，未計入）| 37,015 | — |
| 2026-07-30 | CHANDRASEKARAN NAGASUBRAMANIYAN | CTO | 無金額（D 代碼）| 33,007 | — |
| 2026-10-30 | CHANDRASEKARAN NAGASUBRAMANIYAN | COO | 無金額（D 代碼）| 179,698 | — |

Net 6mo：買進約 19.7M USD（全部為 CEO 公開市場買進），賣出 0 USD（視窗內無有金額的公開市場賣出）。
補充：窗口外仍有 2026-05-01 MILLER BOISE APRIL 賣出約 4.0M USD，以及 2026-05-29 CHANDRASEKARAN 賣出約 2.49M USD，不計入本期淨額，但可作為背景。董事於 2026-05-07 有多筆無金額的 D 代碼交易，多為例行歸屬。

解讀：CEO 在 8 月（95.00）與 11 月（64.73）兩次以現金買進，且第二次價格低於第一次，屬於在回檔中加碼，是本期最明確的內部人訊號，偏多。CFO 與其他高階主管除例行歸屬外無公開市場買進或賣出。

## Ownership shifts
- 內部人持股：約 12.9%。
- 機構持股：約 69.1%（float 口徑約 79.3%），機構數 4,552 家。
- 趨勢：yf 只提供單一時點快照，無法判斷機構持股近期是增是減。此項標示為資料不足。

## Net sentiment score
- 分析師面：中性偏謹慎（Hold 佔 69%，Buy 側 29%，目標價平均高於現價但 12 月股價走弱）。
- 內部人面：偏多（CEO 近 6 個月約 19.7M USD 買進，無公開市場賣出）。
- 散戶面：中性偏空但資料陳舊（11 月看空訊號較集中；多數偏多情緒來自 1 至 3 月，已過時）。
- 綜合：中性（neutral），信心低。內部人買進支撐偏多，但分析師以持有為主、散戶資料時效不足，無法形成強方向。

Divergence flag：部分分歧（低信心）。散戶最近一次可見的訊號偏空，分析師多數持有，兩者方向相近而非明顯相反；內部人買進與散戶偏空有潛在分歧，但散戶樣本太舊，不足以下定論。

## Data gaps
- Reddit、StockTwits 直接抓取被擋，社群資料為二手摘要。
- 12 月散戶情緒與討論量未取得，DATA_UNAVAILABLE（12 月部分）。
- 逐筆評等變動、升降評日期無法由 yf 取得，部分來自 WebSearch 且未交叉驗證。
- 機構持股時間序列無法取得。
- 股價參考數字在不同來源間略有差異（52 至 58.5 USD），使用時請以即時報價為準。

SENTIMENT REPORT COMPLETE
