# Fundamentals — VST (Vistra Corp.) as of 2026-12-01

資料說明：以下為 as-of 2026-12-01 的基本面分析。資料截至 2026-11-30（repo cache 更新於 2026-11-30 19:02 UTC），未見 2026-12-01 之後的資料。財務報表（損益表、資產負債表、現金流量表、季報）與 `prices/yf/VST.json` 快取一致。`pipeline/tools/yf VST info` 與 `insider` 的輸出與快取不一致（info 內 `symbol` 為 CEG、價格約 239.3；insider 成交價約 267-305），本報告不採用，改以 repo 快取 VST 資料為準（詳見文末 Red flags）。金額單位：USD 以 B（十億美元）標示。

## Executive summary
VST 2025 年營收 $17.74B（YoY +3.0%），但 GAAP 淨利由 2024 年 $2.66B 降至 $0.94B，獲利受 FY2025 營業利益率壓縮（12.0%，2024 為 23.7%）拖累；2026 年前三季 TTM 營收回升至 $20.59B、TTM 淨利 $2.71B、TTM FCF $2.61B，獲利與現金流已自低點回升。財務體質為中性：淨負債/EBITDA 約 2.5x、流動比率由 0.78 回升至 1.16（2026-09），但有形淨值為負（-$1.17B）、總負債持續增加，股價 $125.73 對 TTM P/E 16.8x、forward P/E 12.9x、EV/EBITDA 8.0x，估值在數字上偏低，但 2026 年 GAAP EPS 季度間偏離一致預期幅度達 ±40-75%，預測可靠度低，且 6 個月內內部人淨賣出 $23.9M。

## Revenue & profitability
- **營收趨勢（年度，Total Revenue）**：2022 $13.73B → 2023 $14.78B → 2024 $17.22B → 2025 $17.74B。
  - 3 年 CAGR（2022-2025）約 **8.9%**；YoY：2023 +7.7%、2024 +16.5%、2025 +3.0%。
  - 2025 年成長明顯放緩。
- **季度趨勢**：2026-Q3 Total Revenue $6.35B，較 2025-Q3 $4.97B 成長 +27.7%（Operating Revenue $5.99B vs $4.78B，+25.4%）。2026 年前三季合計 TTM 營收 $20.59B，較 FY2025 高 +16.1%，與 repo 快取 `totalRevenue` $20.59B 相符。
- **分部（segment mix）**：yfinance 未提供分部營收數字。依 `info.longBusinessSummary`，公司分為五個分部：Retail、Texas、East、West、Asset Closure；發電容量約 44,000 MW（天然氣、核能、煤、太陽能、儲能）；服務約 500 萬客戶。分部營收/獲利：DATA_UNAVAILABLE。
- **毛利率（Gross Profit / Total Revenue）**：2023 37.4% → 2024 43.7% → 2025 32.9%。2022 為 12.3%（yfinance Gross Profit 與 Total Revenue 口徑不一，僅供參考）。
- **營業利益率（Operating Income / Total Revenue）**：2023 18.3% → 2024 23.7% → 2025 12.0%；TTM（2025-Q4 至 2026-Q3）營業利益 $4.66B，TTM 營業利益率 22.6%。
- **淨利率**：2023 10.1% → 2024 15.4% → 2025 5.3%（淨利 $0.94B）；TTM 淨利率 13.1%（淨利 $2.71B；歸屬普通股 $2.52B）。
- **EPS 核對**：FY2025 Diluted EPS $2.18 × 約 0.346B 稀釋股數 ≈ $0.75B，與歸屬普通股淨利 $0.75B 相符。TTM 歸屬普通股淨利 $2.52B ÷ 2026-09 流通股數 0.335B ≈ $7.5/股，與 `trailingEps` $7.48 相符。
- **ROE**：yfinance `returnOnEquity` 46.3%。依 2026-09 期末普通股權益 $3.83B 自行推算，TTM 歸屬普通股淨利 ROE 約 65.7%（期末權益偏低，數字對權益基數敏感，建議以 46.3% 為準）。
- **ROIC（自行推算）**：TTM 營業利益 $4.66B × (1 − 15.9%，2025 有效稅率) ÷ 2026-09 Invested Capital $24.98B ≈ **15.7%**。
- **EBIT 利息保障倍數（FY2025）**：EBIT $2.11B ÷ 利息費用 $0.98B ≈ 2.1x，偏低。

## Cashflow & balance sheet
**現金流量**
- 營業現金流（CFO）：2023 $5.45B → 2024 $4.56B → 2025 $4.07B；TTM $5.76B（與 `operatingCashflow` $5.76B 相符）。
- 資本支出（Capex）：2023 $1.68B → 2024 $2.08B → 2025 $2.75B（YoY +32%，2022-2025 CAGR 約 28%）；TTM $3.16B。
- **FCF（CFO − Capex）**：2023 $3.78B → 2024 $2.49B → 2025 $1.32B；TTM $2.61B。
  - FCF margin：FY2025 7.4%；TTM 12.7%。
  - **FCF / 淨利**：FY2025 1.40x（以淨利 $0.94B 計）；FY2024 0.93x；FY2023 2.53x；TTM 0.96x。FY2025 以歸屬普通股淨利計約 1.75x。判定：TTM 接近 0.9 健康門檻，但 FY2024 略低於門檻。
  - 註：`info.freeCashflow` 為 $0.90B，與 CFO − Capex 的 TTM 計算 $2.61B 有明顯落差，原因為 yfinance 口徑不同（無法從資料確認），本報告以 CFO − Capex 為準。

**資產負債表（2026-09-30 最新季，2025-12-31 為比較）**
| 項目 | 2025-12-31 | 2026-09-30 |
|---|---|---|
| Total Debt | $20.07B | $21.15B |
| Cash & ST Investments | $0.79B | $2.74B |
| Net Debt | $19.28B | $18.40B |
| Total Assets | $41.55B | $45.03B |
| Current Ratio | 0.78x | 1.16x |
| Working Capital | -$2.64B | +$1.82B |
| Common Stock Equity | $2.62B | $3.83B |
| Preferred Equity | $2.48B | $2.48B |
| Tangible Book Value | -$2.62B | -$1.17B |

- **淨負債 / EBITDA**：約 2.5x（以 TTM 季報 EBITDA $7.47B 計）；yfinance 快取 EBITDA 為 $7.86B。
- **Debt / Equity**：yfinance `debtToEquity` 336.8%（以總負債/總股東權益口徑，含特別股）。
- **有形淨值為負**（-$1.17B，2026-09），負債依賴再融資。2026 年前三季長期負債發行 $8.4B（Q1 $2.40B、Q2 $4.42B、Q3 $1.56B）、償還 $6.06B（Q1 $2.54B、Q2 $3.52B），顯示持續再融資。
- **現金**：2026-09 現金升至 $2.74B（YE2025 $0.79B），流動性較年初改善。

## Capital allocation & insider signal
**資本配置**
- **股票回購**：2022 $1.95B → 2023 $1.25B → 2024 $1.27B → 2025 $1.03B；TTM 約 $1.17B，占 TTM FCF 約 45%。
- **流通股數**：YE2025 338.06M → 2026-09 334.75M（YTD −1.0%）。
- **股利**：普通股 2025 年股利 $0.31B（每季約 $0.077B，年化 `dividendRate` $0.92）；特別股股利 2025 年 $0.19B。
  - 殖利率 0.75%（`dividendYield`），`payoutRatio` 12.4%。
  - 普通股股利覆蓋：FY2025 FCF ÷ 普通股股利 ≈ 4.3x；TTM ≈ 8.5x。
- **資本支出趨勢**：Capex 逐年增加（2022-2025 CAGR 約 28%），TTM Capex 占 CFO 約 55%，資本配置重心偏向投資而非股東回報。

**內部人交易（2026-06-01 至 2026-11-30，repo 快取 insider 資料）**
| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 |
|---|---|---|---|---|---|
| 2026-06-02 | Montemayor Margaret M. | Officer | 賣出 @160.00 | 4,600 | $0.74M |
| 2026-06-15 | Barbas Paul M. | Director | 賣出 @147.93-153.00 | 488 | $0.07M |
| 2026-06-16 | Helm Scott Bradford | Director | 賣出 @160.00 | 25,000 | $4.00M |
| 2026-06-18 | Sult John R. | Director | 賣出 @170.00 | 6,500 | $1.11M |
| 2026-06-18 | Acosta Arcilia C. | Director | 賣出 @165.04-170.00 | 15,000 | $2.51M |
| 2026-08-24 | Burke James A. | CEO | 買進 @135.00 | 2,000 | $0.27M |
| 2026-09-01 | Burke James A. | CEO | 買進 @135.25-135.99 | 6,665 | $0.90M |
| 2026-09-08 | Moldovan Kristopher E. | CFO | 賣出 @151.03 | 20,000 | $3.02M |
| 2026-09-08 | Hudson Scott A. | Officer | 賣出 @150.97-152.56 | 44,444 | $6.75M |
| 2026-10-06 | Hudson Scott A. | Officer | 賣出 @160.14 | 22,222 | $3.56M |
| 2026-10-07 | Moldovan Kristopher E. | Officer | 賣出 @165.00 | 20,000 | $3.30M |

- 賣出 9 筆，合計 $25.05M（158,254 股）；買進 2 筆，合計 $1.17M（8,665 股，皆為 CEO Burke）。
- **淨賣出 $23.9M**，占目前市值 $42.67B 約 0.056%，規模小。
- 內部人賣出價位集中於 $150-170，高於目前股價 $125.73；CEO 於 2026-08/09 以 $135 附近買進。
- 內部人持股 0.77%（`heldPercentInsiders`）。
- 資料最後一筆為 2026-10-07，未見 2026-12-01 之後的交易。

**機構持股**：機構持股 88.4%（institutionsCount 1,891）；前三大為 BlackRock 8.47%（2026-09-30）、Vanguard Capital 6.29%、State Street 5.10%。`shortPercentOfFloat` 3.16%。

## Valuation
股價基準：$125.73（repo 快取 `info.currentPrice`，2026-11-30 19:02 UTC 更新）。`fast_info` 另有 $125.97（cnyes 快取，18:57 UTC），差距約 0.2%。市值 $42.67B、流通股數 339.4M（快取值）、EV $63.28B（快取 `enterpriseValue`）。

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| Trailing P/E | 16.8x | $125.73 ÷ TTM EPS $7.48 |
| Forward P/E | 12.9x | $125.73 ÷ forward EPS $9.76 |
| EV/EBITDA | 8.0x | EV $63.28B ÷ EBITDA $7.86B（快取 `enterpriseToEbitda` 8.05x） |
| EV/EBITDA（季報 TTM） | 8.5x | EV $63.28B ÷ TTM EBITDA $7.47B（季報加總） |
| P/S（TTM） | 2.07x | 市值 $42.67B ÷ TTM 營收 $20.59B |
| P/FCF（TTM） | 16.4x | 市值 $42.67B ÷ TTM FCF $2.61B |
| P/B | 11.0x | $125.73 ÷ bookValue $11.44 |
| PEG | 1.51 | yfinance `pegRatio` |

- 分析師共識（快取 `rec_summary` 0m）：strongBuy 4、buy 19、hold 2、sell 0、strongSell 0；`recommendationKey` strong_buy。
- 目標價：平均 $197.05、中位數 $194、最高 $270、最低 $106（相對現價：平均 +56.7%、最低 -15.7%、最高 +114.7%）。
- 股價位置：52 週區間 $110.89-$182.56，現價位於區間約 21% 位置；較 52 週高點 -31.1%；`fiftyDayAverage` $139.16、`twoHundredDayAverage` $150.61，股價低於兩條均線。
- 產業中位數（估計，非工具數據）：IPP 同業 P/E 約 18x、EV/EBITDA 約 11x、P/S 約 2.5x。VST 在估值倍數上低於此估計中位數。

## Key catalysts
- **最近財報**：2026-11-06/09（Q3 2026）Diluted EPS $3.23，對比一致預期 $2.28，超出 +41.4%（`earnings_dates`；`info.earningsTimestamp` 為 2026-11-06，`earnings_dates` 為 2026-11-09，兩者日期不一致）。
- **下次財報**：2027-02-25（EPS 一致預期 $3.21，財報日期為 yfinance 日程）。
- **近期 EPS 波動**：2025-Q4 $0.54（預期 $2.30，-76.5%）、2026-Q1 $2.87（預期 $1.87，+53.4%）、2026-Q2 $0.76（預期 $1.66，-54.2%）、2026-Q3 $3.23（預期 $2.28，+41.4%）。
- **除息日**：2026-12-22（yfinance `exDividendDate`，為排程日期，非已發生事件）。
- **指引（guidance）**：DATA_UNAVAILABLE（yfinance 無公司指引資料）。
- **分部 / 資產變化**：資產剝離（Asset Closure 分部）與分部營收細節：DATA_UNAVAILABLE。
- **資本支出**：Capex 2026 年前三季合計 $2.32B（Q1 $0.88B、Q2 $0.69B、Q3 $0.75B），全年進度高於 2025 年。

## Metrics table
金額單位：USD（B = 十億美元，M = 百萬美元）。「Sector median」欄為估計值，非工具數據。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Total Revenue（FY2025） | $17.74B | +3.0% | n/a | 成長趨緩 |
| Total Revenue（TTM，至 2026-Q3） | $20.59B | +16.1% vs FY25 | n/a | 回升 |
| 3Y Revenue CAGR（2022-2025） | 8.9% | n/a | 約 5-7%（估計） | 中等偏高 |
| Gross Margin（FY2025） | 32.9% | -10.8pp（43.7%→32.9%） | n/a | 下滑 |
| Operating Margin（FY2025） | 12.0% | -11.7pp | 約 15-20%（估計） | 偏弱 |
| Operating Margin（TTM） | 22.6% | 回升 | 約 15-20%（估計） | 回升至中上 |
| Net Margin（FY2025） | 5.3% | -10.1pp | 約 8-12%（估計） | 偏弱 |
| Net Margin（TTM） | 13.1% | 回升 | 約 8-12%（估計） | 良好 |
| ROE（yfinance） | 46.3% | n/a | 約 10-15%（估計） | 高（權益基數小） |
| ROIC（自行推算，TTM） | 15.7% | n/a | 約 7-9%（估計） | 良好 |
| FCF（TTM） | $2.61B | n/a | n/a | 正向 |
| FCF Margin（TTM） | 12.7% | n/a | 約 8-10%（估計） | 良好 |
| FCF / 淨利（TTM） | 0.96x | n/a | 約 0.8-1.0x（估計） | 接近健康門檻 |
| Net Debt（2026-09） | $18.40B | -4.5%（vs YE25 $19.28B） | n/a | 持平 |
| Net Debt / EBITDA（TTM） | 2.5x | n/a | 約 3-4x（估計） | 尚可 |
| Current Ratio（2026-09） | 1.16x | +0.38（vs 0.78） | 約 1.0-1.3x（估計） | 改善 |
| Debt / Equity（yfinance） | 336.8% | n/a | 約 150-250%（估計） | 偏高 |
| Tangible Book Value（2026-09） | -$1.17B | 改善（vs -$2.62B） | n/a | 負值，需注意 |
| Capex（FY2025） | $2.75B | +32% | n/a | 擴張中 |
| 股票回購（FY2025） | $1.03B | -19% | n/a | 縮減 |
| 普通股股利覆蓋（TTM FCF / 股利） | 8.5x | n/a | 約 2-3x（估計） | 覆蓋充足 |
| 內部人 6 個月淨交易 | 淨賣出 $23.9M | n/a | n/a | 淨賣出，規模小（約 0.06% 市值） |
| Trailing P/E | 16.8x | n/a | 約 18x（估計） | 略低 |
| Forward P/E | 12.9x | n/a | 約 16x（估計） | 偏低 |
| EV/EBITDA | 8.0x | n/a | 約 11x（估計） | 偏低 |
| P/S（TTM） | 2.07x | n/a | 約 2.5x（估計） | 偏低 |
| P/FCF（TTM） | 16.4x | n/a | n/a | 中性 |
| 分析師評等（平均） | strong_buy（1.6） | n/a | n/a | 共識偏多 |

## Red flags
- **資料來源不一致**：`pipeline/tools/yf VST info` 回傳 `symbol` 為 CEG、`currentPrice` $239.3、`trailingEps` 12.44，與 VST 快取（$125.73、EPS $7.48）衝突；`insider` 輸出的成交價（$267-305）亦與 VST 交易區間不符。本報告以 `prices/yf/VST.json` 為準，建議工具層修正。
- **GAAP 獲利波動大**：季度 EPS 相對一致預期偏離幅度達 ±40-75%（2025-Q4、2026-Q1、2026-Q2、2026-Q3 連續四季），預測與估值可靠度低。
- **有形淨值為負**（-$1.17B，2026-09）；Debt/Equity 336.8%；總負債由 2025 年底 $36.44B 升至 2026-09 $38.57B。
- **利息保障偏低**：FY2025 EBIT / 利息費用約 2.1x；利息費用 FY2025 $0.98B，較 FY2024 $0.86B 增加 +14%。
- **FCF 與 yfinance 快取口徑不一**：TTM FCF $2.61B（CFO − Capex）對比 `freeCashflow` $0.90B，差距大，需對照財報確認。
- **FY2025 獲利率明顯下滑**：營業利益率由 23.7% 降至 12.0%，淨利由 $2.66B 降至 $0.94B。
- **資本支出擴張**：Capex CAGR 約 28%，TTM Capex 占 CFO 約 55%，自由現金流未顯著增加。
- **內部人淨賣出 $23.9M**，主要賣出價位高於現價（$135-170 vs $125.73）。
- **股價弱勢**：現價較 52 週高點 -31.1%，低於 50 日與 200 日均線。
- **缺乏指引與分部數據**：guidance、segment revenue 均為 DATA_UNAVAILABLE，無法評估分部結構變化。
- **財報日期不一致**：`info.earningsTimestamp` 2026-11-06 與 `earnings_dates` 2026-11-09 不同（已發生事件，不影響判讀，但需注意來源）。

FUNDAMENTALS REPORT COMPLETE
