# Fundamentals — UUP as of 2026-12-06

> 標的類型: ETF (Invesco DB US Dollar Index Bullish Fund, NYSEArca)。本報告依指示以基金面取代公司財報面。資料最新交易時點為 2026-12-04 收盤 (regularMarketTime 換算 UTC 21:00 = 美東 16:00)，2026-12-06 為週日休市，無資料超過分析日期。

## Executive summary
UUP 為追蹤 ICE 美元指數 (DX) 多頭期貨的 ETF，費用率 0.75%，淨資產 $486.07M，價格 $30.01 高於 50 日均線 (+2.74%) 與 200 日均線 (+6.31%)，接近 52 週高點 $30.04。基金規模偏小、流動性尚可 (3 個月均量 1.75M 股)，折溢價僅約 +0.10%，結構性風險主要來自美元匯率方向與期貨展期，而非發行人或財務槓桿。以上僅為基金特性描述，不構成交易建議。

## Revenue & profitability (基金面: 績效與規模)
- 本標的無營收、毛利、營業利潤、淨利等公司財報欄位，yfinance `financials` 回傳空陣列，依規定寫 n/a。
- 績效 (yfinance info 欄位): YTD 報酬 +10.16%；trailing 3 個月 +6.08%；3 年平均年化報酬 +5.57%；5 年平均年化報酬 +6.20%；52 週漲跌幅 +6.72%。
- 基金目的 (longBusinessSummary): 以期貨合約追蹤指數，指數反映 DX 多頭部位之市值變化。
- 規模 (AUM): totalAssets = netAssets = $486,067,616，即 $486.07M。yfinance 僅提供單一時點，無歷史 AUM 序列，AUM 趨勢 n/a。
- 績效趨勢: 價格自 52 週低點 $26.40 上升，目前距 52 週高點僅 $0.03；all-time high 為 $30.76，all-time low 為 $20.84。

## Cashflow & balance sheet (基金面: 持倉組成、費用與流動性)
- 持倉組成: yfinance 未提供 holdings 明細 (major_holders、inst_holders 皆為空陣列)。依 info 摘要，持有 DX 期貨多頭。若需權重明細，需由 Invesco 官網 holdings 頁面確認，本報告未能以工具驗證。
- 費用率: netExpenseRatio = 0.75%。
- 槓桿/負債: 基金本身無公司債務結構，資產負債表 n/a。
- 流動性: 當日成交量 2,397,121 股，10 日均量 2,081,630 股，3 個月均量 1,749,842 股。當日量約為 3 個月均量的 1.37 倍。bid $30.00 / ask $30.01，價差約 $0.01。
- 折溢價: 市價 $30.01 vs NAV $29.98，溢價約 +0.10%，屬小幅溢價。
- 基金流向 (fund flows / creations-redemptions): 工具未提供，n/a。無法判斷近期資金淨流入或流出。
- 配息: trailingAnnualDividendRate = 0.0，但 dividendYield = 3.11%、yield = 0.0311，兩者互相矛盾，配息數據不可靠，以 n/a 處理。

## Capital allocation & insider signal
- 資本配置與回購/配息覆蓋: 不適用於 ETF，n/a。
- 內部人交易: 不適用於 ETF。yfinance `insider` 回傳空陣列，n/a。
- 機構持有: `inst_holders` 空陣列，n/a。
- 替代參考 (非工具數據): 美元指數走勢是 UUP 的主要驅動，需參考其他分析師報告的宏觀與匯率部分。

## Valuation
- 本標的無 P/E、EV/EBITDA、P/FCF、P/S 等公司估值指標，依規定寫 n/a。
- 可用的價格相對位置指標:
  - 價格 vs 50 日均線: +2.74%
  - 價格 vs 200 日均線: +6.31%
  - 價格位於 52 週區間 $26.40 - $30.04 的上緣，約 99% 位置
- `beta3Year` 回傳 -13.21，數值明顯不合理 (一般 ETF beta 不會低於 -2)，判定為資料錯誤，不採用。
- 不適用 sector median 比較，表格中該欄以 n/a 表示。

## Key catalysts
- 下次財報: n/a (ETF 無財報)。`earnings_dates` 回傳空值。
- 基金事件: 期貨展期、Invesco 公告、配息公告 n/a (工具未提供)。
- 總體面因子 (需由宏觀分析師評估): 美國利率預期、聯準會政策、歐元/日圓/英鎊等成分貨幣走勢。DX 指數中歐元占比最高 (公開資料約 57%，為模型記憶，未經工具驗證)。

## Metrics table
| Metric | Latest (USD / %) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格 (regularMarketPrice) | $30.01 | n/a | n/a | 接近 52 週高點 |
| NAV | $29.98 | n/a | n/a | 與市價接近 |
| 折溢價 | +0.10% | n/a | n/a | 小幅溢價，正常範圍 |
| AUM (totalAssets) | $486.07M | n/a | n/a | 規模偏小 |
| 費用率 (netExpenseRatio) | 0.75% | n/a | n/a | 屬期貨型 ETF 中等水準 |
| YTD 報酬 | +10.16% | n/a | n/a | 強勢 |
| 3 年平均年化報酬 | +5.57% | n/a | n/a | 中性偏正 |
| 5 年平均年化報酬 | +6.20% | n/a | n/a | 中性偏正 |
| 距 50 日均線 | +2.74% | n/a | n/a | 短期趨勢向上 |
| 距 200 日均線 | +6.31% | n/a | n/a | 長期趨勢向上 |
| 52 週區間位置 | 約 99% | n/a | n/a | 接近高點 |
| 日成交量 vs 3 個月均量 | 1.37x | n/a | n/a | 放量 |
| 3 個月均量 | 1,749,842 股 | n/a | n/a | 流動性尚可 |
| 基金淨流入/流出 | n/a | n/a | n/a | 工具未提供 |
| 持倉明細 | n/a | n/a | n/a | 工具未提供 |
| 配息殖利率 | n/a (資料矛盾) | n/a | n/a | 不可靠 |
| beta3Year | n/a (-13.21 判定為錯誤) | n/a | n/a | 不採用 |

## Red flags
- 資料缺口大: 無持倉明細、無基金流向、無 AUM 歷史序列，無法評估資金面趨勢。
- `beta3Year` = -13.21 與配息殖利率 3.11% 對比 trailingAnnualDividendRate = 0 互相矛盾，yfinance 欄位可靠度低。
- 價格位於 52 週高點附近，且高於 50/200 日均線，短期延伸度增加，需留意均值回歸風險 (僅為描述，非交易建議)。
- 規模 $486.07M 偏小，若出現大額贖回，期貨展期與折溢價波動可能放大。
- 本基金以美元指數為唯一驅動，單一因子集中度高。
- yfinance 部分端點因網路 403/ConnectionError 失敗 (fast_info 內 50/200 日均線欄位為 null，改由 info 補足)，資料來源為 cache。

FUNDAMENTALS REPORT COMPLETE
