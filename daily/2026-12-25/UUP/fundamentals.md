# Fundamentals — UUP as of 2026-12-25

## Executive summary
UUP 是 Invesco DB US Dollar Index Bullish Fund（ETF，非公司），不適用營收、獲利、資產負債表或 P/E 分析；本報告改以基金結構（AUM、費用率、NAV 溢價）與價格結構評估。截至快取資料（價格 29.75 USD，基準日 2026-12-23，info 快取時間 2026-12-24）：基金規模約 $486.1M，費用率 0.75%，市價與 NAV 同為 29.75（溢價 0.0%），價格位於 MA50 之上（+0.8%）、MA200 之上（+4.7%），但低於 MA20（-0.9%），RSI14 為 46.9、MACD 柱狀體為負，技術面偏中性。估值吸引力不適用於本標的；其走勢主要取決於美元指數（DXY）的宏觀驅動，本次無法取得即時新聞資料。

## Revenue & profitability
- 不適用：UUP 為追蹤美元指數多頭部位的期貨型 ETF，無營收、毛利、營業利益或淨利。yfinance 未回傳 financials 或 earnings_dates（回傳空陣列）。
- 基金績效替代指標（yfinance info）：YTD 報酬 +10.16%；3 年平均年化報酬 +5.72%；5 年平均年化報酬 +5.98%；trailingThreeMonthReturns +6.08%。
- 技術動能（ta snapshot）：1 個月 -0.1%、3 個月 +3.7%、6 個月 +4.5%、12 個月 +10.1%。

## Cashflow & balance sheet
- 不適用：ETF 無現金流量表與資產負債表。cashflow / balance_sheet 不在本標的分析範圍內。
- 基金流動性：20 日平均成交量 2.38M 股（10 日），3 個月平均 1.905M 股；最近一個交易時段成交量 1.14M 股，約為 3 個月平均的 60%（低 40%）。
- 基金規模：totalAssets / netAssets 為 486,067,616 USD，即約 $486.1M。以 29.75 USD 推算，隱含流通股數約 16.3M 股（推算值，yfinance 未直接回傳 shares outstanding）。
- 期貨結構：基金以 DX 期貨合約建構部位，展期成本（roll yield）與保證金資金效率不在 yfinance 資料內，本報告無法量化。

## Capital allocation & insider signal
- 配息：trailingAnnualDividendRate 為 0.0，trailingAnnualDividendYield 為 0.0；但 dividendYield 與 yield 欄位為 3.11%（兩者不一致，無法確認配息紀錄，以 n/a 處理）。
- 申購贖回、基金淨流入：DATA_UNAVAILABLE（工具未提供）。
- 內部人交易：ETF 不適用，依規範略過。
- 持股集中度：major_holders 回傳空陣列；inst_holders 因 Yahoo 連線被拒無法取得。依規範 ETF 的持股集中度以 DATA_UNAVAILABLE 處理。
- 背景參考（非本次工具輸出，未經當日驗證）：DXY 成分權重中歐元占比最高（約 57%），其次為日圓、英鎊、加幣、瑞典克朗、瑞士法郎。UUP 的權重結構應與 DXY 一致，但請以基金公開揭露為準。

## Valuation
- 不適用 P/E、EV/EBITDA、P/FCF、P/S（ETF 無獲利與營收）。trailingPE、forwardPE 等欄位均不存在於回傳資料中。
- NAV 折溢價：market price 29.75 vs navPrice 29.75，折溢價 0.0%（快取時點）。
- 價格位置：52 週區間 26.40–30.53，距 52 週高點 -2.6%，距 52 週低點 +12.7%；歷史高點 30.76、歷史低點 20.84（info 欄位）。
- 技術估值參考（ta）：MA20 30.02、MA50 29.52、MA200 28.41；BB 中軌 30.02，BB %B 0.256（位於下軌附近區間偏低段）。ATR14 0.183（約 0.6% 價格）；20 日年化波動 11.7%。
- 支撐 / 壓力（ta levels）：壓力 28.60（2026-07-27/28）、29.25（2026-10-14）；支撐 27.87（2026-08-20）、27.92（2026-09-09）、28.84（2026-11-04）、28.85（2026-10-20）。
- 與同類比較：本標的無同業 P/E 中位數可比。費用率同類 DX 反向型 ETF 慣例約 0.75%–0.80%（估計，非工具輸出）。

## Key catalysts
- 財報：不適用（ETF 無 earnings 日期）。
- 宏觀驅動（本次無法取得新聞）：美元指數走勢、Fed 利率路徑、歐元區與日本央行政策、避險情緒（VIX）。WebSearch 工具本次不在可用清單內，故未蒐集當日新聞，需由 news 或 sentiment 分析師補充。
- 基金結構事件：無 corporateActions 紀錄（corporateActions 為空陣列）。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 市價 / NAV（USD） | 29.75 / 29.75 | n/a | n/a | 溢價 0.0%，正常 |
| 基金規模 AUM（$M） | 486.1 | n/a | n/a | 中小型，流動性需留意 |
| 費用率（%） | 0.75 | n/a | 約 0.75–0.80（估計） | 與同類相當 |
| YTD 報酬（%） | +10.16 | n/a | n/a | 年內強勢 |
| 12 個月動能（%） | +10.1 | n/a | n/a | 偏多 |
| 3 個月動能（%） | +3.7 | n/a | n/a | 正向 |
| 1 個月動能（%） | -0.1 | n/a | n/a | 盤整 |
| 52 週位置（距高點 %） | -2.6 | n/a | n/a | 接近高點 |
| RSI14 | 46.9 | n/a | 50 中性 | 中性略弱 |
| MACD 柱狀體 | -0.082 | n/a | n/a | 偏空，短線動能減弱 |
| BB %B | 0.256 | n/a | 0.5 中性 | 偏低段 |
| ATR14（USD / %） | 0.183 / 0.6 | n/a | n/a | 波動低 |
| 20 日年化波動（%） | 11.7 | n/a | n/a | 低波動 |
| 日成交量 / 3M 平均 | 1.14M / 1.905M 股 | n/a | n/a | 最近時段偏低（-40%） |
| 殖利率（%） | 3.11（與配息紀錄不一致） | n/a | n/a | 資料待確認 |
| Beta 3Y | -13.21 | n/a | n/a | 數值不合理，不採用 |
| 持股集中度 / 基金淨流入 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 內部人交易 | n/a（ETF） | n/a | n/a | 略過 |
| 財報 / 盈餘 | n/a（ETF） | n/a | n/a | 略過 |

## Red flags
- Beta 3Y 為 -13.21，數值明顯異常，不可作為風險指標使用。
- 殖利率 3.11% 與 trailingAnnualDividendRate 0.0 互相矛盾，配息資料無法確認。
- 持股、機構持有人、基金淨流入皆無資料（Yahoo 連線被拒），無法評估資金流向。
- 基金以期貨構建，展期成本與追蹤誤差未納入資料，實際報酬可能與 DXY 現貨走勢有差距。
- 最近時段成交量僅為 3 個月平均的約 60%，且 info 狀態為 PRE（盤前），量能判讀需保守。
- 基準日為 2026-12-23，DATE 為 2026-12-25（聖誕假日），本報告未發現超過 DATE 的資料。
- 本次未取得當日新聞與宏觀資料，宏觀驅動判斷缺口需由其他分析師補足。

FUNDAMENTALS REPORT COMPLETE
