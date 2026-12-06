# Sentiment — 6217.TWO as of 2026-12-06

注意: 本報告因資料源大量失效，證據極薄，結論僅供參考。

## 資料源狀態

| 來源 | 狀態 |
|---|---|
| yf recommendations | 失敗，回傳空陣列（Yahoo cookie/crumb 取得失敗，重試仍同） |
| yf rec_summary | 失敗，回傳空陣列 |
| yf insider | 失敗，回傳空陣列 |
| yf major_holders | 成功 |
| Reddit r/wallstreetbets | 失敗（WebFetch 無法連線 reddit.com） |
| Reddit r/stocks | 失敗（同上） |
| StockTwits | 失敗（api.stocktwits.com DNS 無法解析，session 網路白名單未允許該網域） |
| WebSearch（英文 ticker） | 無相關結果，搜到的是 JP:6217 TSUDAKOMA 與其他 .TWO 代號 |
| WebSearch（中文 中探針 目標價 法說會） | 無 6217 相關結果，僅有 6965、3078 等不同公司 |

依規則不推論缺失資料。

## Analyst consensus
無可用數據：rec_summary 與 recommendations 均為空，無法給出 buy/hold/sell 分布、評等變動或目標價變化。WebSearch 唯一對應 6217 的結果是日本 JP:6217（TSUDAKOMA）的 6 hold 評等（¥367 目標價，最後一次 reiterate 為 2025-10-11）。該資料屬於不同上市地、不同公司，不可套用於 6217.TWO。

## Retail social
- Reddit: 無法取得（wallstreetbets 與 stocks 兩個 subreddit 皆被阻擋），無法判定討論量與多空傾向。
- StockTwits / X: StockTwits 無法連線；X 類搜尋無 6217 相關結果。
- 討論量: 無法評估（缺資料，非「低」的證據）。
- 主題: 無可辨識主題。

## Insider activity
Net 6mo: 無資料（yf insider 回傳空，無法確認 $ 買賣金額與申報人身分）。
Notable: 無。

## Ownership shifts（yf major_holders，已成功取得）
| 指標 | 數值 |
|---|---|
| 內部人持股比例（insidersPercentHeld） | 17.24% |
| 機構持股比例（institutionsPercentHeld） | 3.77% |
| 機構流通股持股比例（institutionsFloatPercentHeld） | 4.55% |
| 機構數量（institutionsCount） | 8 |

解讀: 內部人持股集中度高（約 17%），機構持股比例低且僅 8 家機構。這代表股東結構偏向內部人與散戶，機構參與度有限。此為單一時點快照，缺乏時間序列，無法判定機構持股趨勢是增加或減少。

## Net sentiment score
Composite: **neutral（信心：低）**。原因是 analyst、retail、insider 三個主要訊號皆無資料，僅有靜態持股結構，不足以判定多空傾向。
Divergence flag: **無法判定**（需要 analyst 與 retail 兩端的傾向才能比較）。

## 待補項目 / 建議
1. 允許 api.stocktwits.com 網域，或在 session 網路設定中開放，以補 StockTwits。
2. Yahoo cookie/crumb 取得失敗的問題需要在 yf 工具層修正，才能取得 rec_summary 與 insider。
3. 確認 6217.TWO 的正式公司全名，以便改用中文關鍵字搜尋法說會與券商目標價。
4. 目前不建議以本報告的情緒面作為決策依據。

SENTIMENT REPORT COMPLETE
