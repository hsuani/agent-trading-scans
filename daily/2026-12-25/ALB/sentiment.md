# Sentiment — ALB (Albemarle) as of 2026-12-25

資料來源與限制：yf CLI 的 Yahoo 即時端點被代理阻擋（query2.finance.yahoo.com / fc.yahoo.com 回 403），analyst / insider / holders 數據取自 `prices/yf/ALB.json` 快取（檔案時間 2026-12-24 15:09，屬前一日快照）。Reddit 與 StockTwits 直連依規定未嘗試，改以 WebSearch 取得的第三方摘要判讀，多數結果日期早於 2026 年 12 月，已標註。2026-12-25 之後的資料一律視為未知。

## Analyst consensus

快取快照：**14 buy（含 2 strong buy）/ 8 hold / 0 sell**，共 22 筆評級（yf rec_summary）。買進比例約 64%，賣出為 0。

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 目前股價（快取） | 82.54 | USD |
| 分析師平均目標價 | 123.84 | USD，較現價約 +50% |
| 目標價區間 | 83.00 – 190.00 | USD，低點幾乎等於現價 |
| 分析師家數（info） | 21 | 與 rec_summary 合計 22 略有差異，屬來源口徑不同 |
| 52 週高 / 低 | 221.00 / 76.34 | USD，現價距高點約 -63% |
| 市值（快取） | 9.74 | USD B（118.0M 股 × 82.54 ≈ 9.74B，已核對） |

評級結構趨勢（yf recommendations，由近至遠）：

| 期間 | Strong Buy | Buy | Hold | Sell | 合計買進類 |
|---|---|---|---|---|---|
| 0m（現在） | 2 | 12 | 8 | 0 | 14 |
| -1m | 2 | 12 | 8 | 0 | 14 |
| -2m | 2 | 12 | 9 | 0 | 14 |
| -3m | 3 | 10 | 9 | 0 | 13 |

近三個月 Hold 由 9 降至 8，買進類由 13 增至 14，屬小幅偏多，沒有賣出評級出現。

近期調整（來源為 WebSearch 摘要，未經主要來源逐筆核對，個別數字互相矛盾）：
- Citi 升評 Buy，目標價 225（2026-06-18，Investing.com 摘要）。
- Rothschild Redburn 降評 Hold（2026-04-22，Investing.com 摘要）。
- UBS 目標價由 175 調降至 150，維持 Buy（2026-10-05，Benzinga 摘要）。
- Mizuho：Benzinga 摘要記為目標價 140 調至 130、維持 Neutral（2026-10-01）；另一則 MarketBeat 標題為升評 Outperform（2026-10-14）。兩者評級互斥，**DATA_UNAVAILABLE（需主要來源確認）**。
- AAII 摘要：截至 2026-11-30 近一個月 0 家升評、1 家降評。

目標價來源分歧：Simply Wall St 共識約 140.55 USD，Bullstory（2026-12-13 驗證）平均 134.22 USD（21 家，區間 86–211），yf 快取為 123.84 USD。三者皆高於現價，但數字不一致，以 yf 快取為主要基準。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次 WebSearch 未找到 ALB 相關 2026 年 12 月討論串，**DATA_UNAVAILABLE**。直連 Reddit 依規定未嘗試。
- StockTwits：可查到的摘要多為 2025 年 8 月至 2026 年 3 月，例如 2025-09 情緒偏空、2026-03 Deutsche Bank 升評後短暫「極度看多」。2026 年 12 月的即時情緒讀數 **DATA_UNAVAILABLE**。
- X / 新聞輿情：2026 年 12 月的可靠摘要不足。Benzinga 2026-09 摘要指選擇權交易負向情緒多於正向；MarketBeat 新聞情緒分數 0.05，低於 Materials 板塊平均 0.36；空頭部位 2.22% 增加（日期不明，約 2026 年 12 月前後）。
- 聲量（buzz volume）：無法對 2026 年 12 月與歷史基線做量化比較，標為 **DATA_UNAVAILABLE**。

主要討論主題（依可得摘要歸納）：
- 鋰價循環與中國供給：CATL 礦場停產與復產的消息，多次造成 ALB 與鋰概念股急漲或急跌。
- 估值修復論：TradingView 作者認為市場以悲觀預期懲罰 ALB，股價已遠低於分析師目標價。
- 供給過剩疑慮：舊文仍有人認為鋰供給過剩壓制價格。
- 代表性觀點（摘要引述，≤15 字）：「market is punishing ALB based on trailing pessimism」（TradingView 作者）。

## Insider activity

6 個月視窗：2026-06-25 至 2026-12-25（不含股票授予 Stock Award 與 Gift 等非市場交易）。

| 類別 | 金額 | 筆數 | 備註 |
|---|---|---|---|
| 公開市場買進 | 0.00M USD | 0 | 無 |
| 公開市場賣出 | 0.11M USD | 1 | 合計約 0.108M USD |
| 淨額 | -0.11M USD | — | 規模小 |

Notable：
- **Cynthia Renee Lima**（Officer），2026-12-11，賣出 1,369 股，價格 79.11 USD，約 0.108M USD（已核對 1,369 × 79.11 ≈ 108,300）。
- 視窗外但值得留意：CEO **Jerry Kent Masters** 於 2026-03-10 賣出 11,783 股（約 2.01M USD，均價約 171 USD）、2026-03-12 贈與 30,716 股、2026-05-15 賣出 16,393 股（約 3.01M USD，均價約 184 USD）。CEO 的大額減持發生在股價 180 USD 以上，現價 82 USD 附近，不宜直接外推。
- 2025-10-01 董事 Alejandro Daniel Wolff 買進約 0.018M USD（價格 60.77–86.99 USD），為最後一筆公開市場買進，已超過 6 個月。
- CFO Neal Ravi Sheorey、COO Mark Mummert 等在 6 個月內僅有股票授予，無公開市場買賣。

## Ownership shifts

- 內部人持股：0.204%（insidersPercentHeld），幾乎可忽略。
- 機構持股：快取值 102.5%（institutionsPercentHeld = 1.02475），超過 100%，數據口徑異常，**不採用**。機構家數 1,241（institutionsCount）可用。
- 持股趨勢（季度變化）：快取僅單一時點快照，**DATA_UNAVAILABLE**，無法判定集中度變化方向。

## Net sentiment score

- **分析師面：偏多（中等信心）**。買進類 64%、無賣出、平均目標價高於現價約 50%；但目標價分散度大（83–190），且 Mizuho 等評級資料互相矛盾。
- **內部人面：中性偏弱（低信心）**。6 個月內僅一筆 0.11M USD 小額賣出，無買進；前期 CEO 大額減持規模大，但發生在價格 170 USD 以上。
- **零售面：無法判定（DATA_UNAVAILABLE）**。可查到的 2026 年 12 月輿情摘要不足。近期新聞情緒偏低（0.05）、選擇權負向與空頭增加，指向偏空或觀望。
- **綜合：偏多（中等信心，約 55%）**。依據為分析師一致偏多與價格遠低於目標區間，但零售與內部人面缺乏足夠新證據支持，綜合信心不宜超過中等。

**Divergence flag：無法判定**。分析師偏多，但零售面缺乏 2026 年 12 月的可靠數據，無法確認是否背離。若後續取得 Reddit / StockTwits 當期讀數，應再比對。

## 待補項目

- 2026-12-25 當日股價與評級（快取為 2026-12-24 快照）。
- Reddit 與 StockTwits 當期情緒與聲量（DATA_UNAVAILABLE）。
- Mizuho 評級與 UBS、Citi 目標價變動的主要來源確認。
- 機構持股比率異常值與季度持股變化。

SENTIMENT REPORT COMPLETE
