# Sentiment — GLW as of 2026-12-30

資料來源狀態: Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 抓取失敗 (Reddit 回傳無法存取, StockTwits 網域無法解析), 依規則軟失敗, 散戶面僅能以 WebSearch 新聞與報導間接推估。yf 分析師與內部人資料來自 repo 快取, 分析師清單未含逐筆升降評等歷史。

## Analyst consensus

15 buy (含 1 strong buy) / 4 hold / 0 sell (rec_summary 當期)。
趨勢 (近 3 個月): 3 個月前為 13 buy (0 strong buy) / 5 hold / 0 sell, 即 hold 減 1、buy 增 2, 整體評等小幅上移, 無賣出評等。

近期個別動作 (secondary source, MarketBeat 與媒體轉述, 未經一手驗證):
- Morgan Stanley (Meta Marshall) 12/17 維持 Hold, 目標價由 $82 調至 $98。
- Wall Street Zen 由 buy 降為 hold。
- MarketBeat 12/12 快照: 共識 "Moderate Buy", 平均目標價約 $172 (與同期股價約 $102 差距大, 來源數字不一致, 僅供參考)。

目標價變動的其餘細節 (逐家 PT 變化) 在 yf recommendations 輸出中未提供, 標記為 DATA_UNAVAILABLE。

## Retail social

- Reddit: r/wallstreetbets 與 r/stocks 搜尋皆抓取失敗, 本次無樣本貼文, tilt 無法判定 (DATA_UNAVAILABLE)。
- StockTwits / X: StockTwits API 無法存取。WebSearch 找到的 StockTwits 報導引用的散戶情緒是 9 月 ATM 發行當週的快照 (情緒轉弱後仍維持 bullish 區間), 日期早於本次評估窗口約三個月, 僅作背景參考, 不代表 12 月情緒。
  - 代表性散戶看法 (摘引): "the best company out there to double next year" (多方)。
  - 另一則將增發稱為 "2B self registration", 並認為公司需要現金支應成長 (中性偏多解讀)。
- 聲量 (buzz volume): 無可量化的提及次數資料, 無法與平時比較, 標記為 DATA_UNAVAILABLE。
- Themes (由新聞與報導歸納, 非社群原文統計):
  1. AI 基礎建設與光學 (optical) 產能需求, 為主要多方敘事。
  2. 股權稀釋: $2B at-the-market (ATM) 增發計畫 (由 Goldman Sachs 代理), 為主要空方疑慮。
  3. 估值: 前瞻 P/E 約 27x, 媒體分歧 (有「仍有折價」與「本益比高於同業」兩種說法)。
  4. 季報催化劑: 第四季財報 (預計 1 月底) 與超大型雲端業者資本支出, 為市場關注點。

## Insider activity

Net 6mo (2026-06-30 至 2026-12-29): 約 $9.0M 賣出 (USD M), 買入 $0 (未見公開市場買進)。
- 6 個月內主要賣出 (皆為 "Sale", 有金額):
  - 2026-12-17 Ronald L. Verkleeren (Officer): 24,060 股, 約 $2.68M, 價約 $111.33。
  - 2026-12-15 Jaymin Amin (CTO): 27,806 股, 約 $2.80M, 價約 $100.66。
  - 2026-09-04 Michelle L. Gullo (Officer): 9,874 股, 約 $1.50M, 價約 $152.29。
  - 2026-08-28 Lewis A. Steverson (Officer): 13,100 股, 約 $1.98M, 價約 $151.29。
- 12/18 Verkleeren 另有一筆 Stock Gift (無金額)。
- CEO (Wendell P. Weeks) 本窗口內無公開市場賣出紀錄; 其 2026-06-09 行使選擇權後賣出 100,000 股 (約 $18.6M, 價 $186.46) 位於 6 個月窗口之外, 僅列為背景。
- CFO (Edward A. Schlesinger) 本窗口內無交易紀錄 (最近一筆 2026-01-29 賣出, 在窗口外)。
- 另有大量無金額列 (多為例行權益歸屬或代扣性質, 性質待確認, 未計入淨額)。

解讀: 窗口內均為高階主管賣出, 且集中於 12 月 (股價約 $100–111 區間) 與 9 月。與 2026 年 5 月高點期間 (約 $185–207) 相比, 12 月賣出價位明顯較低, 賣壓與股價回落同步出現。

## Ownership shifts

- 內部人持股比例 (insidersPercentHeld): 約 8.1%。
- 機構持股比例 (institutionsPercentHeld): 約 73.0%; 占流通股 (float) 約 79.4%; 機構數 3,014。
- 趨勢 (季度變化): 工具未提供時間序列, 無法判定機構集中度是增加或減少, 標記為 DATA_UNAVAILABLE。

## Net sentiment score

Composite: **中性偏多 (neutral-to-bullish), 信心低**。
- 分析師面: 偏多 (15 buy / 4 hold / 0 sell, 近 3 個月小幅上修)。
- 內部人面: 偏空 (6 個月淨賣出約 $9.0M, 零公開市場買進)。
- 散戶面: 無法判定 (Reddit/StockTwits 無當期資料; 唯一可得的散戶快照為 9 月, 已過時)。
- 信心低的主因是散戶資料缺口, 以及 MarketBeat 目標價與股價數字不一致。

Divergence flag: **部分成立 (partial), 無法確認**。分析師偏多與內部人淨賣出方向相反, 但散戶面資料缺失, 無法判斷「散戶與分析師反向」是否成立。若後續取得當期散戶資料, 須重新評估。

注意事項:
- ATM 增發的日期: 多數來源 (247wallst, Benzinga 轉述) 指向 2026-09-14 發行, 而部分 WebSearch 摘要寫為 12 月初, 本報告以 9 月為準, 12 月的說法不採用。
- 股價歷史數字來源不一致 (9/14 約 $145, 12 月約 $100–111), 本報告未使用任何價格作為進出場依據。
- 本報告為情緒觀察, 不構成交易建議。

SENTIMENT REPORT COMPLETE
