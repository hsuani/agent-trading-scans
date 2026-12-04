# Fundamentals — UUP (Invesco DB US Dollar Index Bullish Fund) as of 2026-12-05

資料時點注意: `info` 來自快取 (cached_at 2026-12-04T14:44 UTC)，`regularMarketTime` 換算為 2026-12-04 約 14:24 UTC (美東 10:24 AM)，屬盤中快照，並非 2026-12-05 收盤資料。`fast_info` 因 Yahoo 連線 403 失敗，僅能取得 cnyes 來源的 last_price 30.04，與 info 的 29.97 不一致。以下皆以 info 為主，並標示來源差異。

## Executive summary
UUP 是追蹤 ICE US Dollar Index (DX) 多頭期貨部位的 ETF，不是營運公司，因此不適用營收、利潤、現金流、內部人交易等公司財務指標。依工具可取得的資料，基金規模約 $486.1M，費用率 (netExpenseRatio) 0.75%，價格 29.97 位於 52 週區間高點 (30.04) 附近，且高於 50 日與 200 日均線。流向資料與持倉明細工具未提供，因此無法判斷資金流向與持倉集中度的即時變化，估值面 (P/E 等) 亦不適用於本標的。

## Revenue & profitability
DATA_UNAVAILABLE / 不適用。UUP 為 ETF，無營收、毛利、營業利益或淨利。`financials` 工具回傳空陣列 `[]`。

基金性質說明: 基金以 DX 期貨多頭部位追蹤美元指數，報酬來源是美元相對六種籃子貨幣的升貶與期貨展期 (roll) 成本，與公司獲利無直接對應。

業績表現 (來自 info):
- YTD return: 10.16%
- 3 年平均年化報酬 (threeYearAverageReturn): 5.66%
- 5 年平均年化報酬 (fiveYearAverageReturn): 6.15%
- 近 3 個月報酬 (trailingThreeMonthReturns): 6.08%
- 52 週報酬 (fiftyTwoWeekChangePercent): 6.98%

## Holdings concentration (USD index futures basket)
工具未提供持倉明細 (`major_holders` / `inst_holders` 皆為空陣列)，以下為依 ICE DX 指數編制方法的結構性描述，屬外部知識而非工具資料，權重需由上層以 Invesco 官方持倉頁核對:
- 籃子貨幣: 歐元 (EUR)、日圓 (JPY)、英鎊 (GBP)、加幣 (CAD)、瑞典克朗 (SEK)、瑞士法郎 (CHF)。
- 權重結構上高度集中於歐元，約佔 57% 左右，其次為日圓 (約 14%)、英鎊 (約 12%)、加幣 (約 9%)。
- 含義: UUP 實質上是「做多美元 對 歐元」的單一主要敞口，歐元走勢約主導基金報酬的大部分變異。
- 基金以期貨持有部位，流動性與持倉規模的 n/a 欄位 (shares outstanding、期貨部位名目值) 工具未提供。

## Cashflow & balance sheet
不適用。ETF 無自由現金流、負債、流動比率等公司財務指標。與基金結構相關的替代指標:
- 淨資產 (netAssets / totalAssets): $486,067,616 (約 $486.1M)。
- 淨值 (navPrice): 30.01，市價 (regularMarketPrice) 29.97，折價約 -0.13% ((29.97 − 30.01) / 30.01)。
- 期貨保證金與現金部位結構: DATA_UNAVAILABLE。

## Capital allocation & insider signal
- 內部人交易: 不適用 (ETF 無內部人)。
- 股息 / 分配: 工具內數值互相矛盾，無法定論。`yield` 0.0311 與 `dividendYield` 3.11 (單位不同)，但 `trailingAnnualDividendRate` 與 `trailingAnnualDividendYield` 皆為 0.0。須以 Invesco 官方分配公告為準，不可直接採用。
- 申購 / 贖回與資金流 (fund flows)、AUM 歷史趨勢: DATA_UNAVAILABLE。工具僅提供單一時點的 totalAssets，無法計算 AUM 趨勢或淨流入流出。
- 成交量: 盤中 volume 135,324 股，averageVolume10days 1,974,410 股，averageVolume3Month 1,739,401 股。盤中量僅為部分時段資料，尚不能判斷量能萎縮。

## Valuation
不適用。P/E、EV/EBITDA、P/FCF、P/S 對 ETF 無意義，故不計算，也不與 sector median 比較。替代評估指標:
- 費用率 (netExpenseRatio): 0.75%，屬於期貨型商品的常見水準。費用拖累每年約 0.75%，為持有成本的核心項目之一。
- 價格位置: 價格 29.97 較 50 日均線 29.18 高約 2.7%，較 200 日均線 28.22 高約 6.2%；距 52 週高點 30.04 僅 −0.23%；52 週低點 26.40，價格處於區間上緣。
- 歷史極值: all-time high 30.76，all-time low 20.84。
- 風險指標: info 內 beta3Year = −13.21，數值明顯異常 (ETF 的 beta 不可能落在此量級)，判定為資料錯誤，不採用。

## Key catalysts
- 總經與央行: 美國與歐元區、日本央行的利率決策與通膨數據會直接影響 DX 成分的相對強弱。工具未提供確切日期，DATA_UNAVAILABLE。
- 歐元區基本面與政治風險: 歐元佔權重約 57%，歐元區數據與 ECB 政策為主要驅動因素。
- 期貨展期 (roll) 與分配公告: 需以 Invesco 官方公告為準，工具無提供。
- 本基金無財報、無法說會，next earnings date 不適用。

## Metrics table
單位: 基金規模以 USD M 表示；無 TWD 或 億 金額。
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 基金規模 totalAssets (USD M) | 486.1 | n/a | n/a | 中小型，流動性需留意 |
| 費用率 netExpenseRatio | 0.75% | n/a | n/a | 期貨型 ETF 常見水準，持有成本偏高 |
| 市價 regularMarketPrice (USD) | 29.97 (盤中) | n/a | n/a | 近 52 週高點附近 |
| 淨值 navPrice (USD) | 30.01 | n/a | n/a | 與市價差 −0.13% |
| 52 週區間 (USD) | 26.40–30.04 | 52 週報酬 +6.98% | n/a | 位於高檔 |
| 50 日均線 / 200 日均線 (USD) | 29.18 / 28.22 | n/a | n/a | 價格位於兩均線之上，趨勢偏多 |
| YTD return | 10.16% | n/a | n/a | 年內表現強 |
| 3 年平均年化報酬 | 5.66% | n/a | n/a | 中期穩定正報酬 |
| beta3Year | −13.21 | n/a | n/a | 資料異常，不採用 |
| 分配收益率 yield / dividendYield | 0.0311 / 3.11 | n/a | n/a | 來源互相矛盾，待核實 |
| 資金流 fund flows | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| AUM 趨勢 | DATA_UNAVAILABLE (僅單點) | n/a | n/a | 無法評估 |
| 持倉集中度 (EUR 約 57%) | 外部知識估計 | n/a | n/a | 單一貨幣敞口高，需人工核實 |
| P/E、EV/EBITDA、P/FCF、P/S | 不適用 | 不適用 | 不適用 | ETF 不適用 |

## Red flags
- 資料時效: info 為 2026-12-04 盤中快照，非 2026-12-05 資料；fast_info 因 Yahoo 403 失敗，價格 (30.04 vs 29.97) 來源不一致。
- beta3Year = −13.21 數值異常，不可採用。
- 分配欄位互相矛盾 (yield、dividendYield、trailingAnnualDividendRate)，未核實前不可用於收益判斷。
- 資金流與 AUM 歷史皆無資料，無法確認是否有大量贖回或規模萎縮。
- 費用率 0.75% 加上期貨展期成本，長期持有會侵蝕報酬。
- 持倉高度集中於歐元 (約 57%)，美元指數走勢幾乎等同於做空歐元的單一敞口。持倉權重為外部知識，需以官方資料核對。
- 工具端持續 Yahoo 連線錯誤 (cookie/crumb 失敗、CONNECT 403)，多數欄位取自快取，可能不是最新。

FUNDAMENTALS REPORT COMPLETE
