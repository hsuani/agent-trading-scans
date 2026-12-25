# Sentiment — 6515.TW 穎崴 as of 2026-12-26

> 資料完整度注意：本次僅可使用 WebSearch 與 pipeline/tools/yf。Reddit、StockTwits 未納入本次取數範圍，視為 DATA_UNAVAILABLE。yf 多數端點因代理層 403 或 Yahoo 連線失敗而無完整資料。系統日期為 2026-12-25，指定 DATE 為 2026-12-26，屬於未來一日的 as-of 設定，下列資料時點多在 2026-07 至 2026-12-15 之間。

## Analyst consensus

| 項目 | 數值 |
|---|---|
| 目前 (0m) 評等分布 | Strong Buy 4 / Buy 8 / Hold 0 / Sell 0 / Strong Sell 0 |
| 3 個月前 (-3m) | Strong Buy 4 / Buy 7 / Hold 0 / Sell 0 / Strong Sell 0 |
| 淨變化 | 過去 3 個月新增 1 筆 Buy，無降評紀錄 |

12 家券商評等，全數為買進類。目前無 Hold 或 Sell。`recommendations` 端點只回傳彙總數字，沒有逐家券商的升降評日期，因此無法列出個別 upgrade 或 downgrade 事件。

目標價：WebSearch 摘要提到 Investing.com 平均 12 個月目標價約 NT$12,112，並列出 Nomura/Instinet 2026-07-24 買進、目標價 NT$8,315。該頁面的現價 (NT$6,250) 與其他來源衝突，因此這些目標價只能視為低可信度參考，未經交叉驗證。

## Retail social

- Reddit: DATA_UNAVAILABLE（本次未取數）。
- StockTwits / X: 僅有 WebSearch 結果，未取得可計量的提及量或貼文樣本，無法判斷聲量相對常態的高低。
- 新聞與專欄面（WebSearch）：主流論述偏多，集中在 AI 測試座、探針卡 (probe card) 與先進封裝 (advanced packaging) 的長期需求，以及 MEMS 產能擴充。一篇分析引用 11 月營收約 11.75 億 (約 NT$1.175 billion)、年增約 87.9%，屬單一來源數字，未經核對。
- 股價資料：多個來源的股價互相衝突（NT$2,940 至 NT$6,250），最近一筆可用快照為 2026-12-11 收盤 NT$3,175，單日跌 9.92%。外資近十日淨賣、投信多為買超。此為籌碼面訊號，不是情緒數據，但可作為散戶與機構情緒的背景參考。
- Themes（論述主軸）: AI 需求帶動測試介面、高階封裝、MEMS 擴產；單日大跌後的外資賣壓與投信承接。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`insider` 端點回傳空陣列，無法區分「確實無申報交易」與「資料來源未涵蓋」，不宜直接解讀為零交易。

Ownership 快照（`major_holders`，單一時點）：
- 內部人持股比例：約 29.3%
- 機構持股比例：約 24.4%（占流通股約 34.6%）
- 持有機構家數：122
- 無歷史時序，無法判斷集中度的增減趨勢。

## Net sentiment score

Composite: **bullish（信心：低）**

理由：分析師面全數買進（12/12），是唯一可量化且完整的訊號。散戶面與內部人面均為 DATA_UNAVAILABLE，綜合判斷只能依賴單一來源。新聞論述偏多，但股價在 12 月出現單日大跌與外資賣超，價格面與分析師面未必一致，需要後續資料補強。

Divergence flag: **無法判定**。散戶情緒資料缺漏，無法比較散戶與分析師方向是否相反。

SENTIMENT REPORT COMPLETE
