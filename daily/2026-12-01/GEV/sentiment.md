# Sentiment — GEV as of 2026-12-01

資料基準：分析師與持股數據為工具輸出（yf 快取 fallback）；價格為 2026-11-30 收盤 $770.73（prices/GEV.csv）。單位：USD，金額以 M / B 表示。

## Analyst consensus

當前（0m）共 37 位分析師：7 Strong Buy / 25 Buy / 5 Hold / 0 Sell / 0 Strong Sell，買方占比 86.5%，無賣出評等。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 | 買方占比 |
|---|---|---|---|---|---|---|
| 0m（當前） | 7 | 25 | 5 | 0 | 37 | 86.5% |
| -1m | 6 | 26 | 6 | 0 | 38 | 84.2% |
| -2m | 6 | 24 | 7 | 0 | 37 | 81.1% |
| -3m | 6 | 24 | 7 | 0 | 37 | 81.1% |

趨勢：三個月內買方占比由 81.1% 升至 86.5%，Hold 由 7 降至 5，賣方評等始終為 0。

近期評等變動（僅來自 WebSearch，日期與數字可信度低，需獨立確認）：
- Erste Group：Buy 降至 Hold，搜尋摘要標示 2026-11-18，理由為 2027 年客戶訂單成長放緩。
- BNP Paribas：Buy 降至 Hold，目標價 $1,179，日期不明。
- JPMorgan：維持 Overweight，目標價由 $1,035 降至 $1,000，日期不明。
- Citi：維持 Neutral，目標價由 $1,125 降至 $1,000，日期不明。
- HSBC：升至 Buy，目標價由 $1,040 升至 $1,100，日期不明。
- 目標價區間約 $940–$1,450，中位數約 $1,000，較 11/30 收盤 $770.73 高約 30%。
- 某聚合站顯示平均目標價 $538.85，與其他來源明顯不符，判定為過時資料，予以排除。

工具限制：`recommendations` 與 `rec_summary` 回傳相同的彙總表，沒有逐筆評等異動紀錄，因此個別升降評無法由工具驗證。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。沙箱封鎖 Reddit，且 WebSearch 未找到相關貼文。
- StockTwits / X：直接抓取被封鎖，未重試。WebSearch 結果多為 StockTwits 新聞標題，如「Retail Ignores Guggenheim Downgrade」、「Retail Finds Buying Opportunity」，顯示散戶傾向逢低買進，但文章日期多不明或為 2025 年。
- LunarCrush 頁面稱 $GEV 過去 24 小時社群情緒 85% 正面，頁面無日期，時效無法確認，低可信度。
- 聲量：無可靠計數來源，無法與常態比較，僅能定性判斷為「無法量化」。
- 主要主題：AI 資料中心與電力需求、wind 業務是否已觸底（HSBC 認為已「derisked」）、估值偏高風險、以及 Q2 財報 EPS 未達預期後的下跌（日期未獨立確認）。

散戶傾向：偏多但低信心，僅依賴少數不可驗證來源。

## Insider activity

Net 6mo（2026-06-01 至 2026-12-01）：買入 $0.00M，賣出 $4.57M，淨額 -$4.57M。
- 2026-06-01：Victor Abate（Officer），賣出 4,819 股 @ $948.08，$4.57M。

Trailing 約 9 個月（2026-03-01 起）公開市場賣出合計 $11.54M，買入為 0：

| 日期 | 人員 | 職位 | 股數 | 金額（USD M） | 性質 |
|---|---|---|---|---|---|
| 2026-03-03 | Steven Baert | Officer | 5,300 | 4.51 | 賣出 @ $850.00 |
| 2026-04-27 | Scott Strazik | CEO | 44,496 | 5.35 | 期權轉換（行使價 $92.13–149.78），無對應賣出紀錄 |
| 2026-05-14 | Matthew Potvin | Officer | 2,333 | 2.47 | 賣出 @ $1,059.09 |
| 2026-05-14 | 8 位董事 | Director | 495–1,350 | 無金額 | 推測為年度股權獎勵 |

- 內部人賣出價格（$850–$1,059）均高於 11/30 收盤 $770.73。
- 資料缺口：工具最後一筆為 2026-06-01，6–11 月無任何紀錄，可能為無交易或資料延遲，未能確認。

## Institutional / ownership

- 機構持股 79.99%（4,222 家），內部人持股 0.14%。
- 前十大機構合計約 36.1%（以 2026-09-30 的 13F 為準）。

| 機構 | 持股比例 | 股數（M） | 較前期變動 |
|---|---|---|---|
| BlackRock | 7.97% | 21.10 | -3.06% |
| Vanguard Capital Mgmt | 6.59% | 17.44 | -0.66% |
| FMR | 5.58% | 14.77 | -8.57% |
| State Street | 4.42% | 11.70 | -0.55% |
| Geode Capital | 2.43% | 6.43 | +1.32% |
| Morgan Stanley | 2.07% | 5.49 | -4.01% |
| Capital World Investors | 1.93% | 5.12 | +2.25% |
| Fisher Asset Mgmt | 1.86% | 4.92 | +38.25% |
| Vanguard Portfolio Mgmt | 1.80% | 4.78 | +1.10% |
| JPMorgan | 1.42% | 3.77 | -39.78% |

前十大中 4 家增持、6 家減持。主動型基金 FMR 與 JPMorgan 明顯減持，Fisher 大幅加碼，指數型基金變動幅度小。

## Net sentiment score

- 分析師：偏多。買方占比 86.5%，無賣出評等；但近期出現降評與目標價下修。
- 內部人：偏空。近 6 個月僅有賣出，無買入；近 9 個月賣出 $11.54M。
- 機構：中性。前十大淨減持，主動型減持與 Fisher 加碼並存。
- 散戶：偏多，信心低。

綜合評估：中性（neutral），信心低至中。

Divergence flag：否。散戶（低信心）與分析師方向一致，皆偏多。內部人賣出與分析師偏多存在分歧，值得留意。

## 資料品質與限制
- `ratings` 與 `holders` 不是有效子命令，已改用 `recommendations` / `rec_summary` 與 `major_holders` / `inst_holders`。
- yf 即時來源因 cookie/crumb 失敗而改用快取，屬沙箱預期行為。
- 目標價與評等異動僅能由 WebSearch 取得，日期多數不明，未獨立驗證。
- Reddit 與 StockTwits 直接抓取被封鎖，未重試，未以 WebFetch 讀取任何金融網站。
- 所有超出 2026-12-01 的資料均視為未知，本報告未採用。

SENTIMENT REPORT COMPLETE
