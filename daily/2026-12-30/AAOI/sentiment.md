# Sentiment — AAOI as of 2026-12-30

資料來源狀態: yf 工具為 repo cache (非當日即時); Reddit 與 StockTwits 直接抓取失敗 (Reddit 被擋, StockTwits 無法解析); X 與新聞以 WebSearch 補充, 多數結果非 2026-12 當月資料。

## Analyst consensus
目前 7 家 (strongBuy 3 / buy 2 / hold 2 / sell 0 / strongSell 0): 5 buy / 2 hold / 0 sell。
趨勢 (rec_summary 三期比較):
| 期間 | Buy (含 strongBuy) | Hold | Sell |
|---|---|---|---|
| 目前 (0m) | 5 | 2 | 0 |
| 前 1 個月 (-1m) | 4 | 2 | 0 |
| 前 2 個月 (-2m) | 3 | 3 | 0 |

評級結構近兩個月由 hold 轉向 buy, 無賣出評級。工具未提供個別券商升降級明細, 無法確認具體 upgrade / downgrade 事件。
Recent moves (WebSearch, 日期需自行確認):
- Piper Sandler 於 12-15 首次評等 Overweight, 目標價 $45 (文中當時股價約 $30.43)。
- Rosenblatt 於 12-11 重申 Buy, 目標價 $115 (同文另稱 2027 年預估仍在下修, 該目標價是否合理有爭議)。
- Raymond James Buy, 目標價 $160, 列於 10-06 維持評等 (來源為 Investing.com 列表, 日期僅供參考)。
- 目標價與股價差距仍大, 但近期新聞多聚焦下修風險 (2027 EPS 預估下調)。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 搜尋皆無法存取, 無法取樣討論串與計算多空傾向。
- StockTwits / X: StockTwits API 無法解析 (api.stocktwits.com 不在允許網路範圍內), 無法取得 bullish/bearish 標記比例。WebSearch 找到的 StockTwits 文章多為 2026 年早期 (AI 資料中心行情) 或空頭觀點 (Citron 做空報告), 非 12 月當月。
- 聲量 (buzz volume): 無法量化, 以 WebSearch 結果數量判斷屬中等, 無法與歷史基準比較。
- Themes (由 WebSearch 新聞與分析文章歸納, 非直接 retail 貼文):
  - 多方: AI 資料中心與 1.6T 光模組需求; 美國與台灣產能擴張; 分析師目標價仍高於股價。
  - 空方: 下單與出貨延遲 (power delays 拖累美國擴產); 1.6T 晶片短缺限制出貨; 約 $550M 股權銷售計畫 (公司端 equity sale, 非內部人交易); 客戶集中度 (雲端與電信大客戶); 估值偏離基本面 (Citron 觀點)。
  - 股價: 近一個月跌幅約 39% (WebSearch 來源, 原文為 month-over-month 描述, 未經 yf 價格工具核對)。
- Retail tilt: 無法判定 (DATA_UNAVAILABLE)。新聞語氣偏空 (短期跌勢與股權稀釋), 但這反映媒體觀點, 不等同散戶情緒。

## Insider activity
Net 6mo (2026-06-30 至 2026-12-30, 僅計公開市場 Sale/Purchase, 排除 Stock Award 與 Stock Gift): $0.00M buys, $8.15M sells (共 14 筆)。
- 買入: 0 筆。最近一次公開市場買入為 2025-08-13/14 (CEO Lin 與董事等), 距今已超過 12 個月, 窗口內無買入。
- 賣出分布 (6mo, USD M):
  - CFO Stefan J. Murry: $2.24M (6 筆, 每月約 4,000 股, 2026-07 至 2026-12)
  - Officer Shu-Hua Joshua Yeh: $2.36M (4 筆)
  - Officer Hung-Lun Fred Chang: $3.55M (1 筆, 2026-09-08, 32,172 股)
- CEO Chih-Hsiang Thompson Lin: 窗口內無公開市場賣出, 僅 2026-07-31 股票獎勵 (grant)。
- 窗口前 (2026-06-12) 為大量賣出集中期 (CEO、CFO、多名 officer 同日以 $166.53 賣出), 不計入本 6 個月數字, 但對判讀情緒很重要。
- 注意: CFO 的固定股數定期賣出 (每月約 4,000 股) 疑似 10b5-1 排程, 工具未確認; 此類交易的情緒訊號強度低於不定期大額賣出。
- Quiver 外部統計為 "36 筆賣出、0 筆買入 (6 個月)", 與本次計算的 14 筆窗口內數字不一致, 可能是不同窗口或計入不同交易類別, 本報告以 yf 工具數據為準。

## Ownership shifts
- 內部人持股: 8.9%
- 機構持股: 66.4% (流通股比 72.9%), 機構數 638 家
- 趨勢: 工具僅提供單一時點快照, 無歷史比較, 機構集中度變化 DATA_UNAVAILABLE。

## Net sentiment score
Composite: 中性偏空 (confidence: 低)
- 分析師: 偏多 (5/7 buy, 0 sell, 近兩個月 buy 增加)。
- 內部人: 偏空 (6 個月淨賣 $8.15M, 0 筆買入, 大額賣出集中在 2026-09 與 2026-06 前後; 部分為固定排程)。
- 散戶: 無法判定 (Reddit 與 StockTwits 資料缺漏)。
- 新聞語氣: 偏空 (股價大幅回檔、股權銷售、交付與晶片短缺疑慮)。
- 信心較低的主因是散戶資料缺漏與分析師評等無個別變動明細。

Divergence flag: 無法判定 (散戶資料缺漏)。
分析師偏多與內部人淨賣出存在方向差異, 此類分歧通常值得留意, 但內部人賣出可能含排程與稅務因素, 不應單獨解讀為看空訊號。

SENTIMENT REPORT COMPLETE
