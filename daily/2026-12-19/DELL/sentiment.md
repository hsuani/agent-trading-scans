# Sentiment — DELL as of 2026-12-19

資料完整度提示：Yahoo 相關網域經 proxy 回報 403、cookie/crumb 取得失敗，yf 工具仍回傳數據（可能為快取），分析師資料為月度彙總。Reddit 與 StockTwits API 無法存取（見下方）。整體信心偏低。

## Analyst consensus

| 項目 | 0m（本期） | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 6 | 6 | 5 | 6 |
| Buy | 15 | 15 | 14 | 14 |
| Hold | 9 | 9 | 10 | 9 |
| Sell | 0 | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 | 0 |
| 合計 Buy 系 / Hold / Sell | 21 / 9 / 0 | 21 / 9 / 0 | 19 / 10 / 0 | 20 / 9 / 0 |

目前共 30 家，Buy 系 21 家（70%），Hold 9 家（30%），無 Sell。過去三個月評級分布幾乎未變，無明顯升降評等潮。

近期變動：yf 的 `recommendations` 只回傳月度計數，沒有個別券商的升降評與目標價變動明細。新聞摘要提到幾家券商在財報後下調目標價（理由為 AI 建置擔憂），但日期與幅度無法由工具確認。另一則 StockTwits 摘要寫 29 家中 20 家 Buy 以上、9 家 Hold，與 yf 的 30 家略有出入，以 yf 為準。

## Retail social

- Reddit：r/wallstreetbets 搜尋 API 被拒（WebFetch 無法連線）；WebSearch 找不到 2026 年 12 月的 Reddit 討論串。無法判定本期討論量與傾向，此項視為缺資料。
- StockTwits：api.stocktwits.com 無法解析（DNS 失敗，網域未放行），無法取得即時訊息流。以 WebSearch 的新聞摘要間接推估：2026 年 11 月下旬 StockTwits 情緒指標為 "extremely bullish"，但股價同期大跌。日期未明的文章也提到散戶認為股價過熱（"overbought"）。
- X / 新聞輿情：Motley Fool（2026-12-01）指出股價距 9 月高點回落逾 46%，儘管公司創下財報紀錄並上修展望。
- 情緒傾向：11 月底前偏多（散戶），與股價走勢背離；12 月無可用數據。
- 主要主題（依新聞與標題彙整）：
  - 利多：AI 伺服器需求、股息調高與加碼買回（StockTwits 標題："Most Stocktwits users view Dell's dividend hike and buyback as confidence in growth"）。
  - 利空：Silver Lake 大量出脫持股、AI 建置擔憂引發目標價下調、新增負債（"fresh debt"）的疑慮。
  - 其他：股價由高點大幅回檔後的估值與技術面爭論。

## Insider activity

Net 6mo（2026-06-19 至 2026-12-19）：買入 $0；賣出約 $1.0B（USD）。

| 類別 | 金額（USD） | 說明 |
|---|---|---|
| Silver Lake 關聯實體（10% 大股東，部分標示為董事） | 約 $0.94B | 2026-07 起持續分批賣出，單一批次常達 $25M–$50M，主要集中在 9 月與 10 月 |
| 高階主管與董事（賣出） | 約 $0.06B | 見下方 Notable |
| 買入 | $0 | 無公開市場買入紀錄 |

> 註：Silver Lake 各實體分別申報，金額可能有重複計算的成分，但整體方向為明確淨賣出。

Notable：
- David Alan Kennedy（CFO）：2026-09-17 賣出，約 $14.0M。
- Peter Trizzino（Officer）：2026-09-11 賣出，約 $21.1M。
- Jennifer D. Saavedra（Officer）：2026-09-04 賣出，約 $13.1M。
- Richard Jay Rothberg（General Counsel）：2026-09-11 與 09-17 合計賣出約 $5.6M。
- Lynn Radakovich（董事）：2026-07 至 11 月每月定期行使選擇權並賣出，每次約 $0.8M–$1.1M，單次規模小，屬例行性質。
- Richard Troy Sharp（Officer）：2026-12-11 賣出約 $0.35M，為近期最新一筆。
- 2026-09-24 有多位董事獲發股票獎勵（價格 0，不計入金額）。

## Ownership shifts

- 內部人持股約 8.0%（insidersPercentHeld = 0.0796）。
- 機構持股約 78.3%，佔流通股約 85.1%；機構數 3,064 家。
- 趨勢：工具只提供單一時點快照，無法判定機構集中度的歷史變化。
- 結構性觀察：Silver Lake 關聯實體在 2026 年下半年持續減持，屬大股東持股下降，而非機構持股增加。

## Net sentiment score

- 分析師面：偏多（Buy 系 70%，無 Sell，評級分布穩定）。
- 內部人面：明確偏空（6 個月淨賣出約 $1.0B，無買入，主要來自 Silver Lake）。
- 散戶面：11 月底前偏多，12 月無資料，信心低。
- 綜合：中性偏空（信心：低）。分析師與散戶偏多，但內部人與大股東持續減持，且股價已大幅回檔，情緒指標之間分歧明顯。

Divergence flag：是（部分）。
- 散戶與分析師同向偏多，兩者與內部人／大股東反向。
- 內部人淨賣出與分析師偏多形成明顯背離，屬需要留意的訊號。
- 注意：散戶面資料已過期，無法確認 12 月是否轉向。

## 資料來源與限制

- yf 工具：`recommendations`、`rec_summary`、`insider`、`major_holders`（Yahoo 網域 403，cookie/crumb 失敗）。
- WebSearch：StockTwits 與 Motley Fool 等新聞摘要（日期多為 2026 年 9 月至 12 月初）。
- 無法取得：Reddit JSON（WebFetch 被拒）、StockTwits API（DNS 失敗，需於 session 網路設定放行 api.stocktwits.com）。

SENTIMENT REPORT COMPLETE
