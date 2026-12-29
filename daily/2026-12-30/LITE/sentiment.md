# Sentiment — LITE as of 2026-12-30

資料截止：工具快取至前一完整交易日；內部資料日期標註於各段。金額單位：USD，以 M（百萬美元）為主。

## Analyst consensus

25 家分析師：3 Strong Buy / 17 Buy / 5 Hold / 0 Sell / 0 Strong Sell（yf rec_summary，當期）。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 當期 (0m) | 3 | 17 | 5 | 0 | 25 |
| -1m | 3 | 17 | 6 | 0 | 26 |
| -2m | 5 | 18 | 5 | 0 | 28 |
| -3m | 5 | 18 | 4 | 0 | 27 |

- 趨勢：近三個月 Strong Buy 由 5 降至 3，Hold 由 4 增至 5；Buy 維持 17 至 18 家，無賣方評等。評等強度微幅降溫，但仍全數偏多。
- 近期升降評與目標價變動：yf 工具僅回傳彙總分布，未提供逐筆升降評清單，**DATA_UNAVAILABLE**（逐筆事件）。
- 目標價：MarketBeat 2026-12-24 快訊列共識目標價 $1,046（二手來源，未能由工具驗證）。
- 來源差異：MarketBeat 為 2 SB / 13 B / 6 H（21 家，"Moderate Buy"）；Barchart 為 22 家 "Strong Buy"（15 SB / 2 MB / 5 H）。與 yf 的 25 家分布不一致，以 yf 為主數據、其餘僅作參考。
- 個別券商動態（二手，日期需留意）：JPMorgan 於 2026 年 12 月初重申 Overweight（Simply Wall St 引述）；Rosenblatt Buy 為 2025 年 12 月舊聞；Barclays 正面評論為 2025 年舊聞。

## Retail social

- **Reddit**：WebFetch 對 r/wallstreetbets 與 r/stocks 的 search.json 皆被拒（無法連線），**本次無原始貼文樣本**。二手來源 AltIndex 引述 Reddit 單日提及約 0 則，Reddit 單獨情緒分數 70/100（Neutral），資料約至 2026 年 9 月，僅供參考，可信度低。
- **StockTwits**：api.stocktwits.com DNS 解析失敗，**無法取得即時訊息流**。二手新聞報導的快照（2 月至 9 月不等）顯示情緒在 bullish 與 bearish 間擺盪；最近一則（日期不明）稱 LITE 2026 年 YTD 漲幅約 108%，情緒仍為 bearish。日期不確定，不採信為當前讀數。
- **X / 新聞聊天**：WebSearch 未找到 12 月內的零售熱度量化資料。
- **聲量**：當前提及次數 **DATA_UNAVAILABLE**；僅能定性描述為 2026 年 9 月前後仍有明顯討論量（StockTwits 報導以 "high" 形容），12 月聲量無法確認。
- **AltIndex 綜合分數**：85/100（Bullish），但 7 月 93 → 9 月 84，呈下滑；綜合分數為二手資料，時點不新。
- **零售傾向**：近期無可驗證的當期讀數，**無法判定為 bullish / bearish**，暫列 mixed / 資料不足。
- **主要主題（來自新聞與社群報導）**：
  - AI 光學需求與 1.6T 收發模組放量（多方論點）
  - Optical Circuit Switch 目標：2026 年 12 月季營收 $100M（管理層目標，二手引述）
  - 超大規模客戶（hyperscaler）資本支出與客戶集中度（多空兩面）
  - 12 個月漲幅約 450%（StockTwits 報導）帶來估值與追高疑慮
  - 財報後「賣消息」下跌（StockTwits 報導，時間約 2026 年中）
  - 12/11 Zacks 文章稱 6 個月下跌約 38%，與 YTD 漲幅敘述相互矛盾，需以價格資料為準
  - 12/24 MarketBeat 提及律所宣布調查（明確註明非不利認定）

## Insider activity

Net 6mo（2026-06-29 至 2026-12-29）：**$0 公開市場買入 / 約 $65.4M 賣出**（yf insider，逐筆加總）。

| 內部人 | 職稱 | 交易 | 合計 (USD M) | 日期範圍 |
|---|---|---|---|---|
| Vincent D. Retort | Officer | 賣出 3 筆 | 37.9 | 8/18–8/25 |
| Jae Kim | General Counsel（資料中另一筆標 CFO） | 賣出 3 筆 | 13.0 | 8/18–8/25 |
| Yuen Wupen | Officer | 賣出 12 筆 | 13.0 | 8/21–11/25 |
| Michael E. Hurlston | CEO | 賣出 2 筆 | 0.8 | 8/27、11/17 |
| Paul R. Lundstrom | Director | 賣出 1 筆 | 0.6 | 11/18 |

- 其餘皆為 $0 獎勵（Stock Award / Grant）：CEO Hurlston 於 2026-12-21 獲 187,253 股獎勵（D）；8 月與 11 月有多筆董事與高管獎勵。獎勵不計入買入。
- 賣出股價區間：8–9 月約 $820–$990，11 月約 $450–$580（交易價格來自 yf）。
- 2026-06-02 Isaac Hosojiro Harris 賣出 $1.4M，已超出 6 個月窗口，未計入。
- 解讀：6 個月內無任何公開市場買入，賣出集中於 8–9 月，11 月仍有 CEO 與董事賣出。屬於偏空的內部人訊號，但需注意多數賣出可能與既定 10b5-1 或例行獎勵兌現有關（資料未提供計畫標記，無法確認）。
- 註：MarketBeat 稱「CFO 於 10 月賣出」，但 yf 逐筆資料中 10 月無任何交易，此說法未能驗證。

## Ownership shifts

- 機構持股 95.1%，機構家數 2,015（yf major_holders，單次快照）。
- 內部人持股 0.35%。
- 無歷史序列，**無法判定機構集中度趨勢**（DATA_UNAVAILABLE）。

## Net sentiment score

- **分析師面**：偏多（Strong Buy + Buy 佔 80%，無賣出評等；近期 Strong Buy 微降）
- **內部人面**：偏空（6 個月賣出約 $65.4M，無公開市場買入）
- **零售面**：無法判定（Reddit 未取得，StockTwits 即時資料不可得，AltIndex 聚合 85 偏多但時點偏舊）
- **綜合**：**中性**（信心：低至中）。分析師偏多的力道被內部人持續賣出與零售資料缺口抵銷；若只看分析師共識則為偏多。

**背離旗標**：**待確認（資料不足）**。分析師偏多，但零售近期傾向無法確認，無法判定是否背離。內部人賣出與分析師偏多之間存在明顯背離，值得後續研究員留意。

SENTIMENT REPORT COMPLETE
