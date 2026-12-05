# Sentiment — 4979.TWO (力特光電 / LuxNet Corporation, TPEx) as of 2026-12-06

> 資料限制：本次執行日為 2026-12-05，報告日期 2026-12-06 為次日。散戶社群來源 (Reddit、StockTwits) 全部無法取得，分析師與內部人資料為 yfinance 快照，無法確認是否為 12/06 當日值。整體信心偏低。

## Analyst consensus
目前 rec_summary 為 2 buy（1 strongBuy + 1 buy）/ 0 hold / 0 sell，共 2 家分析師。近三個期間（0m、-1m、-2m）分布完全相同，無評等變動紀錄，recommendations 歷史也沒有升降評等事件。樣本過小，不具統計意義。

網路搜尋的零散快照中，Investing.com 顯示整體共識為 Strong Buy（近 3 個月），TradingView 僅列 1 位分析師評等。另一來源指平均目標價約 250 TWD、較該時點價格下跌約 27%，與評等偏多方向相互矛盾，且來源時間戳不一致，無法確認是否為最新數據。目標價變動：無可靠的近期調整紀錄。

## Retail social
- Reddit：無法取得。r/wallstreetbets 與 r/stocks 的 JSON 端點皆無回應 (HTTP 000)，WebFetch 亦回報無法連線。本節無樣本討論串，無法判定 tilt 與聲量。
- StockTwits / X：StockTwits 主機無法解析 (DNS 失敗)，需於 session 網路設定中允許 api.stocktwits.com 才能重試。X 端僅有一次一般網路搜尋，未找到 2026-12 月的意見文章，無可引用的代表性發言。
- 聲量：無法量化，相對典型水準判定為「未知」。
- Tilt：無法判定 (bullish / bearish / mixed 均不成立，因無樣本)。
- 主要主題：無資料。若要推論，可參考的公開敘述只有估值偏高與技術面 Strong Sell 訊號（來源不一），但這些是非社群來源，不應計入散戶情緒。

## Insider activity
Net 6mo：資料不可得。yfinance insider 查詢回傳空陣列，無法判斷為「過去 6 個月無申報」或「資料缺漏」，應視為未知而非中性。

Ownership 快照（major_holders）：內部人持股 12.0%、機構持股 30.6%（流通股口徑 34.8%）、機構家數 39。僅為單一時點，無法判斷集中度趨勢。

## Ownership shifts
單一快照：機構持股 30.6%、機構家數 39。缺少前期對照，無法判定增減方向。

## Net sentiment score
Composite：**neutral（信心低）**

依據：
- 分析師面：偏多，但僅 2 家分析師、無近期評等變動，權重有限。
- 散戶面：無資料，不納入計分。
- 內部人面：無資料，不納入計分。
- 外部零散訊號中，估值與技術面偏空、評等偏多，相互抵消後取中性。

Divergence flag：**無法判定**。因散戶 tilt 缺失，無法與分析師 tilt (偏多) 比較是否背離。

## 後續待補
1. 允許 api.stocktwits.com 於 session 網路設定，重試 StockTwits 串流。
2. 確認 Reddit 端點可達性（目前 HTTP 000，可能為代理或網路限制），恢復 wallstreetbets / stocks 搜尋。
3. 以 12/06 當日重新跑 insider 查詢，區分「無申報」與「資料缺漏」。
4. 補 major_holders 歷史快照以判定機構持股趨勢。

SENTIMENT REPORT COMPLETE
