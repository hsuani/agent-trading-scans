# Sentiment — 3231.TW (Wistron) as of 2026-12-11

資料完整度警示：Reddit 與 StockTwits 無法取得（見下方），Yahoo 系列工具因代理拒絕連線而只回傳部分資料，內部交易資料為空。本報告的社群情緒部分幾乎無實質樣本，綜合評分信心偏低。

## Analyst consensus
rec_summary 目前分布：Strong Buy 5 / Buy 11 / Hold 0 / Sell 0 / Strong Sell 0，合計 16 家，全部偏多。

- 近三個月趨勢：三個月前為 Strong Buy 6 / Buy 11（共 17 家），目前減為 16 家，Buy 家數未變，僅 Strong Buy 少 1 家。工具沒有給出是降評、撤出覆蓋或其他原因，無法判定是哪一家。
- 過去一到二個月分布完全相同（5 / 11），沒有可見的評等上修或下修。
- 來源不一致：一筆網頁搜尋結果顯示 14 Buy / 2 Hold，與 yf 工具的 16 Buy / 0 Hold 不同。以 yf 結構化資料為準，但兩者差異需留意。
- 目標價：搜尋結果中有一筆顯示 12 個月平均目標價約 254 TWD，但該頁沒有明確日期，且價格來源混雜，無法確認是否為最新值，只作參考。
- 本次 recommendations 工具沒有回傳個別評等變動明細（upgrade / downgrade 事件列表為空），因此無法列出具體券商動作。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：兩次 WebFetch 均回傳 "unable to fetch"，無法取得貼文樣本，此來源本次不可用。
- StockTwits：DNS 解析失敗（api.stocktwits.com 不在目前允許的網路網域內），本次不可用。需要在 session 網路設定中允許此網域後才能重試。
- X / 新聞搜尋：搜尋結果沒有 2026 年 12 月的意見類內容。可辨識日期最新的一筆是 2026 年 10 月 30 日的報價頁（收盤約 183.50 TWD，當日下跌約 2.65%，年初至該日約上漲 22%）。其餘報價頁沒有日期，價格差異很大（例如約 127.00 TWD），無法用來判斷當前情緒。
- 聲量：無法量化，因社群來源全數不可用。僅能說明「本次無可用資料」，不宜推論聲量高低。
- 主題：無法從樣本歸納。搜尋結果提到的技術面訊號有矛盾（某頁日線為 Strong Sell，8 月快照為 Strong Buy），可視為技術面評價分歧，但不屬於散戶言論。
- 另一項可見催化事件：Investing.com 列出下次財報日為 2026-11-18，已在本報告日期之前，其後市場反應未取得。

## Insider activity
Net 6mo: 資料不可得。insider 工具回傳空陣列，無法判定 CEO/CFO 或其他董監事的買賣方向與金額。空值不等於沒有交易，需人工核對公開資訊觀測站的申報紀錄。

Ownership 參考（major_holders）：
- 內部人持股比例約 4.77%
- 機構持股比例約 34.58%（浮動股口徑約 36.31%）
- 機構家數約 257 家

由於只有單一時點快照，無法判斷機構集中度的變化方向。

## Net sentiment score
Composite: **偏多（bullish），信心低**

依據：
- 分析師端明確偏多：16 家中 16 家為 Buy 或 Strong Buy，沒有 Hold 或 Sell，且過去三個月沒有出現評等下修的跡象（僅 Strong Buy 少 1 家，原因不明）。
- 散戶端完全無資料，無法構成對照。
- 內部人端無資料，無法確認。
- 價格與技術面有分歧，但這不是情緒指標的主要來源。

信心低的原因：社群來源全數失敗、內部交易資料為空、最新可辨識報價距報告日已約六週，且搜尋結果的價格與評等來源彼此矛盾。

Divergence flag: **無法判定**。散戶情緒沒有可用樣本，無法確認散戶傾向是否與分析師傾向相反。

## 資料來源狀態
| 來源 | 狀態 | 說明 |
|---|---|---|
| yf recommendations | 部分可用 | 回傳趨勢，但沒有個別評等變動明細 |
| yf rec_summary | 可用 | 16 家全部偏多 |
| yf insider | 空值 | 無資料，不代表無交易 |
| yf major_holders | 可用 | 單一時點快照 |
| Reddit r/wallstreetbets | 不可用 | WebFetch 無法連線 |
| Reddit r/stocks | 不可用 | WebFetch 無法連線 |
| StockTwits | 不可用 | DNS 解析失敗，需網路白名單 |
| 網頁搜尋 | 部分可用 | 日期混雜，最新可辨識資料為 2026-10-30 |

SENTIMENT REPORT COMPLETE
