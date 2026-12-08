# Sentiment — AVGO as of 2026-12-08

Reddit 與 StockTwits 直連皆被封鎖 (Reddit 回報無法存取, api.stocktwits.com 解析失敗), 散戶面僅能以 WebSearch 結果替代, 且資料時間混雜, 不作為當日數字。yf 快取的內部人交易最新只到 2026-07-10, 與 6 個月窗口 (2026-06-08 至 2026-12-08) 有約 5 個月缺口。

## Analyst consensus
rec_summary (快取, 日期未標示): 47 buy (8 strongBuy + 39 buy) / 3 hold / 0 sell / 0 strongSell, 合計 50 家。
近 4 期趨勢 (0m / -1m / -2m / -3m):
- buy+strongBuy: 47 / 47 / 48 / 47
- hold: 3 / 3 / 2 / 3
- sell: 全期 0

結論: 評級分布幾乎沒有變化, 無任何 sell 評級。yf 工具未提供個別升降評等明細, 下列為 WebSearch 找到的近期事件 (日期多為 2026-11 至 12 月, 未能逐一核對原文):
- Morgan Stanley Joseph Moore 將 AVGO 列為半導體首選, 排在 NVDA 之前 (overweight)。
- BofA Vivek Arya 重申 Buy。
- GF Securities Jeff Pu 維持 Buy, 目標價 $467。
- 2026-11-13 前後的文章: 51 家分析師無一給 Sell, 共識目標價 $533.42 (此數字與快取的 50 家數字略有差異, 來源不同)。
- Truist 目標價由 $500 上調至 $510 (Finviz 標題, 日期未確認)。
- 下一次財報: 來源不一, 有 12/9 與 12/10 兩種說法。這是近期最主要的催化劑, 會在本報告日期後 1–2 天內揭露。

## Retail social
- Reddit: 直連被封鎖, 本次無法取得 r/wallstreetbets 與 r/stocks 當期貼文。第三方追蹤器 (AltIndex) 的快照約 30 則/日提及, 情緒指數 71/100 (中性偏多), 但該數字未標示日期, 僅供背景參考, 不採計為當日數據。
- StockTwits / X: StockTwits 直連失敗。WebSearch 找到的 StockTwits 新聞稿多為 2025 或 2026 年初的舊事件, 內容指向 "extremely bullish" 與留言量暴增, 但時點無法與本日對齊。X 端沒有可靠的當期樣本。
- 整體 Buzz 量: 無法與常態基準做定量比較, 定性判斷為資料不足。
- Themes (舊資料可見的反覆主題): AI 訂單與 backlog、回檔視為買點 (dip-buying)、估值偏高的質疑、VMware 相關風險。
- 散戶傾向: 無法判定當日傾向。舊快照偏多 (逢跌買入), 但當期證據不足, 只能標示為 unknown。

## Insider activity
6 個月窗口 (2026-06-08 至 2026-12-08) 的快取交易共 11 筆, 最新一筆為 2026-07-10。2026-07-10 以後的內部人交易 DATA_UNAVAILABLE。

窗口內買進: $0.37M (1 筆)
- YOU HARRY L (Director) 2026-06-11 買進 1,000 股 @ $373.57, 約 $373,570。

窗口內賣出: $283.7M (已核對, 與各筆加總相符)
- SAMUELI HENRY (Director) 2026-06-24 賣出 654,241 股, 價格 $377.61–388.17, 約 $250.0M。此為最大單筆, 且同日另有 336,893 股贈與 (gift, 未計入金額)。
- BRAZEAL MARK DAVID (Officer) 合計約 $32.4M (2026-06-17 約 $3.18M; 06-25 約 $9.68M; 07-08 約 $9.48M; 07-10 約 $10.03M), 為連續性減持, 價格區間 $377–401。
- DELLY GAYLA J (Director) 2026-07-08 賣出 1,890 股, 約 $0.73M。
- PAGE JUSTINE F. (Director) 2026-06-29 賣出 1,602 股, 約 $0.60M。

其他: O'TOOLE AMIE THUENER (CFO) 2026-06-15 為 50,000 股 Stock Award (授予), 不計入市場買賣。

淨額: 約 -$283.3M (以 USD 計, 賣出以大股東 Samueli 為主)。
解讀注意: 大額賣出主要來自董事與高階主管的結構性出售或贈與, 非 CEO/CFO 的市場訊號; CFO 本窗口無市場買賣。內部人持股比例 1.96%。

## Ownership shifts
- insidersPercentHeld: 1.96%
- institutionsPercentHeld: 79.69% (float 口徑 81.28%)
- institutionsCount: 6,309
- 趨勢: 快取只有單一快照, 無法判定機構持股增減方向, 標示 DATA_UNAVAILABLE (趨勢部分)。

## Net sentiment score
- 分析師面: 偏多 (bullish), 信心高 (47/50 buy, 0 sell, 評級穩定)。
- 散戶面: unknown (Reddit 與 StockTwits 無法取得當期資料; 舊快照偏多但不可用於當日)。
- 內部人面: 偏空 (bearish) 訊號, 以 $283.7M 大額賣出為主, 但多為董事級別與結構性, 信心低至中。
- 綜合: neutral-to-bullish, 信心 中低 (分析師面強, 但內部人賣出與散戶資料缺口拉低整體信心)。

Divergence flag: no (無法確認)。分析師偏多, 但散戶當期傾向無資料, 無法判定是否與分析師相反。若內部人賣出被視為看空, 則內部人面與分析師面相反, 這一點值得後續追蹤。

## 來源
- yf 快取: recommendations, rec_summary, insider, major_holders (prices/yf 快取)
- WebSearch: finance.yahoo.com, 247wallst.com (2026-11-13), fool.com (2026-11-30 / 12-01), tikr.com, finviz.com, aol.com, stocktwits.com 新聞稿 (多為舊年份)。

SENTIMENT REPORT COMPLETE
