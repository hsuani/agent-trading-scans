# Sentiment — PANW (Palo Alto Networks) as of 2026-12-05

**工具說明**
- `yf.py` 無 `ratings` 與 `holders` 子命令，改用 `rec_summary`（分析師評等）、`recommendations`（回傳內容與 rec_summary 相同，無個別升降評事件）、`insider`、`major_holders`、`inst_holders`。
- 資料來源為 repo cache，屬預期情況。Yahoo 相關主機遭 proxy 403，已依規則記錄，未重試。
- Reddit 與 StockTwits 無法直接取得（依指示未嘗試）。零售情緒改以 WebSearch 補充。

## Analyst consensus

分析師評等（rec_summary，共 55 位）：

| 期間 | Buy (含 Strong Buy) | Hold | Sell (含 Strong Sell) | 合計 |
|---|---|---|---|---|
| 目前 (0m) | 44 (80.0%) | 9 (16.4%) | 2 (3.6%) | 55 |
| -1m | 44 (80.0%) | 10 (18.2%) | 1 (1.8%) | 55 |
| -2m | 42 (76.4%) | 12 (21.8%) | 1 (1.8%) | 55 |
| -3m | 42 (76.4%) | 11 (20.0%) | 2 (3.6%) | 55 |

- 目前分布：Strong Buy 10、Buy 34、Hold 9、Sell 1、Strong Sell 1。
- 近三個月趨勢：Buy 由 42 升至 44，Hold 由 12 降至 9，Sell 維持在 2 左右。整體評等小幅轉向買進。
- 目標價（WebSearch，非 yf 工具）：Nov 2026 財報後一篇報導引用共識 12 個月目標價約 USD 408.45，較 11/19 早盤價高約 15.6%。另一份 Benzinga 快照（日期不明）顯示平均目標價 USD 409、高 USD 510、低 USD 290，兩者大致一致，但日期無法確認。
- 近期評等動作：WebSearch 找到 Phillip Securities 升評為 Buy（引述 AI 安全需求）。此事件未出現在 yf 資料中，僅能視為單一來源。

## Retail social

- **Reddit**：無法直接存取。WebSearch 未找到 2026 年 r/wallstreetbets 或 r/stocks 的 PANW 討論串，僅有 AI 摘要站點的間接內容，且多為 2026 年初資料。**樣本不足，無法判定語氣。**
- **StockTwits / X**：無可用的 2026-12 原始貼文。Nov 2026 新聞標題偏多，例如 StockStory 的 "Palo Alto Networks beats expectations in strong Q3 CY2026, stock jumps 12.7%"。
- **聲量**：無法量化。以新聞量代理，11 月財報前後聲量明顯升高，之後回落。
- **語氣**：偏中性至謹慎。財報後股價先漲後跌（11/18 與 11/19 大漲，11/20 下跌 5.1%），市場情緒在利多與估值疑慮間拉鋸。
- **主要主題**
  - 多方：AI 安全需求、財報超預期且上修全年指引、平台整合。
  - 空方：估值偏高（10/30 約 88x forward P/E，明顯高於五年均值約 57x）、Applied Compute 約 USD 4.5B 交易的利潤率疑慮、併購整合（CyberArk、Chronosphere、Koi）、內部人大額賣出。
- **Retail tilt**：謹慎偏空（低信心，因原始社群資料缺乏）。

## Insider activity

6 個月窗口（2026-06-05 至 2026-12-05）：**買入 USD 0M，賣出 USD 90.1M，淨額 -USD 90.1M**。另有 10/30 與 9/18 的無現金股票獎勵，共約 62 萬股，不計入金額。

| 內部人 | 職位 | 6mo 賣出 (USD M) | 主要交易 |
|---|---|---|---|
| GOETZ JAMES JOSEPH | Director | 51.4 | 12/01 賣 95,000 股（約 USD 38.2M，價 393–407）；09/17 USD 7.5M；06/12 USD 5.6M |
| JENKINS WILLIAM D JR | President | 19.9 | 11/02 與 11/04 合計約 USD 19.9M（價 342–367） |
| GOLECHHA DIPAK | CFO | 12.2 | 09/24 USD 10.8M；06/23 USD 1.4M |
| KEY JOHN PHILLIP | Director | 3.0 | 06/12 USD 2.1M；09/14 USD 0.9M |
| PAUL JOSHUA D. | Officer | 1.9 | 約 900 股的小額定期賣出，8 筆，疑為計畫性交易 |
| BAWA APARNA | Director | 1.5 | 小額多筆 |
| THORNING SCHMIDT HELLE | Director | 0.2 | 單筆 |

- **值得注意**：12/01 GOETZ 單筆約 USD 38.2M，為窗口內最大單筆賣出，且發生於股價接近高點時。
- **結構**：CEO 未見交易，無內部人買入。賣出集中於董事與高層（President、CFO）。
- **持股**：內部人持股約 0.64%。
- 已驗算：GOETZ 95,000 股 × 約 USD 402 ≈ USD 38.2M，與 Value 欄位相符。

## Ownership shifts

- 機構持股約 84.4%，機構數 4,092。
- 2026-09-30 13F 季變動（pctChange）：FMR +58.9%、JPMorgan +17.1%、Invesco +6.3%、Vanguard 與 State Street 小幅增持、Morgan Stanley -5.8%、Bank of America -25.9%。整體方向為分化，大型主動基金有增持跡象。
- **資料品質警示**：個別機構的 pctHeld 欄位與股數不一致。例如 BlackRock 顯示 80.3%，不合理。此欄位僅供參考，應以股數變化與方向為主。另外，持股市值隱含的每股價約 USD 467，與 9 月內部人交易價（約 USD 373–396）不符，市值欄位同樣不可靠。

## Net sentiment score

- **綜合評分：中性偏多（信心：中等偏低）**
  - 分析師：偏多（80% Buy，評等近三個月小幅上升）。
  - 內部人：偏空（6 個月 USD 90.1M 賣出、零買入，12/01 大額賣出）。但賣出多為高管與董事的既有計畫或行使選擇權，**無法確認是否為計畫性交易（10b5-1）**，因此權重應低於一般解讀。
  - 機構：分化，主動基金增持、部分大型銀行減持。
  - 零售：謹慎偏空，但原始社群資料缺失，信心低。
- **背離旗標：是（低信心）**。零售與內部人偏空，分析師偏多。此背離值得下游辯論關注，但零售端證據薄弱，不宜過度解讀。
- **價格脈絡**（僅由內部人交易推得）：6 月約 USD 278–292，9 月約 USD 373–396，11 月約 USD 342–367，12/01 約 USD 393–407。以 Nov 2026 目標價 USD 408 推算，股價接近共識目標，上行空間有限。目前實際報價未取得。

SENTIMENT REPORT COMPLETE
