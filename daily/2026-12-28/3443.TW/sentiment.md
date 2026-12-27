# Sentiment — 3443.TW (創意電子) as of 2026-12-28

> 資料限制：Reddit 與 StockTwits 無法連線（Reddit 被代理拒絕，StockTwits DNS 解析失敗），散戶社群聲量與情緒無法量化。內部人交易清單為空，無法確認是否真的無交易或為抓取失敗。以下以分析師共識與新聞搜尋為主。

## Analyst consensus

目前 20 家分析師評級：6 Strong Buy / 14 Buy / 0 Hold / 0 Sell（來源：yf rec_summary，本期）。
近四個月評級分布幾乎不變（前一個月為 19 家買進，0 持有，0 賣出），近期僅新增 1 家買進評級，無降評紀錄。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 本期 (0m) | 6 | 14 | 0 | 0 | 0 |
| -1m | 6 | 13 | 0 | 0 | 0 |
| -2m | 6 | 13 | 0 | 0 | 0 |
| -3m | 6 | 13 | 0 | 0 | 0 |

- 升降評：`recommendations` 工具在近四個月內無降評紀錄，僅見買進數由 13 增至 14。
- 目標價：yf 工具未回傳目標價資料，DATA_UNAVAILABLE。
- 搜尋結果出現兩組目標價，彼此矛盾且日期不明，未驗證，不採信：
  - 聯合報報導：大摩半導體主管「優於大盤」，目標價 3,288 TWD。
  - 投資網頁面：平均目標價約 8,374 TWD（19 家全數買進）。
- 外資動作（聯合報報導）：大和資本、花旗、大摩等同時給予正面評價；分析師認為 Arm 架構 CPU 設計案 2027 年後成為成長動能，車用客戶營收預計 2026 年底開始顯現。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/stocks 搜尋被代理拒絕，r/wallstreetbets 未嘗試；無法取得貼文樣本與傾向）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域）。
- X / 新聞聲量：WebSearch 僅找到 2026 年 11 月前後的新聞與資料站頁面，未找到 2026 年 12 月的專門情緒或社群評論。
  - 報導語氣偏多（外資按讚、股價逆勢收漲 2.48%）。
  - 投資網技術指標顯示「強力賣出」，與基本面評級呈現對立。
- 聲量相對基準：DATA_UNAVAILABLE（無法計算提及次數）。
- 主要主題（僅依新聞）：
  - Arm 架構 CPU 設計案與次世代運算。
  - 車用客戶營收時程。
  - 估值偏高：2026 年 7 月 Yahoo 頁面顯示本益比約 122 倍，股價波動大（52 週區間 1,970 至 8,750 TWD，價格來源時點不一）。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。
`insider` 工具回傳空清單，無法區分「無交易」與「抓取失敗」（Yahoo cookie/crumb 取得失敗，同時多個 Yahoo 網域被代理拒絕）。未列出任何 CEO/CFO 或其他董監事交易。

## Ownership shifts

- 內部人持股：36.7%（單一時點快照）。
- 機構持股：35.0%；流通股機構持股：55.3%；機構家數：250。
- 趨勢（多期比較）：DATA_UNAVAILABLE，僅有單一時點資料，無法判斷集中度變化方向。

## Net sentiment score

Composite: **偏多（bullish），信心低**。
- 分析師面：強烈偏多（20 買進 / 0 持有 / 0 賣出，近期無降評）。
- 散戶面：DATA_UNAVAILABLE。
- 內部人面：DATA_UNAVAILABLE。
- 新聞面：偏多，但技術面指標偏空，且存在無法核實的目標價數據。
- 信心低的原因：散戶與內部人兩個訊號缺失，只有分析師共識可靠；分析師評級在 Yahoo 與搜尋來源之間的目標價不一致。

Divergence flag: **無法判定（DATA_UNAVAILABLE）**。散戶傾向缺失，無法確認是否與分析師傾向相反。新聞與技術指標之間存在對立訊號，但這不等同於散戶與分析師的背離。

## 資料缺口與後續

1. 允許 api.stocktwits.com 網域後重抓 StockTwits。
2. Reddit 需另行允許連線，或改用其他來源。
3. 內部人交易需確認 Yahoo 連線後重抓，以區分無交易與抓取失敗。
4. 2026 年 12 月的最新股價與目標價未取得，所有價格資料僅供參考，時點不一。

SENTIMENT REPORT COMPLETE
