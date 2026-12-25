# Sentiment — 2368.TW (金像電) as of 2026-12-25

> 資料完整度低。Yahoo 相關主機於本次執行被 agent proxy 以 HTTP 403 阻擋，yf 工具僅回傳快取或殘缺資料；Reddit / StockTwits 未抓取；PTT / Dcard 搜尋無結果。以下結論以 WebSearch 摘要與 yf 回傳值為主，多處標示為未驗證。

## Analyst consensus

yf `rec_summary` 回傳: 1 strongBuy / 8 buy / 0 hold / 0 sell / 0 strongSell（約 9 家，全數偏多）。

注意: `recommendations` 與 `rec_summary` 四個期間（0m / -1m / -2m / -3m）數值完全相同，疑為快取或舊快照，無法判斷近期是否有實際評等變動。

| 項目 | 數值 | 來源 / 狀態 |
|---|---|---|
| 評等分布 | 9 家（1 強力買進 / 8 買進 / 0 持有 / 0 賣出） | yf rec_summary，期間數值全同，疑為快取 |
| 近期升降評 | 未確認 | Investing.com 快照列出 Citi、Goldman Sachs、CLSA 皆為 Buy，日期標示為 2026-05 |
| 目標價（平均） | 約 1,576.88 TWD（高 1,810 / 低 850） | Investing.com 快照，日期不明 |
| 目標價 vs 近期股價 | 12/15 收盤 623 TWD（見下方備註） | 目標價與股價落差過大，目標價快照可能已過期，未驗證 |

- 以 TradingView 的 strong buy（11 家）佐證，但其目標價資料看起來陳舊，不採用。
- 不同快照的 52 週區間為 577–1,580 TWD（Morningstar），與 12/15 收盤 623 TWD 的位置無法對照，股價基準未確認。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）: DATA_UNAVAILABLE。本次未抓取（依指示避免 WebFetch 財經類頁面），WebSearch 亦未找到相關討論串。
- StockTwits: DATA_UNAVAILABLE。未抓取。
- PTT 股票板 / Dcard: 搜尋無結果，無法判讀板上多空傾向。
- X / 新聞串流: histock 個股頁的 YouTube 影音標題（更新於 2026-12-18）多為「要續抱還是停損？」、「有辦法反彈嗎？」等問句，顯示短線持有者分歧；樣本少、來源為影音標題而非文字討論，僅作參考。
- 討論量（volume vs typical）: 無法量化，DATA_UNAVAILABLE。

**Themes（由新聞與基本面報導歸納，非社群原文）**
- 伺服器 / 網通 PCB 需求: 產品約九成四應用於伺服器與網通。
- 營收高成長: 11 月合併營收 93.69 億 TWD，年增約 71.8%；1–11 月累計年增約 70.1%。公司稱當月營收含接單增加說明。
- 擴產: 12/15 重大訊息提及 79 億 TWD 擴廠預算（土地 38 億、建廠與設備 41 億），公司澄清為 9 月舊案修正，非新增一筆 79 億；12/8 泰國與蘇州子公司分別公告設備與廠務工程。
- 股價波動與短線分歧: 12/18 前後連跌紀錄（Goodinfo 摘要，時間戳不完整）。
- 私募: 新聞列示亞馬遜參與金像電私募；屬公司層面事件，非內部人交易。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。

- yf `insider` 回傳空陣列 `[]`，但同次執行 Yahoo cookie / crumb 取得失敗，無法確認是真的無申報或資料源被阻擋。不視為「無內部人交易」。
- WebSearch 未取得 MOPS 董監申報明細。已知董事長為 楊承澤（兼任總經理），僅為職務資料，非交易資料。
- 建議之後以 MOPS「董監事持股餘額明細」與「內部人股權異動」為準補查。

## Ownership shifts

yf `major_holders`（快照，期間不明）:
- 內部人持股約 30.3%
- 機構持股約 40.4%（佔流通股約 58.0%）
- 機構家數約 247

趨勢（季變化）: 無歷史序列，無法判斷集中度方向。

## Net sentiment score

- 分析師面: **偏多（信心中）** — 9 家全數買進或強力買進，但期間數值全同，疑為快照。
- 散戶面: **無法判定（DATA_UNAVAILABLE）** — 社群來源未取得有效樣本。
- 內部人面: **無法判定（DATA_UNAVAILABLE）** — 資料源被阻擋。
- 價格 / 新聞面: 基本面成長與擴產消息偏多，但近期股價走弱（連跌）且目標價與股價落差大，訊號分歧。

**Composite: 中性偏多（信心低）**。主要依據為分析師一致偏多與營收成長；散戶與內部人兩個維度缺資料，不足以形成完整判斷。

**Divergence flag: 無法判定**。散戶傾向資料缺失，無法確認是否與分析師傾向相反。

## 資料缺口與數據一致性

1. Q3 EPS 不一致: 報導 A 為 12.24 TWD（季增 32%、年增 87%），報導 B 為 12.18 TWD（前三季 28.41 TWD）。兩者差異未解，引用前需核對 MOPS 財報。
2. yf `recommendations` 與 `rec_summary` 四期數值相同，視為快取，未用於趨勢判斷。
3. Yahoo 主機被 proxy 403 阻擋（query1 / query2 / guce / fc）。依指示不重試被阻擋主機。
4. 單位: 營收以 億 TWD 表示；目標價與股價以 TWD 表示；本報告未使用 B / M 單位。

## 來源（WebSearch 摘要，未逐頁驗證）

- https://finance.technews.tw/2026/12/08/gce-2368-202611-financial-report/
- https://finance.technews.tw/2026/11/06/gce-2368-202610-financial-report/
- https://histock.tw/stock/news.aspx?no=2368
- https://www.investing.com/equities/gold-circuit-e-consensus-estimates
- https://www.investing.com/equities/gold-circuit-e-technical
- https://www.morningstar.com/stocks/xtai/2368
- https://my-finance.com.tw/tw/News_detail/2408/2368-gce-stock-analysis
- https://wantrich.chinatimes.com/tw-market/listed/stock/2368

SENTIMENT REPORT COMPLETE
