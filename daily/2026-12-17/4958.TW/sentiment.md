# Sentiment — 4958.TW（臻鼎-KY） as of 2026-12-17

資料限制：Yahoo Finance 端點本次連線遭 proxy 403 拒絕，`insider` 與 `inst_holders` 回傳空陣列，無法區分「無資料」與「抓取失敗」。Reddit / StockTwits 依任務指示未使用，改以 WebSearch 補充。散戶端資料以新聞與論壇摘要為主，缺乏可量化的提及次數。

## Analyst consensus

**BUY 比例：100%（10 家中 10 家為買進，其中 2 家 Strong Buy、8 家 Buy；Hold 0、Sell 0）。** 來源為 yfinance `rec_summary`，屬於單一快照，無日期欄位。

平均目標價：DATA_UNAVAILABLE（無可直接取得的 yfinance 平均值，且 WebSearch 各來源數字分歧很大，不宜自行平均）。

各來源可見的目標價（TWD/股，日期多為推估）：

| 來源（推估時間） | 評等 | 目標價 (TWD) |
|---|---|---|
| 國內投顧（約 3 月） | 買進（由逢低買進調升） | 247 |
| 美系外資（約 4 月） | 持股續抱 | 145 |
| 日系外資（5 月中） | 未明列 | 510 |
| 法人報告（12 月，WebSearch 摘要） | 買進 | 615 |
| FactSet 共識（日期不明） | — | 中位數 560，EPS 預估中位數 14.46 |
| 個別分析師（日期不明） | — | 最高 750 |
| Investing.com 彙整（日期不明，9 家） | Buy | 區間 245 至 824 |

近期評等動向：yfinance `recommendations` 三個期間（0m、-1m、-2m）的分布完全相同，未顯示任何升評或降評，因此近期評等變動無法從此工具判定。WebSearch 可見 3 月由「逢低買進」升至「買進」，以及 12 月法人仍維持買進，但未找到 12 月的升降評紀錄。

分歧點：Investing.com 摘要提到 1 家 Sell，但 yfinance 顯示 0 家 Sell。兩者日期與樣本不同，無法確認哪個較新，本報告以 yfinance 為準並標註此差異。

## Retail social

- **Reddit**：DATA_UNAVAILABLE（依任務指示未抓取 Reddit；r/stocks、r/wallstreetbets 無法取得）。
- **StockTwits**：DATA_UNAVAILABLE（依任務指示未抓取）。
- **PTT / Dcard**：WebSearch 找到 2026 年 10 月底的 PTT 股板討論摘要，主要是網友對記憶體族群持懷疑態度，認為屬於景氣循環股。該內容並非 12 月資料。Dcard 貼文日期無法確認。
- **新聞端的 12 月散戶反應**：自由時報報導，12 月 14 日臻鼎盤中失守 300 元整數關卡，最低下探 285 元，標題引用網友留言「殺出韭菜汁了」。這反映散戶在近期下跌中的負面情緒，但這是單篇新聞引述，不代表整體聲量。
- **今周刊與其他文章**：指出權值股自高點大幅回檔，部分散戶認為股價「半價很便宜」而進場，屬於逢低承接的敘事。
- **聲量**：缺乏可比較的提及次數基準，聲量判斷為 DATA_UNAVAILABLE。

Retail 整體語氣：**偏空至分歧**。近期股價由高點大幅回檔，散戶留言以認賠與抱怨為主，同時存在逢低買進的論點。

主要主題（依 WebSearch 摘要整理）：
1. AI 高階用板（ABF、HDI、mSAP）與輝達供應鏈題材，是多方的核心敘事。
2. 股價跌破 300 元整數關卡，停損與套牢情緒升溫。
3. 記憶體與 PCB 族群是否為景氣循環股，存在爭議。
4. 「半價便宜」與逢低布局的論調。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yfinance `insider` 回傳空陣列，無法判定為零交易或抓取失敗。本報告不以此推論內部人士態度。

Notable：DATA_UNAVAILABLE。

## Ownership shifts

- `major_holders`（單一快照）：內部人持股 26.86%、機構持股 30.76%、機構占浮動股 42.05%、機構家數 229 家。
- `inst_holders` 回傳空陣列，無法取得個別機構名單。
- 機構持股趨勢（多期比較）：DATA_UNAVAILABLE，目前僅有單一時點數字，無法判定增減方向。

## Net sentiment score

- **分析師端**：偏多（10 家全數買進，多數 WebSearch 目標價高於 2026 年 12 月的股價水準，依來源不一）。信心度：中。原因是 yfinance 樣本有 10 家，但時間與目標價來源不一致。
- **散戶端**：偏空至分歧（近期破位、認賠情緒，同時有逢低承接論調）。信心度：低。原因是缺乏量化聲量與 Reddit / StockTwits 資料。
- **內部人**：DATA_UNAVAILABLE。
- **機構**：持股比例中等，趨勢 DATA_UNAVAILABLE。

**綜合情緒：偏多（分析師） / 偏空（近期散戶）的分歧格局，整體信心度中低。**

**Divergence flag：是。** 分析師全數買進與散戶近期偏空、股價跌破 300 元整數關卡的走勢相反，此分歧值得後續觀察。需注意的是，散戶端證據薄弱，且 yfinance 評等快照未標示日期，分歧的強度可能被高估。

本報告不構成交易建議。

## 摘要表

| 維度 | 判讀 | 來源 |
|---|---|---|
| 分析師 BUY 比例 | 100%（10 家：2 Strong Buy、8 Buy，0 Hold、0 Sell） | yfinance `rec_summary`（快照，無日期） |
| 分析師 Sell 家數 | 0（與 WebSearch 摘要的 1 家 Sell 有差異） | yfinance `rec_summary` vs Investing.com 彙整 |
| 平均目標價 | DATA_UNAVAILABLE；可見區間 145 至 824 TWD，FactSet 中位數 560 TWD | WebSearch（udn、cnyes、Investing.com、FactSet 摘要） |
| 近期升降評 | DATA_UNAVAILABLE（3 期分布相同，未顯示變動）；3 月升評至買進 | yfinance `recommendations`；WebSearch（udn、ctee） |
| Reddit 情緒 | DATA_UNAVAILABLE（依指示未抓取） | — |
| StockTwits 情緒 | DATA_UNAVAILABLE（依指示未抓取） | — |
| PTT / Dcard 情緒 | 2026 年 10 月底 PTT 對記憶體族群偏懷疑；12 月無可確認討論串 | WebSearch（wantrich、Dcard 摘要） |
| 12 月散戶新聞情緒 | 偏空：跌破 300 元，最低 285 元，留言「殺出韭菜汁」 | WebSearch（自由時報 ltn） |
| 散戶聲量（提及次數） | DATA_UNAVAILABLE | — |
| 內部人交易（6 個月淨額） | DATA_UNAVAILABLE（空陣列，無法區分無交易或抓取失敗） | yfinance `insider` |
| 機構持股比例 | 30.76%（占浮動股 42.05%，229 家） | yfinance `major_holders` |
| 機構持股趨勢 | DATA_UNAVAILABLE（單一快照） | yfinance `major_holders`、`inst_holders` |
| 內部人持股比例 | 26.86% | yfinance `major_holders` |
| 綜合情緒 | 分析師偏多、散戶偏空，信心度中低 | 本報告綜合判讀 |
| 分歧旗標 | 是 | 本報告綜合判讀 |

SENTIMENT REPORT COMPLETE
