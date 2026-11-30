# Sentiment — IBM as of 2026-12-01

## 資料狀態
- yf 即時 feed 在本沙箱被阻擋（actions、news 均 403 / ConnectionError），以 repo 快取 `prices/yf/IBM.json`（_refreshed_at 2026-11-30T19:00 UTC）為準。
- 注意：yf.py 子命令名稱為 `inst_holders` / `major_holders` / `recommendations` / `insider`；`ratings` 與 `holders` 不是合法子命令。
- Reddit、StockTwits 直接抓取與 finance 網站皆未嘗試（依規定不重試被封主機）。散戶資料僅能用 WebSearch 二手摘要，時間點多為 2026-06 以前，無 2026-11 的直接讀數。
- 2026-12-01 之後的資料一律視為未知。

## Analyst consensus

**評級分布（快取 rec_summary，0m 為最新快照）**

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | Buy 合計 (SB+B) | 合計家數 |
|---|---|---|---|---|---|---|---|
| 0m（最新）| 3 | 10 | 11 | 1 | 1 | 13 | 26 |
| -1m | 3 | 9 | 11 | 1 | 1 | 12 | 25 |
| -2m | 3 | 9 | 10 | 1 | 1 | 12 | 24 |
| -3m | 3 | 10 | 10 | 1 | 1 | 13 | 25 |

- 結論：13 買 / 11 持有 / 2 賣（以 26 家計）。四個月評級結構大致持平，Hold 由 10 增至 11，Buy 波動 12–13。
- 注意：快取 `info.numberOfAnalystOpinions` 為 24，與 rec_summary 合計 26 不一致，屬不同統計口徑或時點。
- 目標價（快取 info，USD）：均值 260.52、最高 300.00、最低 174.00；現價 246.93；對均值的上行空間約 5.5%。recommendationMean 2.23（買進區間）。
- 最近財報：2026-10-21，EPS 2.95 對比預估 2.87，超預期 +2.7%。下次財報預定 2027-01-27（EPS 預估 4.63）。

**評級變動（僅 WebSearch 二手來源，未經原始來源核實；依時間倒序）**
- Evercore ISI：Outperform，目標 $315（2026-11-19，會後重申，在統計窗內）。
- Baird：首次覆蓋 Neutral，目標 $230（2026-07-21）。
- Oppenheimer：由 Outperform 降至 Perform（2026-07-15）。
- HSBC：由 Hold 降至 Reduce，目標 $191（2026-07-14）。
- DZ Bank：由 Hold 升至 Buy，目標 $295（2026-04 前後）。
- JPMorgan：升至 Overweight，目標 $291（2026 上半年）。
- Citi、Jefferies：維持 Buy，目標均上調至 $280。
- UBS：由 Sell 升至 Neutral，目標 $236（2026-02-25）。
- Erste Group：由 Buy 降至 Hold（2026-02-18）。

**目標價口徑衝突**：二手摘要引用 StockAnalysis 共識目標約 $315、StreetInsider 約 $301，與快取 targetMeanPrice 260.52 不一致。原因為統計家數與時點不同，本報告以快取為主數值，並保留二手數字對照。

## Institutional / insider flow

**內部人（yf insider，6 個月窗 2026-06-01 至 2026-11-30）**
- 公開市場買進：0 筆、$0。
- 公開市場賣出：1 筆。THOMAS ROBERT DAVID（Officer）2026-08-26 賣出 25,000 股，@$230.32，約 $5.76M。
- 凍結股數、無金額的列（ROBINSON ANNE 2026-07-01 7,295 股，無交易說明）：推測為歸屬或扣繳，無法歸類，未計入金額。
- 贈與：FEHRING NICOLAS A. 2026-06-04 400 股，$0。
- 淨額：買 $0 / 賣 $5.76M，淨 −$5.76M。
- CEO KRISHNA ARVIND、CFO KAVANAUGH JAMES J.：窗內無公開市場交易，僅有 2026-01-30 的股票獎勵（$0）。

**窗外背景（不計入 6 個月淨額）**
- 2026-01-30：FARR DAVID N（董事）買進 1,000 股，@$304.00，約 $0.30M。
- 2026-02-25：MIEBACH MICHAEL（董事）買進 434 股，約 $0.10M；HOWARD MICHELLE J.（董事）買進 50 股，約 $0.01M。
- 2025-03-03：THOMAS ROBERT DAVID 賣出 26,543 股，約 $6.7M。

內部人持股比例 0.16%（major_holders）。

**機構持股（inst_holders，13F 截至 2026-09-30）**
- 機構持股比例 64.6%，機構家數 4,295。
- 主要持有人與季變動：

| 機構 | 持股比例 | 季變動 |
|---|---|---|
| BlackRock | 8.04% | −1.0% |
| Vanguard Capital Management | 6.52% | +0.5% |
| State Street | 5.91% | −0.3% |
| Vanguard Portfolio Management | 3.01% | +0.5% |
| Geode | 2.53% | +2.1% |
| Morgan Stanley | 1.79% | −3.0% |
| Bank of America | 1.66% | +4.8% |
| Capital World Investors | 1.16% | −32.5% |
| JPMorgan | 1.13% | 未列 |

- 結論：指數型被動持有人變動小；Capital World 大幅減持（−32.5%），為本季最明顯的主動型減碼訊號。

## Retail / social sentiment（僅 WebSearch 二手摘要，無直接讀數）

- Reddit（r/wallstreetbets、r/stocks）：未直接抓取（封鎖）。二手報導引用 Reddit 評論者的正面看法，例如「IBM making smart moves. They're not burning cash on speculative AI like others.」（來自二手轉述）。另一類質疑集中在估值與 AI 需求能否支撐溢價。
- StockTwits：未直接抓取。二手報導顯示：
  - 2026-02 大跌後，散戶視為「generational buying opportunity」，情緒轉為 bullish。
  - 2025-07 情緒曾為 bearish（38/100）。
  - 2025-12 social 情緒約 48/100，屬中性。
- X / 新聞：2026-06 Axios 報導 IBM 成為散戶「迷因股」，提到 WSB 提及度上升與買權買盤增加，為最近一次的聲量訊號。
- 聲量（buzz volume）：定性判斷，2026-06 前後高於往常。2026-11 無資料，無法確認目前聲量。標示為未知。
- 主題：
  - 正面：AI 策略務實、不燒錢、大跌後的逢低買入敘事。
  - 負面：估值、AI 能否變現、mainframe 疲弱、Anthropic COBOL 工具的威脅（2026-02 股價大跌的觸發因素）、2027 年軟體成長的考驗。

## 淨情緒評分

- 分析師：偏多（13/26 買進、目標均值高於現價約 5.5%，但幅度有限，二手目標價差異大）。信心：中。
- 內部人：偏空訊號（窗內僅 1 筆 $5.76M 公開賣出、無買進；但 2026-01/02 有董事小額買進）。信心：中低。
- 機構：中性（被動持有穩定，Capital World 大幅減持，Bank of America 與 Geode 加碼）。信心：中。
- 散戶：中性偏不明（最近直接讀數缺失，二手資料止於 2026-06；2026-06 出現迷因化討論）。信心：低。
- 綜合：中性（neutral），信心中低。

**背離旗標：部分（不完全確定）**。分析師整體偏多，內部人於窗內淨賣出。散戶在 2026-11 的傾向無法確認，因此無法判斷與分析師是否方向相反。

SENTIMENT REPORT COMPLETE
