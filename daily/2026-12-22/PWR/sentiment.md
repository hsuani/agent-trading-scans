# Sentiment — PWR as of 2026-12-22

**資料時點注意**：執行環境當日為 2026-12-21，任務指定 as-of 2026-12-22。各 tool 回傳的是執行當下的快照，無法確認 12-22 當日或收盤後的狀態。

## Analyst consensus

yf `rec_summary` 最新一期（0m）共 32 位分析師：Strong Buy 1 / Buy 25 / Hold 5 / Sell 0 / Strong Sell 1，即 **26 buy / 5 hold / 1 sell**，買進比例約 81%。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | 買進合計 (SB+B) |
|---|---|---|---|---|---|---|---|
| 0m（最新） | 1 | 25 | 5 | 0 | 1 | 32 | 26 |
| -1m | 1 | 25 | 5 | 0 | 1 | 32 | 26 |
| -2m | 1 | 24 | 4 | 0 | 1 | 30 | 25 |
| -3m | 1 | 24 | 5 | 0 | 1 | 31 | 25 |

Recent moves:
- yf `recommendations` 只回傳月度彙總，沒有個別 upgrade / downgrade 事件，也沒有目標價資料。因此無法列出具體評等變動或目標價調整。
- 近 3 個月買進合計由 25 增至 26，Hold 在 4 到 5 之間浮動，變動幅度小，整體評等結構穩定。
- 次級來源（WebSearch，無日期，未經 yf 核對）：Oppenheimer 於 2026-05-28 由 Perform 升至 Outperform。
- 次級來源的其他共識數字（如 22 SB / 4 Hold、23 B / 6 H / 1 S）與 yf 不一致，本報告以 yf 為準。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：WebFetch 回傳無法存取 www.reddit.com，無法取樣貼文，無法判斷情緒傾向。已略過。
- **StockTwits**：api.stocktwits.com DNS 解析失敗，session 網路設定未允許該網域，已略過。需由使用者於 session 網路設定中允許後才能重試。
- **X / 新聞**：WebSearch 未找到 2026-12 的散戶討論。搜尋結果多為 Yahoo Finance、Nasdaq、Barchart 等分析師彙整文章，屬機構觀點，不代表散戶情緒。
- **Buzz 量**：無法量化，無基準可比。
- **Themes**：沒有可靠的散戶樣本。次級新聞提到的主題包括 AI 與電力基礎建設資本支出、Q2 2026 營收年增、財報後股價單日上漲約 17%（時間點為 7 月底）。以上皆為次級來源，未經核對。
- **不可靠的負面訊號**：某篇 Fintel 來源指出 put/call ratio 約 1.11，並解讀為偏空。此為選擇權市場的機械讀數，無日期，不列為散戶情緒證據。

## Insider activity

**近 6 個月（2026-06-22 至 2026-12-22）**：公開市場買入 **$0**（0 筆），公開市場賣出 **$0**（0 筆）。

窗口內僅有以下非市場交易：
- 2026-12-16 Paul M. Nobel（Officer）贈與 173 股，價值 $0。
- 2026-06-01 董事會成員（Baxter、Wyrsch、Ladhani、Jackman、Fried、Rowe 各 559 股，Beneby 870 股）取得股份，價值欄位為空，推測為非現金授予，未經確認。

**窗口外背景（近 12 個月，單位 USD M）**：

| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-05-05 | Earl Charles Austin Jr. | CEO | 賣出（價格 765–778） | 155,992 | 120.2 |
| 2026-05-04 | Paul M. Nobel | Officer | 賣出（價格 757） | 4,000 | 3.0 |
| 2025-11-06 | Donald Charles Wayne | General Counsel | 賣出（價格 443–447） | 14,000 | 6.2 |
| 2025-11-06 | Gerald A. Ducey Jr. | Officer | 賣出（價格 446） | 7,653 | 3.4 |
| 2025-11-05 | Worthing F. Jackman | Director | 賣出（價格 450） | 6,349 | 2.9 |
| 2025-11-03 | Bernard Fried | Director | 賣出（價格 452） | 4,000 | 1.8 |

- 近 12 個月公開市場賣出合計約 $137.5M，買入為 $0。
- **Notable**：CEO 於 2026-05-05 賣出 155,992 股，約 $120.2M，為窗口內金額最大的一筆。該筆交易是否屬 10b5-1 計畫，資料無法確認。同日另有 4,008 股贈與。
- 2026 年 2 月的 CEO 授予為 90,154 股，本次賣出股數高於該年授予量，可能包含先前既得股份，資料無法確認。
- 內部人持股約 0.67%。

## Ownership shifts

- 機構持股約 91.1%（流通股占比 91.7%），機構數 2,573 家。
- 內部人持股約 0.67%。
- 工具僅提供單一時點快照，無歷史序列，無法判斷機構持股是增加或減少。

## Net sentiment score

**Composite：偏多（bullish），信心中低。**

- 分析師面：偏多，信心高。買進比例約 81%，近期結構穩定。
- 內部人面：中性偏空。窗口內無公開市場買入，窗口外的 CEO 與多位管理層大額賣出（近 12 個月約 $137.5M）。
- 散戶面：無資料，無法評估。
- 綜合時，分析師面為主要依據，內部人面下修信心，散戶面缺失，因此信心只到中低。

**Divergence flag：無法判定。** 缺少可靠的散戶 tilt 樣本，無法與分析師傾向比較。若後續補上 Reddit 或 StockTwits 資料，應再評估是否背離。

## Data gaps and caveats

1. Reddit 與 StockTwits 均不可用，散戶情緒整段缺失。
2. yf `recommendations` 只有月度彙總，沒有評等事件與目標價，無法說明具體 upgrade / downgrade。
3. 部分 yf 請求遭 proxy 以 HTTP 403 阻擋（guce、query1、query2、fc.yahoo.com），cookie / crumb 取得失敗，但資料仍有回傳。
4. 次級網路來源均無日期，數字與 yf 不一致時以 yf 為準。
5. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
