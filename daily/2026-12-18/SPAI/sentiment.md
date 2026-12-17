# Sentiment — SPAI as of 2026-12-18

資料時點注意: 今日為 2026-12-17，本報告以 2026-12-18 為基準日。Yahoo 相關端點於本次執行時連線被 proxy 拒絕，yf 工具以 cache fallback 回傳。多數市場價格與目標價快照日期落在 2026 年 4 月至 6 月，無法確認為 12 月數據，下列以「快照日期」標明。

## Analyst consensus

3 buy / 0 hold / 0 sell (yf rec_summary，0m 與 -1m 皆為相同分布，過去一個月無評等變動)。

近期動態:
- Northland Securities: Buy，目標價 $13.00，快照日期 2026-06-25 (WebSearch)。
- Lake Street: 以 Buy 首次覆蓋，目標價 $9.00 (低點)，確切日期未能確認。
- Litchfield Hills Research: Buy，12 個月目標價由 $8 調升至 $12，日期 2025-09-17 (舊資料)。
- 目標價平均: 約 $10.67 (Investing.com, 3 家) 至 $11.00 (TipRanks, 2 家)；MarketBeat 為 $10.50 (4 家)。來源數量與平均值不一致。
- Benzinga 頁面顯示無目標價，與其他來源矛盾，判定為過期或不完整。
- 升降評歷史: DATA_UNAVAILABLE (yf recommendations 只回傳彙總counts，無逐筆調整紀錄)。
- 價格參照 (皆非 12 月快照): $3.78 (Google Finance，無日期)、$3.92 (StockTwits 頁面，無日期)、$4.03 (2026-04-08)、$4.11 (2026-04-02)、$6.18 (Yahoo，1 月收盤)。以 $4 附近計算，平均目標價隱含上漲空間約 160% 至 190%，但此數字僅代表過期快照，不可作為當前估值依據。

## Retail social

- Reddit: DATA_UNAVAILABLE (proxy 封鎖 reddit.com，依規定未重試)。
- StockTwits: DATA_UNAVAILABLE (proxy 封鎖 api.stocktwits.com，依規定未重試)。僅有搜尋引擎摘要提及 StockTwits 頁面曾顯示 24 小時情緒為 "extremely bullish"，但日期不明，可信度低，不納入評分。
- X / 新聞: WebSearch 未找到 12 月零售討論。可見新聞多為公司公告與股權交易: 2026-08-18 一筆 $180,000 美國國務院 Ukraine demining 小額分包; 2026-03-02 交付 $1M AI 系統給美國政府; 2025-12-18 宣布最高 $3M 買回計畫; 另有 $14M 股票銷售與 $100M 混合證券 shelf 的報導 (日期未明)。
- 新聞情緒 (TipRanks 快照): 本週 3 篇報導，50% 正面，產業平均 54%。此為新聞覆蓋，不等同零售情緒。
- 主題 (由新聞與公告歸納，非社群原文): 政府 AI / 國防合約、股權稀釋與融資、回購、內部人交易定價。
- 零售語氣: DATA_UNAVAILABLE。

Buzz volume: DATA_UNAVAILABLE (無法取得提及次數，無法與歷史基準比較)。

## Insider activity

Net 6mo (2026-06-18 至 2026-12-18，yf insider): $0 buys (公開市場買入), $4.0M sells。

- 2026-09-09 Daniyel Erdberg (CEO), 直接持有 (D)，賣出 1,000,000 股，每股 $4.00，合計約 $4.0M。
- 其他: 2026-05-01 Brian Mack (Officer) 獲發 300,000 股獎勵 (價值 $0)；2026-04-01 Jarret Mathews (COO) 獲發 20,000 股獎勵；2026-03-06 CEO 贈與 9,000 股 (價值 $0)。獎勵與贈與不計入買賣金額。
- 交易對手註記: WebSearch 之新聞稿提到 Frost (Phillip Frost 相關方) 以 $4.00 購入 1,000,000 股限制性股票，並取得以 $6.00 再購 1,000,000 股的權利。此買方未出現在 yf insider 清單中，且新聞稿屬公司宣傳性質，此項未獨立核實。
- 解讀: 6 個月內無公開市場買入，唯一現金交易為 CEO 的大宗賣出，價格為 $4.00，與同期的 Frost 交易相符。此為負面內部人訊號，但交易性質偏向私下協議，不宜直接解讀為對公司前景的看法。

## Ownership shifts

- insidersPercentHeld: 44.2% (內部人持股高度集中)。
- institutionsPercentHeld: 11.2%；institutionsFloatPercentHeld: 20.1%。
- 機構家數: 33。
- 季度趨勢: DATA_UNAVAILABLE (yf major_holders 僅提供快照，無歷史序列)。

## Net sentiment score

Composite: **neutral，信心度低** (中性偏多的分析師面 vs 偏空的內部人面，零售面無資料)。

分項:
- 分析師面: 偏多 (3 Buy / 0 Sell)，但目標價與股價快照皆過期，信心度低。
- 零售面: DATA_UNAVAILABLE，不計分。
- 內部人面: 偏空 (6 個月內 $4.0M 大宗賣出，無公開買入)，且內部人持股 44%，訊號的代表性受持股結構影響。
- 新聞面: 中性 (TipRanks 50% 正面，與產業平均接近)。

Divergence flag: **無法判定** — 因零售面資料缺失，無法確認零售傾向是否與分析師傾向相反。若日後取得 StockTwits 或 Reddit 資料，可再評估。

資料缺口清單: Reddit (blocked)、StockTwits (blocked)、升降評歷史、目標價變動日期、12 月價格、持股季度趨勢。

SENTIMENT REPORT COMPLETE
