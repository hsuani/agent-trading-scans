# Sentiment — 2301.TW (光寶科) as of 2026-12-22

> 資料完整度：低。Reddit 與 StockTwits 無法取得，內部交易查詢回傳空值，分析師評等為唯一可靠來源。

## Analyst consensus
目前評等分布：10 buy（含 4 strong buy）/ 2 hold / 0 sell（共 12 家，yf rec_summary 近四個月皆相同，未見變動）。
Recent moves: 過去四個月評等分布無變化，`recommendations` 工具未回傳個別升降評等紀錄，無法確認近期 upgrade / downgrade。
目標價（外部聚合頁，未經交叉驗證）：平均約 NT$266.75，區間 NT$176–370。
近期財報（單一來源）：最新 EPS 3.27 優於預估 2.92，但財報後股價反應偏弱，來源提到電力供應、庫存累積與資本支出為投資人關注點。

## Retail social
- Reddit：無法取得。r/wallstreetbets 與 r/stocks 搜尋皆被網路設定阻擋（無法連線），本次無樣本，無法判斷討論量與多空傾向。
- StockTwits / X：StockTwits 因網域無法解析而失敗，需於 session 網路設定中允許 api.stocktwits.com。X / 新聞搜尋僅找到聚合網站，未找到 2026 年 12 月與光寶科直接相關的散戶討論。
- 聲量：無法量化（缺乏 Reddit / StockTwits 原始數據）。
- 傾向：無法判定（資料缺口，不應視為中性）。
- Themes：無可靠主題樣本。以聚合頁面內容推論，市場關注點集中於電力限制、庫存與資本支出，但這屬於外部摘要而非散戶原文。

## Insider activity
Net 6mo：無法判定。`insider` 工具回傳空陣列，可能代表近六個月無申報交易，也可能是資料源缺漏，兩者無法區分。
Notable：無。

## Ownership shifts
- 內部人持股比例：14.16%
- 機構持股比例：38.80%（占流通股約 45.20%）
- 機構家數：286
- 趨勢：工具僅提供目前快照，無歷史變化，無法判斷集中度是增加或減少。

## Net sentiment score
Composite: **偏多（bullish-leaning），信心低**。
- 分析師面：強烈偏多（10 buy / 2 hold / 0 sell）。
- 散戶面：無資料。
- 內部人面：無資料。
- 價格資料有衝突：聚合頁面顯示約 NT$206–217（2026-12 初），另一來源顯示 NT$154.5（2026-12-17）。本次報告不採用價格數字，建議以 TWSE 即時報價核對。

Divergence flag: **無法判定（no）**。目前沒有散戶傾向可與分析師比較，因此不宣告背離。待 Reddit 或 StockTwits 可用後重新評估。

## 資料缺口與待辦
1. api.stocktwits.com 與 reddit.com 需於網路設定中允許，再重跑散戶面。
2. 價格來源衝突需以 TWSE 核對。
3. `recommendations` 回傳與 `rec_summary` 相同，未提供逐筆升降評等，需另尋來源確認近期 upgrade / downgrade。

SENTIMENT REPORT COMPLETE
