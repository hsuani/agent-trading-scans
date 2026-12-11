# Fundamentals — UUP as of 2026-12-12

> 標的類型: ETF (Invesco DB US Dollar Index Bullish Fund, NYSEArca)。本報告依指示以基金面取代公司財報面。資料最新交易時點為 2026-12-10 收盤 (regularMarketTime 換算 UTC 2026-12-10 21:00 = 美東 16:00)，此為截至分析日期 (2026-12-12) 前最新的已結算收盤資料；2026-12-11 (當日) 盤前報價顯示 $30.06 (較 12-10 收盤下跌約 -0.69%)，但盤前/延遲報價不計入本報告之正式指標。yfinance 部分即時端點 (fast_info、query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com) 因代理網路限制回傳 403/ConnectionError，核心基金資料改由快取的 `info` 端點取得 (cached_at 2026-12-11T11:16:12Z)。

## Executive summary
UUP 為追蹤 ICE 美元指數 (DX) 多頭期貨的 ETF，費用率 0.75%，淨資產 $486.07M。價格 $30.27，為 52 週區間高點 (52 週區間 $26.40–$30.27，位於區間頂端 100%)，高於 50 日均線 (+3.37%) 與 200 日均線 (+7.07%)。基金規模偏小、流動性尚可，當日成交量 4,549,976 股為 3 個月均量 (1,824,506 股) 的約 2.49 倍，屬顯著放量。市價對 NAV 溢價約 +0.17%，屬正常範圍。結構性風險主要來自美元匯率方向與期貨展期成本，而非發行人信用或財務槓桿。以上僅為基金特性描述，不構成交易建議。

## Revenue & profitability (基金面: 績效與規模)
- 本標的無營收、毛利、營業利潤、淨利等公司財報欄位，yfinance `financials` 回傳空陣列 `[]`，依規定寫 n/a。
- 績效 (yfinance info 欄位): YTD 報酬 +10.16%；trailing 3 個月 +6.08%；3 年平均年化報酬 +5.31%；5 年平均年化報酬 +6.12%；52 週漲跌幅 +7.20%。
- 基金目的 (longBusinessSummary): 以期貨合約追蹤指數，指數反映 DX (美元指數) 多頭部位之市值變化。
- 規模 (AUM): totalAssets = netAssets = $486,067,616，即 $486.07M (與 2026-12-06 報告數值相同，yfinance 僅提供單一時點快取，無法確認是否已更新，AUM 趨勢 n/a)。
- 績效趨勢: 價格 $30.27 已創 52 週新高 (前波高點 $30.27 即為當前價)，距 52 週低點 $26.40 上漲約 +14.66%；歷史全期高點 (allTimeHigh) $30.76、全期低點 (allTimeLow) $20.84，目前價位距歷史高點約 -1.6%。

## Cashflow & balance sheet (基金面: 持倉組成、費用與流動性)
- 持倉組成: yfinance 未提供 holdings 明細 (`major_holders`、`inst_holders` 皆為空陣列 `[]`)。依 info 摘要，基金持有 DX (美元指數) 期貨多頭部位，無法以工具驗證各成分貨幣權重。
- 費用率: netExpenseRatio = 0.75%，與上期 (12-06) 相同，無變化。
- 槓桿/負債: 基金本身無公司債務結構，資產負債表 n/a。
- 流動性: 當日 (2026-12-10) 成交量 4,549,976 股，10 日均量 2,222,610 股，3 個月均量 1,824,506 股。當日量約為 3 個月均量的 2.49 倍、10 日均量的 2.05 倍，屬顯著放量 (與同期技術面報告中 "放量創 52 週新高" 的描述一致)。bid/ask 欄位於快取中回傳 0.0 (延遲報價限制)，無法計算即時價差。
- 折溢價: 市價 $30.27 vs NAV (navPrice) $30.22，溢價約 +0.165%，屬小幅溢價，正常範圍。
- 基金流向 (fund flows / creations-redemptions): 工具未提供，n/a。無法判斷近期資金淨流入或流出。
- 配息: trailingAnnualDividendRate = 0.0，但 dividendYield = 3.11%、yield = 0.0311，兩者互相矛盾 (與前期報告相同問題)，配息數據不可靠，以 n/a 處理。

## Capital allocation & insider signal
- 資本配置與回購/配息覆蓋: 不適用於 ETF，n/a。
- 內部人交易: 不適用於 ETF。yfinance `insider` 類端點未提供可用資料，n/a。
- 機構持有: `inst_holders` 回傳空陣列 `[]`，n/a。
- 替代參考 (非工具數據): 美元指數 (DXY/DX) 走勢是 UUP 的主要驅動因子，需參考宏觀/利率分析師報告中關於聯準會政策與主要央行利差的部分，本報告不就此展開推測。

## Valuation
- 本標的無 P/E、EV/EBITDA、P/FCF、P/S 等公司估值指標，依規定寫 n/a。
- 可用的價格相對位置指標:
  - 價格 vs 50 日均線 (fiftyDayAverage $29.28): +3.37%
  - 價格 vs 200 日均線 (twoHundredDayAverage $28.27): +7.07%
  - 價格位於 52 週區間 $26.40 – $30.27 的頂端，約 100% 位置 (即 52 週新高)
- `beta3Year` 回傳 -13.21，數值明顯不合理 (一般 ETF beta 不會低於 -2)，判定為資料錯誤，不採用 (與前期報告一致)。
- 不適用 sector median 比較，表格中該欄以 n/a 表示。

## Key catalysts
- 下次財報: n/a (ETF 無財報)。
- 基金事件: 期貨展期、Invesco 公告、配息公告，工具未提供，n/a。
- 總體面因子 (需由宏觀/技術分析師評估，本報告不展開): 美國利率預期、聯準會政策路徑、歐元/日圓/英鎊等 DX 成分貨幣走勢。近期技術面顯示價格以放量方式創 52 週新高，RSI 已進入超買區 (此為技術面觀察，細節請見市場分析師報告，本報告僅標註作為基本面之互補背景)。

## Metrics table
| Metric | Latest (USD / %) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格 (regularMarketPrice, 2026-12-10 收盤) | $30.27 | n/a | n/a | 52 週新高 |
| NAV (navPrice) | $30.22 | n/a | n/a | 與市價接近 |
| 折溢價 | +0.17% | n/a | n/a | 小幅溢價，正常範圍 |
| AUM (totalAssets) | $486.07M | n/a | n/a | 規模偏小，與前期持平 |
| 費用率 (netExpenseRatio) | 0.75% | n/a | n/a | 屬期貨型 ETF 中等水準，與前期持平 |
| YTD 報酬 | +10.16% | n/a | n/a | 強勢 |
| 52 週報酬 | +7.20% | n/a | n/a | 正向 |
| 3 年平均年化報酬 | +5.31% | n/a | n/a | 中性偏正 |
| 5 年平均年化報酬 | +6.12% | n/a | n/a | 中性偏正 |
| 距 50 日均線 | +3.37% | n/a | n/a | 短期趨勢向上 |
| 距 200 日均線 | +7.07% | n/a | n/a | 長期趨勢向上 |
| 52 週區間位置 | 約 100% (新高) | n/a | n/a | 位於高點，短線延伸 |
| 日成交量 vs 3 個月均量 | 2.49x | n/a | n/a | 顯著放量 |
| 3 個月均量 | 1,824,506 股 | n/a | n/a | 流動性尚可 |
| 基金淨流入/流出 | n/a | n/a | n/a | 工具未提供 |
| 持倉明細 | n/a | n/a | n/a | 工具未提供 |
| 配息殖利率 | n/a (資料矛盾: dividendYield 3.11% vs trailingAnnualDividendRate 0) | n/a | n/a | 不可靠 |
| beta3Year | n/a (-13.21 判定為錯誤) | n/a | n/a | 不採用 |

## Red flags
- 資料缺口大: 無持倉明細、無基金流向、無 AUM 歷史序列，無法評估資金面趨勢。
- `beta3Year` = -13.21 與配息殖利率 3.11% 對比 trailingAnnualDividendRate = 0 互相矛盾，yfinance 欄位可靠度低，與前期 (2026-12-06) 報告相同問題持續存在。
- 價格位於 52 週高點，且高於 50/200 日均線，加上當日放量 2.49 倍，短期延伸度高，需留意均值回歸風險 (僅為描述，非交易建議)。
- 規模 $486.07M 偏小，且與 2026-12-06 報告數值完全相同，無法確認 yfinance 快取是否已更新 AUM，若實際發生大額贖回，期貨展期與折溢價波動可能放大而未被本報告捕捉。
- 本基金以美元指數為唯一驅動，單一因子集中度高。
- yfinance 即時端點 (fast_info、query2/guce/fc.finance.yahoo.com) 因代理網路限制回傳 403/ConnectionError，核心資料改用快取 `info` 端點 (cached_at 2026-12-11T11:16:12Z)，非完全即時；bid/ask 回傳 0.0 無法用於價差分析。

FUNDAMENTALS REPORT COMPLETE
