# Sentiment — CRDO as of 2026-12-06

注意: 系統日期為 2026-12-05，本報告依指定 DATE=2026-12-06 撰寫。Reddit 與 StockTwits 兩個社群來源皆未取得，散戶情緒部分為低可信度。

## Analyst consensus
20 家: 5 Strong Buy / 14 Buy / 1 Hold / 0 Sell / 0 Strong Sell（rec_summary，0m 至 -3m 四個時點數字完全相同，無變化）。買進評級占比約 95%。

- yf `recommendations` 只回傳上述四期彙總計數，沒有逐筆升降評等紀錄，無法列出具體 upgrade/downgrade 日期。
- 近期目標價調整（網路新聞，日期與數字多處互相矛盾，需對照原始研報）:
  - Rosenblatt: 目標價由 235 降至 140，評等 Neutral（TIKR 報導稱為 12/2）。
  - Jefferies: 目標價由 270 降至 205，維持 Buy，認為長期故事未變。
  - JPMorgan: 目標價由 335 降至 310，維持 Overweight（日期不明，報導提及 fiscal Q1 2027 結果）。另一則 StockTwits 標題 "execution is now clearly in question" 指 JPM 再次砍目標。
  - Stifel 亦有調降目標，日期不明。
- Benzinga 評等頁列示 15 of 16 Buy、1 Hold，與 yf 的 20 家計數不一致，屬來源差異。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 JSON 搜尋被工具拒絕（Claude Code 無法存取 www.reddit.com），本次無貼文樣本與情緒傾向數據。
- StockTwits: 無法取得。api.stocktwits.com 解析失敗（DNS ENOTFOUND），需在 session 網路設定中允許此網域後才能重試。
- X / 新聞: 一則 StockTwits 新聞轉述稱，散戶情緒於數日內由 "bearish" 翻為 "extremely bullish"，訊息量大增。此為二手轉述，未能直接驗證原始貼文，可信度低。
- 聲量: 無法量化。無 Reddit 或 StockTwits 原始計數，不提供相對於平常水準的估計。
- 主要話題（由新聞標題推估，非社群原文）:
  1. 12/1 財報後股價下跌，市場質疑毛利率走弱而營收持續成長。
  2. 光學（optical）業務成長能否跟上，以及執行力是否受質疑。
  3. SpaceX 相關需求是否反映在指引中（Jefferies 有此疑慮）。
  4. 「是否已見底」的逢低買進討論（TIKR 文章提出此問題）。
- 散戶傾向: 無法判定。僅有的二手線索偏向由悲觀轉為樂觀，但缺乏直接樣本支撐。

## Insider activity
過去 6 個月（2026-06-06 至 2026-12-06）: 買入 $0.00M，賣出約 $187.7M（43 筆中有 41 筆為市價賣出，另有 2 筆無價值欄位，見下）。沒有任何公開市場買入紀錄。

主要賣方（USD）:
| 內部人 | 職位 | 筆數 | 賣出金額 (USD M) | 備註 |
|---|---|---|---|---|
| CHENG CHI FUNG | CTO | 17 | 97.0 | 多為每筆約 27,500 股，節奏規律，疑似 10b5-1 計畫（未驗證） |
| LAM YAT TUNG | COO | 4 | 67.0 | 含一筆 100,000 股賣出（2026-09-25，約 $20.6M） |
| FLEMING DANIEL W | CFO | 3 | 13.5 | 另有 2026-06-30 一筆 25,000 股無價值紀錄 |
| BRENNAN WILLIAM JOSEPH III | CEO | 2 | 5.5 | 另有 2026-06-30 一筆 50,000 股無價值紀錄；其餘為贈與 |
| LAUFMAN JAMES L | Officer | 3 | 3.3 | |
| 其他董事 | Director | 3 | 1.5 | HOSEIN、SUTARDJA、DANESH |

- 無價值欄位的兩筆（CEO 50,000 股、CFO 25,000 股，皆為 2026-06-30）無法分類，可能為選擇權行使或代號不明的交易，需人工確認。
- 另有多筆股票贈與與董事年度授予（0 美元），不計入買賣淨額。
- 價格脈絡: 內部人賣出價區間約 $155–$281（2026-06 至 2026-10）。12/1 收盤 $117.02，低於多數賣出價。
- 資料時效: 最後一筆交易日為 2026-10-27，11 月至 12 月初無紀錄，可能資料延遲或確實無交易，需留意。

## Ownership shifts
- 內部人持股 9.09%。
- 機構持股 77.9%，流通股口徑 85.7%，機構數 1,339 家。
- yf 只提供當前快照，沒有季度機構持股變化趨勢，無法判斷集中度方向。

## Net sentiment score
- 分析師面: 偏多（約 95% Buy，目標價普遍仍高於 12/1 收盤價，但目標價持續下修）。信心: 高（樣本 20 家，但目標價下修趨勢需注意）。
- 內部人面: 偏空。6 個月約 $187.7M 純賣出、零買入，且集中於 CTO、COO。信心: 中（部分可能為計畫性賣出，無法確認）。
- 散戶面: 無法判定。Reddit 與 StockTwits 皆取不到，僅有一則二手轉述偏多。信心: 低。
- 綜合: 中性偏多（分析師偏多、內部人偏空、散戶缺資料）。整體信心: 低至中。

Divergence flag: 是。分析師與內部人方向相反：分析師 95% 買進，內部人 6 個月全為賣出。散戶面因資料缺失無法判定是否與分析師反向，故此旗標僅能確認分析師與內部人之間的背離。

## 資料缺口與矛盾
1. Reddit 與 StockTwits 未取得，散戶部分不完整。
2. 網路搜尋結果夾雜 2025 年與 2026 年報導，日期與價格數字多處不一致，例如「2026 年跌 15%」與「較 52 週高點 $308.67 跌 65%」並存；以 $117.02 計算約跌 62%。目標價日期亦不明。
3. analyst 人數 20 家（yf）與 15/16 Buy（Benzinga）不一致。
4. yf recommendations 沒有逐筆評等變動紀錄。

SENTIMENT REPORT COMPLETE
