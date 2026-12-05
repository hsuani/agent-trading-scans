# Sentiment — POET as of 2026-12-06

> 資料狀態說明：本次有效資料多數停在 2026 年 5 月至 10 月。Reddit 直接存取被擋，StockTwits 網域無法解析，yf analyst 工具回傳全 0。以下結論信心偏低。另外，系統日期為 2026-12-05，as-of 日期 2026-12-06 晚一天，已依指示沿用 2026-12-06。

## Analyst consensus

yf `rec_summary` 與 `recommendations` 皆回傳全 0 / 空陣列，無法取得官方 buy/hold/sell 分布。以下為網路二手資料，未能逐筆核實：

| 來源 | 評等 | 目標價 (USD) | 日期 |
|---|---|---|---|
| TipRanks 單一分析師 | Neutral（reiterated） | 12.50 | 2026-05-20 |
| 另一來源單一分析師 | Buy | 20.25 | 未註明 |
| 247wallst 共識 | 未註明 | 14.75 | 2026-10 |
| Investing.com 平均 | Strong Buy（僅 1 位） | 17.50 | 未註明 |

- 覆蓋極薄：Stockanalysis 顯示過去 12 個月無分析師目標價。
- 2026 年未找到可確認日期的 upgrade / downgrade。
- 247wallst 引用的估算：2026 年營收約 4.67M USD，2027 年 138.4M USD。這是約 30 倍的跳升，屬於媒體估算，可信度低。
- 媒體的 BUY 與 SELL 評等（24/7 Wall St）屬模型輸出，不是 sell-side 評等。

結論：分析師傾向中性偏多，但樣本只有 1 人，信心低。

## Retail social

- **Reddit**：WebFetch 被擋（`Claude Code is unable to fetch from www.reddit.com`）。改以搜尋結果間接判斷，時間只到 2026-05：
  - 2025 年末：WSB / r/options 狂熱，24/7 Wall St 估 sentiment 70.62，偏多。
  - 2026-04：短空報告加上單日跌約 45%，情緒轉空，集體訴訟隨後出現。
  - 2026-05：Lumilens 聯合開發協議後情緒回升，aggregate sentiment 約 94（同一來源）。一則 WSB 貼文以年底 40 美元目標為標題。
  - 2026-05-28 文章標題：「Jim Cramer Won't Touch POET...」，反映 Cramer 不建議追價。
  - 上述 sentiment 分數來自 24/7 Wall St 與 AI 摘要，屬粗略指標。
- **StockTwits**：`api.stocktwits.com` DNS 解析失敗，需在 session 網路設定中允許該網域後才能重試。
- **X / 新聞**：找到一則 StockTwits 文章，稱散戶情緒在 24 小時內由偏空轉偏多，訊息量增加超過 58%，日期未明。Photon Capital 在 X 上質疑 POET 需證明自身價值。
- **Options flow**：Benzinga 指近期選擇權交易偏空（日期未明）。
- **Buzz 量**：無法取得 2026-12 的提及數，無法與常態比較。歷史上有 2025 年末與 2026-04 兩波大量討論。
- **Tilt**：未知。最後已知資料為混合偏多，但已超過 6 個月無直接資料。

Themes（來自新聞與討論摘要，未能逐篇核實）：
- 多方：AI 光學 / 光子題材、Lumilens 合作、融資後的美國工廠計畫。
- 空方：營收極小（2026 Q1 FY 約 0.05M USD）、虧損大、稀釋、執行風險。
- 事件：一則未核實來源稱 Marvell 於 2026-04-27 取消 Celestial AI 採購訂單，並指涉及 POET 揭露問題。此事僅見二手來源。

## Insider activity

以 yf `insider` 取 2026-06-06 至 2026-12-06 區間，單位 USD M。資料最後一筆為 2026-08-19，之後到 as-of 日期無紀錄。

**Net 6mo：買入 0 M / 賣出約 1.49 M（僅計有成交價的公開市場 disposition）**

| 日期 | 內部人 | 職稱（工具欄位） | 性質 | 股數 | 價格 (USD) | 金額 (USD M) |
|---|---|---|---|---|---|---|
| 06-12 | James (Lee) | Director / Sr Officer | 賣出 | 25,000 | 14.68 | 0.37 |
| 06-16 | Kankipati (Venkata Rama Raju) | Sr Officer | 賣出 | 5,500 | 14.73 | 0.08 |
| 06-30 | Ende (Theresa Lan) | Director | 賣出 | 7,085 | 6.71 | 0.05 |
| 06-30 | Riley (Glen) | Director | 賣出 | 7,024 | 6.71 | 0.05 |
| 06-30 | Tirva (Robert Linas) | Director | 賣出 | 6,307 | 6.71 | 0.04 |
| 07-08 | Khan (Sohail A) | Director | 賣出 | 9,924 | 5.84 | 0.06 |
| 08-07 | Mika (Thomas R) | Sr Officer | 賣出 | 45,799 | 8.93 | 0.41 |
| 08-07 | Kankipati | Sr Officer | 賣出 | 23,241 | 8.93 | 0.21 |
| 08-10 | Barnes (Kevin) | Sr Officer | 賣出 | 14,655 | 8.93 | 0.13 |
| 08-19 | Riley (Glen) | Director | 賣出 | 10,892 | 9.45 | 0.10 |

- 金額已以股數乘價驗算，例：10,892 × 9.45 ≈ 102,929 USD。
- 合計約 1.49 M USD。
- 另有 2026-08-07 一批無價格的 disposition（Venkatesan 合計 539K 股、Mika、James、Jinyu、Kankipati、Barnes 等），性質不明，未計入金額。
- 期間內另有若干期權行使（exercise），屬取得股份而非買入，未計入。
- 窗口外參考：06-01 至 06-05 另有約 2.37 M USD 賣出（James、Jinyu、Barnes），05-20 Barnes 賣出約 1.23 M USD。
- Notable：Venkatesan 工具標示為 Director，但 Sherwood 報導稱其為 CEO。其 8 月的無價格 disposition 需進一步查證性質。
- 多數內部人於 2026 年 6 月至 8 月在 5.84 至 14.73 USD 區間出售，未見任何公開市場買入。
- 內部人持股僅 0.072%（`insidersPercentHeld`），樣本本身偏小。

## Ownership shifts

- 機構持股 16.58%，機構數 188 家（`major_holders`）。
- 工具只給單一時點快照，無趨勢資料，無法判斷集中度變化方向。

## Net sentiment score

- **Analyst**：中性（偏多），信心低，樣本僅 1 位分析師。
- **Insider**：偏空，6 個月內僅賣出、無買入，但內部人持股極低，且無法確認是否為計畫性出售，訊號強度中等。
- **Retail**：無法判定，最後可靠資料為 2026-05，且當時情緒劇烈擺動。
- **Composite：中性（neutral），信心低。** 主要因 retail 資料斷層，並非因多空訊號相抵。

Divergence flag：**暫無法判定**。若 retail 仍偏多而內部人在 6 月至 8 月高檔持續賣出，則構成潛在背離，但目前缺少 2026-09 之後的 retail 資料，無法確認。

建議補資料：(1) 允許 `api.stocktwits.com` 後重試；(2) Reddit 改用其他可連線來源或稍後重試；(3) 補查 Venkatesan 與 Barnes 在 08-07 無價格 disposition 的性質；(4) 以 TipRanks 或 MarketBeat 取得官方評等分布。

SENTIMENT REPORT COMPLETE
