# Sentiment — RGTI as of 2026-12-16

> 資料時效說明：yf 工具的 Yahoo 即時連線遭 proxy 403 阻擋，analyst / insider / holder 資料來自 repo 快取（`"source":"cache"`，屬正常）。Reddit 直接 JSON 被拒（WebFetch 回報 "unable to fetch from www.reddit.com"），StockTwits 的 `api.stocktwits.com` DNS 無法解析，兩者皆 soft-fail，未取得。零售面僅能以 WebSearch 摘要補充，多數結果日期不明或屬較早期間。本報告不採用 2026-12-16 之後的任何資料。價格參考為 `prices/RGTI.csv` 最後完整收盤 2026-12-14 $9.98；2026-12-15 列的成交量為 0，視為未確認。

## Analyst consensus

**BUY% = 64%（9 / 14）**，rec_summary（0m，快取）為 1 Strong Buy / 8 Buy / 4 Hold / 1 Sell / 0 Strong Sell，共 14 家。Hold 29%（4 / 14），Sell 7%（1 / 14）。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（當期） | 1 | 8 | 4 | 1 | 0 | 14 |
| -1m（上月） | 1 | 8 | 4 | 0 | 0 | 13 |

Recent moves:
- 相較上月，Sell 由 0 增為 1，總家數由 13 增為 14。快取的 rec_summary 無法判斷這是既有覆蓋者降評還是新覆蓋者給 Sell，需對照個別券商動作確認。
- `recommendations` 工具只回傳彙總計數，沒有逐筆評等變動明細，無法從 yf 確認升降評日期。
- WebSearch 可見 TD Cowen 於 2026-02-12 由 Buy 降為 Hold，理由為估值過高（來源：[Yahoo Finance](https://finance.yahoo.com/news/rigetti-computing-shares-drop-9-205601244.html)、[CoinCentral](https://coincentral.com/rigetti-computing-rgti-stock-falls-8-8-on-td-cowen-downgrade/)）。部分來源稱 TD Cowen 同時移除目標價，但無法從一手報告確認。
- AAII 報導指截至 2026-12-04，上一個月無分析師變動評等（[AAII](https://www.aaii.com/investingideas/article/575926-why-rigetti-computing-inc8217s-rgti-stock-is-up-522)）。此說法與上表 -1m 到 0m 的 Sell 增加不完全一致，需以後續資料核對。
- 目標價：快取 `info` 欄位 targetMeanPrice 為 $18.99（numberOfAnalystOpinions 13），約為 2026-12-14 收盤 $9.98 的 1.9 倍。其他來源的共識目標價不一（如 TipRanks 舊資料 Moderate Buy 7 Buy / 3 Hold；Yahoo 引用 $38.85，日期不明）。各來源樣本與日期差異大，本報告以快取 $18.99 為準，其他數字僅作背景。

結論：評等面仍偏多（BUY 64%），但目標價水準明顯高於股價，且近期有估值相關降評。評等與目標價之間的落差需留意。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：WebFetch 被拒，未取得 threads 清單、分數與發文量。無法量化討論量，也無法給出精確 tilt。
- **StockTwits**：`api.stocktwits.com` DNS 解析失敗，未取得訊息流與 bullish / bearish 標籤。若要補上，需在 session 網路設定中允許該網域。
- **X / 新聞摘要（WebSearch）**：
  - 一則 Motley Fool 轉載文章稱市場對該股的熱情降溫，並指 P/S 約 1,000 倍（日期不明）。
  - 一篇 Yahoo Finance 文章標題為 "Valuation Concerns Trigger Selling"，描述股價因估值擔憂下跌（發文日期為 2026 年 2 月，非本期）。
  - 一篇 Zacks 來源文章指 P/B 15.06X，高於產業平均 5.4X，並提到營收下滑、毛利率收縮與持續營業虧損（期間為較早季度）。
  - 一則以股價摘要為主的報導指 2026-12-10 收盤 $11.30，當日下跌約 5.7%，12 月迄今上漲約 19.8%，相對強弱指標偏弱（來源為聚合網站，數字未與 prices 快取逐一核對）。
- **Reddit / StockTwits / X 討論量相對基準**：無法取得，標示為未知。
- **傾向**：無法以一手社群資料判定。現有可見的零售與新聞聲量偏空至中性，但時間分散，信心低。

**主要主題（從可見摘要歸納）**
1. 估值過高（P/S、P/B 偏離同業）。
2. 營收成長不足與持續虧損。
3. 量子概念股受市場情緒影響大，個股波動放大。
4. 2026 年 2 月 TD Cowen 降評後的情緒轉弱仍被提及。

## Insider activity

Net 6mo（2026-06-16 至 2026-12-16）：**$0 open-market buys，$4.32M sells**（USD，依 yf insider 原始 Value 加總）。淨額為 -$4.32M，屬淨賣出。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-06-22 | Johnson Ray O | Director | 賣出 @ $20.55 | 84,944 | 1.75 |
| 2026-08-20 | Rivas David | COO | 賣出 @ $16.79 | 9,038 | 0.15 |
| 2026-08-20 | Bertelsen Jeffrey A | CFO | 賣出 @ $16.89 | 3,860 | 0.07 |
| 2026-09-03 | Bertelsen Jeffrey A | CFO | 賣出 @ $15.00 | 25,000 | 0.38 |
| 2026-09-09 | Kulkarni Subodh K | CEO | 賣出 @ $15.68 | 120,000 | 1.88 |
| 2026-11-20 | Rivas David | COO | 賣出 @ $7.78 | 9,277 | 0.07 |
| 2026-11-20 | Bertelsen Jeffrey A | CFO | 賣出 @ $7.79 | 3,979 | 0.03 |

- 期間內另有 2 筆選擇權行使（非公開市場買入，不計入買方）：Bertelsen 2026-09-03 行使 25,000 股（成本 $15K），Kulkarni 2026-09-09 行使 150,000 股（成本 $145K）。
- 2026-06-09 四位董事各獲 9,208 股股票獎勵（$0 價值），屬薪酬性質，不計入買賣。
- 單位檢查：Kulkarni 120,000 股 × $15.68 ≈ $1.88M，與原始 Value 吻合。
- Notable：CEO Kulkarni 9 月賣出約 $1.88M 為期間最大單筆之一；CFO 與 COO 於 11 月 20 日以約 $7.8 價位賣出，為期間低點附近的交易。Director Johnson 6 月以 $20.55 賣出 $1.75M。
- 內部人持股比例 1.68%（major_holders 快取）。
- 中長期觀察：2025 年至 2026 年，內部人以賣出為主，期間幾乎沒有公開市場買入紀錄（僅見 2025-03 與 2026-03 的股票獎勵）。

## Ownership shifts

- 機構持股比例 50.7%（major_holders 快取），機構數 641 家。
- 前十大機構（截至 2026-09-30，快取）：BlackRock 7.95%（季減 4.5%）、Vanguard PM 5.98%（增 3.1%）、Vanguard CM 4.38%（增 4.0%）、State Street 3.74%（增 8.4%）、Geode 2.52%（微減）、Morgan Stanley 1.76%（增 27.5%）、Shaw D.E. 1.17%（減 25.0%）、Unicom Systems 1.03%（持平）、Van Eck 1.00%（增 80.5%）、Defiance ETFs 0.99%（微減）。
- 趨勢：前十大中多數為指數型與被動基金，本季增減多為被動調整。主動型部位變動較小（Morgan Stanley 增、Shaw 減），信號強度低。
- 注意：快取的持股日期為 2026-09-30，早於本報告日期約兩個半月，無法反映 Q4 變化。

## Net sentiment score

**Composite：偏空至中性（信心：低）**

| 面向 | 訊號 | 權重觀察 |
|---|---|---|
| 分析師評等 | 偏多（BUY 64%，1 Sell） | 中 |
| 分析師目標價 | 目標價與股價差距大，近期有估值降評，偏謹慎 | 中 |
| 內部人 | 淨賣出 $4.32M，無公開市場買入 | 中高 |
| 零售社群 | 無一手資料，可見摘要偏空至中性 | 低（資料缺口） |
| 機構持股 | 以被動調整為主，無明顯主動加碼或撤出 | 低 |

- 評等偏多、內部人與估值訊號偏空，綜合判斷為偏空至中性。
- 信心低的主因：Reddit 與 StockTwits 皆未取得，零售面只能依未標日期的摘要推測；analyst 資料為快取，無逐筆變動；機構持股日期為 2026-09-30。

**Divergence flag：是（有限度）**
- 分析師評等（64% BUY）與內部人行為（集中賣出）出現方向分歧。
- 零售面無法以一手資料判定，因此無法確認是否與分析師方向相反。若日後取得 Reddit 或 StockTwits 資料，需再核對零售 tilt 是否與評等反向。

SENTIMENT REPORT COMPLETE
