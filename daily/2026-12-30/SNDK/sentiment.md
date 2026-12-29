# Sentiment — SNDK as of 2026-12-30

資料來源狀態: Reddit (r/wallstreetbets, r/stocks) 與 StockTwits API 本次皆無法連線 (WebFetch 回傳錯誤, api.stocktwits.com DNS 解析失敗), 散戶面僅能以 WebSearch 新聞摘要替代, 且多數摘要日期不在 2026-12 月, 可信度低。Yahoo 系列工具為快取資料, 分析師與內部人數據截至快取日。

## Analyst consensus

rec_summary (期間 0m) 為 4 Strong Buy / 17 Buy / 4 Hold / 0 Sell / 0 Strong Sell, 即 21 Buy (含 Strong Buy) / 4 Hold / 0 Sell。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m (本期) | 4 | 17 | 4 | 0 | 0 |
| -1m | 5 | 17 | 3 | 0 | 0 |
| -2m | 4 | 17 | 3 | 0 | 1 |
| -3m | 4 | 17 | 3 | 0 | 1 |

評等分布趨勢: 評等結構近三個月大致穩定, Buy 維持 21 至 22 家, 上月 Strong Buy 減 1 家、Hold 增 1 家, 整體仍偏多。注意 recommendations 工具回傳的是月度計數快照, 無逐筆升降評紀錄。

近期目標價調整 (WebSearch, 2026-12 相關報導):
- Wells Fargo 目標價由 $163 下調至 $100, 維持 Equal Weight (12/17)。
- Susquehanna 由 $340 下調至 $275。
- Cantor Fitzgerald 由 $200 下調至 $170。
- 最低目標價 $85, 已接近或低於當時股價。
- MarketBeat 彙整平均目標價 $241.41, 但該數字可能包含 12 月下修前的舊目標, 僅供參考。
- JPMorgan 以 Neutral 首次覆蓋, Barclays 有升評報導, 兩則報導日期未在工具輸出中確認。

解讀: 評等仍偏多, 但目標價在 12 月明顯下修, 分析師內部對 NAND 價格循環的看法分歧。

## Retail social

- Reddit: 本次無法取得 (WebFetch 錯誤), 無法判定 r/wallstreetbets 與 r/stocks 的貼文傾向與熱度。
- StockTwits / X: StockTwits API 無法取得 (DNS 解析失敗)。WebSearch 找到的 StockTwits 新聞摘要多為 2026 年前幾個月, 描述散戶情緒在 "extremely bullish" 與 "bearish" 之間擺盪, 訊息量在高點時曾達 "extremely high"。這些摘要不屬於 12 月, 不作為當前讀數。
- 熱度量能: 無法量化 (無 12 月的提及數資料), 定性判斷無法確認。
- Themes (來自新聞摘要, 非 12 月貼文):
  1. 記憶體 (NAND/DRAM) 價格走勢是散戶多方主要論點, 相關引用的 TrendForce 預測差異很大。
  2. 空方論點: Citron 認為 "SanDisk Sells A Commodity", Morningstar 認為漲幅屬 cyclical 而非 structural。
  3. 價位心理關卡: 股票分割前後的心理價位 (如 $1,000 分割前) 在散戶討論中反覆出現。
  4. 近期 12 月 WebSearch 摘要提到 NAND 現貨價下跌, 市場擔心 2027 年初合約價可能轉弱; Micron CEO 則表示 2027、2028 年 NAND 仍會偏緊。
- 12 月 WebSearch 摘要提到 Benzinga 快照顯示選擇權交易近期情緒偏空, 但時點不確定。

Tilt: 無法對散戶傾向給出可靠判定, 近期新聞面為多空分歧, 散戶面讀數 DATA_UNAVAILABLE。

## Insider activity

Net 6mo (2026-06-30 至 2026-12-30): 公開市場買入 $0, 賣出約 $124.8M。未見 open-market 買入交易。

以下金額為 USD, 股數為分割前計算 (8-for-1 分割於 2026-11-19 生效, 賣出價格為分割前價格):

| 內部人 | 職位 | 6mo 賣出金額 (USD M) | 主要交易 |
|---|---|---|---|
| GOECKELER DAVID V | CEO | 105.0 | 2026-09-14 與 09-17 合計約 67,679 股, 價格約 1,522 至 1,587 (分割前) |
| ILKBAHAR ALPER | CTO | 8.3 | 2026-09-03 約 $7.26M; 11-23 與 11-27 小額賣出 |
| SHEK BERNARD | Officer | 7.6 | 多筆定期賣出, 含 09-08 約 $4.08M |
| POKORNY MICHAEL | Officer | 2.4 | 2026-11-23 約 26,016 股 |
| VISOSO LOMELIN LUIS FELIPE | CFO | 1.6 | 2026-09-15 約 1,000 股 |

非買賣性質的處分與授予 (不計入上方金額):
- SHEK BERNARD 2026-12-04 贈與 9,448 股 (Stock Gift)。
- ILKBAHAR ALPER 2026-06-02 贈與 2,694 股 (在 6 個月視窗外)。
- 2026-09-17 CEO、CFO、CTO 等多位高管獲授予股票, 2026-11-17 董事獲授予股票。

Notable: 最大賣方為 CEO GOECKELER, 2026-09 約 $105.0M, 占 6mo 賣出總額約 84%。CEO 與 CFO 在 2026-09 亦有股票授予紀錄, 賣出與授予同月, 可能與薪酬結構有關, 原因工具未確認。CEO 於 2025-09 與 2025-02 亦有大額授予紀錄, 本次未見 CEO 的公開市場買入。

解讀: 內部人 6 個月內淨賣出, 買入為 0, 屬於偏負面的內部人訊號。但賣出集中在 2026-09 (分割前高價區), 解讀需保守。

## Ownership shifts

- 內部人持股比例: 約 1.08% (insidersPercentHeld 0.0108)。
- 機構持股比例: 約 77.06%, 機構數 2,472 家, 浮動股持股比例約 77.9%。
- 10% 以上大股東: Western Digital 持有約 29.86M 股, 申報日期為 2025-02-13 (較舊, 目前是否仍持有未確認)。
- 機構持股趨勢: 工具僅提供當下快照, 無歷史趨勢 (DATA_UNAVAILABLE), 無法判定近季機構集中度是增加或減少。

## Net sentiment score

Composite: neutral (信心: 低)

- 分析師面: 偏多 (21 Buy / 4 Hold / 0 Sell, 但目標價 12 月下修), 權重高。
- 內部人面: 偏空 (6mo 淨賣 $124.8M, 買入 $0, 以 CEO 大額賣出為主), 權重中。
- 散戶面: 無當期資料 (DATA_UNAVAILABLE), 歷史新聞摘要多空混雜。
- 新聞面: 多空分歧, Wells Fargo、Susquehanna、Cantor 下修目標, 但 Micron 評論指 NAND 2027-2028 仍偏緊。

Divergence flag: 無法判定。分析師偏多, 但缺乏當期散戶資料, 無法確認散戶是否與分析師相反。若散戶面後續取得, 需重新檢視此項。

## Data gaps

- Reddit 與 StockTwits 當期資料缺失 (來源錯誤), 散戶 tilt 與熱度量能為 DATA_UNAVAILABLE。
- 分析師逐筆升降評歷史無資料, 僅有月度計數快照。
- 機構持股趨勢無歷史資料。
- 本報告未推薦任何交易動作。

SENTIMENT REPORT COMPLETE
