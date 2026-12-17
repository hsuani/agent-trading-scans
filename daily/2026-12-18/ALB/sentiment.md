# Sentiment — ALB (Albemarle) as of 2026-12-18

資料截止：2026-12-18。之後的資料視為未知。部分來源（Reddit、StockTwits）因 proxy 封鎖無法取得，以 DATA_UNAVAILABLE 標示。

## Analyst consensus

rec_summary（yf，當前月 0m）：**14 Buy（2 Strong Buy + 12 Buy）/ 8 Hold / 0 Sell**，合計 22 家。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（當前） | 2 | 12 | 8 | 0 | 0 |
| -1m | 2 | 12 | 8 | 0 | 0 |
| -2m | 2 | 12 | 9 | 0 | 0 |
| -3m | 3 | 10 | 9 | 0 | 0 |

近三個月趨勢：Strong Buy 由 3 降為 2，Hold 由 9 降為 8，Buy 由 10 增為 12。評級結構近乎持平，沒有出現評級集體轉向，也沒有任何 Sell 評級。

- 個別升降評級：DATA_UNAVAILABLE。`recommendations` 指令回傳的內容與 rec_summary 相同，是月度彙總，沒有逐筆評級變動紀錄。
- 網路搜尋（聚合站，日期未完全確認，未交叉驗證）：Mizuho Buy、目標價 115 美元（標示日期 11/12/2026，可能是 11 月 12 日或 12 月 11 日）；Morgan Stanley Hold、目標價 105 美元（標示 09/11/2026）。這兩筆無法確認為 12 月內的動作，僅列為參考。
- 目標價共識：來源之間數字分歧很大。Investing.com 頁面顯示平均 12 個月目標價約 128.6 美元（21 家）；Simply Wall St 顯示約 140.55 美元；另兩個快照分別為約 187 與約 197 美元，但日期不明。**目標價共識無法確認為當前值**。
- 2026 年中的評級動作（已確認日期）：Citi 於 6/18 升級為 Buy，目標價 225 美元；7 月間 UBS 目標價由 264 降至 205、BofA 由 225 降至 155、RBC 由 257 降至 166，評級維持不變；Truist 於 7/20 維持 Buy，目標價 245 美元。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。proxy 封鎖，依指示未重試。
- StockTwits：DATA_UNAVAILABLE。proxy 封鎖，依指示未重試，未取得訊息量與多空比。
- X / 新聞與論壇（WebSearch）：搜尋結果以 2025 年與 2026 年中的內容為主，未找到 2026 年 12 月的散戶討論。可參考的零散內容：
  - StockTwits 文章曾描述散戶情緒在 2025 年隨鋰價反覆擺盪，從「bearish」到「extremely bullish」都有出現，但這些都是舊文，不代表現在。
  - TradingView 與 Seeking Alpha 留言的多方論點集中在鋰價循環與電動車需求回升，空方論點則集中在鋰價供過於求與稀土題材分散資金。
  - 一篇 Zacks 文章提到股價在一個月內下跌 25.5%，並於 2026-05-15 跌破 50 日均線。
- 訊息量相對一般水準：DATA_UNAVAILABLE（無可靠的計數來源）。
- 主要主題（依有限來源推斷，信心低）：鋰價是否回升、電動車與儲能需求、2026 年資本支出收縮、股價相對於 2026 年中高點的大幅回落。

## Insider activity

以 2026-06-18 至 2026-12-18 為 6 個月窗口：

- 買入：**$0**（無公開市場買進紀錄）
- 賣出：**約 $0.11M**（僅一筆）
- 其他：多筆 0 成本的股票獎勵（Stock Award），屬於薪酬性質，不計入淨買賣。

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-12-11 | Cynthia Renee Lima | Officer | 賣出 @ 79.11 | 1,369 | 約 0.11M |
| 2026-09-14 | Mark Richard Mummert / Autumn Gagarinas / Eric Norris | COO / Officers | 股票獎勵 | 6,086 / 5,217 / 10,867 | 0 |
| 2026-07-01 | 多位董事 | Director | 股票獎勵 | 約 1,250–1,290 | 0 |

6 個月窗口外的重要交易（僅供背景）：
- 2026-05-15：CEO Jerry Kent Masters 賣出 16,393 股，均價約 183–185 美元，金額約 3.01M。
- 2026-03-10：CEO 賣出 11,783 股，均價約 170–172 美元，金額約 2.01M。
- 2026-03-12：CEO 贈與 30,716 股（非市場交易）。

解讀：CEO 2026 年的大額賣出發生在價格約 170–185 美元時，目前股價約 79–82 美元（以 12/11 Lima 的成交價與 Simply Wall St 的報價推算）。由於賣出價位遠高於現價，單看交易時點不易推論管理層的當前看法。近六個月沒有內部人買進。

## Ownership shifts

- 機構持股比例：約 102.2%（yf 原始值，超過 100%，屬資料異常，不可直接使用）。
- 機構家數：1,242。
- 內部人持股比例：約 0.2%。
- 趨勢：DATA_UNAVAILABLE。目前只取得單一時點快照，無法判斷機構集中度的變化方向。

## Net sentiment score

- 分析師面：**偏多（中度）**。14 Buy / 8 Hold / 0 Sell，無 Sell；但目標價共識無法確認，且 Hold 佔比約 36%。
- 內部人面：**中性**。近 6 個月僅一筆小額賣出（約 0.11M），無買進，賣出規模低。
- 散戶面：**無法判定（DATA_UNAVAILABLE）**。Reddit、StockTwits 皆無資料，X 與論壇資料過舊。
- 綜合：**中性偏多，信心低**。結論只能依賴分析師面與內部人面，缺少散戶面，綜合判斷的可靠度有限。

Divergence flag：**無法判定**。散戶情緒資料缺失，無法比較散戶與分析師的傾向是否相反。若後續取得散戶資料，應優先檢查這一點。

## 資料缺口與可靠度註記

1. Reddit 與 StockTwits 因 proxy 封鎖而缺失，未重試。
2. 目標價共識在不同來源之間差距很大（約 128 至 197 美元），需以實際終端機或 MarketBeat、Benzinga、stockanalysis.com 核對當前值。
3. 機構持股比例超過 100%，屬資料異常。
4. 兩筆 Mizuho 與 Morgan Stanley 評級的日期不確定，僅供參考。
5. 股價推算值（約 79–82 美元）來自 12/11 內部人成交價與聚合站報價，並非即時報價。Simply Wall St 的市值約 9.6B 美元，與此價位大致吻合（以約 1.18 億股估算，數量級一致）。

SENTIMENT REPORT COMPLETE
