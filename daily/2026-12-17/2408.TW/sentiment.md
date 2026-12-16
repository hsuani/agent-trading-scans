# Sentiment — 2408.TW (南亞科) as of 2026-12-17

> 資料時效注意：本報告要求的 as-of 日期 2026-12-17 晚於系統當日 2026-12-16。工具回傳與搜尋結果實際涵蓋至約 2026 年 9 月，未找到 12 月的論壇討論。以下結論應視為「截至可取得資料」的快照。

## Analyst consensus
目前 15 位分析師評級分布：12 buy（strongBuy 4 + buy 8）/ 2 hold / 1 sell / 0 strongSell。
- 三個月前（-3m）為 11 buy（strongBuy 4 + buy 7）/ 0 hold / 1 sell。
- 近三個月變化：buy 增加 1 檔，hold 由 0 增至 2，sell 維持 1。整體仍偏多，但中性評級有小幅增加，代表部分分析師態度轉為觀望。
- Recent moves：yf `recommendations` 回傳的內容與 `rec_summary` 相同（僅為月度計數快照），無逐筆升降評等紀錄，因此無法確認具體升級或降級事件。
- 目標價變動：工具未提供，標記為 DATA_UNAVAILABLE。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。Reddit 端回傳封鎖（proxy 403 / fetch 失敗），依指示略過。
- StockTwits：未於本次執行中取得，視為 DATA_UNAVAILABLE。
- PTT / CMoney / 媒體（WebSearch 替代來源）：
  - 聲量：無法量化。搜尋結果多為 6 月至 9 月的文章與留言，12 月的論壇討論未被搜尋引擎收錄，無法與常態比較。定性判斷為「中等、以事件驅動為主」（股東會擴產與 HBM 消息、法說會時點前後較集中）。
  - 傾向：**多空分歧，略偏謹慎**。
    - 偏多側（PTT 7 月樓）：認為南亞科為記憶體上游的首選之一，並認為 AI 需求能讓它擺脫景氣循環股的宿命。
    - 偏空側（PTT 與 CMoney）：擔心現在擴產、兩年後可能供過於求，也有留言點出 1B 製程技術仍落後國際大廠。
    - CMoney 股市爆料同學會：摘要顯示多數同學對股價風險偏悲觀，但同時也有人認為 AI 需求會帶動台灣記憶體需求。有持股者在討論中關心成本區解套問題（有提到 480 元附近的買進成本）。
    - 追高疑慮：多篇文章與留言質疑目前位階是否還能追。
- Themes（重複出現的主題）：
  1. HBM 與 AI 需求能否改變景氣循環屬性。
  2. 擴產後 2 年的供需風險（供過於求）。
  3. 1B / EUV 製程與技術競爭力。
  4. 股價是否已提前反映利多、追高風險。
  5. 大股東籌碼集中（第三方文章引述千張大戶持股比重超過 83%，為 2026 年 9 月資料，未經 TWSE 驗證）。
- 專家意見（媒體彙整）：一檔節目 5 位專家中 1 位偏多、1 位中立、3 位偏空；偏多派看籌碼，偏空派擔心利多已反映。

## Insider activity
Net 6mo: DATA_UNAVAILABLE（無法判定為零交易或來源失敗）。
- yf `insider` 回傳空陣列。Yahoo 在本次執行中多項請求遭 proxy 403 或 cookie/crumb 取得失敗，TWSE（董監持股申報來源）亦遭封鎖。因此無法確定「空陣列」代表無內部人交易，或只是來源未取得。
- 不得據此推論「內部人零買賣」。
- 參考：yf `major_holders` 顯示 insidersPercentHeld 約 51.7%。此數字屬於持股結構，並非交易訊號，且其定義（是否含母公司或大股東）未經確認。
- Notable: 無可驗證的 CEO / CFO / 其他人員交易紀錄。

## Ownership shifts
- yf `inst_holders` 回傳空陣列，無法取得機構持股明細。
- yf `major_holders`（快照）：institutionsPercentHeld 約 15.2%；institutionsFloatPercentHeld 約 31.4%；機構數 250。
- 趨勢：工具僅提供單一快照，無歷史比較，無法判斷增減方向。Trend: 未知。

## Net sentiment score
- 分析師面：偏多（12/15 buy，三個月內小幅轉向觀望）。
- 散戶與媒體面：多空分歧，略偏謹慎（以擴產風險與追高疑慮為主，同時承認 AI 基本面）。
- 內部人與機構面：資料不足，不納入計分。
- **Composite：中性（neutral），偏多信心低。** 分析師偏多與散戶偏謹慎相互抵銷，加上 insider 與 inst 資料缺失，整體信心為低到中等（low-to-medium）。
- Divergence flag：**是（yes，中等強度）**。分析師多數偏多，而散戶與專家意見偏謹慎，方向相反。此類分歧在景氣循環股上通常值得留意，但目前樣本來自 9 月前後，且散戶端無量化數據，建議以較新資料驗證後再採用。

## 資料缺口與限制
1. 日期：要求 as-of 2026-12-17，系統當日為 2026-12-16；資料實際止於約 2026 年 9 月。
2. Reddit、StockTwits：DATA_UNAVAILABLE（依指示）。
3. yf `recommendations` 與 `rec_summary` 回傳相同，無逐筆評等變動。
4. yf `insider`、`inst_holders`：空陣列，原因可能為來源失敗。
5. TWSE 與 cnyes 遭 proxy 封鎖，無法交叉驗證董監持股申報。
6. 所有論壇與媒體內容為第三方整理，非原文逐篇核實。

## 參考來源（WebSearch 摘要）
- [南亞科擴產拚HBM 網憂 2 年後供過於求（udn）](https://udn.com/news/story/12806/9517682)
- [南亞科爆量衝漲停 分析師揭長期基本面改善（Yahoo 股市）](https://tw.stock.yahoo.com/news/%E3%80%90hot%E5%8F%B0%E8%82%A1%E3%80%91%E5%8D%97%E4%BA%9E%E7%A7%91%E7%88%86%E9%87%8F%E8%A1%9D%E6%BC%B2%E5%81%9C-%E7%B6%B2%E5%95%8F%E3%80%8C%E5%88%B0%E5%BA%95%E6%9C%89%E4%BB%80%E9%BA%BC%E5%A4%A7%E5%88%A9%E5%A4%9A%EF%BC%9F%E3%80%8D%E5%88%86%E6%9E%90%E5%B8%AB%E6%8F%AD%E3%80%8C%E9%95%B7%E6%9C%9F%E5%9F%BA%E6%9C%AC%E9%9D%A2%E6%94%B9%E5%96%84%E3%80%8D-035512833.html)
- [CMoney 股市 2408 討論區](https://www.cmoney.tw/forum/stock/2408?tab=news)
- [股感 南亞科 2026Q3 法說會整理](https://www.stockfeel.com.tw/%E5%8D%97%E4%BA%9E%E7%A7%91-2408-2026q3-%E6%B3%95%E8%AA%AA%E6%9C%83/)
- [Business Today 2026 年 9 月報導](https://www.businesstoday.com.tw/article/category/183008/post/202609010044/)
- [PTT Stock 板討論串（2408 多方記憶體行情）](https://disp.cc/ptt/Stock/1gO33QWg)

此報告僅為情緒彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
