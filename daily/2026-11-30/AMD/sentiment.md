# Sentiment — AMD as of 2026-11-30

## Analyst consensus
54 家覆蓋：6 strongBuy / 42 buy / 6 hold / 0 sell / 0 strongSell（Buy 側 48 家，佔 89%；Sell 側 0）。

| 期間 | strongBuy | buy | hold | sell | Buy 側合計 |
|---|---|---|---|---|---|
| 本期 (0m) | 6 | 42 | 6 | 0 | 48 |
| -1m | 5 | 39 | 11 | 0 | 44 |
| -2m | 5 | 40 | 11 | 0 | 45 |
| -3m | 4 | 40 | 11 | 0 | 44 |

Recent moves: 本月 hold 由 11 降至 6、Buy 側由 44 增至 48，顯示約 5 家由 hold 轉向買進，評等趨勢明顯上調。工具只提供家數彙總，無個別券商升降評與目標價明細，無法逐家核對。WebSearch 所見 Oppenheimer 於 11/9 升評至 Outperform、目標價 600 美元（來源為二手新聞，未經官方原文核對）。另一則來源的「32 Strong Buy / 11 Hold」為無日期文章，與工具數字不一致，已捨棄。

## Retail social
- Reddit：r/wallstreetbets 與 r/stocks 兩個 JSON 端點 WebFetch 皆失敗（站點不可達），curl 亦無回應。本節無原始貼文樣本，**軟失敗**。
- StockTwits：`api.stocktwits.com` DNS 解析失敗（session 網路未允許該網域），**軟失敗**。需於 session 網路設定允許該網域後方可補抓。
- StockTwits / X 替代來源（WebSearch 二手彙整）：11/12 前後 StockTwits 情緒指標落在「extremely bullish」區間，訊息量高；年初至今股價漲幅超過 147%。此為聚合站點轉述，非本人抓取，可信度中等。
- 近期 AMD 股價在 11/13 因 NVDA 領導層疑慮及半導體族群拉回，單日跌約 10% 至 527.52 美元（二手來源）。聲量高、情緒偏多，但缺乏可量化的提及次數與基準，**聲量僅能定性描述為高於一般水準**。
- Themes（來自二手彙整，未能逐篇驗證）：
  - 看多主軸：AI 加速器與資料中心成長；NVDA 競爭者定位；分析師普遍看多。
  - 看空主軸：本益比偏高（trailing 約 156 倍），估值是主要空方論點；內部人高檔賣股。
  - 雜音：財報超預期但市場反應打折，市場關注分部表現。
- 零售傾向：偏多（bullish），僅依二手來源判斷，信心中等偏低。

## Insider activity
統計窗口：2026-05-30 至 2026-11-30（6 個月）。只計公開市場 Sale（Value 為現金金額）；排除 Stock Gift（0 元）、Conversion of Exercise（選擇權行使，非現金賣出）、以及 Value 為空的稅務代扣類紀錄。

**Net 6mo：$0.00 買入 / $225.2M 賣出（淨賣出約 $225.2M，約 0.23B 美元）。** 本窗口內無公開市場買進紀錄。

| 內部人 | 職位 | 6mo 賣出 (M USD) |
|---|---|---|
| Lisa T. Su | CEO | 148.4 |
| Forrest E. Norrod | Officer | 31.0 |
| Mark D. Papermaster | CTO | 23.9 |
| Paul D. Grasby | Officer | 7.7 |
| Jean X. Hu | CFO | 7.1 |
| Nora M. Denzel | Director | 5.5 |
| Ava M. Hahn | General Counsel | 1.5 |

Notable：
- Lisa Su（CEO）：11/16 賣出 70,000 股，約 $35.5M，價格區間 502–526 美元；9/10 賣出 95,000 股，約 $48.1M；6/10 賣出 125,000 股，約 $57.6M。6 個月內多筆、規模大，為淨賣出主力。
- Forrest Norrod（Officer）：9–11 月多次賣出約 17,000 股，部分伴隨選擇權行使（行使價 84.85 或 34.19 美元），6 個月合計約 $31.0M。
- Mark Papermaster（CTO）：8/20 賣出約 28,800 股，約 $13.6M。
- Jean Hu（CFO）：8/25 賣出 15,000 股，約 $7.1M。
- 窗口外對照：2025-11 至 2026-04 股價約 200–350 美元期間也有大量賣出；本窗口股價區間約 450–560 美元。
- 贈與（Stock Gift）：Su 於 6/12、9/10、11/10 多次贈與，不計入賣出。

解讀：內部人淨賣出規模大，但多數為週期性行使或分批出售，無法從工具資料判斷是否為 10b5-1 預定計畫，故不宜直接推定為看空訊號。Buy 側為零。

## Ownership shifts
- 機構持股：75.3%（流通股 75.7%），機構家數 5,246。
- 內部人持股：0.45%。
- 工具僅提供單一時點快照，無歷史季度資料，**無法判定機構集中度趨勢**。

## Net sentiment score
Composite：**偏多（bullish），信心中等**。
- 分析師面：強偏多（Buy 側 89%、近月評等上調、0 賣出評等）。
- 零售面：偏多，但 Reddit / StockTwits 直接資料缺失，僅有二手彙整，權重降低。
- 內部人面：偏空（6mo 淨賣出約 $225.2M，無買進），但與高點套現、分散持股的常見動機一致，權重低於分析師面。
- 估值面：偏高（trailing P/E 約 156 倍），為主要風險點。

Divergence flag：**否**（零售與分析師皆偏多，方向一致）。另有一項值得注意的差異：內部人（賣出）與分析師（升評）方向相反，此為「內部人 vs 分析師」背離，而非零售背離，屬需追蹤的訊號。

資料限制：
- 資料最新交易日為 2026-11-17，較 DATE 有數日落後。
- Reddit、StockTwits 無原始資料，零售情緒結論依賴 WebSearch 二手彙整。
- Yahoo cookie/crumb 取得失敗（ConnectionError），但 recommendations / insider / major_holders 仍回傳資料。

SENTIMENT REPORT COMPLETE
