# 情緒分析 — 3711.TW 日月光投控 (ASE Technology) 截至 2026-12-13

> 資料基準注意：系統今日日期為 2026-12-12，本報告依任務指定之分析日 2026-12-13 撰寫。法人評等與社群資料來源多為 2026-12-12 前已公開之內容，未見 2026-12-13 當日資料。

## 資料來源狀態

| 來源 | 狀態 | 說明 |
|---|---|---|
| yfinance rec_summary / recommendations | 部分可用 | 回傳月度彙總，但 Yahoo 連線遭 proxy 403，數值可能來自 repo 快取，抓取時間不明 |
| yfinance major_holders | 部分可用 | 同上，快取值 |
| yfinance inst_holders | DATA_UNAVAILABLE | 回傳空陣列 |
| yfinance insider | DATA_UNAVAILABLE | 回傳空陣列；台股董監持股申報未必在此來源 |
| Reddit (r/stocks, r/wallstreetbets) | DATA_UNAVAILABLE | WebFetch 無法連線 reddit.com |
| StockTwits | DATA_UNAVAILABLE | api.stocktwits.com 無法解析（此 session 網路設定未允許） |
| WebSearch（新聞 / 法人 / 論壇） | 可用 | 找不到 PTT 或 Reddit 個股討論串，僅有新聞與法人報導 |

## 分析師共識 (Analyst consensus)

現行分布（rec_summary，period 0m）：**19 家中 6 Strong Buy / 13 Buy / 0 Hold / 0 Sell**，評等全數偏多。

近 3 個月趨勢：

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 0m（現行） | 6 | 13 | 0 | 0 | 19 |
| -1m | 6 | 12 | 0 | 0 | 18 |
| -2m | 6 | 12 | 0 | 0 | 18 |
| -3m | 6 | 12 | 0 | 0 | 18 |

- 近期動向：過去三個月的變化只有 Buy 由 12 增至 13，代表 1 家新增 Buy 或升評，屬於增加覆蓋，沒有降評紀錄。
- 逐筆升降評與目標價：recommendations 回傳的是月度彙總，沒有逐筆機構名稱與目標價，DATA_UNAVAILABLE。
- 外部補充（WebSearch，時效不一）：
  - 2026-12 新聞提到摩根士丹利與高盛先前調升或維持買進，兩家看好高階先進封裝（LEAP）營收成長；該報導股價基準約 304.5 元，時點偏早。
  - 另一則法人報導維持買進評等，認為 2027 年新產能放量、先進封測占比提升，利潤率仍有空間。
  - StockAnalysis 的共識為 Strong Buy，平均目標價約 575.75 USD，但該快照來自 2026 年 6 月，已過期。

## 機構持股 (Institutional ownership and flow)

- 機構持股比例：34.53%（佔總股本）；佔流通股 45.74%。
- 機構家數：446 家。
- 內部人持股：24.50%（快取值，時點不明）。
- 機構持股趨勢：inst_holders 無資料，無法判斷季度增減。**DATA_UNAVAILABLE**（季度變動）。
- 外資近期動向（WebSearch 新聞，2026-12-10 前後）：外資單日賣超 709 張，已連續 4 個交易日賣超。這是短期籌碼面的偏空訊號，與分析師評等的偏多形成對照。

## 內部人交易 (Insider transactions)

- 6 個月淨買賣：**DATA_UNAVAILABLE**。insider 工具回傳空陣列。
- 無法判斷 CEO、CFO 或其他董監的買賣方向與金額。
- 建議另行查詢台灣公開資訊觀測站的董監事持股申報與內部人質押資料。

## 散戶與社群情緒 (Retail / social sentiment)

- Reddit：**DATA_UNAVAILABLE**，無法存取。
- StockTwits：**DATA_UNAVAILABLE**，無法解析。
- PTT Stock 版：本次搜尋未取得討論串，**DATA_UNAVAILABLE**。
- 社群聲量：無法量化，僅能以新聞曝光程度間接判斷。12 月 10 日盤中大漲逾半根停板，相關新聞多，但未能估計散戶提及次數。
- 主流新聞語氣（代替散戶語氣）：偏多。標題多為「營收連 5 個月飆新高」與「漲逾半根停板」等正面敘述。
- 主要議題（依新聞歸納）：
  1. 營收動能：2026 年 11 月營收 950.3 億元，月增 7.2%、年增 61.6%；前 11 個月累計 7,925.32 億元，年增 35.1%，已連續 5 個月單月新高。
  2. 先進封裝與 CPU 封裝放量：美系大客戶 CPU 封裝自第 3 季放量，2026 年資本支出上修至約 105 億 USD。
  3. 股價波動與估值：P/E 約 44.9 倍（Investing.com，時點不明），TradingView 估計波動率與 Beta 偏高，市場對高估值有所疑慮。
  4. 外資調節：短線賣超與高檔震盪並存。

## 綜合情緒評分 (Net sentiment score)

- **分析師共識：偏多（信心：高）**。19 家全數為 Buy 或 Strong Buy，過去三個月無降評。但目標價與逐筆評等資料缺漏，無法確認共識目標價的最新數字。
- **機構與籌碼：中性偏空（信心：中）**。外資連續賣超 4 日，機構持股變動資料缺漏。
- **內部人：無法判斷（DATA_UNAVAILABLE）**。
- **散戶社群：無法判斷（DATA_UNAVAILABLE）**。僅有新聞語氣偏多，不能當作散戶語氣。
- **綜合：偏多（信心：中低）**。分析師與基本面新聞偏多，但籌碼與社群兩個面向缺資料，證據面不完整。

**背離旗標 (Divergence flag)：無法判定。** 原因是散戶語氣無資料，無法與分析師偏多做比對。外資賣超與分析師偏多之間存在方向上的落差，這點值得後續追蹤，但不能視為社群背離。

## 摘要表 (Summary)

| 面向 | 指標 | 數值 / 結論 | 信心 | 狀態 |
|---|---|---|---|---|
| 分析師評等 | 買進比例 | 19 家中 19 家偏多（6 Strong Buy、13 Buy） | 高 | 可用（快取） |
| 評等趨勢 | 三個月變化 | 無降評，1 家新增 Buy | 中 | 可用（月度彙總） |
| 目標價 | 共識目標價 | 約 575.75 USD（2026-06 快照，已過期） | 低 | 過期 |
| 機構持股 | 持股比例 / 家數 | 34.53%（佔總股本）、446 家 | 中 | 可用（快取） |
| 機構流向 | 季度增減 | 無資料 | — | DATA_UNAVAILABLE |
| 外資籌碼 | 近期買賣超 | 單日賣超 709 張，連續 4 日賣超 | 中 | 新聞來源 |
| 內部人 | 6 個月淨買賣 | 無資料 | — | DATA_UNAVAILABLE |
| 散戶社群 | Reddit / StockTwits / PTT | 無資料 | — | DATA_UNAVAILABLE |
| 新聞語氣 | 主流報導 | 偏多（營收新高為主軸） | 中 | 可用 |
| 綜合情緒 | 分析師 + 籌碼 + 社群 | 偏多，信心中低 | 中低 | 部分缺資料 |

## 來源

- 營收與股價新聞：ltn.com.tw（焦點股，日月光投控營收連 5 個月飆新高）、technews.tw（2026-12-09 11 月財報）
- 法人評等：money.udn.com（日月光後市、大摩與高盛）
- 共識與目標價：stockanalysis.com（TPE:3711 forecast，快照 2026-06）

SENTIMENT REPORT COMPLETE
