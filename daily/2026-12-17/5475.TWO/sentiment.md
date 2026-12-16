# Sentiment — 5475.TWO（德宏）as of 2026-12-17

資料完整度提醒：本次 yfinance 分析師、內部人、機構持股資料多數為空，Reddit / StockTwits 依規定不可用，市場情緒主要依 WebSearch 結果拼湊。多項數字來源日期不一、互相矛盾，以下標註 DATA_UNAVAILABLE 或「待核對」處不予補值。

## Analyst consensus

| 項目 | 數值 | 說明 |
|---|---|---|
| Buy / Hold / Sell 家數 | DATA_UNAVAILABLE | `yf rec_summary` 回傳空陣列 |
| 買進比例（consensus BUY %） | DATA_UNAVAILABLE | 無分析師樣本 |
| 平均目標價 | DATA_UNAVAILABLE | 無資料，未推算 |
| 近期升降評 | DATA_UNAVAILABLE | `yf recommendations` 未於本次查詢，WebSearch 未找到外資目標價或評等 |

補充：WebSearch 僅找到法人買賣超與注意股新聞，無券商評等。外資籌碼報導說法不一（見下方「機構」段）。建議以 MoneyDJ「法人評等」或券商研究報告補核。

## Retail social

- **Reddit**：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 依規定不查，本次未使用）
- **StockTwits**：DATA_UNAVAILABLE（依規定不查）
- **X / 台灣論壇**：CMoney 股市爆料同學會討論偏悲觀，有貼文提及股價大跌，亦有貼文提及外資大買，整體氛圍偏中性觀望。樣本量與發文時間不明，屬低可信度參考。
  - 代表性觀點（節錄）：「EVT 量產落地預計最快 2027 年」，屬個人推測，未經證實。
- **聲量**：無法量化，DATA_UNAVAILABLE（未取得可比的提及次數基準）
- **Themes（可見於搜尋結果）**：
  1. 股價劇烈波動，52 週區間資料來源間差異極大（Investing.com 顯示 52.10 至 404.50，數字需核對，未採信）
  2. 估值與基本面疑慮：統計狗排除地雷股檢查僅通過 33%；Goodinfo 財報評分偏低（最新 23 分、平均 29 分）
  3. 石英纖維新產品（EVT 相關）的題材想像
  4. 2026 年現金增資與獨立董事、審計與薪酬委員會成員異動的治理疑慮
  5. 注意股與處置股身分帶來的交易限制情緒

## Insider activity

Net 6mo：DATA_UNAVAILABLE（`yf insider` 回傳空陣列，無法計算淨買賣金額）

- 公開資訊：WebSearch 未取得董監持股申報或轉讓具體張數。Goodinfo 與吉鋒財經有相關頁面，但截取內容無數字。
- 治理事件（非內部人買賣，但影響解讀）：2026/09/16 公告審計委員會及薪酬委員會委員、獨立董事逝世解任；另有 2026 年現金增資認股基準日公告。
- `yf major_holders` 顯示內部人持股比例 約 27.93%（insidersPercentHeld = 0.27935）。此為持股結構數字，不等同於近期買賣方向。

## Institutional ownership

- `yf inst_holders`：空陣列，DATA_UNAVAILABLE（無持股明細與季度變化）
- `yf major_holders`：機構持股 約 2.73%（institutionsPercentHeld = 0.0273）；占浮動股比 約 3.79%；機構家數 6
- 趨勢：DATA_UNAVAILABLE（無歷次快照可比，無法判斷增減）
- 近期法人買賣超（WebSearch，來源與日期不一，待核對）：
  - 時報財經報道近 5 日三大法人賣超 799 張，其中外資賣超 794 張，當沖比例偏高
  - 另一則報道指近 5 日外資買超 550 張
  - 兩則說法方向相反，且日期不同，無法定論。依規定不採信其一，列為待核對

## Net sentiment score

- **Composite**：偏中性至偏空，信心度低（low confidence）
  - 理由：分析師面 DATA_UNAVAILABLE，無法給出 consensus 偏向；散戶面為中性偏觀望，論壇樣本少；內部人面無買賣資料，僅有治理異動與高持股集中的結構訊號；機構面資料矛盾。
- **Divergence flag**：無法判定（分析師端無資料，無法比較與散戶方向是否相反）

## 來源與日期備註

- WebSearch 結果涵蓋 Goodinfo、統計狗、Investing.com、時報財經（wantrich.chinatimes.com）、CMoney、ctee.com.tw、Yahoo 股市等，快照日期分散於 2 月至 11 月，非 2026-12-17 當日資料。
- yfinance 查詢期間 Yahoo 相關網域遭代理拒絕（HTTP 403），cookie / crumb 取得失敗，部分結果可能來自快取。
- 本報告不含交易建議。

SENTIMENT REPORT COMPLETE

## 結構化摘要

| dimension | reading | source |
|---|---|---|
| 分析師 consensus BUY % | DATA_UNAVAILABLE | yf rec_summary（空）、WebSearch（無評等） |
| 平均目標價 | DATA_UNAVAILABLE | 同上 |
| 近期升降評 | DATA_UNAVAILABLE | yf recommendations 未取得；WebSearch 未找到 |
| Reddit 情緒 | DATA_UNAVAILABLE | 依規定不查 |
| StockTwits 情緒 | DATA_UNAVAILABLE | 依規定不查 |
| 台灣論壇情緒 | 中性偏觀望，低可信度 | CMoney 股市爆料同學會（WebSearch） |
| 散戶主要題材 | 股價波動、估值疑慮、EVT 石英纖維、現金增資與治理異動 | WebSearch（統計狗、Goodinfo、ctee、Chinatimes） |
| 聲量 vs 基準 | DATA_UNAVAILABLE | 無基準 |
| 內部人 6 個月淨買賣 | DATA_UNAVAILABLE | yf insider（空） |
| 內部人持股比例 | 約 27.93% | yf major_holders |
| 機構持股比例 | 約 2.73%（浮動股 3.79%，6 家） | yf major_holders |
| 機構趨勢 | DATA_UNAVAILABLE | yf inst_holders（空） |
| 近 5 日法人買賣 | 矛盾（賣超 799 張 vs 外資買超 550 張） | Chinatimes、WebSearch，待核對 |
| 綜合情緒 | 中性偏空，信心低 | 本報告綜合判斷 |
| 分歧旗標 | 無法判定 | 分析師端無資料 |
