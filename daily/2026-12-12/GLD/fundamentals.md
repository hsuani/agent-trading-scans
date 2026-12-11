# Fundamentals — GLD (SPDR Gold Shares) as of 2026-12-12

## Executive summary
GLD 為實體黃金信託型 ETF（Commodities Focused），費用率 0.40%，資產規模約 121.2B USD，以 NAV 計價的折溢價約 -1.4%，屬於小幅折價。價格 338.14 USD 位於 50 日與 200 日均線下方（分別低 6.3% 與 15.0%），YTD 報酬 -15.51%，距 52 週高點 509.7 仍有 -33.7%，技術面偏弱但 RSI(14) 43.4 尚未進入超賣區。ETF 不適用營收、獲利、財報與內部人交易指標；資金流向、持倉集中度與 AUM 歷史趨勢工具無法取得，已標示 DATA_UNAVAILABLE。

## Revenue & profitability
不適用。GLD 為實體黃金信託，無營收、毛利、營業利益或 ROE/ROIC 等公司財務指標，`yf financials` 與 `quarterly_fin` 在本次查詢中亦未回傳可用資料。資產端的直接損益來源是黃金現貨價格變動，成本端為每年 0.40% 的 expense ratio。

- 報酬（工具回傳 `ytdReturn`、`trailingThreeMonthReturns`、`fiftyTwoWeekChangePercent`）：
  - YTD：-15.51%
  - 近 3 個月：-20.02%（NAV 口徑同值）
  - 近 52 週：-10.31%
  - 3 年平均年化：+23.86%
  - 5 年平均年化：+16.29%
- 股息：`trailingAnnualDividendYield` 與 `yield` 皆為 0，無配息。

## Cashflow & balance sheet
不適用。ETF 無自由現金流、負債、流動比率等公司型指標。以下為信託層級的可得數據：

- 總淨資產 `totalAssets` / `netAssets`：121,222,177,000 USD，即約 121.2B USD。
- 流通股數 `sharesOutstanding`：260.3M 股。
- 與 NAV 推算不一致：121.2B USD ÷ NAV 342.90 ≈ 353.5M 股，與 260.3M 相差約 36%。`sharesOutstanding` 可能為過期欄位，此差異無法於工具內自行調和，下游引用 AUM 或市值時需留意。
- 每股淨值 `navPrice`：342.898 USD；`bookValue`：170.017（信託會計口徑，不可直接與市價比較）；`priceToBook`：1.99。
- 以 AUM 估算年度費用規模：121.2B × 0.40% ≈ 0.485B USD（由工具數據推算，非來源直接揭露）。

## Capital allocation & insider signal
- 資本配置：不適用。ETF 不做資本支出、回購或配息；申購與贖回以實物黃金籃子進行，AUM 變動來自資金流與金價。
- 內部人交易（`yf insider`）：回傳為空陣列 `[]`，且 ETF 無內部人交易申報概念，標記為 n/a。
- 資金流（fund flows）：DATA_UNAVAILABLE。本次工具未提供申購/贖回或淨流入資料，WebSearch 亦不在本次可用工具清單中，無法補充，不應由本報告推測資金方向。
- AUM 趨勢（歷史序列）：DATA_UNAVAILABLE。僅有當期 `totalAssets`，無歷史 AUM 時間序列。
- 持倉集中度（`major_holders`、`inst_holders`）：兩者皆回傳空陣列，DATA_UNAVAILABLE。黃金實物保管結構與大型持有人分布無法由工具確認。

## Valuation
ETF 不適用公司估值倍數。可用的估值與定價相關指標如下：

- 市價 vs NAV：市價 338.14 USD、NAV 342.898 USD，折溢價 = 338.14 ÷ 342.898 − 1 ≈ -1.39%（小幅折價）。
- P/E（trailing）、forward P/E、EV/EBITDA、P/FCF、P/S：n/a（ETF 不適用）。`epsTrailingTwelveMonths` = -9.394 為信託會計口徑，不具公司獲利意義，不應用於估值。
- 相對基準：`beta3Year` = 0.53（相對大盤的 3 年 beta，僅供參考）。
- 費用率 0.40%，與同類黃金 ETF 比較：同業中位數估計約 0.25%–0.40%（估計值，非工具輸出，未經驗證）。GLD 處於同類費用率區間偏高端。

技術面補充（`ta GLD snapshot`，as_of 2026-12-10）：
- 價格 338.14，MA20 340.25（-0.6%）、MA50 360.77（-6.3%）、MA200 397.63（-15.0%）。
- MACD -5.18，Signal -7.70，柱狀 +2.52（柱狀翻正但仍在零軸下方）。
- RSI(14) 43.38；BB %B 0.449（位於中軌附近偏下）；ATR(14) 8.15（約價格 2.4%）；20 日年化波動 33.5%。
- 動能：1M -8.5%、3M -15.2%、6M -12.5%、12M -12.7%。

## Key catalysts
- 財報：不適用（ETF 無財報）。`yf earnings_dates` 回傳錯誤，無下次事件日期，標記 DATA_UNAVAILABLE。
- 金價驅動因子（由標的性質說明，工具未提供具體數據）：實質利率、美元走勢、央行黃金購買、地緣政治避險需求。本報告未取得近期新聞或總經數據，相關事件日期與影響均為 DATA_UNAVAILABLE。
- 技術關鍵價位（`ta GLD levels`）：
  - 壓力：380.18（2026-11-09 高點）、429.42（2026-08-24 高點）
  - 支撐：363.60（2026-07-17 低點）、313.96（2026-11-25 52 週低點）
- 當日（資料日 2026-12-10）：開盤 346.67、高 347.57、低 338.17、收 338.14，較前收 352.71 下跌 -4.13%；成交量 10.57M，高於 3 個月均量 9.42M 約 12%。

## Metrics table
單位：AUM 與市值以 USD B 表示；價格以 USD 表示；股數以 M 表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格 (USD) | 338.14 | 52 週變動 -10.31% | n/a | 弱於均線 |
| NAV (USD) | 342.90 | n/a | n/a | 參考值 |
| 折溢價 (市價 vs NAV) | -1.39% | n/a | 約 0% | 小幅折價 |
| AUM (USD B) | 121.2 | DATA_UNAVAILABLE | n/a | 規模大、流動性佳 |
| 流通股數 (M) | 260.3 | DATA_UNAVAILABLE | n/a | 與 AUM/NAV 推算值不一致，待核對 |
| Expense ratio | 0.40% | n/a | 約 0.25%–0.40%（估計） | 同類偏高 |
| 年化費用規模 (USD B，推算) | 約 0.485 | n/a | n/a | 估算值 |
| 資金流（申購/贖回） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 持倉集中度 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 股息殖利率 | 0.00% | n/a | n/a | 不適用 |
| YTD 報酬 | -15.51% | n/a | n/a | 弱 |
| 近 3 個月報酬 | -20.02% | n/a | n/a | 弱 |
| 3 年平均年化報酬 | +23.86% | n/a | n/a | 長期強 |
| 5 年平均年化報酬 | +16.29% | n/a | n/a | 長期強 |
| Beta (3Y) | 0.53 | n/a | 1.00（市場基準） | 低於市場 |
| P/B（工具欄位） | 1.99 | n/a | n/a | 信託會計口徑，僅供參考 |
| RSI(14) | 43.38 | n/a | 50（中性） | 偏弱未超賣 |
| MACD 柱狀 | +2.52 | n/a | n/a | 柱狀翻正 |
| 距 MA50 | -6.3% | n/a | n/a | 弱勢 |
| 距 MA200 | -15.0% | n/a | n/a | 弱勢 |
| ATR(14) / 價格 | 2.4% | n/a | n/a | 波動中等 |
| 20 日年化波動 | 33.5% | n/a | n/a | 偏高 |
| 距 52 週高點 | -33.7% | n/a | n/a | 大幅回落 |
| 內部人交易 | n/a | n/a | n/a | ETF 不適用 |
| 下次財報 | n/a | n/a | n/a | ETF 不適用 |

## Red flags
- 資金流、AUM 歷史與持倉集中度皆為 DATA_UNAVAILABLE，無法判斷申購/贖回是否轉為淨流出，此為最大資料缺口。
- AUM 與 `sharesOutstanding` 不一致（推算約 353.5M 股 vs 260.3M 股），下游引用流通股數或市值前需核對。
- 價格較 NAV 折價約 1.4%，且 `marketState` 為 PRE，盤前欄位（`preMarketPrice` 341.85、`preMarketChange` +1.09%）與常規收盤欄位（`regularMarketChange` -4.13%）方向相反，報價時點需以收盤價 338.14（資料日 2026-12-10）為準。
- 技術面全面弱於 50 日與 200 日均線，YTD -15.5%、3M -20.0%，趨勢偏空。
- 20 日年化波動 33.5%，ATR 約價格 2.4%，單日波動風險偏高。
- `yf` 與 `ta` 多個端點因網路限制回傳快取或空值（holders、insider、earnings_dates），部分欄位資料完整性受限。
- 資料時效：快取時間為 2026-12-11 11:14 UTC，技術指標 as_of 為 2026-12-10，早於分析日 2026-12-12，未發現晚於分析日的資料。

FUNDAMENTALS REPORT COMPLETE
