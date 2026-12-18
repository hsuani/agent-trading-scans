# Fundamentals — SH (ProShares Short S&P500) as of 2026-12-19

資料說明：SH 為 ETF，不適用營收、獲利、資產負債表分析，本報告略過。info 與 fast_info 來源為 repo cache（cached_at 2026-12-18 12:32 UTC），屬正常回退。價格歷史最後一根為 2026-12-17，未出現 2026-12-19 之後的資料。

## Executive summary
SH 為 -1x 每日反向追蹤 S&P 500 的 ETF，費用率 (netExpenseRatio) 為 0.88%，總資產約 0.92B USD，規模不大但日均成交量充足（10 日均量約 8.54M 股）。目前價格 34.50 USD 與 NAV 34.5101 USD 幾乎平價（折溢價約 -0.02%），股價位於 52 週區間 31.64–39.20 中段偏低，且高於 200 日均線 (33.78)。本基金屬交易工具而非長期持有型資產，持有超過一日會因每日再平衡產生複利與波動拖累（decay），不適合作為基本面投資標的評估。

## 基金結構
- 類型：ProShares 發行之 Exchange Traded Fund，NYSEArca 掛牌，category 為 Trading--Inverse Equity，non-diversified（資料來源：info.longBusinessSummary、category、legalType）。
- 目標：每日 -1x 報酬，即標的 S&P 500 單日漲跌的反向。摘要指出在正常情況下至少 80% 總資產投資於反向 S&P 500 曝險或具類似經濟特性之工具。
- 工具：摘要未明載，依 ProShares 公開架構一般為 total return swap 與 S&P 500 期貨（外部知識，未由工具數據驗證）。
- 再平衡：每日重設曝險，因此多日報酬不等於 -1x 乘上期間指數報酬。

## 費用、規模與流動性
- 費用率：netExpenseRatio 0.88%。
- 總資產 (totalAssets)：924,654,784 USD，約 0.92B USD（netAssets 924,654,780 USD）。
- AUM 歷史趨勢：DATA_UNAVAILABLE。工具無歷史 AUM 序列。
- 基金申購贖回/資金流 (fund flows)：DATA_UNAVAILABLE。工具無此欄位，shares outstanding 亦為 null。
- 日成交量：最新 6,696,232 股；10 日均量 8,537,090 股；3 個月均量 10,400,903 股。
- 買賣價差：info 之 bid 為 0.0、ask 為 34.63，屬快取快照，無法可靠計算即時價差。

## NAV 與市價
- 市價 (regularMarketPrice)：34.50 USD，當日 -1.17 USD（-3.28%）。
- NAV (navPrice)：34.5101 USD。
- 折溢價：約 -0.02%（市價略低於 NAV），幅度極小。
- 注意：NAV 之時點與市價未必同步，本數值為快取快照。

## 價格與報酬
- 最新收盤 34.50（2026-12-17）；前收 35.67。
- 1 年歷史區間（400 根 K 線，2025-05-16 至 2026-12-17）：收盤最高 42.63，最低 31.74。
- 均線：SMA20 34.58、SMA50 33.43、SMA200 33.78（由收盤價自算）。yfinance 之 fiftyDayAverage 33.4252、twoHundredDayAverage 33.77625，與自算一致。
- 報酬（info）：ytdReturn -3.93%；52 週變動 -5.51%；trailing 3 個月 +5.21%；3 年平均報酬 -8.31%；5 年平均報酬 -5.25%。
- beta3Year：-0.92（與 S&P 500 負相關，符合反向定位）。
- 資料異常：allTimeHigh 843.52 與 allTimeLow 31.64 之中，843.52 明顯不符 1 年歷史區間，疑為舊版價格或未調整資料，不採用。

## 複利與衰減風險（decay）說明
- 每日 -1x 的累積報酬不等於標的累積報酬的反向。舉例：S&P 500 第一日 +10%、第二日 -10%，指數累積為 1.10 × 0.90 = 0.99（-1%）；SH 理論每日 -1x 則為第一日 -10%、第二日 +10%，累積為 0.90 × 1.10 = 0.99（-1%）。SH 的累積報酬並非「指數累積報酬的反向」（若指數累積 -1%，反向理應 +1%），此差額即波動拖累（volatility drag）。
- 反向基金在指數長期上漲的趨勢下，持有期越長，衰減越明顯。在高波動、震盪行情中衰減尤其顯著。
- 本基金適合的持有期為單日或極短期，超過一日的報酬與 S&P 500 反向的累積績效可能顯著偏離。
- 費用率 0.88% 亦會持續侵蝕報酬。

## 價值評估與估值
- P/E、EV/EBITDA、P/FCF、P/S：皆不適用於 ETF，標記 n/a。
- 同類基金比較：DATA_UNAVAILABLE（工具無同類 inverse 基金之費用與報酬資料）。
- 費用率 0.88% 對照同類 inverse 基金一般區間（估計約 0.8–1.0%），屬中等水準（外部估計，未由工具驗證）。

## 內部人與機構持股
- 內部人交易：不適用（ETF 無內部人）。
- 機構持有人 (inst_holders)：空陣列，DATA_UNAVAILABLE。
- major_holders：空陣列，DATA_UNAVAILABLE。

## 分配與收益
- yield / dividendYield：0.0376（3.76%）。此為 ETF 收益分配之指標，反向基金之收益主要來自現金與衍生工具之利息結構，需以 ProShares 官方配息紀錄確認實際分配，本報告不以此推估股息。

## 重要事件
- 下次財報：不適用。
- 基金層面之重要事件（如結構調整、規模變動、清算風險）：工具無資料，DATA_UNAVAILABLE。

## Metrics table
| 指標 (Metric) | 最新值 | 年比 YoY | 同類中位數（估計） | 判讀 |
|---|---|---|---|---|
| 市價 (USD) | 34.50 | n/a（52 週 -5.51%） | n/a | 位於 52 週區間中段偏低 |
| NAV (USD) | 34.5101 | n/a | n/a | 與市價平價 |
| 折溢價 | -0.02% | n/a | 接近 0% | 正常 |
| 費用率 (netExpenseRatio) | 0.88% | n/a | 0.8–1.0%（估計） | 中等 |
| 總資產 (USD) | 0.92B | DATA_UNAVAILABLE | n/a | 中小型規模 |
| AUM 趨勢 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判讀 |
| 資金流 (fund flows) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判讀 |
| 10 日均量 (股) | 8.54M | 3 個月均量 10.40M | n/a | 流動性充足 |
| 52 週區間 (USD) | 31.64–39.20 | n/a | n/a | 股價位於中段偏低 |
| SMA50 / SMA200 | 33.43 / 33.78 | n/a | n/a | 股價高於兩均線 |
| beta (3Y) | -0.92 | n/a | 反向基金約為負值（估計） | 與 S&P 500 負相關，符合設計 |
| YTD 報酬 | -3.93% | n/a | n/a | 年初至今下跌 |
| 3 年平均報酬 | -8.31% | n/a | n/a | 長期反向基金拖累明顯 |
| 收益率 (yield) | 3.76% | n/a | n/a | 不宜作為股息推估 |
| 內部人交易 | 不適用 | 不適用 | 不適用 | 無內部人 |

## Red flags
- 每日 -1x 再平衡結構，持有超過一日會產生複利衰減，長期持有與 S&P 500 反向之累積績效可能顯著偏離。
- 3 年平均報酬 -8.31%、5 年平均報酬 -5.25%，長期持有效果不佳。
- AUM 歷史與資金流資料缺失，無法判斷規模變化與投資人情緒（DATA_UNAVAILABLE）。
- allTimeHigh 843.52 與歷史區間不符，資料品質存疑，未採用。
- bid 為 0，即時買賣價差無法確認；本報告所有價格為快取快照。
- 報告所用 info 與 fast_info 為 repo cache（2026-12-18 12:32 UTC），非即時資料。

FUNDAMENTALS REPORT COMPLETE
