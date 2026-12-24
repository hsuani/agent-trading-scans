# Sentiment — FANUY (FANUC Corp ADR) as of 2026-12-25

> 資料時點說明: 系統時鐘為 2026-12-24 UTC，本報告以 2026-12-25 為 as-of 日。價格與 yf 快取皆為 2026-12-24 13:44 UTC 前後刷新，視為收盤前快照。2026-12-25 之後的資料一律視為未知。
> 產業分類: robotics 板塊掃描，Phase 1。
> 數據來源狀態: yf 即時 feed 遭 proxy 封鎖 (guce / fc / query2.finance.yahoo.com 403)，改用 repo 快取 `prices/yf/FANUY.json`。Reddit / StockTwits 主機無法存取，改以 WebSearch 補充。

## 分析師共識

**評級分佈 (yf rec_summary，快取與即時一致)**: 2 位分析師，1 strongBuy / 1 hold / 0 buy / 0 sell / 0 strongSell。
**yf 共識 key**: `none` (recommendationKey)，樣本數僅 2，統計意義極低。

**價格目標 (yf info，USD)**:
| 指標 | 數值 (USD) | 相對 currentPrice 18.87 |
|---|---|---|
| 平均目標 targetMeanPrice | 22.70 | +20.3% |
| 高位 targetHighPrice | 22.81 | +20.9% |
| 低位 targetLowPrice | 22.58 | +19.7% |

高低區間僅 0.23 USD，與 2 位分析師一致性過高，需保留懷疑。

**外部聚合 (WebSearch，日期不一，互相矛盾)**:
- pricetargets.com 標示 consensus 為 Strong Buy；TipRanks 情緒 Positive、50/100/200 日均線皆為正，MACD 為負。
- Investing.com 平均目標 21.72 USD (頁面標註 2026-08)，當日技術信號 Strong Sell。
- 日本券商動態 (2026-05，多來源):
  - Nomura: 來源 A 寫 Sell / 目標 5,600 円；來源 B 寫 Buy / 目標 8,500 円 (2026-05-14)。**兩者直接矛盾，未驗證。**
  - Citi Buy 8,000 円；Daiwa Buy 7,500 円 (2026-05-08)；Macquarie 7,300 円、Bernstein 7,000 円 (年份不明，"10-25")。
- 聚合頁 consensus 約 9 Buy / 10 Hold / 1 Sell，平均目標約 6,632 円 (日期不明)，另一頁約 7,410 円。

**近期升降級**: 未找到 2026-12 內可驗證的升級或降級紀錄 (DATA_UNAVAILABLE)。yf `recommendations` 歷史僅有當期快照，無逐筆升降級明細。

**價格交叉檢查**: 5,622 円 (聚合頁，2026-12-09，日期格式不確定) 相較 2026-05-26 的 8,399 円約下跌 33%。若假設 ADR 比率 0.5 股/ADR 與 USD/JPY 約 150 (皆未驗證)，換算約 18.7 USD，與 yf currentPrice 18.87 相近，故方向上可信，但為推算值。

## 零售社群 (Retail social)

- **Reddit (r/wallstreetbets, r/stocks)**: DATA_UNAVAILABLE。主機網路封鎖，無法直接搜尋。WebSearch 未找到 2026-12 內的 FANUY Reddit 討論串。
- **StockTwits**: DATA_UNAVAILABLE。未嘗試 API 以免 rate-limit 干擾；WebSearch 亦未回傳訊息流。
- **X / 新聞 / 論壇**: WebSearch 僅回傳報價與聚合頁面。Moomoo FANUY 留言區僅見一則極短留言 (提及 "wind is next" 等概念)，樣本不足以代表整體情緒。
- **聲量**: 定性判斷為**低**。FANUY 為 OTC ADR，散戶討論熱度遠低於 TSE 原股 (6954)，2026-06-24 舊報告亦有相同觀察。
- **Buzz 量**: 無可驗證的提及次數，mention count 記為 DATA_UNAVAILABLE。

**Tilt**: 無法判定 (DATA_UNAVAILABLE)。

**主題 (僅依 2026-06 舊報告與本次聚合頁，非本期零售原文)**:
1. 物理 AI / 機器人熱點: 2026-06 曾有與 NVIDIA 合作消息推升股價約 13%，屬於較早期的正面主題。
2. 估值擔憂: 舊報告記錄 P/E 約 35x 對比產業約 12.6x；本期 yf trailingPE 為 28.2x，估值爭議仍存在。
3. 近期走弱: 聚合頁顯示自 2026-05 起股價由約 8,400 円 回落至約 5,600 円 量級，技術面偏弱。

## 內部人交易 (Insider activity)

- yf `insider` 回傳空陣列 (即時與快取皆然，`_misses` 為空)。
- 判讀: 在 yf 資料集中 6 個月內**無可見內部人交易**。但 FANUC 內部人申報主要在日本 (TSE 原股) 體系，yf 對 OTC ADR 的覆蓋不足，**無法確認實際為零交易**。
- 淨買入 / 淨賣出金額: Net 6mo = DATA_UNAVAILABLE (yf 無資料；未取得日本申報資料)。
- Notable 人員 (CEO/CFO 等): DATA_UNAVAILABLE。
- `major_holders` 的 insidersPercentHeld 為 0.0，同樣可能是覆蓋不足，不宜當作確認值。

## 股權結構變化 (Ownership shifts)

- institutionsCount: 27 (yf)。
- institutionsPercentHeld: 0.0019 (疑似小數比例或單位錯誤，約 0.19%，**低可信**，ADR 機構持股比例不應僅 0.19%，需以 13F 原始資料交叉驗證)。
- inst_holders 快取 (報告日 2026-09-30，前 10 大):
  - Aristotle Capital Management: 2.72M 股，約 51.3M USD，較前期 -23.7%，為最大變動。
  - 其他 9 家合計約 3.5M USD；4 家減持、6 家增持，增減互見。
  - 前 10 大市值合計約 54.9M USD，相對 34.8B USD 市值佔比極小，顯示 ADR 機構持有以零散小戶為主 (或僅 ADR 層面覆蓋)。
- 趨勢判定: 混合，偏中性。大型主動基金 (Aristotle) 減碼為負面訊號，但樣本僅 10 家且為 2026-09-30 資料。

## 數據邊界 / 未取得項目

- DATA_UNAVAILABLE: Reddit 全部、StockTwits 全部、X 原文、mention count、retail tilt、insider 金額與人員、2026-12 內的升降級紀錄、日本券商 2026-12 最新評等。
- 矛盾未解: Nomura Sell vs Buy、Consensus Strong Buy (聚合) vs 2 位分析師 1 Hold (yf)、平均目標 22.70 USD (yf) vs 21.72 USD (Investing.com) vs 日圓目標換算值。
- 價格來源不一: Yahoo 收盤 16.65 USD (2025-12-15 附近)、Motley Fool 17.13 USD (2026-11-30)、yf currentPrice 18.87 USD (2026-12-24 快取)。以 yf 快取為準，其餘僅作參考。

## Net sentiment score

- 分析師面 (Analyst): **偏多 (Bullish-leaning)**，信心 **低**。yf 僅 2 位分析師，但聚合來源多為 Buy / Strong Buy，平均目標高於現價約 20%。
- 零售面 (Retail): **無法評分 (DATA_UNAVAILABLE)**。
- 內部人面 (Insider): **無資料**，不計入分數。
- 股權面 (Ownership): **中性偏弱**，前 10 大 Aristotle 減碼，樣本小。

**Composite: 中性偏多 (neutral-to-bullish)，信心低。**
主要依據是分析師端的偏多傾向，但樣本極小且彼此矛盾；零售與內部人面缺乏可驗證資料，故綜合分數的可信度受限。

**Divergence flag: 無法判定 (DATA_UNAVAILABLE)。** 因為零售 tilt 無資料，無法確認零售與分析師方向是否相反。舊資料 (2026-06) 顯示零售主題偏正面 (AI 熱點) 但估值擔憂上升，與分析師偏多方向大致同向，但這屬於舊資料推論，不應視為本期結論。

本報告不含交易建議，僅彙整情緒與共識資料。

SENTIMENT REPORT COMPLETE
