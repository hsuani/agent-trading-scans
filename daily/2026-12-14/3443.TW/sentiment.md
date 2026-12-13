# Sentiment — 3443.TW (創意電子) as of 2026-12-14

> 資料完整度警示：本次只取得分析師評等（yfinance 快照）與股東結構。Reddit、StockTwits 無法連線，insider 查詢回傳空陣列且無法確認是否為真實零交易。X／新聞搜尋未找到 2026-12 的資料。整體結論信心偏低。

## Analyst consensus
目前評等分布（rec_summary，期別 0m）：**20 buy**（strongBuy 6 / buy 14）、**0 hold**、**0 sell**。

| 期別 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（當前） | 6 | 14 | 0 | 0 | 0 |
| -1m | 6 | 13 | 0 | 0 | 0 |
| -2m | 6 | 13 | 0 | 0 | 0 |
| -3m | 6 | 13 | 0 | 0 | 0 |

- 近三個月評等幾乎沒有變動：唯一變化是 buy 家數由 13 增至 14，即一家新增買進評等，無降評或 hold／sell。
- recommendations 歷史回傳的數字與 rec_summary 完全相同，無個別券商的升降評紀錄與目標價變動，無法判斷單一券商動向。
- 目標價資料未取得。
- 注意：資料快照的日期不明，且 yfinance 的評等統計可能滯後，不能視為 2026-12-14 當日的精確狀態。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法連線（WebFetch 回傳 unable to fetch）。本次無討論串樣本、無法估算提及量。
- StockTwits：DNS 解析失敗（api.stocktwits.com 不在允許網域內），無法取得。
- X／新聞：WebSearch 結果以舊資料為主。搜尋結果中最新的行情快照為 2026-08-03，收盤 4,185 TWD（單日 +9.99%）。外資大摩的「優於大盤」評等與目標價 3,288 TWD 出處未標日期，且目標價低於該快照股價，時效存疑。散戶論壇（Mobile01）的文章多為 2025 年初舊文，參考價值有限。
- 提及量：無法量化，無法與常態比較。
- 主題：無法從 2026-12 的散戶討論中萃取。搜尋中可見的舊有敘述包括 Arm 架構 CPU 設計案、車用客戶營收於 2026 年底開始顯現，但這些是外資論述，不是散戶論述，且日期不在本次範圍內。
- 散戶傾向：**無法判定**。

## Insider activity
insider 查詢回傳空陣列（[]）。在 yfinance 認證失敗（Yahoo 連線遭 403 阻擋）的情況下，此結果無法區分「無交易」與「查詢失敗」。
- 6 個月內淨買入／淨賣出：**無資料**（不寫為零）。
- 持股結構參考（major_holders）：insiders 持股 36.7%，institutions 持股 35.0%（占浮動股 55.3%），機構家數 241 家。內部人持股比例高，但這是持股存量，不是交易動向。

## Ownership shifts
- 僅有當期快照，無歷史比較，無法判斷機構集中度的變化趨勢。
- 機構家數 241 家、機構持股 35.0%，顯示機構基礎相當廣，但無法判斷近期是增持還是減持。

## Net sentiment score
- **Composite：bullish（信心：低）**
- 依據：分析師評等全部為 buy（20 buy / 0 hold / 0 sell），為唯一可用的量化訊號；散戶與內部人訊號全部缺失。
- 若只取分析師評等，結論為偏多；但評等近三個月幾乎未變，且快照日期不明，不能當作 2026-12-14 的確定狀態。

**Divergence flag：無法判定。** 散戶傾向缺失，無法比較散戶與分析師是否背離。

## 資料缺口與後續建議
1. 允許 www.reddit.com 與 api.stocktwits.com 的網路存取後重跑 Reddit 與 StockTwits 查詢。
2. Yahoo Finance（query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com）被 agent proxy 以 403 阻擋，導致 insider 與可能的目標價、評等時間序列無法取得。允許後需重新確認 insider 是否真的為零。
3. 2026-12 的三大法人買賣超、融資融券與研究報告，是比散戶社群更可靠的替代訊號，建議補查。

SENTIMENT REPORT COMPLETE
