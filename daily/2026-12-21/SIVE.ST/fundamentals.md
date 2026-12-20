# Fundamentals — SIVE.ST（Sivers Semiconductors AB）as of 2026-12-21

資料說明：yfinance 快照（source: cache，快照時間 2026-12-20 12:02 UTC）。股價為最近收盤 13.85 SEK（info.regularMarketPrice）。最近已報季度為 2026-09-30（info.mostRecentQuarter）；最近一次財報日為 2026-11-30（早於分析日）；下次財報 2027-02-25 為 Yahoo 估計值（isEarningsDateEstimate = true），晚於分析日，僅作未來參考。本次工具僅提供年度損益、年度資產負債表、年度現金流與 info 欄位，無季度財報與分部營收，TTM 數字取自 info。
貨幣：SEK。金額單位統一為 **億 SEK**（1億 = 100,000,000 SEK）；股數以百萬股（M）標示；全文不使用 B。

## Executive summary
Sivers 財務體質偏弱：FY2025 營收 3.07億 SEK 較 FY2024 成長 39.8%，但毛利率幾乎為 0%（-0.7%）、營業利益率 -58.0%，FCF 連續四年為負（FY2025 為 -1.06億 SEK），營運主要靠股權籌資（FY2025 發行股票收款 2.11億 SEK）支撐。TTM 營收已降至 2.17億 SEK（較 FY2025 低 29.4%），TTM 淨損 3.14億 SEK 較 FY2025 擴大 41%。估值上 TTM P/E、Forward P/E、EV/EBITDA、P/FCF 均因盈利與現金流為負而無法計算（n.m.），僅能以 P/S 22.0x 與 P/B 4.54x 衡量，基本面無法支撐目前股價；唯一一位分析師目標價 8.0 SEK 低於現價約 42%。本報告只評估基本面，不含交易建議。

## Revenue & profitability

單位：億 SEK（除非註明）

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 | TTM（info） |
|---|---|---|---|---|---|
| 營業收入（Operating Revenue） | 1.33 | 2.36 | 2.19 | 3.07 | 2.17 |
| 營收 YoY | n/a | +78.2% | -7.2% | +39.8% | 較 FY2025 -29.4%（info revenueGrowth 為 -66.9%，定義與期間未明） |
| 毛利（Gross Profit） | 1.43（異常，見紅旗） | 2.27 | 0.04 | -0.02 | -0.40 |
| 毛利率 | 107.8%（異常） | 96.1% | 1.9% | -0.7% | -18.5% |
| 營業利益（EBIT） | -1.85 | -1.59 | -1.94 | -1.78 | 推算約 -3.38（info operatingMargins -155.9%） |
| 營業利益率 | -139.6% | -67.1% | -88.7% | -58.0% | -155.9% |
| 淨利（Net Income） | -0.86 | -1.57 | -1.84 | -2.23 | -3.14 |
| 淨利率 | -65.1% | -66.6% | -83.9% | -72.6% | -144.8% |
| 正規化 EBITDA | -0.62 | -0.38 | -0.80 | -1.39 | -2.76（info ebitda，定義不同） |

- **成長**：營收 3 年 CAGR（FY2022→FY2025）約 32.2%；FY2021 無資料，無法做 3–5 年完整 CAGR。FY2024 營收下滑 7.2%，FY2025 回升 39.8%，但 TTM 已回落至 2.17億 SEK，代表 2026 年營收動能轉弱。
- **分部結構**：info.longBusinessSummary 指出 Wireless（5G mmWave RFIC、BFIC、射頻模組）與 Photonics（InP DFB 雷射、增益晶片）兩大部門，應用包括 AI datacenter、衛星通訊、國防與電信，但無分部營收數字。分部營收占比：DATA_UNAVAILABLE。
- **獲利能力**：毛利率由 FY2023 的 96.1% 驟降至 FY2024 的 1.9%，主因 Yahoo 的 COGS 口徑在 FY2023（0.92億）與 FY2024（2.15億）之間明顯不可比，因此 FY2023 以前的毛利率不宜直接與 FY2024 之後比較。FY2025 毛利為 -0.02億，代表直接成本幾乎吃掉全部營收。
- **費用結構**：FY2025 研發費用（R&D）0.36億 vs FY2024 1.03億（-64.9%）；銷管費用（SG&A）0.70億 vs 0.39億（+80.1%）；其他營業費用 1.69億 vs 1.01億（+67.2%）。費用分類在年度間改變幅度大，應以營業利益總額為主要比較基準。
- **報酬率**：FY2025 ROE 以淨利 -2.23億 / 期末股東權益 9.50億 計算為 -23.4%（info returnOnEquity 為 -22.3%，期間未明）；info ROA -12.2%；ROIC（EBIT -1.78億 / 投入資本 10.52億）為 -16.9%。以上皆為負值，代表現有資本未產生經濟報酬。

## Cashflow & balance sheet

### 現金流（億 SEK）

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營業現金流（OCF） | -1.37 | -1.06 | -0.48 | -0.39 |
| 資本支出合計（Capex） | -0.85 | -0.54 | -0.42 | -0.67 |
| 　其中：無形資產（含資本化研發） | -0.71 | -0.47 | -0.34 | -0.59 |
| 　其中：PPE | -0.14 | -0.07 | -0.09 | -0.09 |
| 自由現金流（FCF = OCF + Capex） | -2.22 | -1.60 | -0.91 | -1.06 |
| FCF margin | -167.8% | -67.6% | -41.3% | -34.5% |
| 淨利 | -0.86 | -1.57 | -1.84 | -2.23 |
| FCF / 淨利 | n.m. | n.m. | n.m. | n.m. |

- **現金流品質**：FCF 與淨利皆為負，FCF/NI 比率失去判讀意義（不能達到 >0.9 的健康門檻）。FY2025 現金燒耗 1.06億 SEK 約為淨損的 47.5%，差距來自折舊攤銷（D&A 0.73億）、股份報酬（SBC 0.08億）與營運資金流入（+0.26億）。
- **燒錢趨勢**：OCF 由 FY2022 的 -1.37億 收斂至 FY2025 的 -0.39億，改善明顯；但 FCF 因資本化研發支出（FY2025 無形資產 0.59億）仍為 -1.06億，FY2025 FCF 較 FY2024 惡化 16.8%。FY2022–FY2025 四年 FCF 累計約 -5.78億 SEK。
- **TTM 不一致**：info 的 TTM operatingCashflow 為 -2.21億 SEK，但 TTM freeCashflow 為 -0.31億 SEK，兩者差 +1.90億 無法以資本支出解釋，需以季度現金流表核對（工具不提供）。

### 資產負債表（億 SEK）

| 項目 | FY2025（12/31） | FY2024（12/31） |
|---|---|---|
| 總資產 | 13.31 | 15.02 |
| 股東權益 | 9.50 | 10.91 |
| 總負債 | 3.81 | 4.11 |
| 有息負債（Total Debt） | 1.22 | 1.69 |
| 　其中：流動負債借款（Current Debt） | 0.91 | 1.30 |
| 　其中：長期借款 | 0.12 | 0.20 |
| 　租賃負債（合計） | 0.19 | 0.19 |
| 現金及約當現金 | 0.30 | 0.18 |
| 受限現金 | 0.14 | 0.00 |
| 淨負債（Yahoo Net Debt） | 0.73 | 1.32 |
| 商譽 + 無形資產 | 10.23 | 12.11 |
| 有形淨值（Tangible Book） | -0.73 | -1.20 |
| 流動資產 | 2.32 | 2.03 |
| 流動負債 | 2.52 | 2.39 |
| 流動比率（BS 計算） | 0.92 | 0.85 |
| 營運資金 | -0.21 | -0.35 |
| 負債 / 股東權益（BS 計算） | 12.9% | 15.5% |

- **短期償債壓力**：FY2025 流動負債借款 0.91億 SEK 為年底現金 0.30億 的 3.05 倍，流動比率 0.92，營運資金為負，依賴再融資。
- **資產品質**：商譽 + 無形資產占總資產 76.9%（FY2024 為 80.6%），有形淨值為 -0.73億 SEK。若未來減損，權益將快速縮水。
- **應收結構**：其他應收款（Other Receivables）1.13億 SEK，較 FY2024 的 0.59億 增加 90.4%，占流動資產約 48.8%；應收帳款反而由 0.78億 降至 0.43億。其他應收款的性質需進一步確認。
- **2026 年 info 快照（時點未明，應為 2026-09-30 附近）**：info totalCash 6.31億 SEK、totalDebt 0.18億 SEK、currentRatio 4.83、quickRatio 4.03、debtToEquity 1.054（即 105.4%）。若 totalCash 正確，代表 2026 年曾有大額募資，淨現金約 6.13億 SEK；但 debtToEquity 105.4% 與 BS 計算的 12.9% 差異極大，且 totalDebt 0.18億 低於 FY2025 租賃負債以外的借款合計，兩組 info 數字需以季度資產負債表核對後才能採用。
- **粗估現金跑道（僅供參考）**：以 info totalCash 6.31億 除以 TTM OCF 2.21億，約 2.9 年；若以 FY2025 現金 0.30億計，則不足以覆蓋任何一年 OCF。

## Capital allocation & insider signal

### 資本配置
- **資本支出**：Capex 由 FY2022 的 0.85億 降至 FY2025 的 0.67億，佔營收比 FY2025 為 21.9%；其中 87.0% 為無形資產（研發資本化），顯示投入重心在技術開發而非產能。
- **股利**：info dividendYield 0.0%，trailingAnnualDividendRate 0.0；股利覆蓋率不適用（FCF 為負）。
- **回購**：FY2025 回購 0.08億 SEK（8.15M），但庫藏股股數由 3.64M（FY2023）增至 16.30M（FY2025），增加 12.66M 股，與現金支出規模不成比例，機制需確認（可能為非現金或股份轉移，工具無法判定）。
- **股權籌資（核心資本來源）**：發行股票收款 FY2023 1.50億、FY2024 0.20億、FY2025 2.11億（較 FY2024 增加約 10.4 倍）。普通股流通數由 FY2022 的 210.3M 股增至 FY2025 的 296.5M 股，FY2025 單年增加 24.8%；info sharesOutstanding 為 343.9M 股，較 FY2025 年底再增 16.0%。
- **債務**：FY2025 借款還款 1.58億、新借 1.18億，淨還款 0.40億；利息支出 0.26億 SEK，利息已無法由營業利益覆蓋（EBIT 為負）。FY2025 有息負債較 FY2024 下降 27.6%。

### 內部人與機構訊號
- **內部人交易（6 個月）**：insider 工具回傳空清單，即 6 個月內無交易紀錄。淨買賣為 0，相對市值為 0.0%。此結果可能為資料缺口（瑞典市場內部人申報資料於 Yahoo 覆蓋有限），無法確認。
- **內部人持股**：Yahoo heldPercentInsiders 為 21.3%，以 info 股本 343.9M 股與股價 13.85 SEK 估算，約值 10.2億 SEK（約為市值 47.63億 SEK 的 21.3%）。
- **高階主管薪酬（FY2025）**：CEO Vickram Vathulya totalPay 3.767M SEK（約 0.038億）；Executive Chairman Bamdad Bastani 1.926M SEK（約 0.019億）；CFO Heine Thorsgaard 薪酬 DATA_UNAVAILABLE。exercisedValue、unexercisedValue 均為 0。
- **機構持股**：Yahoo 顯示機構持股 18.3%（約 6,300 萬股）、機構數 64；但 inst_holders 只列 3 筆（合計 54,490 股，約 0.02%），與上述數字嚴重不符，屬不完整資料，不可用於判斷機構增減持方向。

## Valuation

| 指標 | 數值 | 計算 / 來源 |
|---|---|---|
| 股價 | 13.85 SEK | info.regularMarketPrice（最近收盤） |
| 市值 | 47.63億 SEK | info.marketCap；以 13.85 × 343.87M 股校驗相符 |
| 企業價值（EV） | 40.93億 SEK | info.enterpriseValue |
| Trailing P/E | n.m. | TTM EPS -0.78 SEK 為負 |
| Forward P/E | n.m. | Yahoo 回報 -69.25x，forwardEps -0.20 SEK 為負，倍數無意義 |
| EV/EBITDA（TTM） | n.m. | info enterpriseToEbitda -14.8x，EBITDA 為負 |
| EV/Revenue（TTM） | 18.9x | info enterpriseToRevenue |
| P/S（TTM） | 22.0x | info priceToSalesTrailing12Months；47.63 / 2.17 校驗 |
| P/S（FY2025） | 15.5x | 47.63 / 3.07 |
| P/FCF | n.m. | FCF 為負 |
| P/B | 4.54x | info priceToBook；每股淨值 3.051 SEK |
| 每股現金（TTM） | 1.857 SEK | info totalCashPerShare，約為股價 13.4% |
| 產業中位數（Sector median） | DATA_UNAVAILABLE | 本次工具未提供同業估值中位數 |

- **估值判讀**：Sivers 的 TTM EBITDA、FCF、淨利皆為負，無法以盈利錨定估值。唯一可用的倍數 P/S 22.0x 對應的是持續下滑的營收（TTM 較 FY2025 -29.4%）與負毛利（TTM -18.5%），P/B 4.54x 對應的是有形淨值為負的權益，兩者均缺乏基本面支撐。
- **股價結構**：52 週區間 2.85–110.0 SEK，現價較 52 週高點低 87.4%，但較 52 週低點高 386%；50 日均線 16.75 SEK（現價低 17.3%），200 日均線 34.97 SEK（現價低 60.4%）。極端波幅與未調整股本事件的可能性需以價格來源核對。info beta 為 -0.44，對小型股無參考價值。
- **流動性**：3 個月平均日成交量 6.80M 股，約 0.94億 SEK/日，流動性尚可。
- **分析師**：僅 1 位分析師覆蓋，recommendationKey 為 strong_buy（mean 1.0），目標價 8.0 SEK（mean / median / high / low 皆為 8.0），較現價低 42.2%。單一分析師覆蓋不具統計意義，且目標價低於現價。

## Key catalysts
- **下次財報**：2027-02-25（Yahoo 估計）。earnings_dates 最新列 EPS 共識 -0.10 SEK。
- **最近財報（2026-11-30，Q3 2026）**：Reported EPS -0.12 SEK vs 共識 -0.10，未達 17.8%。
- **前幾季**：2026-05-29 EPS -0.12 vs -0.10（未達 22.0%）；2026-02-26 EPS -0.04 vs -0.11（優於 63.5%）；2025-10-24 EPS -0.15 vs -0.12（未達 25.1%）。
- **歷史命中率**：earnings_dates 中 18 筆已公布財報，僅 6 筆 EPS 優於共識（約 33%）；近 9 季僅 3 筆優於。EPS 為負時 Yahoo 的 Surprise % 符號與幅度解讀易失真，僅供參考。
- **公司行動**：info 顯示 nameChangeDate 2026-12-19，前名 Sivers IMA Holding AB (publ)，現名 Sivers Semiconductors AB (publ)。原因與是否屬重大公司行動：DATA_UNAVAILABLE，需確認。
- **產業催化**：業務描述指向 AI datacenter、衛星通訊、國防與電信市場，但無訂單、營運指引或分部營收數字，營運指引：DATA_UNAVAILABLE。
- **股本與融資**：流通股數由 296.5M（FY2025 年底）增至 343.9M（info），若 info totalCash 6.31億 SEK 正確，代表 2026 年已完成大額募資；募資公告與條件：DATA_UNAVAILABLE。
- **股本增加 vs 目前 P/S 估值**：後續任何再增資都會持續稀釋每股指標，是最直接的事件風險。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營業收入（億 SEK） | 3.07（FY2025） | +39.8% | DATA_UNAVAILABLE | 成長但不穩定 |
| 營業收入 TTM（億 SEK） | 2.17 | 較 FY2025 -29.4% | DATA_UNAVAILABLE | 差 |
| 毛利率 | -0.7%（FY2025）；-18.5%（TTM） | 較 FY2024 1.9% 下滑 2.6 pp | DATA_UNAVAILABLE | 差 |
| 營業利益率 | -58.0%（FY2025） | +30.7 pp（FY2024 為 -88.7%） | DATA_UNAVAILABLE | 差（仍大幅虧損） |
| 淨利率 | -72.6%（FY2025）；-144.8%（TTM） | +11.3 pp | DATA_UNAVAILABLE | 差 |
| ROE | -23.4%（FY2025 計算） | n/a | DATA_UNAVAILABLE | 差 |
| ROIC | -16.9%（FY2025 計算） | n/a | DATA_UNAVAILABLE | 差 |
| FCF margin | -34.5%（FY2025） | +6.8 pp（FY2024 為 -41.3%） | DATA_UNAVAILABLE | 差 |
| FCF / 淨利 | n.m.（兩者皆為負） | n.m. | DATA_UNAVAILABLE | 無法判讀（不達 >0.9 門檻） |
| 營業現金流（億 SEK） | -0.39（FY2025） | 燒錢減少 19.9%（FY2024 -0.48） | DATA_UNAVAILABLE | 差（仍為負） |
| 淨負債（億 SEK） | 0.73（FY2025） | -44.8%（FY2024 為 1.32） | DATA_UNAVAILABLE | 中性（年度 BS 可控，但 2026 年現金口徑未核對） |
| 流動比率 | 0.92（FY2025 BS）；4.83（info） | FY2024 為 0.85 | DATA_UNAVAILABLE | 中性（兩組數字不一致） |
| 負債 / 股東權益 | 12.9%（BS 計算）；105.4%（info） | FY2024 為 15.5% | DATA_UNAVAILABLE | 資料不一致，待核對 |
| 商譽 + 無形資產 / 總資產 | 76.9%（FY2025） | FY2024 為 80.6% | DATA_UNAVAILABLE | 差（減損風險高） |
| 有形淨值（億 SEK） | -0.73（FY2025） | 改善（FY2024 為 -1.20） | DATA_UNAVAILABLE | 差 |
| 流通股數（M 股） | 343.9（info） | 較 FY2025 年底 296.5 增 16.0%；FY2025 年增 24.8% | DATA_UNAVAILABLE | 差（稀釋） |
| 股權籌資（億 SEK） | 2.11（FY2025） | 約 10.4 倍（FY2024 為 0.20） | DATA_UNAVAILABLE | 差（依賴外部資金） |
| P/S（TTM） | 22.0x | n/a | DATA_UNAVAILABLE | 差（營收下滑下估值偏高） |
| EV/EBITDA（TTM） | n.m.（-14.8x，EBITDA 為負） | n/a | DATA_UNAVAILABLE | n.m. |
| Trailing P/E | n.m.（EPS -0.78 SEK） | n/a | DATA_UNAVAILABLE | n.m. |
| Forward P/E | n.m.（forwardEps -0.20 SEK） | n/a | DATA_UNAVAILABLE | n.m. |
| P/B | 4.54x | n/a | DATA_UNAVAILABLE | 偏高（有形淨值為負） |
| 股利殖利率 | 0.0% | n/a | DATA_UNAVAILABLE | 不適用 |
| 內部人淨買賣（6 個月） | 0 筆（空清單） | n/a | DATA_UNAVAILABLE | 無訊號（資料可能不完整） |
| 分析師評級 | strong_buy（1 位）；目標價 8.0 SEK | 目標價較現價 -42.2% | DATA_UNAVAILABLE | 覆蓋不足，不具統計意義 |
| EPS 命中率（近 9 季） | 3 / 9 優於共識 | n/a | DATA_UNAVAILABLE | 差 |

## Red flags
- **營運惡化**：TTM 營收 2.17億 SEK，較 FY2025 下滑 29.4%；TTM 淨損 3.14億 SEK，較 FY2025 擴大 41%；TTM 毛利率 -18.5%。
- **FCF 連續四年為負**：FY2022–FY2025 累計 FCF 約 -5.78億 SEK，且 FY2025 FCF 較 FY2024 惡化 16.8%。
- **依賴股權籌資**：FY2025 發行股票收款 2.11億 SEK，遠大於當年 FCF 缺口 1.06億；流通股數 FY2025 年增 24.8%，info 目前 343.9M 股。
- **資產減損與權益風險**：商譽 + 無形資產占總資產 76.9%，有形淨值 -0.73億 SEK。
- **短期償債壓力**：FY2025 流動負債借款 0.91億 SEK（現金 0.30億 的 3.05 倍），流動比率 0.92，營運資金為負。
- **其他應收款異常增加**：其他應收款 1.13億 SEK，較 FY2024 增 90.4%，占流動資產 48.8%，性質需確認。
- **利息覆蓋不足**：FY2025 利息支出 0.26億 SEK，EBIT 為負，利息保障倍數無法以盈利計算。
- **資料不一致（使用前需核對）**：
  - info totalCash 6.31億 vs FY2025 BS 現金 0.30億（時點不同，無季度 BS 可核對）。
  - info debtToEquity 105.4% vs BS 計算 12.9%。
  - info totalDebt 0.18億 低於 FY2025 租賃負債以外的借款合計。
  - TTM operatingCashflow -2.21億 vs TTM freeCashflow -0.31億，差額無法解釋。
  - FY2022 毛利 1.43億 高於營收 1.33億，COGS 為負值（-0.10億），且 FY2023 毛利率 96.1%，與 FY2024 的 1.9% 口徑不可比。
  - info ebitda（TTM -2.76億）與 FY2025 正規化 EBITDA（-1.39億）及 EBIT + D&A（約 -1.05億）三者差距大。
  - 52 週高點 110.0 SEK 與現價 13.85 SEK、200 日均線 34.97 SEK，可能是未調整股本事件或極端行情，需核對價格來源。
- **估值脫鉤**：P/S 22.0x、P/B 4.54x 皆缺乏盈利與現金流支撐；單一分析師目標價 8.0 SEK 低於現價 42.2%。
- **內部人與機構資料缺口**：insider 6 個月無紀錄；inst_holders 只列 3 筆（54,490 股），與 Yahoo 機構持股 18.3%（約 6,300 萬股）不符，無法判斷籌碼方向。
- **EPS 命中率低**：18 筆已公布財報僅 6 筆優於共識，最近兩季皆未達預期。
- **Beta 不可用**：info beta -0.44，對本標的無參考價值。
- **公司行動待確認**：nameChangeDate 2026-12-19（前名 Sivers IMA Holding AB）。
- **未來資料標記**：2027-02-25 財報日為估計值，屬分析日之後，未作為已發生事件使用。

FUNDAMENTALS REPORT COMPLETE
