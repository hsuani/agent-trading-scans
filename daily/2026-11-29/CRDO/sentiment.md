# Sentiment — CRDO as of 2026-11-29

注意事項: 今天是 2026-11-28, 報告日期為 2026-11-29。最新可取得的內部人與新聞資料約停在 2026-10-27 (內部人) 及 2026-09 (財報新聞), 因此本報告為「截至最近可得資料」的版本, 並非 11/29 當日情緒。Reddit 與 StockTwits 無法取得, 散戶面的結論信心很低。

## Analyst consensus

14 buy + 5 strong buy / 1 hold / 0 sell (共 20 家)。Buy 類占比約 95%。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 目前 (0m) | 5 | 14 | 1 | 0 | 0 |
| -1m | 5 | 14 | 1 | 0 | 0 |
| -2m | 5 | 14 | 1 | 0 | 0 |
| -3m | 4 | 14 | 1 | 0 | 0 |

Recent moves:
- 評級分布在近 3 個月幾乎沒有變化, 僅 -3m 的 Strong Buy 少 1 家。`recommendations` 工具只回傳彙總, 沒有逐筆升降評等歷史。
- 2026-09-01 財報 (FQ1 2027) 後目標價調整 (新聞來源, 約 2026-09): JPMorgan 335→310 (Overweight), BofA 340→275 (Buy), Evercore ISI 325→292 (Outperform), Roth 200→300 (Buy), Jefferies 225→270 (Buy), Rosenblatt 215→235 (Neutral)。平均目標價約 $273。
- 2026-04 Jefferies 首次給予 Buy (新聞來源)。
- 注意: Rosenblatt 的 Neutral 與 rec_summary 的 1 hold 相符, 其餘 19 家為買進面。目標價數字來自新聞, 不是工具回傳, 未與現價核對。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 JSON 查詢皆回傳 "unable to fetch"。
- StockTwits: 無法取得。api.stocktwits.com 解析失敗 (DNS ENOTFOUND)。
- X / 新聞: 搜尋結果 (未標註日期) 提到 StockTwits 文章 "CRDO Plunges Despite Q1 Beat: Retail Feels Stock Will Recover 'Strongly'", 散戶在財報後的語氣偏多頭。此為媒體摘要, 無法量化。
- 選項流: Benzinga 頁面 (2026-06 更新) 顯示期權交易近期負面情緒多於正面。這是舊資料。
- Buzz 量: 無法量化 (缺 Reddit/StockTwits 數據)。
- Themes (由新聞與媒體摘要歸納, 非直接爬文):
  - 財報超預期但毛利率與下一季指引引發拋售 (FQ2 指引 $525–535M, 中位數 $530M 高於預期 $516.5M)
  - AI 光學 (optical) 成長能否維持
  - 客戶集中度風險
  - 估值: 股價自 2026-07 高點約 $262 (Hosein 賣出價) 回落至 2026-10 約 $155–168

## Insider activity

6 個月 (2026-05-29 至 2026-11-29, 資料止於 2026-10-27) 共 47 筆交易:

| 人員 | 職位 | 賣出金額 (USD M) | 筆數 |
|---|---|---|---|
| CHENG CHI FUNG | CTO | 98.6 | 18 |
| LAM YAT TUNG | COO | 67.0 | 4 |
| BRENNAN WILLIAM JOSEPH III | CEO | 17.5 | 3 |
| FLEMING DANIEL W | CFO | 13.5 | 3 |
| LAUFMAN JAMES L | Officer | 4.4 | 4 |
| 其他董事 (Hosein, Acevedo, Sutardja, Daneshi) | Director | 2.0 | 4 |

Net 6mo: $0 買進, 約 $202.8M 賣出 (約 0.20B)。

Notable:
- 2026-10-27 CHENG CHI FUNG (CTO) 賣出 27,500 股, 約 $4.5M, 價格 $155–168。
- 2026-10-19 William Brennan (CEO) 賣出 16,666 股, 約 $2.9M, 價格 $170–180。
- 2026-09-25 LAM YAT TUNG (COO) 賣出 100,000 股, 約 $20.6M, 價格 $205–208 (單筆最大)。
- CTO 的賣出為每週或兩週固定節奏, 形式上像預先排定的交易計畫, 但工具未標示 10b5-1, 無法確認。
- 解讀: 高管持續大量賣出, 股價自高點下跌後賣出價格也明顯下滑, 內部人情緒偏弱。但多數為分散式、固定節奏的賣出, 與「看空」的關聯需保留。

## Ownership shifts

- 機構持股比例 78.3% (流通股 86.2%), 機構數 1,332 家。
- 內部人持股比例 9.1%。
- 歷史趨勢: 工具只回傳當期快照, 無法判斷近期增減。持股集中度高, 大型機構為主。

## Net sentiment score

Composite: **中性偏多 (neutral-to-bullish), 信心低**

- 分析師面: 偏多 (19/20 買進面, 評等近 3 個月穩定, 平均目標價高於 2026-10 價格區間)
- 內部人面: 偏空 (6 個月 $0 買進、約 $203M 賣出, 主要為 CTO 與 COO)
- 散戶面: 無法量化, 媒體摘要偏多但時點不明
- 新聞面: 財報超預期但股價因利潤率與情緒大跌, 整體混合

Divergence flag: **無法判定**。散戶資料缺失, 無法與分析師傾向比較。

Data gaps: Reddit 與 StockTwits 皆無法取得; 內部人資料止於 2026-10-27, 缺 11 月的交易; 評等歷史無逐筆事件, 目標價數字來自新聞而非工具; 現價未在本次查詢中核對。

SENTIMENT REPORT COMPLETE
