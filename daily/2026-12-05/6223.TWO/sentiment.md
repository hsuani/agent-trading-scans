# Sentiment — 6223.TWO (旺矽) as of 2026-12-05

注意：Reddit 與 StockTwits 無法取得，散戶情緒部分資料不完整。

## Analyst consensus

rec_summary（14 位分析師）：4 Strong Buy / 9 Buy / 1 Hold / 0 Sell / 0 Strong Sell。即 Buy 系 13 位，約 93%。

| 期間 | Strong Buy | Buy | Hold | Sell |
|---|---|---|---|---|
| 0m（目前） | 4 | 9 | 1 | 0 |
| -1m | 4 | 9 | 1 | 0 |
| -2m | 4 | 9 | 0 | 0 |

- 近兩個月唯一變化是 Hold 由 0 增為 1，其餘未變。yf 的 recommendations 工具回傳的是彙總趨勢，沒有逐筆升降評等紀錄，因此無法列出具體升降評等事件。
- 目標價（TWD/股，新聞彙整，日期多不明，以下僅供參考）：
  - Macquarie 由 7,950 上調至 9,500。
  - BofA 與 Goldman Sachs 上調至 8,500。
  - Morgan Stanley 重申 8,000。
  - ALETHEIA 由 4,000 大幅上修至 10,000，為目前見到的最高目標價，該報告估 2026 年 EPS 達 78.1 元以上。
  - Goldman Sachs 早期曾由 1,420 上調至 2,000，屬較早期資料。
- Investing.com 的平均 12 個月目標價約 8,134.55 元，最高 12,000、最低 6,340。該頁股價數字前後不一（4,390 與 5,770），日期不明，僅作參考。
- 基本面背景：第三季營收 59.04 億 TWD，年增 72.9%，毛利率 61.68%。管理層看好 2027 年營收至少成長五成。Investing.com 顯示 P/E 約 166 倍，遠高於同業，估值分歧是法人討論的核心。

## Retail social

- **Reddit**：r/stocks 搜尋請求被拒（WebFetch 無法連線 reddit.com）。r/wallstreetbets 未嘗試，同樣預期無法取得。本項無資料，soft-fail。
- **StockTwits**：api.stocktwits.com 解析失敗（DNS 不在允許網域內），無資料，soft-fail。
- **X / 新聞論壇**：以 WebSearch 取得中文財經媒體與投顧文章，屬於機構與意見文，不是散戶原始貼文。
  - 萬寶週刊認為旺矽已是台灣第一大探針卡廠、全球前五，列為中長線標的（文章較早，附免責聲明）。
  - 口袋學堂標題「旺矽明年營收拚增五成,法人估值為何分歧?」點出估值爭議。
- **Buzz 量**：無法量化提及次數，只能定性判斷。投顧與媒體報導集中在 Q3 財報後，12 月當月的個股討論量未找到足夠樣本。
- **散戶偏向**：無法判定。現有可得文字多為媒體與分析師觀點，偏多居多，但不能代表散戶情緒。
- **主要主題**（依媒體與分析文字歸納）：
  1. AI ASIC 與 HPC 測試需求帶動探針卡成長。
  2. MEMS 探針產能擴張，產能仍供不應求。
  3. CPO 測試設備進展。
  4. 2027 年營收成長目標（至少五成）是否可達。
  5. 高 P/E 下的估值合理性。
- 2025 年兆豐證券提到 Amazon Trainium 3 專案的測試平台驗證與高市占假設，屬於較舊資訊，僅供背景參考。

## Insider activity

yf insider 工具回傳空陣列。無法確認 6 個月內是否有董監事或經理人買賣，不能視為「零交易」。淨買賣金額：無資料。

## Ownership

- 內部人持股 12.52%，機構持股 53.76%，機構流通股占比 61.45%，機構數 212 家。
- 目前只有單一時點快照，無法判斷機構集中度趨勢。major_holders 未提供前期比較。

## Net sentiment score

- **Composite**：偏多（bullish），信心中低。
- 分析師面明確偏多（13/14 Buy 系）。目標價大多高於 Investing.com 所列的股價區間，但各報告日期不明，且股價資料互相矛盾。
- 散戶面無資料（Reddit、StockTwits 皆不可得），無法確認散戶情緒方向。
- 估值面（P/E 約 166 倍）是主要風險，會降低綜合分數的確信度。
- **Divergence flag**：無法判定（缺散戶資料）。

## 資料缺口與可靠度

1. Reddit、StockTwits 無法取得（網路與權限限制）。
2. 內部人交易資料為空，無法計算 6 個月淨買賣。
3. 目標價與股價來源日期不明，且 Investing.com 數字不一致。
4. Investing.com 的 "next earnings 12/08/2026" 日期格式不明（12/8 或 8/12），需以公司或櫃買中心公告為準。

SENTIMENT REPORT COMPLETE
