# Sentiment — FCX as of 2026-12-04

資料時效聲明: 本報告以 2026-12-04 為基準日。Reddit 與 StockTwits 無法取得即時資料 (見下方來源狀態)。網路搜尋結果多為 2026 年中至 10 月的文章, 未找到 11 月至 12 月的可靠市場或輿情資料。以下凡無法確認日期者皆標示為「未確認」。

## Analyst consensus

Yahoo 彙總 (rec_summary, 0m 期): 18 buy (Strong Buy 6 + Buy 12) / 4 hold / 1 sell (Strong Sell 1, 合計 23 家)。
近兩期 (-1m, -2m) 買進與持有家數未變, 僅賣方評級在 0m 期由 Sell 1 轉為 Strong Sell 1, 總家數不變。換算買進比例約 78%。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m (目前) | 6 | 12 | 4 | 0 | 1 | 23 |
| -1m | 6 | 12 | 4 | 1 | 0 | 23 |
| -2m | 6 | 12 | 4 | 1 | 0 | 23 |

近期評級變動 (網路搜尋, 日期不完整):
- UBS 於 2026-04-24 將目標價由 USD 66 上調至 USD 74, 維持 Buy。
- Morgan Stanley 將評級由 Overweight 調為 Equal Weight, 目標價由 USD 70 降至 USD 66, 原因為印尼產量下修。
- Argus 於 2026-02-13 由 Hold 升為 Buy。
- MarketBeat 於 2026-06-18 快照: 23 家分析師, 平均目標價約 USD 67.81, 最高 USD 85.00, 股價約 USD 68.80。
- Benzinga 快照 (日期未確認): 共識目標價約 USD 63.02, 區間 USD 39 至 USD 82。
- Fintel (2026-02-03 快照): 平均目標價 USD 62.23。

限制: yf 工具未提供逐筆升降評與目標價歷史, 上述目標價變動來自網路搜尋, 未能與 0m 期的評級數字逐筆對齊。12 月的評級異動無法確認。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com", 依規則軟失敗。WebSearch 也未找到相關 Reddit 串文。因此本節無樣本數, 無法判斷聲量與傾向。
- StockTwits: 無法取得。api.stocktwits.com 解析失敗 (ENOTFOUND), 此域名需在 session 網路設定中開放後才能重試。
- X / 新聞輿情 (WebSearch): 搜尋結果以基本面與分析師文章為主, 未找到 12 月的散戶討論。可辨識的敘述包括:
  - 2026-09 一篇文章稱 FCX 年初至當時上漲約 44%, 收盤約 USD 72.73 (日期與價格來源未完全一致)。
  - Trefis 頁面顯示 2026-11-16 價格約 USD 59.10, 與上一項有出入, 目前價格未確認。
  - 部分文章指出 FCX 的避險角色: 金價維持強勁時, 部分資金把 FCX 當作地緣政治與金價的代理部位。
- 聲量: 無法與歷史基準比較, 標記為「未知」。

Themes (以新聞與分析文章為準, 非散戶原文):
- 銅需求敘事: 電動車之外, 加上 AI 資料中心與電網儲能的電力需求。
- Grasberg 產能恢復: 管理層在 2026-10 表示 Grasberg 爬坡仍按計畫, 預計 2027 年中達 80% 產能、2027 年底接近全產能。主要疑慮是 2028 年展望與 2026 年產量下修。
- 成本壓力: 單位淨現金成本在 2025Q4 大幅上升, 市場關注。
- 高 beta: 銅價下跌時股價回撤幅度大。

Retail tilt: 未知 (無可用樣本)。

## Insider activity

Net 6mo (2026-06-04 至 2026-12-04, 公開市場交易, USD M):
- 買進 (open-market purchase): 0 筆, USD 0 M。
- 賣出: 約 USD 8.39 M (5 筆)。
- 淨值: 約 -USD 8.39 M (淨賣出)。

明細 (USD):

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-27 | KENNARD LYDIA H | Director | 賣出 @79.11 | 3,798 | 0.30 |
| 2026-08-25 | CURRAULT DOUGLAS NICHOLAS II | General Counsel | 選擇權行使 (不計入賣出) | 80,000 | 1.20 |
| 2026-08-25 | CURRAULT DOUGLAS NICHOLAS II | General Counsel | 賣出 @78.56 | 80,000 | 6.28 |
| 2026-08-05 | HIGGINS STEPHEN T | Officer | 賣出 @69.50 | 14,277 | 0.99 |
| 2026-08-05 | MIKES ELLIE L. | Officer | 賣出 @70.00 | 4,773 | 0.33 |
| 2026-07-30 | HIGGINS STEPHEN T | Officer | 賣出 @63.00 | 7,550 | 0.48 |

說明:
- 6mo 窗口內 CEO (QUIRK KATHLEEN L.) 與 CFO (ROBERTSON MAREE E.) 無公開市場交易。CFO 最近一筆賣出為 2026-02-13, 不在窗口內。
- 最大單筆為 General Counsel CURRAULT 於 2026-08-25 的選擇權行使後賣出 (約 USD 6.28 M)。
- 董事多為 Stock Award 或 Grant, 非市場買進。
- 窗口外參考: Chairman ADKERSON 於 2026-02-11 賣出約 USD 25.46 M (400,991 股, 價格 USD 62.80 至 65.21), 不計入 6mo 淨額。
- 贈與 (Stock Gift): ADKERSON 於 2026-11-27 贈與 2,253 股, 不計入買賣。
- 資料來源為 yf insider 工具, 股數與金額為工具原始值 (USD)。

## Ownership shifts

- 機構持股: 89.03% (institutionsPercentHeld), 機構數 2,653 家。
- 內部人持股: 0.72% (insidersPercentHeld)。
- 趨勢: yf major_holders 僅提供單一時點快照, 無法判斷 QoQ 變化。趨勢標記為「未知」。
- 解讀: 機構持股極高, 集中於機構, 內部人持股偏低。

## Net sentiment score

- Analyst: 偏多 (18/23 買進, 無 Sell 評級轉變明顯惡化, 目標價區間集中於 USD 60 至 75)。信心: 中。
- Insider: 偏空 (6mo 淨賣出約 USD 8.39 M, 0 筆公開市場買進)。信心: 中。注意選擇權行使後賣出占較大比重, 部分屬於制度性套現而非看空信號。
- Retail: 未知 (Reddit/StockTwits 不可得, 網路搜尋無 12 月輿情)。
- Composite: 中性 (偏多分析師與偏空內部人相互抵消, 散戶項缺失)。整體信心: 低。

Divergence flag: 無法判定。散戶傾向缺失, 因此無法判斷散戶與分析師是否背離。目前可見的分歧僅為分析師偏多與內部人淨賣出之間的差異。

## 資料缺口與來源狀態

- yf: recommendations、rec_summary、insider、major_holders 均回傳資料。Cookie/crumb 抓取失敗 (fc.yahoo.com ConnectionError), 工具仍回傳結果, 未確認是否來自快取。
- Reddit: WebFetch 失敗 (不可達), 軟失敗。
- StockTwits: DNS 解析失敗, 軟失敗。需開放 api.stocktwits.com 才能重試。
- WebSearch: 可用, 但未找到 2026-11/12 的可靠文章。文中價格與日期互相矛盾, 已盡量標示。
- 建議後續: 取得即時股價 (目前價格未確認), 以及 2026-11 至 12 月的評級異動與 Q3 財報後的分析師調整。

SENTIMENT REPORT COMPLETE
