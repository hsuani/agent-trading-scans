# Sentiment — 6805.TW (富世達) as of 2026-12-30

資料來源限制：本次 yf 工具回傳的是 repo cache，Yahoo 端點與 Reddit、StockTwits 皆被沙箱擋下，社群面只能用 WebSearch 的新聞與論壇片段替代。所有數字以本次工具輸出與 WebSearch 結果為準，未引用舊日期報告。

## Analyst consensus
yf rec_summary（近 4 個月資料相同）：Strong Buy 3 / Buy 6 / Hold 0 / Sell 0 / Strong Sell 0，即 9 buy / 0 hold / 0 sell。
- 近 4 個月評級分布無變化（0m、-1m、-2m、-3m 皆相同），本工具未提供個別升降評等與目標價異動紀錄，recommendations 歷史無可見的 upgrade/downgrade 事件。
- WebSearch 片段顯示有券商調升 2027 獲利預估與目標價（理由：水冷快接頭 QD 在 NVIDIA Vera Rubin 相關規格的產值增加、AWS 出貨 2027 年第 1 季起增溫）。另一則 2026 年 11 月的報導提到，有法人因 CSP 建置遞延而調降目標價。兩者方向相反，無法確認 12 月底的最新目標價。
- 數字差異：Investing.com 快照為 8 位分析師全買，與 yf 的 9 buy 略有出入，以 yf 為主。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 搜尋遭封鎖，無法取得 thread、分數與留言）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域）。
- X / 新聞論壇（WebSearch）：未找到 2026 年 12 月的專門討論文章。最新可辨識的報導為 2026 年 11 月初，內容以第 3 季財報為主。
  - 第 3 季單季 EPS 18.11 元，創單季新高；前 3 季營收 124.25 億元，年增 47.3%。
  - 報導當日股價盤中由紅翻黑，一度下跌逾 9%。
  - 12 月初至中旬的 Goodinfo 片段顯示，12 月 11 日股價單日下跌約 10%，當時台股因 AI 投資疑慮與升息擔憂重挫。
- 聲量：無法量化與平常水準比較，定性判斷為資料不足。
- 散戶傾向：無法判定（無社群原文樣本）。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空清單，無法區分「無申報交易」與「資料缺漏」，因此不得推論為零交易。本次未取得 CEO/CFO 或其他董監事的買賣方向與金額。

## Ownership shifts
yf major_holders（單一時點快照，無趨勢資料）：
- 內部人持股 21.1%
- 機構持股 52.2%（流通股口徑 66.1%）
- 機構家數 88
- 持股集中度的時間序列 DATA_UNAVAILABLE，無法判斷機構增減趨勢。

## Net sentiment score
Composite：**偏多（bullish-lean），信心低**。
- 分析師面：偏多且一致（9 買 / 0 持有 / 0 賣），但近期目標價方向有分歧。
- 散戶面：DATA_UNAVAILABLE，無社群樣本可判斷。
- 內部人面：DATA_UNAVAILABLE。
- 信心偏低的原因：只有單一來源（分析師）有明確量化資料，且 12 月股價與目標價的最新數字無法確認。WebSearch 回傳的股價片段彼此不一致（例如 10 月 22 日約 2,335 元，11 月初盤中約 1,955 元，12 月 11 日約 1,405 元），因此本報告不引用任何當前股價。

Divergence flag：**無法判定**。散戶傾向資料缺漏，無法與分析師傾向比較。若日後取得 Reddit 或 StockTwits 資料，再確認是否出現散戶偏空、分析師偏多的背離。

SENTIMENT REPORT COMPLETE
