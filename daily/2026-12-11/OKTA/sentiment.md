# Sentiment — OKTA as of 2026-12-11

資料說明：yf 工具走 repo 快取（live feed 被 proxy 阻擋，屬預期情況）。分析師評等為快取內的月度彙總，內部人交易最新一筆為 2026-09-22，距本報告日約 2.5 個月，快取可能未涵蓋 9 月底之後的申報。Reddit 與 StockTwits 在本沙盒被阻擋，零售social 資料列為 DATA_UNAVAILABLE。

## Analyst consensus
快取評等（最近期 0m）：Strong Buy 9 / Buy 24 / Hold 10 / Sell 0 / Strong Sell 0，共 43 家，買進方（Strong Buy + Buy）占 76.7%，無賣出評等。近四個月結構幾乎不變（Buy 由 24 增至 25 後持平，Hold 維持 10）。
- 近期動態：快取 `recommendations` 不含逐筆升降評等紀錄，無法列出具體 upgrade / downgrade 與目標價變動 — DATA_UNAVAILABLE。
- 補充（WebSearch 摘要，日期不一）：Cantor Fitzgerald 於 2026-05-29 維持 Buy，目標價由 US$100 上調至 US$125；另有 Barclays、Jefferies 升評等的標題，但摘要未附日期與細節，無法確認時點。
- 財報脈絡：WebSearch 摘要提及 8 月 26 日公布的季度調整後 EPS 為 US$1.05，優於 US$0.97 的預估。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 於本沙盒被阻擋，未重試）。
- StockTwits：DATA_UNAVAILABLE（同上）。
- X / 新聞聚合（WebSearch）：搜尋結果未出現 2026 年 12 月的輿情文章，多數為無日期頁面或舊年度內容。可辨識的近期敘事為兩則 Weiss Ratings 快訊（日期未明），分別描述單日下跌約 5.9% 與 4.6%：前者歸因於市場對「免費 AI 安全工具」的板塊疑慮，後者歸因於估值與分析師目標價壓力。TipRanks 部落客情緒顯示 bullish 約 70%（25 則意見，日期未明）。
- 聲量：無可靠的提及次數資料，相對常態無法量化 — DATA_UNAVAILABLE。
- 零售傾向：無法直接判定。依現有新聞語氣，屬「基本面偏多、估值與板塊敘事偏空」的混合。
- 主要主題（依新聞歸納）：(1) AI 資安板塊競爭與免費替代品疑慮；(2) 估值偏高與目標價是否跟上；(3) 財報後的評價重估。

## Insider activity
Net 6mo（2026-06-11 至 2026-12-10，快取資料實際涵蓋至 2026-09-22）：
- 公開市場買入：$0M（無買入紀錄）
- 公開市場賣出：約 $34.8M（依快取 Value 加總，D 或 D/I 持有）
- 其他：2 筆股票贈與（零對價）、數筆受贈與 RSU/選擇權轉換與限制性股票授予（零對價）、若干無金額的稅務扣繳類申報

| 日期 | 姓名 | 職稱 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-09-22 | MCKINNON TODD | CEO | 賣出 @ 189.04–197.79 | 48,822 | 9.45 |
| 2026-09-18 | KELLEHER ERIC ROBERT | President | 賣出 @ 182.23–188.56 | 6,395 | 1.17 |
| 2026-09-11 | KELLEHER ERIC ROBERT | President | 賣出 @ 168.55 | 2,549 | 0.43 |
| 2026-09-02 | TIGHE BRETT | CFO | 賣出 @ 158.51–167.09 | 80,000 | 12.88 |
| 2026-07-08 | MCKINNON TODD | CEO | 賣出 @ 145.63–148.16 | 68,936 | 10.11 |
| 2026-06-22 | SCHWARTZ LARISSA NICOLE | Officer | 賣出 @ 120.00 | 2,463 | 0.30 |
| 2026-06-18 | KELLEHER ERIC ROBERT | President | 賣出 @ 107.98–118.49 | 3,977 | 0.45 |

Notable：
- CFO TIGHE BRETT 9 月的 80,000 股賣出為本期最大單筆（約 $12.9M），CEO MCKINNON TODD 於 7 月與 9 月合計賣出約 $19.6M。
- 賣出價位由 6 月約 $108–118 上升至 9 月約 $158–197，顯示內部人在股價大幅走高後持續減持。
- 高階主管的賣出金額集中於 CEO、CFO 與 President，董事多為贈與或授予而非市場賣出。
- 快取未提供交易計畫（10b5-1）標註，無法判定賣出是否屬預先排程；此為資料限制。
- 內部人持股比例 0.53%（快取 insidersPercentHeld），屬低持股結構，持股比例變動的參考價值有限。

## Ownership shifts
- 機構持股比例 96.86%（float 口徑 97.38%），機構數 1,381。
- 內部人持股 0.53%。
- 歷史機構持股趨勢：快取僅有當期快照，無法判斷集中度變化 — DATA_UNAVAILABLE。

## Net sentiment score
Composite：**neutral（信心中低）**，偏向「分析師偏多、內部人偏空、零售未知」的分歧。
- 分析師面：bullish（43 家中 76.7% 為 Buy 以上，無 Sell，信心高；但屬 sell-side 立場，且快取缺升降評等紀錄，時效性有限）。
- 內部人面：bearish 傾向（6 個月約 $34.8M 市場賣出、零買入；賣出價位隨股價上升而增加。但高階主管賣出常見於多元化與稅務安排，單憑賣出不足以推斷基本面惡化，信心低）。
- 零售面：DATA_UNAVAILABLE，新聞語氣混合偏謹慎（估值與板塊 AI 競爭疑慮）。

Divergence flag: **是（分析師 vs 內部人）**。sell-side 全數偏多，內部人於股價高檔持續減持；零售面因資料缺漏無法判定是否與分析師反向，待 Reddit/StockTwits 恢復後再補。

SENTIMENT REPORT COMPLETE
