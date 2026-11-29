# Sentiment — TSM as of 2026-11-30

注意: Reddit 與 StockTwits 無法取得（連線被封鎖），零售情緒部分資料不足。

## Analyst consensus
22 家: 6 strongBuy / 14 buy / 1 hold / 0 sell（Buy 類 20 家，佔 91%；0 sell）。
近 3 個月變化: -3m 時為 6 strongBuy / 12 buy / 1 hold / 0 sell，目前 buy 增加 2 家，strongBuy 與 hold 持平，無降評紀錄。
注意: `recommendations` 工具回傳的是各期間的評等分布，不含個別升降評事件，因此無法列出具體 upgrade/downgrade 日期。
目標價為次要來源，可信度低: 網頁搜尋 Benzinga 顯示平均目標價約 $515、最高 $670；另有 Bernstein 於 11-04 將目標價由 $554 上調至 $600 並維持 Outperform（來源日期與頁面標價未完全確認，需人工核對）。

| 指標 | 數值 | 備註 |
|---|---|---|
| Buy 類（strongBuy+buy） | 20 / 22 | 91% |
| Hold | 1 / 22 | |
| Sell 類 | 0 / 22 | 無賣方評等 |
| 目標價均值 | 約 $515（次要來源） | 可信度低，未驗證 |

## Retail social
- Reddit: 無法取得（WebFetch 被封鎖 www.reddit.com，r/wallstreetbets 與 r/stocks 皆失敗）。未能抽樣討論串，也無法估算提及量與偏向。
- StockTwits / X: StockTwits 因 api.stocktwits.com 無法解析而跳過，需在 session 網路設定中允許該網域後才能重試。X 端無直接資料。
- 網頁搜尋的次要參考（日期多不明確，權重低）:
  - AltIndex 情緒分數 82/100，標示偏多（頁面日期不明）。
  - TipRanks 部落客觀點 95% Bullish，樣本約 94 則（頁面日期不明）。
  - Benzinga 選擇權 put/call 約 0.57，偏向 call；空單比率約 0.6% 且上升，此為偏空訊號。
  - Stockchase 個別觀點分歧，多數為 2024–2025 年舊文，有一則認為非長期持有標的；這些我不採信。
- 相關主題（僅由網頁摘要推得，非原文抽樣）: 分析師上調目標價、選擇權偏多、空單比率上升。
- 零售提及量: 無法量化，無基準比較。
- 零售傾向: 無直接資料，無法判定 bullish / bearish / mixed。

## Insider activity
Net 6mo（2026-05-30 至 2026-11-30）: $0.81M buys, $0M sells（以 USD 計）。
工具未回傳任何 6 個月內的賣出交易，但列表長度有限，無法排除漏列。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（USD M） | 單價（USD） |
|---|---|---|---|---|---|---|
| 2026-11-17 | BURNS URSULA M | Director | 買入 | 1,375 | 0.50 | 363.66 |
| 2026-11-05 | SPLINTER MICHAEL R | Director | 買入 | 840 | 0.30 | 357.00 |
| 2026-07-28 | TIEN BOR-ZEN | Officer | 買入 | 15 | 0.006 | 390.00 |
| 2026-07-20 | TIEN BOR-ZEN | Officer | 買入 | 10 | 0.004 | 405.00 |

6 個月外的紀錄（不計入淨額）: TIEN 於 2026-05-20 買入約 $0.007M；TIEN 於 2026-04-28 買入約 $0.008M；BURNS 於 2026-03-31 買入 1,000 股，約 $0.32M，單價 $322.05。
股數 × 單價驗算: 1,375 × 363.66 ≈ $0.50M，與工具金額吻合。

Notable: 近兩個月有兩位董事大額買入（BURNS 約 $0.50M、SPLINTER 約 $0.30M），沒有 CEO/CFO 的大額交易。TIEN（Officer）的買入金額小，約為 $0.01M。近期買價約 $357–$364，高於 2026-03-31 的 $322。

## Ownership shifts
- 機構持股比例: 15.4%（institutionsPercentHeld 0.15421），機構數 4,760。
- 內部人持股: 0.02%。
- 趨勢: 工具只回傳單一時點快照，無法判斷機構持股是增加還是減少。
- 注意: 此數字可能受 ADR 結構與資料來源影響，低估實際機構持有比例，解讀時請保守。

## Net sentiment score
Composite: **bullish（信心中低）**
- 分析師: 偏多，評等分布強烈偏向 Buy，無賣方評等（信心高，目標價數字除外）。
- 內部人: 偏多，兩位董事近期大額買入，無賣出紀錄（信心中，樣本少）。
- 零售: 無有效資料，無法納入評分（信心低）。
- 次要參考: 選擇權偏多，但短期空單比率上升，屬混合訊號。

Divergence flag: **無法判定**。零售傾向缺失，無法確認與分析師傾向是否相反。若後續取得 Reddit 或 StockTwits 資料，需再評估。

## 資料缺口與待辦
1. Reddit: WebFetch 被封鎖，需允許 reddit.com 或改用其他來源。
2. StockTwits: api.stocktwits.com 無法解析，需在 session 網路設定中允許。
3. 目標價與部落客/情緒分數來自網頁摘要，日期不明，需人工核對原始頁面。
4. `recommendations` 工具未提供個別升降評事件，需另找來源以補足 upgrade/downgrade 日期。

SENTIMENT REPORT COMPLETE
