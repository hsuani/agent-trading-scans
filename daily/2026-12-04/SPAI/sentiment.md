# Sentiment — SPAI as of 2026-12-04

資料時點說明: yf 資料取自 repo 快取 (refreshed 2026-12-03 07:01 UTC, 未超過 14 天上限)。Reddit 與 StockTwits 無法取得, 零售端資料缺失。本報告不含 2026-12-04 之後的資訊。

## Analyst consensus

3 buy / 0 hold / 0 sell (strongBuy 0, strongSell 0)。0m 與 -1m 期間分布相同, 近一個月無評等變動。

近期動態 (來自 WebSearch 聚合站, 日期需自行核對):
- Lake Street: 2025-11-18 首次覆蓋, Buy, 目標價 $9
- Litchfield Hills Research: 首次 Buy, 目標價 $8; 之後上調至 $12, 維持 Buy
- Northland: 2025-09-09 首次覆蓋, Buy, 目標價 $13
- 聚合站平均目標價約 $10.67–$11.00 (高 $13, 低 $9); 來源數據版本不一, 且多為 2025 年評等, 時效性不足
- TipRanks 片段曾列出一筆 Hold, 但無日期與目標價, 與 yf 的 3 buy 不一致, 無法確認, 不採信

注意: 上述目標價為 2025 年下半年設定。最新可得的價格資料為 2026-11-17 收盤 $3.04 (AAII 引用), 明顯低於多數目標價, 但缺乏 2026-12-03 的即時報價, 無法精確計算上行空間。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法取得 (WebFetch 被拒, 工具端回報 "unable to fetch from www.reddit.com")。無法判定討論量與傾向。
- StockTwits: 無法取得 (api.stocktwits.com DNS 解析失敗, 此雲端 session 未在允許網域內)。需於 session 網路設定允許該網域後才能重試。
- X / 新聞: WebSearch 未找到 SPAI 相關的零售討論貼文; 搜尋結果以分析師頁面、技術面頁面為主, 無可辨識的社群情緒樣本。
- 技術面聚合頁 (TipRanks) 顯示 sentiment 為 Neutral, 均線偏多; Trade-Ideas 標示 signal 為 Poor, 並稱年初至今下跌約 32%。兩者皆無日期, 僅作參考。
- 零售聲量: 無法量化 (無 Reddit/StockTwits 樣本), 定性判斷為資料不足。
- 主要題材: 無法從本次資料中識別可靠的重複主題。
- 另有兩個標題為 "spai stock" 的聚合頁內容疑似自動生成, 含明顯不實的敘述, 已排除不用。

零售傾向: 無法判定 (資料缺失)。

## Insider activity

Net 6mo (2026-06-04 至 2026-12-04): $0 buys, $4.0M sells (USD)。

明細 (6 個月內):
- 2026-09-09, Daniyel Erdberg, Chief Executive Officer, 賣出 1,000,000 股, 每股 $4.00, 金額 $4.0M (1,000,000 × 4.00 = 4,000,000 已核對), 直接持有 (D)。

6 個月外 (僅供背景, 不計入淨額):
- 2026-05-01 Brian William Mack (Officer) 獲配股票 300,000 股 (grant, 無現金)
- 2026-04-01 Jarret Daniel Mathews (Chief Operating Officer) 獲配 20,000 股 (grant)
- 2026-03-06 Erdberg 贈與 9,000 股 (gift, 無現金)
- 2025-12-23 Erdberg 贈與 24,000 股 (gift)
- 2025-08-22 Theresa Carlise (CFO) 獲配 40,000 股; 三位董事各 25,000 股 (grant)
- 2025-02-28 Erdberg 獲配 400,000 股 (grant)

解讀: 6 個月內唯一的現金交易是 CEO 的一次大額賣出, 無內部人買進。該筆賣出的成交價 $4.00 高於 2026-11-17 的 $3.04 收盤價。是否屬於 10b5-1 預設計畫、稅務安排或其他原因, 資料中無法判斷。其餘多為股權獎勵與贈與, 不屬於市場買賣訊號。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 44.2%
- 機構持股 (institutionsPercentHeld): 11.2%; 占流通股 (float) 20.1%; 機構數 33
- 前十大機構 (報告日 2026-09-30) 合計約 9.0% 股本。其中 Vanguard Capital Management 持 563,837 股 (2.69%), 持股不變; Themes Management 報告增持 100%; Tudor 減持 28.9%; State Street 增持 57.2%; Cresset 減持 3.3%; Blackrock 減持 7.9%。
- 無多期歷史資料, 無法判斷趨勢方向。目前只能確認單一季度快照, 增減混合, 無明顯機構集中加碼或撤退。
- 內部人持股高 (44%), 股權集中於管理層與早期股東, 流通股比例相對有限, 流動性與籌碼面需另行評估。

## Net sentiment score

綜合判斷: **中性偏弱 (neutral to cautious)**, 信心度 **低**。

依據:
- 分析師: 偏多 (3/3 Buy), 但評等與目標價多為 2025 年設定, 近期無更新, 權重下調。
- 內部人: 偏空 (6 個月內 CEO 現金賣出 $4.0M, 無買進)。
- 零售: 無資料, 不計入。
- 技術面聚合頁: 中性, 且顯示年初至今下跌約 32%, 動能偏弱 (參考用, 非本報告核心來源)。

Divergence flag: **無法判定** (零售傾向缺失, 無法比較零售與分析師方向)。若後續 StockTwits 或 Reddit 恢復可用, 需重新評估; 目前可確認的一個分歧是分析師全數 Buy 與 CEO 大額賣出之間的訊號落差。

資料缺口與後續:
1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. Reddit 來源被拒, 需確認可用的替代路徑。
3. 缺 2026-12-03 之後的即時報價, 目標價與價格的落差需以即時價格確認。
4. 分析師評等的日期與 TipRanks Hold 的來源需以原始頁面核實。

來源 (WebSearch 聚合, 日期部分未驗證): Yahoo Finance analysis 頁, Benzinga sentiment 頁, TipRanks AI stock analysis 頁, Trade-Ideas SPAI 頁, AAII 2026-11-17 文章, Nasdaq (Lake Street 覆蓋), Barchart (Litchfield Hills 目標價上調), stockanalysis.com forecast 頁。yf 資料: prices/yf/SPAI.json (refreshed 2026-12-03)。

SENTIMENT REPORT COMPLETE
