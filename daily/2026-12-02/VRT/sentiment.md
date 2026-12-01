# Sentiment — VRT (Vertiv Holdings) as of 2026-12-02

資料來源與時效：yfinance 即時請求失敗（Yahoo cookie/crumb 無法連線），全部數值取自 `prices/yf/VRT.json` 快取，快取更新時間為 2026-12-01 10:17 UTC（早於 as-of，無 12-02 之後資料）。現價 $187.74 為快取值，非 12-02 收盤價。Reddit、StockTwits 直接 API 與 nasdaq.com 無法存取，改用 WebSearch，多數結果日期不完整，已標註。

## Analyst consensus

單位：USD（評級為家數，目標價為 USD，市值為 B）

| 指標 | 數值 | 備註 |
|---|---|---|
| 評級分布（現在，rec_summary） | Strong Buy 4 / Buy 23 / Hold 5 / Sell 0 / Strong Sell 0，共 32 家 | info 欄位顯示 30 家，家數口徑略有差異 |
| 4 個月前（-3m）分布 | Strong Buy 3 / Buy 21 / Hold 4，共 28 家 | 4 個月內 Buy 類淨增 3 家，Hold 增 1 家，無 Sell |
| recommendationMean | 1.44（1 = Strong Buy，5 = Sell） | 偏多 |
| 目標價 mean / median | $327 / $334 | 相對現價 $187.74，隱含上漲約 +74% |
| 目標價 high / low | $416 / $200 | low $200 疑為 2026-01 的舊目標，可能過時 |
| 52 週高 / 低 | $379.94 / $147.82 | 現價較 52 週高約回落 51% |
| 市值 | $72.3B（流通股 385.1M，價格 × 股數驗算一致） | |

近期評級動作（多為 WebSearch 轉述，日期大多未完整確認）：
- Wolfe Research：2025-12-09 由 Outperform 降至 Peer Perform，無目標價，理由為估值（NTM P/E 由約 13x 升至約 36x）。屬 6 個月窗口之外，但為近年首次不推薦。
- Barclays：2026-01-02 由 Equal-Weight 升至 Overweight，目標價 $200。
- Bernstein：上調目標價至 $376（時點約 2026 Q3 後）。
- GLJ Research：Sell 評級，目標價 $188（2026-10 版本）；另有 2025-08 版本（Sell，目標 $112）。兩版本細節互相矛盾，未能驗證，是目前唯一可見的 Sell 觀點。
- Jefferies：有降評報導，日期與評級未確認。
- 快取中的 rec_summary 與 recommendations 欄位內容完全相同，只提供家數，無逐筆升降評紀錄。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：直接存取未成功，WebSearch 未找到 2026-11 至 12 月的相關討論串，本欄 soft-fail，無法給出樣本與 tilt。
- **StockTwits**：直接 API 未取得。WebSearch 找到一篇 2026-10-28（Q3 財報當日）的 StockTwits 報導，描述 retail sentiment 在高訊息量下進入「extremely bullish」區間。另一篇標示 11/19 的「record high」文章年份不明，疑為 2025 年，不採信為 2026-11 證據。
- **X / 聚合站**：
  - AltIndex：情緒分數 74/100（偏多），頁面無日期，並註明近期低於 30 日均值，即降溫。
  - SentiSense：截至 2026-11-08 的 30 日情緒偏多，但較一個月前降溫，Reddit 側偏多。
  - Quiver：社群有人提到近期「dips」，年底交易清淡。
- **聲量（定性）**：財報前後訊息量高，11 月股價大跌後討論熱度回落，目前屬中等偏低，缺乏可量化的 mention count。
- **主要主題**：
  1. AI 資料中心建置週期，管理層表示「largest infrastructure buildout」加速（Q3 財報）。
  2. 估值與 out-year margin 疑慮（Wolfe、GLJ、Jefferies 的論點）。
  3. 11 月初股價重挫的歸因：AI 板塊疲弱、政策不確定性、資料中心專案可能延後（Trefis 轉述，未驗證）。
  4. Q3 2026 財報：EPS $2.21，高於預估 $1.82（+21%），全年 adjusted EPS 指引上調至 $7.10–7.20。

## Insider activity

視窗：2026-06-02 至 2026-12-02（6 個月）。USD，M 為百萬。

| 項目 | 筆數 | 金額 | 說明 |
|---|---|---|---|
| 公開市場買進 | 0 | $0 | 無內部人買進 |
| 公開市場賣出 | 1 | $3.88M | Edward L. Monser（Director），2026-09-01，15,287 股，價 $249–256 |
| 選擇權行權（配對上述賣出） | 1 | $0.18M | Monser 同日行權 15,287 股，行權價 $11.50，非新增部位 |
| 贈與 | 1 | 未報價 | CEO Giordano Albertazzi，2026-09-08，118,523 股（若依 9 月約 $250 估算約 $30M，僅為量級參考） |
| 獎勵發放（非市場交易） | 多筆 | 小額或 $0 | CEO、CFO、CTO 等，含 2026-10-05 Michael Resha（Officer）$0.81M 獎勵 |

- **淨額（6 個月）**：公開市場買進 $0，賣出約 $3.9M，淨賣出約 $3.9M，主要來自單一董事。
- **6 個月窗口之外的大量賣出（背景）**：2026-02-26 至 03-06，約 6 筆公開市場賣出合計約 $123M（含 Fradin Roger B. $51.4M、Monser $19.0M、Reinemund Steven S. $25.4M、Cote David M. $10.2M），價位約 $240–260。
- **Quiver 數據差異**：其 6 個月統計為 0 買 / 7 賣，與 yfinance 的 1 筆公開賣出不一致，可能是計算口徑不同（含行權配對），本報告以 yfinance 逐筆為準。

## Ownership shifts

- 機構持股 83.9%（機構數 2,658），內部人持股 0.25%。
- 最新 13F（季末 2026-09-30）前 9 大持股，10 家中 8 家增持：
  - BlackRock 8.10%，31.2M 股，QoQ **-13.1%**（唯一明顯減持的大型機構）
  - Vanguard Capital 6.54%，+0.4%
  - Vanguard Portfolio Mgmt 4.74%，+2.0%
  - State Street 4.31%，+0.4%
  - T. Rowe Price 2.94%，**+24.3%**
  - JPMorgan 2.85%，+9.0%
  - Geode 2.37%，+1.1%
  - Bank of America 2.20%，+2.1%
  - Morgan Stanley 2.13%，**+18.9%**
  - Norges Bank 1.26%（6/30 資料），-2.7%
- 解讀：股價自高點大幅回落的同時，主動型機構在 Q3 加碼，屬偏多訊號。

## Net sentiment score

- **分項**：
  - 分析師：**強烈偏多**（信心：高，評級家數面；低，目標價面，因 $327 mean 與 $188 現價落差過大，且部分目標可能為舊值）。
  - 散戶：**偏多但降溫**（信心：低，來源多為聚合站或日期不完整，Reddit、StockTwits 未能直接取得）。
  - 內部人：**中性偏空**（6 個月無買進，僅 1 筆公開賣出；但 2026-02 至 03 有大量賣出）。
  - 機構持股變化：**偏多**（10 家中 8 家增持）。
- **綜合**：**偏多（bullish）**，信心**中低**。主要支撐為分析師評級與機構加碼，扣分來自散戶降溫、內部人 2 月至 3 月的集中賣出，以及股價自 52 週高回落約 51% 所反映的市場信任落差。
- **Divergence flag：否**。分析師與散戶方向一致（皆偏多），沒有相反訊號。但有一個值得注意的「價格與賣方」落差：股價大跌而目標價仍高於現價約 74%，市場可能不採信目標價，這一點建議下游留意。

## 資料缺口與風險提示

1. Yahoo 即時資料不可用，全部以快取（12-01）為準，現價非 12-02 收盤。
2. Reddit、StockTwits 直接存取失敗，散戶面主要依賴聚合與轉述，信心偏低。
3. 多筆評級與新聞日期不完整（Bernstein、Jefferies、GLJ 兩版本、StockTwits 11/19 文章），已標註為未確認。
4. 目標價 low $200 與部分目標可能為 2026-01 之前的舊值，平均目標價可能高估現況。
5. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
