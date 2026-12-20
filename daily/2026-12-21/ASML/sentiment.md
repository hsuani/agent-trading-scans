# Sentiment — ASML as of 2026-12-21

資料時點與來源說明：分析日為 2026-12-21，系統當日為 2026-12-20。Yahoo Finance 即時連線在本次 session 被代理阻擋（HTTP 403），yf 工具改以快取資料回傳，故 rec_summary、holders 數據沒有明確的擷取日期。機構持股基準日為 2026-09-30。2026-12-21 之後的資料一律視為未知。

## Analyst consensus

41 位分析師（rec_summary, period 0m）：38 buy（7 strongBuy + 31 buy）/ 2 hold / 1 sell / 0 strongSell。買進比例約 92.7%。

近四個月分布：-3m 為 38 buy / 3 hold / 1 sell（共 42 家）；-2m、-1m、當期皆為 38 / 2 / 1（共 41 家）。近期唯一變化是一家持有評等消失（hold 3 → 2，總數 42 → 41），買進與賣出家數未變，沒有可見的整體評等上調或下調。

recommendations 工具回傳的仍是彙總計數，沒有逐家券商的評等變動明細，因此無法確認個別機構的升降評紀錄。

新聞側補充（WebSearch，日期不一，部分年份未在摘要中明示）：
- BofA 將 ASML 列為 Top Pick，認為 2027 將成為轉折點。
- Citi 維持 Buy，目標價上調至 EUR 1,200（約 12/10）。
- 另一家券商在 12/11 收盤價 €1,214.80 附近下調目標價，理由是對 AI 資本支出與中國銷售限制的假設轉為保守，但維持正面評等。
- Benzinga 顯示的共識為 Outperform，但資料停在 9/29，屬過時資料。

## Retail social

- Reddit：WebFetch 被拒（無法存取 reddit.com），r/stocks 與 r/wallstreetbets 皆無取樣結果。
- StockTwits：api.stocktwits.com 無法解析（不在本 session 允許網域），無資料。
- X / 新聞標題：WebSearch 只取得標題層級資料，內文無法讀取。可見的標題包括 Motley Fool 2026-12-16 的「Why ASML Holding Stock Popped Today」，以及 Mitrade 2026-12-05 的「ASML Can't Build Enough Machines. Is the Stock Still Worth Holding?」。後者的標題語氣偏向估值質疑，但它是媒體文章，不是散戶的直接發言。
- 聲量（buzz volume）：無法量化，無法與平常水準比較。
- 散戶傾向：無法判定。
- 可辨識的主題（來自媒體與券商，非散戶原文）：AI 資本支出與 EUV 訂單能見度是多方論點；中國銷售限制與估值偏高是主要的空方或審慎論點。

## Insider activity

Net 6mo：無資料。yf insider 回傳空列表，這不等於沒有交易，只能說明資料缺口。內部人持股比例（insidersPercentHeld）為 0.009%，即使有交易，對整體籌碼影響也很有限。Notable：無可確認的 CEO、CFO 或其他內部人交易紀錄。

## Institutional flow

機構持股比例（institutionsPercentHeld）為 20.0%，機構家數 3,003。以下為 2026-09-30 申報基準的前十大持股（單位：shares 為 M 股，value 為 USD B）：

| 機構 | pctHeld | Shares (M) | Value (USD B) | 持股變化 |
|---|---|---|---|---|
| FMR, LLC | 1.54% | 5.98 | 8.58 | +9.2% |
| Fisher Asset Management | 1.25% | 4.84 | 6.94 | +2.1% |
| Capital World Investors | 0.88% | 3.43 | 4.91 | -8.1% |
| Invesco Ltd. | 0.72% | 2.79 | 4.00 | -11.1% |
| State Farm Mutual | 0.71% | 2.74 | 3.94 | -0.5% |
| Capital International | 0.61% | 2.38 | 3.41 | -2.5% |
| Van Eck Associates | 0.59% | 2.29 | 3.28 | -6.9% |
| JPMorgan Chase | 0.54% | 2.10 | 3.02 | -12.2% |
| T. Rowe Price | 0.52% | 2.03 | 2.92 | +5.1% |
| Morgan Stanley | 0.46% | 1.80 | 2.58 | +0.6% |

- 前十大合計持股 7.82%，市值約 USD 43.6B（以申報日價格加總）。
- 增持 4 家（FMR、Fisher、T. Rowe、Morgan Stanley），減持 6 家（JPMorgan、Invesco、Capital World、Van Eck、Capital International、State Farm）。
- 推估前十大淨股數變化約 -0.47M 股，約佔流通股 0.12%，以申報日價格換算約 USD -0.67B。
- 推算依據：FMR 持股 5,984,181 股 ÷ 0.0154 ≈ 388.6M 股流通股；FMR 持股市值 USD 8,583,889,073 ÷ 5,984,181 股 ≈ USD 1,434.5/股。兩者與 ASML 的股本規模相符，數值量級無誤。
- 解讀：前十大機構淨略減，減持集中在幾家大型主動基金的倉位調整，沒有一面倒的出貨跡象，但也談不上明確的加碼。

## Net sentiment score

Composite：**Bullish，信心中低**。

- 分析師面：強烈偏多（買進比例 92.7%，近期無評等下調）。
- 機構面：中性偏穩（前十大淨略減，增減持互見）。
- 內部人面：無資料。
- 散戶面：無資料。

信心偏低的原因是四個面向中有兩個（內部人、散戶）無法取得資料，綜合判斷主要建立在分析師共識與機構持股的微幅變化上。

Divergence flag：**無法判定**。缺乏可靠的散戶傾向資料，無法確認散戶與分析師是否背離。媒體標題的估值質疑語氣與分析師共識方向不同，但這不能代替散戶情緒的觀察。

## 資料缺口與待補項

1. Reddit 與 StockTwits 在本 session 無法存取，散戶情緒欄位為空。
2. Yahoo 即時資料被代理阻擋，insider 與 recommendations 明細需於網路放行後重跑。
3. 部分新聞的年份未經確認，引用時需再核對。

## Metrics summary

| Metric | Value | 備註 |
|---|---|---|
| Analyst count (0m) | 41 | rec_summary 快取值 |
| Buy 比例 | 92.7% | 38 / 41 |
| Hold / Sell | 2 / 1 | 0m 快照 |
| 3m 評等變化 | hold -1 | 無 buy/sell 變化 |
| insidersPercentHeld | 0.009% | 內部人持股比例 |
| Insider net 6mo | 無資料 | yf 回傳空列表 |
| institutionsPercentHeld | 20.0% | 機構持股比例 |
| institutionsCount | 3,003 | 家數 |
| Top 10 pctHeld | 7.82% | 2026-09-30 基準 |
| Top 10 value | USD 43.6B | 2026-09-30 基準 |
| Top 10 淨股數變化 | 約 -0.47M 股 | 推估值 |
| Top 10 淨市值變化 | 約 USD -0.67B | 以申報日價格推估 |
| Reddit / StockTwits | 無資料 | 來源無法存取 |
| Retail buzz volume | 無資料 | 無法量化 |
| Composite sentiment | Bullish，信心中低 | 兩個面向缺資料 |
| Divergence flag | 無法判定 | 散戶資料缺失 |

SENTIMENT REPORT COMPLETE
