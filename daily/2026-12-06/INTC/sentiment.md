# Sentiment — INTC as of 2026-12-06

注意：環境日期為 2026-12-05，本報告依任務指定的 2026-12-06 作為 as-of 日期。Reddit 與 StockTwits 均無法取得，retail 面向資料不完整，綜合評分信心偏低。

## Analyst consensus
目前 49 家覆蓋：**14 buy**（含 strong buy 2）/ **34 hold** / **1 sell**（yfinance rec_summary，0m 期間）。

| 期間 | Buy（含 Strong Buy） | Hold | Sell（含 Strong Sell） |
|---|---|---|---|
| 目前 (0m) | 14 | 34 | 1 |
| 1 個月前 (-1m) | 12 | 36 | 1 |
| 2 個月前 (-2m) | 15 | 32 | 2 |

過去兩個月整體穩定，無明顯評等集體轉向。

- 近期評等動向（次級來源，日期部分不完整，未經逐筆核實）：JP Morgan 由 underweight 上調至 neutral（2026-10）；Piper Sandler 2026-09 首次覆蓋給 neutral；Citi 維持 sell（日期不明）；KGI Securities 有上調報導（日期不明）。
- 目標價：來源互相矛盾，約 $45 至 $200 不等（HSBC Buy $200 為 7 月資料）。不採用單一數字。
- 資料差異：Investing.com 12/5 快照為 13 buy / 30 hold / 5 sell，與 yfinance 不一致，以 yfinance 為準。
- `recommendations` 端點回傳的內容與 `rec_summary` 相同，沒有逐筆升降評等的歷史紀錄。

## Retail social
- **Reddit**：無法取得。WebFetch 無法連線 www.reddit.com，r/wallstreetbets 與 r/stocks 的近期貼文均未取得，無法判斷 tilt。
- **StockTwits**：無法取得。api.stocktwits.com 解析失敗（DNS），需於 session 網路設定允許此網域。本次未重試。
- **X / 新聞搜尋**：兩次搜尋的結果多為新聞與 StockTwits 文章標題，且多數日期落在early 2026 至 9 月。
  - 可見的最近指標：一篇 Yahoo 文章稱 sentiment 在 30 天內由 72.69 降至 40.35，文中未標示日期，推測為 2026 上半年資料。
  - 早期 StockTwits 讀數曾處於 "extremely bullish" 區間（1 月），一項 1 月投票中 68% 受訪者看好轉機。
  - 12 月的 retail tilt 無法判定。
- **Buzz 量**：無法量化，沒有可用的 mention count。
- **主要主題**（來自次級文章，時效不明）：
  - 代工（foundry）與 AI 轉型的敘事，市場以此作為多方論點。
  - 管理層執行力與獲利能力的疑慮。
  - 政府持股形成的下檔支撐論（headline: "Downside Is Capped By Uncle Sam"）。
  - 次級文章引用的 Q1 2026 數據：GAAP 淨損 $3.73B、自由現金流 -$3.87B（USD，未與 10-Q 核對）。
- 代表性標題（非貼文引用）：「Retail Traders Feel Selloff Is Overdone」，顯示 retail 曾在回檔時偏向逢低買進。

## Insider activity
6 個月窗口（2026-06-06 至 2026-12-06）：**淨買入 $19.71M，無有金額的賣出**。

| 日期 | 人員 / 職位 | 交易 | 股數 | 價格 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-11-02 | Tan Lip-Bu / CEO | 買入（間接持有） | 150,000 | $64.73 | 9.71 |
| 2026-08-11 | Tan Lip-Bu / CEO | 買入（間接持有） | 105,263 | $95.00 | 10.00 |
| 2026-10-30 | Nagasubramaniyan / COO | 無價格交易（性質未標示） | 179,698 | — | 不計入 |
| 2026-07-30 | Nagasubramaniyan / CTO | 無價格交易（性質未標示） | 33,007 | — | 不計入 |

- 金額已核對：150,000 × $64.73 ≈ $9.71M；105,263 × $95.00 ≈ $10.00M。
- 無價格的兩筆多半是 RSU 歸屬或代扣，不應解讀為買入或賣出。
- 窗口外的前期交易（2026-05-29 CTO 賣出約 $2.49M；2026-05-01 Miller 賣出約 $4.01M）不計入。

重點是 CEO 在 2026 年 8 月與 11 月兩次公開市場買入，價格區間約 $65 至 $95。次級來源提到股價約 $60，但未經驗證。

## Ownership
- 機構持股：69.1%（流通股占比 79.3%），機構數 4,539。
- 內部人持股：12.9%。
- 只有單一時點快照，沒有歷史序列，因此**機構集中度趨勢無法判定**。

## Net sentiment score
**綜合：中性偏多（信心中低）**
- 分析師：中性。hold 占 69%，buy 占 29%，sell 占 2%，過去兩個月穩定。
- 內部人：偏多。CEO 6 個月淨買入 $19.71M，為本次最強的訊號。
- Retail：無法判定，因 Reddit 與 StockTwits 皆無法取得，最近的可用資料也不在 12 月。

**Divergence flag：否（無法完整判定）**。分析師與內部人方向不互相衝突，但 retail 缺資料，無法確認是否與分析師方向相反。

## 資料缺口
1. Reddit：WebFetch 無法連線，需確認網路政策。
2. StockTwits：api.stocktwits.com 需加入 session 允許清單。
3. 12 月 retail 資料：現有搜尋結果時效不足。
4. 逐筆評等歷史：`recommendations` 端點未回傳逐筆資料。
5. 機構持股歷史：只有單點快照。

參考來源（搜尋結果）：
- https://uk.investing.com/equities/intel-corp-consensus-estimates
- https://www.nasdaq.com/articles/kgi-securities-upgrades-intel-intc
- https://finviz.com/news/252706/citi-keeps-a-sell-rating-on-intel-corporation-intc
- https://stocktwits.com/news-articles/markets/equity/intel-stock-down-over-20-since-q4-report-retail-traders-feel-downside-is-capped-by-uncle-sam/cmyali1R4hM
- https://stocktwits.com/news-articles/markets/equity/is-intel-stock-a-buy-after-its-worst-dip-in-over-a-year-retail-traders-feel-selloff-is-overdone/cmy7gheR4WF

SENTIMENT REPORT COMPLETE
