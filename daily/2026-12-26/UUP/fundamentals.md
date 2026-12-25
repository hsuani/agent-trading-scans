# Fundamentals — UUP as of 2026-12-26

資料基準: 最新可用收盤 2026-12-24 (盤中早收, 時間戳 13:00 ET 附近); 工具快取時間 2026-12-25 13:36 UTC。2026-12-26 之後資料未採用。UUP 為 ETF (期貨型指數商品), 無財報、無內部人交易、無個股分析師盈餘概念, 以下以基金structure、AUM、費用率、價格與淨值關係為主。

## Executive summary
UUP 為 Invesco DB US Dollar Index Bullish Fund, 以 USD 指數期貨 (DX) 追蹤美元多頭部位, 基金規模約 486.1 M USD, 費用率 0.75%。最新價 29.68 USD 與淨值 29.67 USD 幾乎平價, 股價位於 52 週區間約 79% 位置, 站上 50 日與 200 日均線, YTD 報酬 +10.16%。本身不具估值指標, 「便宜或昂貴」不適用; 屬於總體美元方向性工具, 判讀重點在於美元趨勢與資金流, 而資金流資料本次未取得。

## Revenue & profitability (基金收益與績效)
- 本基金無營收、毛利、淨利概念。以績效與分配代替:
  - YTD 報酬: +10.16% (工具欄位 ytdReturn = 10.15885)
  - 52 週報酬: +10.05% (fiftyTwoWeekChangePercent = 10.048199)
  - 近三個月報酬: +6.08% (trailingThreeMonthReturns = 6.08324)
  - 3 年平均年報酬: 5.80% (threeYearAverageReturn = 0.0580047)
  - 5 年平均年報酬: 6.05% (fiveYearAverageReturn = 0.0604593)
- 3 年與 5 年平均報酬欄位為小數格式, YTD 與 52 週為百分比格式, 單位不一致, 已統一換算為百分比呈現。
- 長期 CAGR (3-5 年): 本次僅有平均年報酬欄位, 無完整淨值序列, 無法精確計算 CAGR, 以 DATA_UNAVAILABLE 標示。
- 成分結構 (segment mix): 本基金追蹤 USD 指數期貨, 無公司業務分部。ICE DX 指數的六種成分貨幣權重 (歐元、日圓、英鎊、加幣、瑞典克朗、瑞士法郎) 屬方法論固定權重, 本次工具未回傳, 且 WebSearch 不可用, 故 持股明細 DATA_UNAVAILABLE。
- ROE / ROIC: 不適用於 ETF。

## Cashflow & balance sheet (基金現金流與資產負債)
- 無公司 FCF 與資產負債表。基金層面可見項目:
  - 基金淨資產 (netAssets): 486.07 M USD (工具 totalAssets = 486,067,616 USD)
  - 殖利率 (yield): 3.11% (工具 dividendYield = 3.11)。注意: trailingAnnualDividendRate 為 0.0, 與殖利率欄位不一致, 分配來源與是否為期貨收益再投資型態需另行確認, 標為資料衝突。
  - 期貨型基金無傳統負債比、流動比率概念, 以 DATA_UNAVAILABLE 標示 (保證金、抵押品結構未回傳)。
- 流動性: 今日成交量 1,026,908 股; 10 日均量 2,029,230 股; 3 個月均量 1,903,261 股。今日量約為 10 日均量的 0.51 倍, 偏淡。
- 買賣價差: bid 29.67 / ask 29.85, 價差約 0.61%, 為收盤後報價之參考, 不代表盤中實際成交成本。

## Capital allocation & insider signal
- 內部人交易: 不適用於 ETF。insider 工具回傳空陣列 []。
- 機構持有人: major_holders 與 inst_holders 皆回傳空陣列 [], 持有人集中度 DATA_UNAVAILABLE。
- 資金流 (fund flows, 申購贖回): 本次無可用資料, DATA_UNAVAILABLE。以 AUM 與成交量代理觀察: 486.1 M USD 規模在本基金歷史中屬中等偏小, 但 AUM 的歷史時間序列未取得, 無法判斷近期淨流入或流出方向。
- 分配 (distribution): 殖利率 3.11% 見上方說明, 但分配紀錄 DATA_UNAVAILABLE。

## Valuation (價格與淨值關係)
- P/E, EV/EBITDA, P/FCF, P/S: 不適用於 ETF, 不做估值判斷。
- 價格與淨值 (premium / discount):
  - 最新價 29.68 USD, 淨值 navPrice 29.67 USD, 溢價約 +0.03%, 實務上可視為平價。
  - 盤後價 postMarketPrice 29.6717 USD, 盤後變動 -0.03%, 不影響上述結論。
- 技術位置 (非估值, 供參考):
  - 52 週區間: 26.40 - 30.53 USD, 現價位於區間約 79% 位置 (距高點 -2.78%, 距低點 +12.42%)。
  - 50 日均線 29.53 USD, 現價高於約 +0.5%。
  - 200 日均線 28.42 USD, 現價高於約 +4.4%。
  - 歷史高點 allTimeHigh 30.76 USD, 歷史低點 allTimeLow 20.84 USD。
- 當日變化: 收盤 29.68 vs 前收 29.75, 跌 -0.24% (regularMarketChangePercent = -0.235293%)。
- 風險參數: beta (3 年) 工具回傳 -13.21, 數值明顯異常 (非合理市場 beta 範圍), 判定為資料錯誤, 不採用, 標為 n/a。

## Key catalysts
- 財報 / 盈餘日期: 不適用 (ETF)。earnings_dates 工具回傳錯誤 (proxy 403, Yahoo 端點無法連線), 無此欄位。
- 基金層面驅動因子 (方向性, 無具體日期, 資料未驗證):
  - 美國聯準會政策預期與利率路徑 (影響美元方向)
  - 歐元區、日本央行政策差異 (DX 權重最高為歐元, 其次日圓)
  - 美國通膨與就業數據發布
  - 2026-12-26 之後之事件未納入本次分析
- 基金事件: corporateActions 為空陣列, 無近期分配、拆分或更名紀錄。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 最新價 (USD) | 29.68 | 52 週報酬 +10.05% | n/a (指數商品無同類中位數) | 價格位於區間中上段 |
| 淨值 NAV (USD) | 29.67 | n/a | n/a | 與市價平價 (溢價約 +0.03%) |
| 基金淨資產 (USD M) | 486.1 | n/a (歷史序列 DATA_UNAVAILABLE) | n/a | 中等偏小規模, 趨勢不明 |
| 費用率 (expense ratio) | 0.75% | n/a | n/a (同類商品無數據) | 中等水準, 長期持有成本需納入考量 |
| 殖利率 (yield) | 3.11% | n/a | n/a | 數據與 trailing 分配欄位衝突, 待確認 |
| YTD 報酬 | +10.16% | n/a | n/a | 年內表現強 |
| 近三個月報酬 | +6.08% | n/a | n/a | 近期動能正面 |
| 距 50 日均線 | +0.5% | n/a | n/a | 短期趨勢偏多 |
| 距 200 日均線 | +4.4% | n/a | n/a | 長期趨勢偏多 |
| 52 週區間位置 | 約 79% | n/a | n/a | 接近高檔 |
| 10 日均量 (股) | 2,029,230 | 對 3 個月均量 1,903,261 約 +6.6% | n/a | 量能略高於 3 個月均值 |
| 今日成交量 (股) | 1,026,908 | 約為 10 日均量 0.51 倍 | n/a | 今日量偏淡 (盤早收因素) |
| 買賣價差 | 約 0.61% | n/a | n/a | 收盤後報價, 參考性有限 |
| Beta (3 年) | n/a (工具值 -13.21 異常) | n/a | n/a | 資料錯誤, 不採用 |
| 資金流 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判斷 |
| 持股明細 / 成分權重 | DATA_UNAVAILABLE | n/a | n/a | 無法驗證 |
| 內部人交易 | 空陣列 (不適用) | n/a | n/a | 不適用 |
| 機構持有人 | 空陣列 | n/a | n/a | DATA_UNAVAILABLE |
| 下次盈餘日期 | 不適用 | n/a | n/a | 不適用 |

## Red flags
- beta (3 年) 為 -13.21, 明顯資料錯誤, 任何以 beta 為依據的風險計算需排除此值。
- 殖利率 3.11% 與 trailingAnnualDividendRate 0.0 不一致, 分配來源未確認。
- 持股明細、資金流、機構持有人、AUM 歷史序列全部 DATA_UNAVAILABLE, 基金層面的資金面判斷不完整。
- 價差 0.61% 與收盤後報價可能失真, 實際執行成本需以盤中報價為準。
- 費用率 0.75% 加上期貨滾動成本 (roll yield) 會影響長期跟蹤效果, 工具未提供滾動成本數據。
- 期貨型商品之特性: 報酬與 DX 指數連動, 非股權資產, 無公司層面財務安全邊際。
- 資料時效: 最新價為 2026-12-24 盤早收, 2026-12-26 盤中行情未採用。

FUNDAMENTALS REPORT COMPLETE
