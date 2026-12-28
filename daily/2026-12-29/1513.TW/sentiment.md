# Sentiment — 1513.TW (中興電) as of 2026-12-29

資料可得性總覽：分析師評等（yf rec_summary，有資料但時效待確認）、網路搜尋摘要（第三方頁面，日期不一）可用；Reddit、StockTwits、X 直接抓取失敗（見各節）；內部人交易與持股趨勢無可靠資料。

## Analyst consensus

單位：家數（非金額）。

| 評等 | 家數 |
|---|---|
| Strong Buy | 1 |
| Buy | 6 |
| Hold | 1 |
| Sell | 0 |
| Strong Sell | 0 |

合計 8 家，買進側（Strong Buy + Buy）7 家，佔 87.5%；Hold 1 家；無賣出評等。

- 近四個月（0m、-1m、-2m、-3m）分布完全相同，yf 資料中看不到任何升評或降評事件，recommendations 歷史無變動紀錄。
- 目標價：第三方頁面（investing.com）列 12 個月平均目標價 TWD 185.50，高點 214、低點 166，共 7 位買進建議。此數字來源日期未標明，且 yf 原始資料未提供目標價欄位，需視為未驗證。
- 現價：搜尋結果中 statementdog 顯示 11/06 收盤價 TWD 138.5，但 2026-12-29 的即時收盤價 DATA_UNAVAILABLE。若以 138.5 粗估，目標價均值隱含上行約 34%，僅供參考，不代表最新行情。
- 數字核對：2025 年歸屬母公司淨利 TWD 39.88 億，EPS 8.07 元，反推流通股數約 4.9 億股，兩者相乘約 TWD 39.9 億，與報導一致。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 回傳 "unable to fetch from www.reddit.com"，本次未取得任何貼文樣本。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（DNS 失敗，屬於 session 網路白名單限制），需於 session 設定中允許該網域後才能重試。
- X / 新聞輿情：僅執行一次 WebSearch（"中興電 1513 股票 分析 評論 2026年12月"），結果以財經資料站與個股分析頁為主，未找到散戶論壇式的多空討論樣本。因此無法判定散戶傾向。
- 提醒：搜尋結果的分析頁多為財報摘要與估值說明，偏向機構或研究視角，不能當作散戶情緒代理。
- 聲量：無法量測相對歷史的提及次數，標記 DATA_UNAVAILABLE。
- 主題（來自搜尋摘要，屬基本面議題而非散戶討論）：
  - GIS 氣體絕緣開關設備與台電、電網工程訂單
  - AI 資料中心相關應用布局（公司自述）
  - 2025 年獲利創高、每股現金股利 TWD 6 元
  - 董監持股質押比例偏高（約 22.9%，來源為 statementdog 類頁面）
  - 重電產業景氣循環風險

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列 []，但同一次呼叫伴隨 Yahoo cookie/crumb 取得失敗，無法區分「確實無交易」與「資料抓取不完整」，故不以空值推定為無內部人交易。
- 未取得 CEO、CFO 或其他董監的買賣紀錄與金額。
- 留意：搜尋摘要提到董監持股約 10.6%，與 yf major_holders 的 insidersPercentHeld 約 19.9% 不一致，兩者定義或時點可能不同，未能確認。

## Ownership shifts

yf major_holders（時點未標明）：
- insidersPercentHeld：19.9%
- institutionsPercentHeld：13.9%
- institutionsFloatPercentHeld：17.3%
- institutionsCount：56 家

持股趨勢（季度變化）：DATA_UNAVAILABLE，單一時點快照無法判斷集中度是升或降。

## Net sentiment score

Composite: neutral 偏 bullish（信心：低）

- 分析師側：偏多。8 家中 7 家買進，無賣出，評等在近四個月無變動。
- 散戶側：DATA_UNAVAILABLE，無法計分。
- 內部人側：DATA_UNAVAILABLE，無法計分。
- 基本面新聞語氣：中性偏正面（獲利創高、訂單成長），但來源為第三方摘要，日期不一。
- 綜合僅有一個可靠方向（分析師偏多），其餘兩個主要訊號缺失，故信心標為低。

Divergence flag: 無法判定（no）。散戶傾向資料缺失，無法與分析師傾向比較。待 Reddit 或 StockTwits 可用後重新評估。

本報告為情緒觀察，不構成交易建議。

SENTIMENT REPORT COMPLETE
