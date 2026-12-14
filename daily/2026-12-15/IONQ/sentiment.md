# Sentiment — IONQ as of 2026-12-15

> **資料時點聲明**：系統今日日期為 2026-12-14，as-of 日期 2026-12-15 尚未到來，本報告無法取得 12-15 當日資料，以最新可得資料為準。
> - yf 資料：即時 Yahoo 連線被 proxy 403 封鎖，改用 `prices/yf/IONQ.json` 快取（`_refreshed_at` 2026-12-14 09:46 UTC）。
> - Reddit（r/wallstreetbets、r/stocks）WebFetch 被封鎖；StockTwits API DNS 解析失敗（ENOTFOUND）。散戶面改以 WebSearch 摘要為主，多數時效落在 2026-02 至 2026-12 初。

## Analyst consensus

15 家覆蓋：1 Strong Buy / 12 Buy / 2 Hold / 0 Sell / 0 Strong Sell。BUY 佔比 86.7%（13/15），前一月為 85.7%（12/14）。

近期變動：
- 月內 Buy 家數 +1（11 → 12），Hold 持平（2），Sell 無變動。yf `recommendations` 欄位與 `rec_summary` 內容相同，只有彙總計數，無法逐家驗證升降級。
- 2026-12-08：Needham 維持 Buy，目標價 $48（WebSearch 轉引 Tikr 報導）。
- Canaccord 首次覆蓋 Buy，目標價 $50（日期未確認）。
- Bank of America 首次覆蓋 Buy，目標價 $60（日期未確認，Barchart 轉載）。
- 2026-12-03 彙整報導：目標價區間 $40–$70，中位數 $50。

## Retail social

- **Reddit**：WebFetch 被封鎖，無 2026-12 貼文樣本。WebSearch 可見的最近一波熱度在 2026-02-25：r/wallstreetbets 有貼文提到 IONQ 入選國防合約，情緒指數一度升至 84（極度看多），之後迅速降溫。整體傾向為「分歧、高度跟隨新聞」。
- **StockTwits**：API 無法連線。WebSearch 結果顯示 2026-03 Kerrisdale 空頭報告後，StockTwits 情緒由 bearish 翻為 bullish（68/100）；此數據已過時，不代表現在。
- **X / 媒體**：2026-12 可見文章三篇。Motley Fool（12-05）標題為看空，認為股價未來一年難以反彈；247wallst（12-01）討論 $20 是否為「forever floor」；Needham 則維持看多。12-02 收盤市值約 USD 11.2B，估算約 29x trailing revenue（對照 S&P 500 約 3x）。
- **聲量**：無即時提及數，無法與常態比較。定性判斷：媒體文章討論量存在，但散戶社群數據缺口大，不宜據此判定聲量高低。
- **主要主題**：
  1. 估值：營收倍數偏高，批評聲音集中在此（「absurd revenue multiple」為 2026-03 空頭報告的用語，引述自媒體標題）。
  2. 股價回撤：距 2026-05 高點約 -57%，市場反覆討論是否已接近底部（「$20 floor」）。
  3. 政府與國防合約、DARPA 合作：多頭的主要敘事來源。
  4. 空頭報告與做空風險：2026-03 Kerrisdale 報告為歷史事件，仍是散戶討論的參照點。

## Insider activity

6 個月區間：2026-06-15 至 2026-12-15。
**Net 6mo：公開市場買入 USD 0.00M，公開市場賣出 USD 0.60M（4 筆，皆為董事），淨值 -USD 0.60M。**

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-09-10 | John W. Raymond | Director | 賣出 @ $37.21 | 2,407 | 0.09 |
| 2026-06-18 | Gabrielle B. Toledano | Director | 賣出 @ $55.01 | 2,757 | 0.15 |
| 2026-06-18 | Kathryn K. Chou | Director | 賣出 @ $55.02 | 2,757 | 0.15 |
| 2026-06-18 | John W. Raymond | Director | 賣出 @ $55.01 | 3,815 | 0.21 |

其他值得注意的事項：
- **CFO Gary D. Merrill** 於 2026-12-03 獲配 798,258 股 stock award（價格 $0，屬授予而非市場買入）。數量大，但不屬於方向性交易。
- 6 個月內 CEO（Niccolo M. De Masi）與 CFO 無公開市場交易。
- 歷史參照：CEO De Masi 最後一次公開市場賣出為 2025-09-11（約 USD 0.72M）；前任 CFO Thomas G. Kramer 最後一次賣出為 2025-09-03（約 USD 2.70M）。
- 內部人持股比例 0.79%。整體來看，內部人在 6 個月內以董事小額獲利了結為主，無高層加碼買入。

## Ownership shifts

- 機構持股比例 41.45%（流通股口徑 41.78%），機構家數 1,012（yf 快取，未標明季別，主要對應 2026-09-30 的 13F）。
- 前十大機構（多數為 2026-09-30 申報）：7 家增持、3 家減持，以 `pctChange` 反推的淨變動約 +4.6M 股。
  - 增持：Goldman Sachs +82.1%、Bank of America +30.0%、Vanguard Capital Management +15.1%、Vanguard Portfolio Management +10.8%、Norges Bank +16.6%（2026-06-30）。
  - 減持：UBS -24.4%、BlackRock -9.2%、Morgan Stanley -1.6%。
- **數據衝突**：WebSearch 轉引的 Q4 2025 機構持股合計為 54.71%（Fintel / WhaleWisdom 口徑），與 yf 的 41.45% 不一致。兩者口徑與來源不同，本報告未能調和，以 yf 為準並標示為未經驗證。
- **機構資金流向：小幅淨流入**（前十大中增持家數多於減持，且增持幅度較大）。樣本僅前十大，且為單季快照，信心低至中。

## Net sentiment score

**Composite：偏多（bullish），信心低至中。**

各面向判讀：
- 分析師面（偏多，信心高）：86.7% BUY，無 Sell，目標價中位數高於多數市場報導價格區間。
- 內部人面（中性偏空，信心中）：6 個月僅有董事小額賣出，無公開市場買入；CFO 大量授予股票不計入方向。
- 機構面（偏多，信心低至中）：前十大淨增持。
- 散戶面（無法判定）：無即時 Reddit、StockTwits 數據，不計入加權。
- 媒體面（偏空，信心中）：2026-12 出現看空與估值批評文章，但這是媒體而非散戶。

**Divergence flag：無法確認（資料不足）。**
- 分析師與媒體/估值論述出現分歧（分析師偏多、媒體偏空），此分歧存在。
- 散戶與分析師是否反向，因缺乏 2026-12 社群數據，無法判定。建議後續補充 Reddit 與 StockTwits 即時資料後重新評估。

## 本報告資料限制摘要

- 散戶社群數據時效落後 6 至 9 個月，且只能以媒體轉述呈現。
- yf 為快取資料（2026-12-14 更新），非即時。
- 目標價與市值來自 WebSearch 聚合，個別報導日期不一，未逐一核實。
- 機構持股口徑存在衝突，未能調和。

## 指標表

| 指標 | 數值 | 單位 / 來源 |
|---|---|---|
| 分析師 %BUY（Strong Buy + Buy）/ 全部覆蓋 | **86.7%**（13/15） | 家數；yf `rec_summary` 快取 |
| 分析師 %BUY 前一月 | 85.7%（12/14） | 家數；yf 快取 |
| 分析師 Hold / Sell | 2 / 0 | 家數 |
| 目標價區間 / 中位數 | $40–$70 / $50 | USD；WebSearch 聚合（2026-12-03） |
| Insider 6mo 公開市場買入 | USD 0.00M | USD M；yf `insider` 快取 |
| Insider 6mo 公開市場賣出 | USD 0.60M（4 筆） | USD M；yf `insider` 快取 |
| Insider 6mo 淨額 | -USD 0.60M | USD M |
| 內部人持股比例 | 0.79% | %；yf `major_holders` 快取 |
| 機構持股比例 | 41.45% | %；yf `major_holders` 快取 |
| 機構持股家數 | 1,012 | 家數；yf 快取 |
| 前十大機構淨變動 | 約 +4.6M 股（7 增 / 3 減） | 股；yf `inst_holders` 快取（2026-09-30） |
| **機構資金流向** | **小幅淨流入** | 方向判斷 |
| 散戶情緒（Reddit / StockTwits） | 無即時資料 | 資料缺口 |
| 市值（參考） | 約 USD 11.2B | USD B；WebSearch 轉引 2026-12-02 收盤 |
| 綜合情緒 | 偏多，信心低至中 | 判斷 |

SENTIMENT REPORT COMPLETE
