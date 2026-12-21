# Sentiment — DELL as of 2026-12-21

資料截止：2026-12-21。此日期之後的資料一律視為未知。部分來源有日期混亂或互相矛盾，已在各段標註。

## Analyst consensus
30 家覆蓋：6 strongBuy / 15 buy / 9 hold / 0 sell / 0 strongSell。
- 買進比例（strongBuy + buy）：70.0%（21/30）；持有：30.0%；賣出：0.0%。
- 與 -3 個月相比（6 / 14 / 9 / 0，共 29 家）：買進比例約 69.0%，幾乎持平，評等分布沒有明顯轉向。

近期動作（WebSearch 彙整，來源日期不一致）：
- Morgan Stanley（Erik Woodring）：2026-12-07 目標價由 408 上調至 435 USD；一處來源標示為 Equal Weight。另一處 MarketScreener 顯示 2026-11-17 評等降為 Underweight、目標價 144 改 110 USD，後續又調為 113 USD。兩者無法調和，評等歷史列為 **DATA_UNAVAILABLE（來源衝突）**，需回原始來源核實。
- TD Cowen：2026-11-25 目標價由 550 降至 325 USD。
- Deutsche Bank：2026-11-25 目標價由 520 降至 400 USD。
- Goldman Sachs：2026-12-17 目標價由 185 降至 165 USD，維持 Buy。此目標價與當時約 349 USD 的股價差距很大，請留意。
- Evercore ISI：目標價由 160 升至 180 USD，維持 Outperform；來源無日期，僅作參考。
- Piper Sandler：2026-11-25 目標價 555 USD（來源僅列出目標價，無評等變動）。
- 共識目標價：單一追蹤站顯示平均約 524.75 USD、中位數約 527.5 USD（18 家，近六個月）。此數字高於多數 12 月內的個別目標價，與股價相比也偏高，**可信度低**。

結論：評等分布仍偏多（約七成買進），但 11–12 月多家機構下修目標價，評等本身沒有大幅下調。

## Retail social
- Reddit：
  - `r/wallstreetbets` 與 `r/stocks` 直接搜尋皆被 WebFetch 拒絕（無法存取 www.reddit.com），**DATA_UNAVAILABLE**，此來源軟失敗。
  - 間接來源：TipRanks 報導指 DELL 為 Reddit 上熱議股票之一（未註明日期）。AltIndex 論壇情緒分數 82/100，但其資料只到 2026-05，已過時。
  - 無法取得 12 月的直接討論串，因此無法計算提及次數與情緒比例。
- StockTwits：API 因 DNS 解析失敗而無法存取（api.stocktwits.com 不在允許網域內），**DATA_UNAVAILABLE**，需由使用者於 session 網路設定開放該網域。
  - 間接報導：11 月下旬 StockTwits 情緒被形容為「極度看多」，即使股價下跌仍然如此。
  - 新聞標題引述：「Most Stocktwits users view Dell's dividend hike...」，顯示散戶解讀股利與回購計畫為信心訊號。
- X / 新聞輿情：
  - 股價大幅回落：Motley Fool（2026-12-01）指股價較 9 月高點下跌逾 46%。MarketBeat 快照（12-10）報 329.07 USD，單日跌 7.05%。
  - 基本面與估值辯論：Josh Brown 評論「$200 Billion in Revenue This Year」但股價仍弱，屬看多論點。
  - Morningstar 警示：股價為 2021 年以來最差月份，看空論點之一。
  - 另有 TradingView 頁面指 put/call 比偏高，顯示短線偏空押注，但頁面日期不明。
- 輿情量（buzz volume）：**DATA_UNAVAILABLE**。無可靠的提及次數，僅 TipRanks 一處定性描述為「熱議」。

Retail 語氣：**混合偏多（低可信度）**。依據為間接報導，非直接抓取的貼文。

主要主題：
1. AI 伺服器訂單與毛利率：TIKR 指毛利率由 FY2024 的 23.9% 降至 FY2026 的 20.1%，AI 伺服器占比上升。
2. AI 建置擔憂與估值：股價回落被解讀為 AI 資本支出疑慮，也有人認為是買點。
3. 內部人與大股東出售：多個標題將 insider selling 與負面情緒連結。
4. 股東回報：股利提高與加碼回購被視為信心訊號。
5. 負債：新增債務是主要批評點之一。

## Insider activity
資料期間：2026-07-06 至 2026-12-11（工具回傳最早一筆為 07-06，6 個月內無更早資料，視為完整覆蓋）。金額以 USD 計。

| 類別 | 合計 (USD M) | 說明 |
|---|---|---|
| 公開市場買進 | 0.0 | 無 open-market purchase 紀錄 |
| 公開市場賣出（全部） | 約 999.3 | 共 76 筆 Sale |
| 其中 Silver Lake 相關實體 | 約 937.6 | 10% 大股東及董事關聯實體 |
| 其中高階主管與其他董事 | 約 61.6 | 非 Silver Lake 之賣出 |
| 選擇權行使（Conversion） | 不計入賣出 | 5 筆，皆為 Radakovich 行使 |

Notable：
- Silver Lake Partners IV（約 370.4M）、SL SPV-2（約 342.1M）、Silver Lake Partners V（約 212.6M）。多筆在 2026-09 至 10 月以約 515–590 USD 區間分批出售。此類大股東分批減持占本期賣出的絕大部分，**不宜直接解讀為高階主管看法**，但仍是明確的供給壓力。
- David Alan Kennedy（CFO）：2026-09-17 以約 585 USD 賣出 23,896 股，約 14.0M。
- Peter Trizzino（Officer）：2026-09-11 以約 560 USD 賣出 37,735 股，約 21.1M。
- Jennifer Saavedra（Officer）：2026-09-04 以 520 USD 賣出 25,251 股，約 13.1M。
- Richard Rothberg（General Counsel）：2026-09-11 與 09-17 合計約 5.6M。
- Lynn Radakovich（Director）：多次行使選擇權後賣出，最近一次為 2026-11-23，約 766K USD。
- Richard Troy Sharp（Officer）：2026-12-11 以 301.35 USD 賣出 1,177 股，約 0.35M。為最近一筆，且價格較 9 月明顯回落。
- 董事多筆 Stock Award（2026-09-24）與 Stock Gift（2026-10-01）皆為 0 USD，不計入情緒。

判讀：高階主管與董事無公開市場買進，且 9 月以後的賣出價位明顯高於 12 月。整體為**內部人淨賣出**，但大股東分批減持占比極高，因此訊號強度需要打折。

## Ownership shifts
- 機構持股：78.3%（流通股口徑 85.1%），機構數 3,064 家。
- 內部人持股：約 8.0%。
- 機構持股趨勢（季度變化）：**DATA_UNAVAILABLE**。工具只提供單一時點快照，無法判斷增減持方向。
- 大股東動向：Silver Lake 在本期大量減持（見上），屬持股結構上的明確變化，但工具未提供其持股比例的前後對照，無法精確換算。

## Net sentiment score
Composite：**中性偏空，信心低**。

依來源分項：
- 分析家：偏多，信心中高（評等分布清楚，但目標價與個別動作資料有衝突）。
- 內部人：偏空，信心中（淨賣出金額極高，但以大股東減持為主，且無公開市場買進）。
- 散戶：混合偏多，信心低（只有間接來源，Reddit 與 StockTwits 直接資料皆無法取得）。

Divergence flag：**是（部分）**。
- 分析家偏多與內部人淨賣出方向相反，此分歧有資訊價值。
- 散戶與分析家在間接來源中大致同向偏多，兩者沒有明顯相反。
- 股價在 9–12 月由 500 多 USD 回落至 300 多 USD，市場定價已先行反映部分負面，但與分析家評等偏多並存。

資料缺口摘要（DATA_UNAVAILABLE）：
1. Reddit 直接討論串（WebFetch 被拒）。
2. StockTwits 訊息流（DNS 無法解析）。
3. 輿情提及次數量化。
4. 機構持股季度變化。
5. Morgan Stanley 評等歷史（來源衝突）。
6. 共識目標價的可信來源。

SENTIMENT REPORT COMPLETE
