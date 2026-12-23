# Sentiment — HPE as of 2026-12-24

## 資料來源與限制
- yf 工具: `ratings/insider/holders` 並非單一子命令, 已分別呼叫 `rec_summary`、`recommendations`、`insider`、`major_holders`、`inst_holders`。Yahoo 部分連線遭代理 403 (cookie/crumb 失敗), 數據為工具回傳之快取/備援值。
- 散戶社群: 依指示以 WebSearch 取得, 未直接抓取 Reddit / StockTwits 貼文。Reddit 與 StockTwits 發文量: DATA_UNAVAILABLE。X 貼文: 未取得。
- 個別券商目標價歷史: 工具未提供, DATA_UNAVAILABLE。僅以網路報導補充, 報導日期彼此不一致, 未採信為定論。
- 機構持股為 2026-09-30 之 13F 資料, 第四季 13F 尚未公布。

## Analyst consensus
目前 24 家: 5 Strong Buy / 10 Buy / 9 Hold / 0 Sell / 0 Strong Sell。
**%BUY (Strong Buy + Buy) = 62.5%** (15/24)。

| 快照 | Strong Buy | Buy | Hold | Sell | %BUY |
|---|---|---|---|---|---|
| 0m (現在) | 5 | 10 | 9 | 0 | 62.5% |
| -1m | 5 | 10 | 9 | 0 | 62.5% |
| -2m | 4 | 10 | 10 | 0 | 58.3% |
| -3m | 4 | 10 | 10 | 0 | 58.3% |

- 近期變動 (工具): 約 1 至 2 個月前有一家由 Hold 升為 Strong Buy, 無個別券商名單。
- 近期變動 (網路報導, 日期待確認):
  - Evercore ISI 由 Outperform 降為 In Line, 目標價維持 $65, 理由為估值 (約 13 倍 FY27 EPS, 五年均值約 8 倍)。
  - Morgan Stanley 維持 Overweight, 目標價由 $64 降至 $56 (Defense World 報導日期 2026-12-08)。
  - Barclays 警示股價已大幅上漲, 伺服器與儲存業務可能因記憶體價格正常化承壓。
- 資料落差: 工具快取的 Sell 與 Buy 數未反映 Evercore 降評, 快取可能落後於網路報導。本段以工具數字為準, 並標註此落差。

## Retail social
- Reddit: DATA_UNAVAILABLE (未依指示直接抓取, 發文量與語氣無法量化)。
- StockTwits / X: 網路摘要顯示 StockTwits 歷史情緒曾為高分偏多 (快照 87/100 與 92/100), 但日期不明, 2025-08 曾為中性。近期標題 "Stock Drops 11% To Worst Day In Over A Year After Evercore Downgrade" 顯示短期情緒可能轉弱, 日期待確認。X: 未取得。
- 其他聚合站: AltIndex 情緒 75/100 偏多; TipRanks 投資人情緒正面, 部落客 19 則全數偏多 (快照)。
- 討論量 (mention count): DATA_UNAVAILABLE, 無法與歷史基準比較。
- 整體語氣: 長期偏多, 但近期對估值的擔憂升高。

**Themes**
1. 2026 年 AI 伺服器需求帶動大漲後, 估值是否過高 (報導中的年內漲幅數字不一致, 介於 137% 至 159%)。
2. 記憶體價格正常化對伺服器與儲存毛利的風險。
3. 短期缺乏明確催化劑 (StockTwits 相關報導用語)。
4. 券商分歧: Evercore 以估值降評, Morgan Stanley 仍維持 Overweight 但降目標價。

代表性貼文 (標題引述): "Lack Of Near-Term Catalysts" (StockTwits 報導標題)。

## Insider activity
觀察窗口: 2026-06-24 至 2026-12-24 (6 個月)。
**Net 6mo: 買入 $0.0M (0 筆公開市場買入), 賣出 $59.0M (12 筆), 淨額 -$59.0M。**
選擇權行權 (Conversion)、股票獎勵 (Stock Award)、贈與 (Gift) 不計入買入或賣出。2026-12-07 有數筆 CEO/CTO 等人之交易無金額資料 (合計如 CEO 170,792 股), 性質未明 (可能為稅務扣繳或 RSU 歸屬), 未計入。

| 日期 | 內部人 | 職稱 (工具標示) | 股數 | 金額 (USD M) | 價格 (USD) | 持有性質 |
|---|---|---|---|---|---|---|
| 2026-09-11 | Antonio F. Neri | CEO | 250,000 | 15.11 | 60.44 | 間接 |
| 2026-10-05 | Antonio F. Neri | CEO | 250,000 | 17.08 | 68.31 | 間接 |
| 2026-09-14 | Gary M. Reiner | 董事 | 17,000 | 0.97 | 56.91 | 間接 |
| 2026-09-29 | Rami Rahim | Officer | 34,456 | 2.12 | 61.42 | 間接 |
| 2026-11-16 | Rami Rahim | Officer | 25,555 | 1.18 | 46.34 | 間接 |
| 2026-12-10 | Marie Elizabeth Myers | CFO | 39,830 | 1.86 | 46.61 | 直接 |
| 2026-12-11 | Fidelma Russo | CTO | 212,174 | 9.05 | 42.03–46.61 | 直接 |
| 2026-12-11 | Neil B. MacDonald | Officer | 165,000 | 7.05 | 42.01–46.61 | 直接 |
| 2026-12-11 | Maeve C. Culloty | Officer | 36,951 | 1.61 | 42.20–46.61 | 直接 |
| 2026-12-11 | Jeremy K. Cox | CTO | 28,775 | 1.28 | 42.20–46.61 | 直接 |
| 2026-12-11 | Kirt P. Karros | Officer / Treasurer | 13,804 | 0.61 | 42.20–46.61 | 直接 |
| 2026-07-22 | Kirt P. Karros | Officer / Treasurer | 23,675 | 1.11 | 47.02 | 直接 |

- notable: CEO Neri 於 2026-09 至 10 月兩筆大額賣出合計 $32.2M, 價格區間 $60–68。
- notable: 2026-12-10 至 12-11 共 6 名內部人密集賣出約 $21.5M, 價格區間 $42–47, 為窗口內最集中的賣壓。
- 2026-07-02 Rami Rahim 行權 $46.3M (行權價 41.23), 隨後 07-07 有 655,427 股贈與, 行權後的持股去向未完全揭露。
- 2026-12-15 有數名內部人以 $42.64 行權 (含 Rahim 76,365 股, 約 $3.3M), 尚未見對應賣出紀錄。
- 董事之定期股票獎勵 (每季約 $30–40K) 屬例行薪酬, 非市場買入訊號。

## Ownership shifts
- 機構持股比例 90.1%, 機構數 2,219 家; 內部人持股 0.36%。
- 前十大機構合計 44.5%。

| 機構 | 持股比例 | 股數 (M 股) | 市值 (USD B) | 持股數季變動 |
|---|---|---|---|---|
| BlackRock | 10.3% | 135.4 | 6.57 | +1.0% |
| Vanguard Capital | 6.4% | 84.5 | 4.10 | -2.5% |
| Vanguard Portfolio | 5.2% | 68.7 | 3.33 | -5.5% |
| State Street | 5.2% | 68.1 | 3.31 | +0.0% |
| Capital World | 4.1% | 53.8 | 2.61 | -9.7% |
| JPMorgan | 3.8% | 50.4 | 2.44 | +25.7% |
| Geode | 2.9% | 37.6 | 1.82 | +2.6% |
| Bank of America | 2.6% | 34.6 | 1.68 | -12.4% |
| Elliott Investment Mgmt | 2.1% | 27.0 | 1.31 | -16.3% |
| Ameriprise | 1.9% | 24.3 | 1.18 | +15.6% |

- 前十大中 5 家增持、5 家減持, 結構分歧。
- 指數型被動機構 (BlackRock、Vanguard、State Street、Geode) 大致持平。
- 主動型機構中, Capital World、Bank of America、Elliott 減持; JPMorgan、Ameriprise 加碼。Elliott 為積極型股東, 其減持原因資料未揭露。
- 此為 2026-09-30 快照, 距今約一季, 不代表最新持股。

## Net sentiment score
**Composite: 中性 (neutral), 信心中低。**

- 分析師面偏多: 62.5% BUY、0 Sell, 但近期有估值降評, 共識正在分化。
- 內部人面偏空: 6 個月淨賣 $59.0M、0 筆買入, 12 月初集中賣出。
- 散戶面偏多但資料過時: 聚合站快照偏多, 近期短線估值擔憂升高, 日期無法確認。
- 機構面中性: 前十大增減各半, 無一致方向。
- 信心受限於: Reddit / StockTwits 量化數據缺失、目標價歷史缺失、13F 為 9 月快照、網路報導日期不一致。

**Divergence flag: 是 (內部人 vs 分析師)。** 內部人淨賣與分析師 62.5% 買進方向相反, 此為本報告最具參考性的背離訊號。散戶 vs 分析師: 否, 兩者大致同向偏多, 但散戶資料時效不足。

## 來源 (WebSearch)
- [Defense World, 2026-12-08 HPE 下跌與 Morgan Stanley 目標價調整](https://www.defenseworld.net/2026/12/08/hewlett-packard-enterprise-nysehpe-shares-down-5-following-analyst-downgrade.html)
- [IBTimes, Evercore 降評報導](https://www.ibtimes.com.au/hpe-shares-fall-evercore-downgrade-ai-selloff-1875498)
- [StockTwits, Evercore 降評後股價下跌報導](https://stocktwits.com/news-articles/markets/equity/hpe-stock-drops-11-to-worst-day-in-over-a-year-after-evercore-downgrade/cZtmjV3RBTJ)
- [Barron's 經由 Digg 轉載, 降評與 2026 年漲幅報導](https://digg.com/tech/lp9ebz9k)
- [Webull, Barclays 警示報導](https://www.webull.com/news/15769906861648896)
- [AltIndex, HPE 情緒頁](https://altindex.com/ticker/hpe/sentiment)
- [TipRanks, HPE 投資人情緒頁](https://www.tipranks.com/stocks/hpe/stock-investors)
- [Barchart, 華爾街多空共識](https://www.barchart.com/story/news/37296136/is-wall-street-bullish-or-bearish-on-hewlett-packard-enterprise-stock)

---
摘要: HPE 分析師 62.5% BUY (15/24, 0 Sell); 6 個月內部人淨賣 $59.0M、0 筆買入, 12 月初密集賣出; 前十大機構持股 44.5%, 增減各半; 散戶快照偏多但日期不明 → 綜合中性 (信心中低), 內部人與分析師背離。

SENTIMENT REPORT COMPLETE
