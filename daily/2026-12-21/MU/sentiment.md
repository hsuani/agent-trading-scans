# Sentiment — MU as of 2026-12-21

資料時點說明：分析日為 2026-12-21，今日為 2026-12-20。晚於 2026-12-21 的資訊一律視為未知。部分新聞來源的日期或價位互相矛盾，下文已標示。

## Analyst consensus

yf `rec_summary`（最新期 0m）：9 Strong Buy / 33 Buy / 5 Hold / 0 Sell / 1 Strong Sell，共 48 家。Buy 側（含 Strong Buy）佔 42 家，約 87.5%。

趨勢（近四個快照）：Buy 側家數由 -3m 的 45 家、-2m 的 45 家、-1m 的 44 家，到 0m 為 42 家；Hold 由 3 家升至 5 家；Strong Sell 在 -1m 為 0，0m 為 1。以上顯示共識仍偏多，但評等邊際上略為降溫。

近期評等變動（WebSearch 彙整，屬二手來源，未逐一核對原文）：
- 12/03：Goldman Sachs 升級至 Buy，目標價 $1,100（來源另述由 $1,250 下調），認為近期拋售是進場點，但承認 2028 年需求「仍是重大風險」。
- 12/07：Bernstein 由 Outperform 降為 Market Perform，目標價由 $1,300 降至 $760。其分析師預期 NAND 與 DRAM 價格在 6 至 12 個月內見頂，2028 年回落。
- 12/14：有數家分析師下調目標價，當日股價仍上漲約 2%。
- 12/17 財報後：一則來源提到 BofA 上修 FY2026–FY2028 pro forma EPS 預估，但僅見單一來源，需保守看待。
- 來源提到的共識目標價約 $1,503，但各來源價位彼此不一致（例如 Goldman 稱 53% upside，另一來源稱 45%），本報告無法確認當前股價，目標價數字僅供參考。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次未直接抓取 search.json，未取得原始貼文樣本，無法給出討論量與貼文傾向的實證。
- StockTwits：直接 API 未抓取。WebSearch 摘要提到 12 月初 StockTwits 散戶情緒偏「bearish」，但此為二手描述，且未取得量化數據。
- X / 新聞聊天：以 WebSearch 為主，主要為機構評等新聞與文章，屬媒體觀點而非散戶貼文。
- 討論量：無法與歷史基準比較，定性評為「無法判斷」。
- 主要主題（依新聞標題與文章歸納）：
  - AI 驅動的 HBM / DRAM 需求與 2027 供給偏緊論述（支持多方）
  - 記憶體價格可能於 2027–2028 見頂的疑慮（支持空方，Bernstein 觀點）
  - 股價自 6 月高點回落後的進場時機爭論
  - 財報後情緒修復的討論，但證據有限

## Insider activity

6 個月窗口（2026-06-21 至 2026-12-21）內，yf `insider` 記錄 11 筆，全部為 Sale（Purchase 為 0）。

- 淨額（美元）：Buy 0.00M，Sell 207.85M，淨額 -207.85M。
- 主要賣方：
  - Sanjay Mehrotra（CEO）：約 122.38M（多筆，6/26 至 10/16 區間內多次出售，最新一筆為 2026-08-21）
  - April S. Arnzen（Officer）：約 43.36M（2026-07-01，40,000 股）
  - Scott J. DeBoer（President）：約 25.69M（2026-10-16，28,544 股）
  - Sumit Sadana（Officer）：約 14.01M（2026-08-18）
  - Lynn A. Dugle（Director）：約 1.50M；Scott R. Allen（Officer）約 0.88M；Alexis Bjorlin（Director）約 0.03M
- 註：賣出價格約在 $900 至 $1,190 之間，高於本期間早前部分交易價位。是否為 10b5-1 計畫屬未知，資料未標示。
- 窗口外參考：2026 年初至 4 月有數筆小額買進（Teyin Mark Liu 於 2026-01-14 買進約 $7.8M），因窗口為 6 個月，不列入淨額計算。
- 解讀：6 個月內內部人幾乎只賣不買，CEO 與總裁為主要賣方，這是偏空的內部情緒訊號，但需結合賣出計畫性質判斷。

## Ownership shifts

- 機構持股：79.9%（institutionsFloatPercentHeld 80.2%），機構家數 5,221。
- 內部人持股：0.27%。
- 13F 資料日期為 2026-09-30（最新可得）：
  - BlackRock 9.27%（QoQ +0.02%）
  - Vanguard Capital 6.53%（+0.36%）
  - State Street 4.52%（+2.09%）
  - Invesco 3.22%（+0.21%）
  - FMR, LLC 3.14%（QoQ +32.8%，明顯加碼）
  - Geode 2.50%（+1.95%）
  - Vanguard Portfolio Mgmt 2.20%（+0.98%）
  - JPMorgan 1.98%（-13.2%，明顯減碼）
  - Morgan Stanley 1.76%（+8.0%）
  - Primecap 1.65%（-3.1%）
- 趨勢：前十大持股中多數為指數型與被動型機構小幅增持；主動型資金呈分歧，FMR 加碼、JPMorgan 減碼。整體籌碼集中度穩定，無明顯集中或撤出訊號。

## Net sentiment score

- 分析師面：偏多（Buy 側 87.5%，但評等與目標價邊際下修、Bernstein 降評）。
- 內部人面：偏空（6 個月淨賣 $207.85M，無買進）。
- 機構面：中性偏多（前十大多數增持，FMR 明顯加碼，JPMorgan 減碼）。
- 散戶面：偏空至中性，證據薄弱（僅二手描述 StockTwits 12 月初偏空，Reddit 未取得）。
- 綜合：**中性（neutral），偏多結構但信心中等偏低**。分析師與機構面支持多方，內部人賣出與散戶偏空描述形成反向拉扯。
- 背離旗標：**是**。散戶與內部人偏空方向，與分析師偏多方向相反。此背離具參考價值，但散戶端證據不足，故不宜單獨作為結論。

## Metrics summary

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| Analyst Buy 側（SB+B） | 42 / 48 (87.5%) | 家數，yf 0m |
| Analyst Hold | 5 / 48 | 家數，較 -3m 的 3 增加 |
| Analyst Sell 側（S+SS） | 1 / 48 | 家數（Strong Sell 1） |
| 近期 Bernstein 目標價 | $760（由 $1,300 下調） | USD，12/07 |
| 近期 Goldman 目標價 | $1,100 | USD，12/03 升 Buy |
| 6 個月內部人買進 | 0.00 | USD M |
| 6 個月內部人賣出 | 207.85 | USD M |
| 6 個月內部人淨額 | -207.85 | USD M |
| CEO 6 個月賣出 | 122.38 | USD M |
| 機構持股比例 | 79.9% | 占已發行股數，13F 2026-09-30 |
| 內部人持股比例 | 0.27% | 占已發行股數 |
| 機構家數 | 5,221 | 家 |
| FMR 持股變化（QoQ） | +32.8% | 13F 2026-09-30 |
| JPMorgan 持股變化（QoQ） | -13.2% | 13F 2026-09-30 |
| 散戶情緒 | 偏空／中性（證據弱） | 定性 |
| 綜合情緒 | 中性（信心中等偏低） | 綜合評分 |
| 背離旗標 | 是 | 散戶／內部人 vs 分析師 |

資料限制：yf 之 Yahoo 端點於本環境遭 proxy 拒絕（403），工具退回快取資料；Reddit 與 StockTwits 未直接抓取；WebSearch 來源的價位與日期有矛盾，未能確認當前股價。

SENTIMENT REPORT COMPLETE
