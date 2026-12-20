# Sentiment — TSM as of 2026-12-21

> 資料時點注意：系統當日為 2026-12-20，分析日為 2026-12-21。超過 2026-12-21 的資料一律視為未知，本報告未採用。yf 工具的 Yahoo cookie/crumb 取得失敗，部分資料走快取；Reddit 與 StockTwits 直接抓取本次未執行，零售情緒僅來自 WebSearch 摘要。

## Analyst consensus

21 位分析師：6 strongBuy / 14 buy / 1 hold / 0 sell / 0 strongSell，買進比例約 95%（20/21）。

- 近期評級變動：yf `recommendations` 本次未執行，無法列出具體升降評等明細。WebSearch 來源指 Goldman Sachs 於 12 月中旬重申買進並上調目標價，但未經 yf 交叉驗證，列為待確認。
- 目標價：StockAnalysis 平均目標價約 USD 590.09（21 位分析師）；Benzinga 較低，約 USD 520.56。兩來源不一致，以區間看待。
- 資料品質疑慮：rec_summary 的 `0m`、`-1m`、`-2m`、`-3m` 四個時點數字完全相同，疑為快取值而非逐月變動，因此無法判斷評等是否在近幾個月內轉變。

## Retail social

- Reddit：本次未抓取（非本任務必要來源，且未取得 r/wallstreetbets、r/stocks 的即時樣本）。
- StockTwits：WebSearch 摘要指 12 月 10 日時 retail sentiment 為 bearish，12 月 16 日轉為 neutral，轉折點與 Goldman Sachs 買進建議相關。直接 API 未驗證。
- X / 新聞：主流敘事為 TSMC 11 月營收年增約 64%，但股價仍持續下跌，市場關注焦點在 AI 資金面疑慮與 NVIDIA 相關波動，而非台積電自身基本面。
- 股價背景：ADR 自 10 月 5 日約 USD 485.80 跌至 12 月 7 日約 USD 340.80，跌幅約 30%（來源多為摘要，未逐日核對）。
- 聲量：WebSearch 僅回傳少量結果，無法量化提及次數，聲量判定為「低於一般水準」（定性，非實測）。

- 主要議題（定性）：
  1. AI 資金面與 NVIDIA 波動是否拖累半導體股。
  2. 估值是否便宜：一篇 TIKR 文章指出 12 月 9 日收盤約 15x forward P/E，低於五年均值 18x。
  3. 月營收強勁但股價不漲的背離。
- 代表性觀點（短引述）：「TSMC Is Down 26% From Its October High」（標題，來自 TIKR 文章）。

## Insider activity

Net 6mo（2026-06-21 至 2026-12-21）：約 USD 0.81M 買進，USD 0 賣出，淨買進約 USD 0.81M。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-11-17 | URSULA M BURNS | 董事 | 買進 @ 363.66 | 1,375 | 0.50M |
| 2026-11-05 | MICHAEL R SPLINTER | 董事 | 買進 @ 357.00 | 840 | 0.30M |
| 2026-07-28 | BOR-ZEN TIEN | 高階主管 | 買進 @ 390.00 | 15 | 0.006M |
| 2026-07-20 | BOR-ZEN TIEN | 高階主管 | 買進 @ 405.00 | 10 | 0.004M |

- 6 個月以外的交易（不計入 net）：BURNS 2026-03-31 買進 1,000 股 @ 322.05，約 USD 0.32M；TIEN 2026-05-20、2026-04-28 小額買進。
- 解讀：買進集中在股價下跌期間，且以董事為主，金額較大；高階主管 TIEN 為零星小額買進。yf 未列出任何賣出紀錄，但工具回傳可能不完整，需保留此不確定性。
- insidersPercentHeld 為 0.022%，內部人持股占比極低，買進的絕對金額與持股基礎相比有限，訊號強度中等。

## Ownership shifts

- institutionsPercentHeld 約 15.4%，institutionsCount 4,785 家。此百分比對 ADR 結構可能偏低，僅作為相對參考。
- 前 10 大機構（季報日 2026-09-30）：
  - 增持：FMR +10.9%（持股約 6,537 萬股，約 USD 232 億）、T. Rowe Price +9.3%、Bank of America +9.5%、Morgan Stanley +2.2%、Fisher Asset Management +0.3%、Van Eck 持平。
  - 減持：JPMorgan -25.6%、Sanders Capital -6.5%、BlackRock -2.9%、Capital World Investors -1.7%。
- 整體：前 10 大中增持 6 家、減持 4 家，以股數變化看為「小幅淨增持」，但減持方多為大型主動或被動持有者，集中度無明顯單向趨勢。
- 機構資料為 2026-09-30 季報，距分析日已有一段時間，不代表 12 月現況。

## Net sentiment score

- 綜合判斷：**偏多（bullish），信心中等**
  - 分析師端：強烈偏多（95% 買進評等，目標價高於 WebSearch 股價摘要）。
  - 內部人：偏多（董事於低檔買進）。
  - 機構：中性偏多（前 10 大增持家數多於減持，但規模不大）。
  - 零售：中性（StockTwits 由 bearish 轉為 neutral）。
- 信心降低因素：資料多為快取或二手摘要；目標價來源分歧；內部人買進金額相對市值與機構持股規模偏小；零售資料僅由單一 WebSearch 摘要構成。

**Divergence flag：是。** 分析師普遍看多，而零售情緒在 12 月初為 bearish、12 月中轉為 neutral，兩者方向不同。此背離在歷史上常具參考價值，但本次零售資料樣本不足，判讀需保留彈性。

## 來源（WebSearch 摘要）

- [TSMC November Sales Jumps 64%, But Stock Keeps Sliding](https://stocktwits.com/news-articles/markets/equity/tsmc-november-sales-jumps-64-but-stock-keeps-sliding/cN5ZH3OR9Du)
- [TSMC A Stronger Buy After AI Selloff, Goldman Sachs Says](https://stocktwits.com/news-articles/markets/equity/tsmc-a-stronger-buy-after-ai-selloff-goldman-sachs-says-as-chip-stocks-rally-on-us-china-cooperation-hopes/cNdGTNaRaRq)
- [StockAnalysis TSM forecast](https://stockanalysis.com/stocks/TSM/forecast/)
- [Benzinga TSM quote](https://www.benzinga.com/quote/TSM?nid=49984019)
- [TIKR: TSMC Is Down 26% From Its October High](https://www.tikr.com/blog/tsmc-is-down-26-from-its-october-high-but-c-c-wei-doesnt-have-any-more-wafers-to-share)
- [TIKR: TSMC dropped 12% in a month](https://www.tikr.com/blog/tsmc-dropped-12-in-a-month-chip-stocks-were-pricing-almost-no-forward-earnings-growth-per-morgan-stanleys-mike-wilson)

## Metrics summary

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師買進評等數（strongBuy + buy） | 20 / 21 | 位數 |
| 分析師持有 / 賣出 | 1 / 0 | 位數 |
| 買進比例 | 約 95% | 百分比 |
| 平均目標價（StockAnalysis） | 590.09 | USD（每 ADR） |
| 平均目標價（Benzinga） | 520.56 | USD（每 ADR），與上列不一致 |
| 內部人淨買進（6 個月） | +0.81 | USD M |
| 內部人賣出（6 個月） | 0 | USD M，工具回傳可能不完整 |
| insidersPercentHeld | 0.022 | % |
| institutionsPercentHeld | 15.4 | %，ADR 結構下偏低 |
| institutionsCount | 4,785 | 家 |
| 前 10 大機構淨增持家數 | 6 增 / 4 減 | 家，季報 2026-09-30 |
| FMR 持股 | 6,537 萬股 / USD 23.2 B | 季報 2026-09-30 |
| StockTwits 零售情緒 | bearish（12/10）→ neutral（12/16） | 定性，WebSearch 摘要 |
| 零售聲量 | 低於一般水準 | 定性，未實測 |
| Divergence flag | 是 | 分析師偏多 vs 零售中性偏空 |
| 綜合情緒 | 偏多，信心中等 | 判斷值 |

SENTIMENT REPORT COMPLETE
