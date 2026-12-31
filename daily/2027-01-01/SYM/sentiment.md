# Sentiment — SYM as of 2027-01-01

資料說明：Reddit 與 StockTwits 來源不可用（依任務指示未重試，StockTwits 回報 api.stocktwits.com 無法解析），散戶討論量與情緒無法量化。yf 工具的 Yahoo 端點部分被代理阻擋（query2.finance.yahoo.com、guce.yahoo.com 回 403），但 rec_summary、insider、major_holders 有回傳資料。analyst upgrade/downgrade 歷史與目標價變動時間序列未取得，標示 DATA_UNAVAILABLE。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 本期 (0m) | 0 | 9 | 7 | 1 | 1 | 18 |
| -1m | 0 | 9 | 6 | 2 | 1 | 18 |
| -2m | 1 | 9 | 5 | 2 | 1 | 18 |
| -3m | 1 | 8 | 5 | 2 | 1 | 17 |

目前 9 buy / 7 hold / 2 sell（含 1 strong sell）。含 strong buy 計，近四個月 buy 家數持平（-3m 為 9，本期為 9），hold 由 5 升至 7，sell（含 strong sell）由 3 降至 2。
近期變動：
- 升評/降評的明細與日期：DATA_UNAVAILABLE（yf recommendations 端點僅回傳彙總表）。
- 搜尋結果提及 KeyBanc upgrade 與 Weiss Ratings「hold (c)」，但摘要頁未標明確切日期，無法確認是否落在本期。
- 目標價：Benzinga 頁面列出平均目標價 $55（21 位分析師），頁面日期不明，視為不確定。

## Retail social

- Reddit：DATA_UNAVAILABLE（403 / 依指示不重試）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域）。
- X / 新聞chatter（WebSearch，聚合站為主，非社群原文）：
  - 價格面偏弱。AAII 相關文章提到 2026-12-16 收盤約 $31.41；另一篇 SwingTradeBot 轉載標題為「Symbotic Stock Down 47% Year to Date」，且問是否該逢低買進。
  - AAII 12 月初提到四季相對強弱 -11.90%，動能偏弱。
  - Benzinga 情緒頁顯示 short interest 31.7%，趨勢標示 bearish，但頁面日期不明。
  - TipRanks 技術面 gauge 為 Negative，但該頁與 5 月財報期有關，時效性低。
- 語氣傾向：散戶面 DATA_UNAVAILABLE；可取得的新聞聚合傾向偏空（股價跌幅與高空單比例）。
- 討論量相對基準：DATA_UNAVAILABLE。
- 主要主題（僅依新聞聚合推定）：股價大幅回檔後是否逢低買進、估值與動能、空方部位偏高。

## Insider activity

6 個月區間：2026-07-01 至 2027-01-01（以 yf insider 資料計算，僅計入有金額欄位的交易）。

| 項目 | 金額 (USD M) | 筆數 |
|---|---|---|
| 買進 (Purchase) | 3.20 | 1 |
| 賣出 (Sale) | 7.16 | 25 |
| 淨額 | -3.96 | — |

- 另有 13 筆期間內交易金額為空值（多為 CTO、officer 相關之股權類異動），未計入上述金額，屬資料缺口。
- Notable：
  - Stephen G. Pagliuca（Director）2026-12-11 買進 100,000 股，約 $3.20M，成交價 $31.76–32.41。為期間內唯一大額買進，且為本期最近一筆。
  - Charles F. Kane（Director）2026-12-04 賣出 25,000 股，約 $0.99M，成交價 $39.70。
  - Izilda P. Martins（CFO）2026-07-27 賣出 27,463 股，約 $1.12M；2026-10-28 再賣 7,224 股，約 $0.28M。
  - James J. Kuffner Jr.（CTO）為賣出金額最高的常態性賣方之一，2026-07-24 賣出約 $0.77M，2026-10-27 賣出約 $0.74M。
- 賣出頻率高，多為董事與 officer 按期小額賣出（每月或每季固定股數，如 Krasnow、Kane 每月約 2,000 股），屬例行性質居多；但 CFO 與 CTO 的單筆金額較大。
- 期間內有金額的交易中未見 CEO 的紀錄（無金額的 13 筆未逐一核對職稱）。

## Ownership

- 內部人持股比例：21.1%（insidersPercentHeld 0.21118）。
- 機構持股比例：81.8%；機構家數 556。
- 機構持股趨勢（季度變化）：DATA_UNAVAILABLE（僅取得單一時點快照）。
- 注意：yf 回傳的 institutionsFloatPercentHeld 為 103.7%，超過 100%，疑為口徑問題，不採用。

## Net sentiment score

Composite：**neutral 偏 bearish**（信心：低）

依據：
- 分析師面：多數為 buy（9/18），但 hold 與 sell 合計 9 家，且近四個月 buy 家數持平、hold 增加，屬偏多但不強。
- 內部人面：6 個月淨賣 $3.96M，賣方以董事與 officer 為主；唯一大額買進來自 Pagliuca（Director），為明顯反向訊號，權重需保留。
- 價格與新聞面：股價大幅回檔、動能偏弱、短期空方部位偏高，偏空。
- 散戶面：無資料，無法納入。

信心偏低的原因：Reddit、StockTwits 不可用，散戶情緒完全缺席；升降評明細與目標價時間序列缺失；新聞來源為聚合站且日期不一。

Divergence flag：**yes（以可得資料判斷）**。分析師多數偏 buy，內部人淨賣出且股價偏弱，兩者方向不一致。散戶 tilt 無法判定，因此無法確認是否也與分析師背離。

SENTIMENT REPORT COMPLETE
