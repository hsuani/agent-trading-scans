# Fundamentals — SH (ProShares Short S&P500 ETF) as of 2026-12-05

> 資料時點說明：本次工具快取時間為 2026-12-04 14:44 UTC（約美東 09:44，盤中），`regularMarketTime` 與之吻合。DATE 為 2026-12-05，晚於目前系統日期 2026-12-04，故本報告所有數字皆為 2026-12-04 盤中快取值，未含 2026-12-05 之後的資料。即時 Yahoo 連線失敗（proxy 403 / cookie-crumb 失敗），多數 holder、insider、財報類欄位為空。

## Executive summary
SH 是 ProShares 的 -1x 每日反向 S&P 500 ETF，屬於工具型標的而非公司，不適用營收、獲利、現金流、內部人交易等公司基本面框架。以快取資料看，價格約 33.78 USD、資產淨值（totalAssets / netAssets）約 9.25 億 USD（$0.92B），費用率 0.88%，YTD 報酬 -3.93%，3 年平均報酬 -10.90%，體質上屬於「短期對沖工具、長期持有會因每日重置而衰減」的結構。本報告無法提供持倉集中度、基金資金流向與 AUM 歷史序列，相關欄位已標示 DATA_UNAVAILABLE。

## Instrument profile（工具型標的概況）
- 類型：Exchange Traded Fund，分類 Trading--Inverse Equity，發行商 ProShares，交易所 NYSEArca（PCX）。
- 目標：每日報酬約為 S&P 500 每日報酬的 -1 倍（依 longBusinessSummary：「inverse exposure to at least 80% of its total assets」）。
- 成立：fundInceptionDate 對應約 2006 年 6 月。
- 資產構成：longBusinessSummary 僅描述「financial instruments ... with similar economic characteristics」，未明列 swaps / futures / 現金擔保品比例。使用者提示之「swaps / futures 複製」屬合理的一般結構推論，但工具未能驗證，標示為未確認。
- 股息：trailingAnnualDividendRate = 0.0，trailingAnnualDividendYield = 0.0；但 yield = 0.0376 與 dividendYield = 3.76 並存，二者互相矛盾，判定為資料異常，不納入判斷。

## Holdings concentration（持倉集中度）
- 工具回傳：major_holders 與 inst_holders 皆為空陣列 []。
- 持倉明細（個別 swap counterparty、期貨合約、現金與國庫券比例）：DATA_UNAVAILABLE。
- 因為本工具是單一指數的反向曝險，個股層級集中度不適用；真正的集中度風險在於交易對手（swap counterparty）與衍生性工具保證金，這些資訊需從 ProShares 月度持倉揭露或 N-PORT 文件取得，本次未取得。

## AUM trend & fund flows（資產規模與資金流向）
- 目前 AUM：totalAssets = 924,654,784 USD，約 $0.92B（以 $M 表示為 $924.7M）。netAssets = 924,654,780 USD，兩者一致。
- 推算流通股數（僅為估算）：netAssets ÷ navPrice = 924.65M ÷ 33.547 ≈ 27.6M 股。sharesOutstanding 工具未提供，此值為推算，非官方數字。
- AUM 歷史序列（月度或季度）：DATA_UNAVAILABLE，無法判斷近期是否淨流入或淨流出。
- 資金流向（creation / redemption）：DATA_UNAVAILABLE。
- 成交量參考：盤中 volume = 626,743（開盤後約 15 分鐘，樣本不足，不具代表性）；averageVolume（3 個月）= 10,468,379；averageVolume10days = 12,040,720。近 10 日均量高於 3 個月均量約 15%，顯示近期交易活躍度偏高，但需要更完整的歷史才能判斷趨勢。

## Expense, tracking & premium/discount（費用、追蹤與折溢價）
- 費用率（netExpenseRatio）：0.88%。以年化計，持有 1 年約損耗 0.88% 的成本，此為每日重置結構之外的固定拖累。
- 折溢價：price 33.7776（regularMarketPrice）對 navPrice 33.547，溢價約 +0.69%（33.7776 ÷ 33.547 − 1）。注意 navPrice 可能為前一日或延遲值，故此溢價僅為參考，不代表盤中即時折溢價。
- 價格來源差異：fast_info（cnyes feed，快取）last_price = 33.55；info（Nasdaq 即時）regularMarketPrice = 33.7776。兩者相差約 0.7%，屬於資料來源時點不同造成，本報告以 info 為準並註明。
- 追蹤誤差：無法直接計算。以 beta3Year = -0.92 作為相對 S&P 500 的粗估：長期約為 -0.92 倍的 beta，與理論 -1x 有差距，部分來自每日重置與衍生性工具成本，但工具未提供 R-squared 或 tracking error，此數字不能直接解讀為追蹤誤差。

## Performance & decay risk（績效與每日重置衰減風險）
報酬數字（工具回傳）：
- YTD 報酬：-3.93%
- 近 3 個月報酬：+5.21%（trailingThreeMonthReturns）
- 3 年平均年化報酬：-10.90%（threeYearAverageReturn = -0.10897）
- 5 年平均年化報酬：-6.79%（fiveYearAverageReturn = -0.067855）
- 52 週變動：-7.52%

解讀：3 年與 5 年平均報酬皆為負值，表示長期持有 SH 的投資人在 S&P 500 長期上漲的環境下承受虧損，與 -1x 目標一致，但數字也反映每日重置造成的衰減（compounding decay）。-1x 每日反向 ETF 的期間報酬不等於 -1 倍的期間指數報酬，尤其在高波動、來回震盪的市場中會明顯偏離。

衰減示意（純數學示範，非市場資料）：
假設指數第一天上漲 10%、第二天下跌 10%，指數累積報酬為 1.10 × 0.90 − 1 = -1%。
- 靜態做空（期初做空一單位後不再調整）：+1%（與指數累積報酬相反）。
- SH 每日重置 -1x：第一天 -10%（1.00 → 0.90），第二天 +10%（0.90 → 0.99），累積 -1%。
- 兩者差距約 2 個百分點，此即波動拖累（volatility drag）。

結論：SH 適合短期對沖或戰術性看空，不適合作為長期部位；持有期間越長、市場波動越高，衰減越明顯。

## Technical reference（價格位置，僅作背景）
- 價格（info regularMarketPrice）：33.7776
- 52 週區間：31.64 – 39.20；現價高於 52 週低點約 6.8%，低於高點約 13.8%。
- 50 日均線：32.8612，現價高於約 2.8%。
- 200 日均線：33.8337，現價幾乎貼近（低約 0.2%）。
- allTimeHigh = 843.52、allTimeLow = 31.64：allTimeHigh 與目前價格量級不符，疑為歷史價格未做拆分或合併調整所致，判定為資料異常，不採用。

## Valuation（估值）
- 公司估值指標（P/E、EV/EBITDA、P/FCF、P/S）：不適用於 ETF，DATA_UNAVAILABLE / N/A。
- 工具未提供 ETF 的 premium/discount 歷史統計，無法與歷史均值比較。
- 本欄位以折溢價與費用率代表估值面：目前溢價約 +0.69%（以 navPrice 為參考），費用率 0.88%。

## Key catalysts（催化劑）
- 財報與 EPS：不適用。earnings_dates 工具回傳錯誤（proxy 403），且 SH 無財報。
- 相關事件：S&P 500 指數本身的總經數據、利率決議、重大財報季（指數權重大型股）會透過每日報酬影響 SH。這些是指數層面的催化劑，非 SH 本身的基本面。
- 基金公告：分配（distribution）、費用變動、結構調整、清算風險：工具未提供公告資料，DATA_UNAVAILABLE。
- 內部人交易：insider 回傳為空陣列，ETF 無內部人交易概念，不適用。

## Metrics table（單位：USD；AUM 以 USD $M / $B 表示，不使用 億）
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格 regularMarketPrice (USD) | 33.78 | n/a | n/a | 盤中快取值 |
| 52 週變動 (%) | -7.52% | — | n/a | 偏弱 |
| YTD 報酬 (%) | -3.93% | — | n/a | 偏弱 |
| 3 年平均年化報酬 (%) | -10.90% | — | n/a | 衰減結構明顯 |
| 5 年平均年化報酬 (%) | -6.79% | — | n/a | 衰減結構明顯 |
| AUM totalAssets (USD $B) | $0.92B（$924.7M） | n/a | 同類 -1x 反向 ETF：估計數百 $M 至數 $B，無法精確 | 規模中等，流動性尚可 |
| 費用率 netExpenseRatio (%) | 0.88% | n/a | 估計 0.8%–1.0%（一般反向 ETF 區間，非工具數據） | 偏高但符合同類 |
| 殖利率 yield | 矛盾（0.0376 vs 3.76） | n/a | n/a | 資料異常，不採用 |
| beta3Year | -0.92 | n/a | 反向 ETF 理論值約 -1.0 | 符合反向特性，與 -1x 有差距 |
| 折溢價（price vs NAV） | 約 +0.69% | n/a | 估計 ±0.5% 內為常態 | 溢價略高，需看盤中即時 NAV |
| 近 10 日平均量 | 12,040,720 | n/a | n/a | 活躍 |
| 3 個月平均量 | 10,468,379 | n/a | n/a | 流動性充足 |
| 買賣價差 bid/ask | 33.77 / 33.78（約 0.03%） | n/a | n/a | 價差極小 |
| 持倉集中度 / swap counterparty | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 資金流向 creation / redemption | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 股息 trailing | 0.0 | n/a | n/a | 無配息 |
| 內部人交易 | 不適用 | n/a | n/a | ETF 無此概念 |

## Red flags
- 每日重置衰減：長期持有會因波動拖累與 0.88% 費用率而持續損耗，3 年與 5 年平均報酬皆為負值。
- 交易對手與衍生性工具風險：未能取得 swap counterparty、期貨保證金與擔保品資訊，無法評估對手風險。
- AUM 與資金流向無資料：無法判斷是否有大量贖回或資金外流的壓力。
- 資料異常：yield 與 dividendYield 矛盾、allTimeHigh 不合理、fast_info 與 info 價格不一致，使用本報告數字時需留意。
- 時點問題：DATE（2026-12-05）晚於目前系統日（2026-12-04），本報告為盤中快取，不是 2026-12-05 收盤後數據。
- 工具覆蓋不足：Yahoo 即時連線失敗，多數 holder、財報、現金流欄位為空。建議於交易前以 ProShares 官網與即時報價重新確認 NAV、AUM 與持倉。

FUNDAMENTALS REPORT COMPLETE
