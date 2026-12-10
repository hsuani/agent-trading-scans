# Sentiment — FANUY (Fanuc Corp ADR) as of 2026-12-11

> 資料限制：Yahoo、Reddit、StockTwits 於本沙箱無法連線（proxy 403），本報告的散戶與內部人數據多數為 DATA_UNAVAILABLE。WebSearch 找到的新聞與分析師頁面多為 2026 年中以前的快照，未能確認 12 月的即時狀態。

## Analyst consensus
工具 `rec_summary` 回傳 2 家分析師（1 strongBuy / 1 hold / 0 buy / 0 sell），樣本過小，不具代表性。`recommendations` 歷史評等變化為空，無法判斷近期升降評。

WebSearch 另見 Investing.com 評等統計為 9 buy / 10 hold / 1 sell（來源為東京 6954 或不同期間，與工具數字不一致，未採用為主要依據）。S&P Global 彙整之東京 6954 共識為 Buy，平均目標價約 ¥7,380（2026 年 6 月頁面）。ADR 平均 12 個月目標價約 $21.72（Investing.com，約 2026 年 8 月快照）。

近期動向：Jefferies 維持 Hold 並在 2026 年調高目標價（來源為 WebSearch 摘要，日期未能驗證）。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 無法連線）。WebSearch 未找到 FANUY 相關 Reddit 討論串。
- StockTwits / X：StockTwits 無法連線，DATA_UNAVAILABLE。WebSearch 結果中僅見 Moomoo FANUY 留言區，一則貼文把 Fanuc 與 Vestas、Siemens 歸為風電題材輪動的候選，屬於單一樣本，不足以代表整體散戶傾向。
- 聲量：無法量化。以 WebSearch 結果判斷屬低曝光小型 OTC ADR 題材，討論量明顯低於美股大型股。
- 散戶傾向：僅能判定為弱中性，沒有可靠的多空比例。
- 主要主題（有限樣本）：
  - 風電／工業自動化題材輪動（Moomoo 留言）
  - 估值偏高與動能轉弱的質疑（TipRanks 摘要）
  - 近期營收創高（Morningstar 摘要：9 月季營收 ¥2,420 億，為紀錄高）

## Insider activity
`insider` 工具回傳空陣列，6 個月內無可查詢的內部人交易紀錄。淨買賣金額：$0.0M 買入 / $0.0M 賣出（資料來源缺失，不代表確定無交易，且日本公司內部人申報規則與美國 Form 4 不同，工具可能未涵蓋）。
Notable：無。

## Ownership shifts
`major_holders` 回傳：機構持股 27 家（institutionsCount = 27）；內部人持股 0.0%；機構持股比例欄位 0.00185，單位疑似為小數而非百分比，且與 ADR 的實際機構佔比不一致，無法確認。以現有資料無法判斷機構集中度的趨勢（歷史季度資料不可得）。

## Net sentiment score
Composite: **neutral（信心：低）**

- 分析師面：偏多。工具樣本僅 2 家，其中 1 Buy / 1 Hold；WebSearch 的 Tokyo 共識為 Buy，ADR 目標價略高於 2026 年 8 月附近價格，但數據時間已過期。
- 散戶面：無可靠數據，無法判斷。
- 內部人面：無資料。
- 整體以「分析師偏多、其他面向無資料」判為 neutral，信心低，因為核心訊號（Reddit、StockTwits、內部人）全部缺失。

Divergence flag: **no（無法判定）**。散戶傾向資料缺失，無法確認是否與分析師傾向相反。

SENTIMENT REPORT COMPLETE
