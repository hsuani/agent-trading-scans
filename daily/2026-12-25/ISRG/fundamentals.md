# Fundamentals — ISRG (Intuitive Surgical) as of 2026-12-25

> 資料時點說明：價格與 info 為 cache 快照（cached_at 2026-12-24 13:45 UTC），`regularMarketTime` 對應 2026-12-23 收盤 436.00 USD。2026-12-25 為美股聖誕節休市日，本報告以最後可得收盤價為準。財報資料最新至 2026-09-30 季報（Q3 2026）。未發現晚於 2026-12-25 的實際數據；2027-01-21 的財報日為 Yahoo 估計值，屬未來事件。貨幣單位統一為 USD，以 B（十億）與 M（百萬）標示。

## Executive summary

ISRG 財務體質極佳：TTM 營收 11.58B USD、GAAP 淨利 2.96B USD、無負債，現金及短期投資 4.04B USD，TTM FCF 3.60B USD（FCF/NI 1.22）。但 2026 Q3 因 450M USD 特殊費用使 GAAP 淨利年減 25.8%，且 2026 年前三季買回股票 4.42B USD 已超過同期 FCF 2.87B USD，現金加長期投資由 9.03B 降至 6.80B。估值明顯偏高（forward P/E 34.9x、EV/EBITDA 32.9x、PEG 4.24），分析師平均目標價 487.85 USD 僅較現價高約 11.9%，估值吸引力有限。

## Revenue & profitability

**營收成長**
- 年度營收（B USD）：2022 6.22 → 2023 7.12 → 2024 8.35 → 2025 10.06。
- YoY：2023 +14.5%、2024 +17.2%、2025 +20.5%。
- 2022–2025 三年 CAGR 約 17.4%。yfinance 年度資料僅提供 4 年，無法計算 5 年 CAGR。
- 季度營收（M USD）：2025 Q3 2,505.1 → 2025 Q4 2,866.2 → 2026 Q1 2,770.8 → 2026 Q2 2,892.3 → 2026 Q3 3,048.7。2026 Q3 YoY +21.7%，與 info 的 revenueGrowth 0.217 一致。
- 產品線：依 longBusinessSummary，核心為 da Vinci 手術系統，並含 Ion 支氣管內診斷平台、器械與服務。yfinance 未提供分部營收，segment mix 標示為 DATA_UNAVAILABLE。

**獲利能力**

| 年度 | 毛利率 | 營業利益率 | 淨利率 | GAAP 淨利（B USD） |
|---|---|---|---|---|
| 2022 | 67.4% | 25.3% | 21.3% | 1.32 |
| 2023 | 66.4% | 24.8% | 25.2% | 1.80 |
| 2024 | 67.5% | 28.1% | 27.8% | 2.32 |
| 2025 | 66.0% | 29.3% | 28.4% | 2.86 |

- 2025 淨利率高於營業利益率，主因利息收入 365.9M USD（2025 稅前利潤 3.31B USD = 營業利益 2.95B + 利息 0.37B）。
- 季度趨勢：2026 Q3 毛利率 68.4%（創本次資料期間新高，2025 Q3 為 66.4%）。
- 2026 Q3 營業利益 1.04B USD（yfinance Operating Income，未扣特殊費用）；扣除 450M USD 特殊費用後，報告口徑營業利益為 592.6M USD，營業利益率 19.4%（不扣除為 34.2%）。
- 2026 Q3 GAAP 淨利 522.8M USD，較 2025 Q3 的 704.4M USD 下降 25.8%。Q3 稅率 21.5%，Q1 為 12.2%，Q2 為 21.9%，稅率波動亦影響淨利。
- ROE：info 顯示 17.9%。以 2025 年淨利 / 平均權益估算約 16.7%。
- ROIC（分析員估算）：2025 NOPAT = EBIT 2.95B × (1 − 稅率 13.1%) ≈ 2.56B，除以平均投入資本 17.13B，約 14.9%。此為估算值，非 yfinance 直接提供。

**EPS 與 NI 對帳**
- info trailingEps 8.27 × 隱含稀釋股數約 358M ≈ 2.96B，與 TTM 淨利 2,957.2M USD 相符（TTM 淨利 = 2025 Q4 794.8 + 2026 Q1 821.5 + Q2 818.1 + Q3 522.8）。
- Yahoo earnings_dates 的 Reported EPS（非 GAAP 口徑）：2026 Q1 2.50、Q2 2.80、Q3 3.00，FY2026 合計約 11.26（epsCurrentYear 11.257），與 GAAP TTM EPS 8.27 口徑不同。

## Cashflow & balance sheet

**現金流量**

| 年度（B USD） | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| 營業現金流 | 1.49 | 1.81 | 2.42 | 3.03 |
| 資本支出 | 0.53 | 1.06 | 1.11 | 0.54 |
| FCF | 0.96 | 0.75 | 1.30 | 2.49 |
| FCF margin | 15.4% | 10.5% | 15.6% | 24.7% |
| FCF / NI | 0.73 | 0.42 | 0.56 | 0.87 |

- TTM（2025 Q4 至 2026 Q3）：OCF 3.20B、資本支出 0.49B、FCF 3.60B、FCF margin 31.1%、FCF/NI 1.22（>0.9 健康）。
- FY2025 FCF/NI 為 0.87，略低於 0.9 門檻；TTM 已回到健康水位，但 2026 Q3 的 FCF 有相當比例來自營運資金（見紅旗）。
- SBC（股權激勵）：2025 為 788.2M USD（7.8% 營收）；TTM 為 835.3M USD（約 7.2% 營收）。若扣除 SBC，TTM FCF 約 2.76B USD。

**資產負債表（截至 2026-09-30）**
- 現金及約當現金加短期投資：4.04B USD（2025-12-31 為 5.93B）。
- 長期投資（Investments and Advances）：2.76B USD（2025-12-31 為 3.10B）。
- 有息負債：0（info totalDebt = 0；2021 年曾有 87M USD 租賃負債，之後資料中無）。淨現金 4.04B USD（僅計現金與短期投資）；若加上長期投資，流動性合計 6.80B USD。
- 流動比率 3.33x（流動資產 8.43B / 流動負債 2.53B）；速動比率 2.32x（info）。
- 負債權益比（總負債 / 股東權益）0.20x（總負債 3.23B / 權益 15.99B）。
- 股東權益：15.99B USD，較 2025-12-31 的 17.82B 下降約 10.3%，主因買回股票使保留盈餘由 7.01B 降至 4.53B。
- 每股淨值：約 45.3 USD（以 2026-09-30 股數 353.3M 計算）；info bookValue 為 46.12 USD。
- 商譽及無形資產：0.75B USD（2025-12-31 為 0.38B）。2026 Q1 有 528M USD 的企業收購現金流出，標的與交易細節 DATA_UNAVAILABLE。
- 存貨：2.13B USD（2025-12-31 為 1.84B，+15.7%；2025-09-30 為 1.78B，YoY +19.4%）。
- 應收帳款（淨額）：1.47B USD（2025-09-30 為 1.12B，YoY +31.4%）。

## Capital allocation & insider signal

**資本配置**
- 資本支出：2025 為 0.54B USD（2024 為 1.11B）。2026 前三季 0.33B（Q1 103.3M、Q2 112.6M、Q3 113.1M）。TTM 資本支出 0.49B（約營收 4.2%），低於同期折舊攤銷 0.86B，可能意味擴產節奏放緩（或投資時點性）。
- 買回股票：2022 2.61B、2023 0.42B、2024 0、2025 2.30B；2026 前三季 4.42B（Q1 1.12B、Q2 0.32B、Q3 2.98B）。
- 2026 前三季買回 4.42B USD 超過同期 FCF 2.87B USD，差額由現金與投資部位支應（現金加長期投資減少 2.23B USD，同期另有收購支出約 0.53B USD）。
- 股數：2025-12-31 355.1M → 2026-09-30 353.3M，約減少 0.5%。
- 股利：無（dividendYield 0，payoutRatio 0）。股利覆蓋率 n/a。

**內部人交易（6 個月，2026-06-24 至 2026-12-15）**
- 未發現公開市場買進紀錄。
- 已揭露金額的賣出（Sale）合計約 29.7M USD，約為市值 151.1B USD 的 0.02%。
  - Guthart（Executive Chair，多數為間接持股）：約 17.6M USD（2026-08-11 10,000 股、10-23 20,095 股、11-04 10,000 股）。
  - Widman（Officer）：約 7.0M USD（含 12-15 賣出 5,710 股 2.37M USD，10-30 賣出 5,448 股 2.38M USD）。
  - Jeddi（Officer）：2.37M USD（06-01，5,625 股）。
  - Barratt（Director）：約 1.04M USD；Brosius（Officer，約 13 筆小額）約 0.54M USD；Loeb 約 0.50M USD；Wadors 約 0.48M USD；Ladd 約 0.18M USD。
- 多筆賣出與「Conversion of Exercise of derivative security」同日出現（如 Widman 10-30、10-23、09-15），屬行權後即賣模式，並非純粹看空訊號。
- 另有 Rosa（CEO）2026-06-10（1,358 股）與 2026-07-10（1,910 股），以及 Loeb、Wadors 於 2026-10-09 的處分紀錄，未提供價格，性質（稅務扣繳、RSU 歸屬或其他）DATA_UNAVAILABLE。
- 10b5-1 交易計畫資訊 DATA_UNAVAILABLE。
- 解讀：賣出金額相對市值極小，但 CEO 本期無公開市場賣出紀錄，Executive Chair 為主要賣方；整體屬內部人持續減持，未見集中性大額出清。

**機構持股**
- 機構持股比例 88.7%（機構數 3,151）；內部人持股 0.53%。
- 前幾大：BlackRock 8.53%、Vanguard Capital Management 6.67%、State Street 4.67%、Invesco 3.47%、T. Rowe Price 2.87%（2026-09-30 持股，T. Rowe 季減 11.7%）。
- 空單：Short interest 7.36M 股，占流通股 2.13%，shortRatio 2.92 日。

## Valuation

**估值倍數（價格 436.00 USD，市值 151.14B USD）**
- Trailing P/E 52.7x；Forward P/E 34.9x（forward EPS 12.48 USD）。
- EV 147.2B USD；EBITDA（info）4.47B USD；EV/EBITDA 32.9x。
- EV/Revenue 12.7x；P/S 13.1x。
- P/FCF（TTM）約 42.0x（市值 151.14B / TTM FCF 3.60B），FCF 殖利率約 2.4%。
- P/B 9.45x；PEG 4.24。
- EBITDA 口徑差異：以季度正常化 EBITDA 加總約 5.05B USD（含 450M 特殊費用加回），EV/EBITDA 約 29x；採 info 4.47B 為 33x。
- 市值計算口徑：info sharesOutstanding 346.6M，與 2026-09-30 資產負債表股數 353.3M 差約 1.9%；以 353.3M 計算市值約 154.0B USD，P/E 與 EV 倍數同步上修約 2%。

**預估與分析師共識**
- FY2026 EPS（non-GAAP 口徑，Yahoo 共識）約 11.26；FY2027 forward EPS 12.48（+10.8%）。
- 分析師 32 位，recommendationMean 1.72（buy）。
- 目標價：均價 487.85（+11.9%）、中位數 500.0（+14.7%）、最高 685.0（+57.1%）、最低 324.0（−25.7%）。
- 股價位置：52 週區間 328.57–603.88；現價較 52 週高點低 27.8%，較 52 週低點高 32.7%；52 週漲跌 −24.5%；價格位於 50 日均線（430.5）與 200 日均線（419.3）之上。
- Beta 1.43。
- 同業中位數（sector median）：DATA_UNAVAILABLE，工具未提供醫療器材同業倍數，故無法判定相對折溢價。

## Key catalysts

- **下次財報**：2027-01-21（Yahoo 估計值，`isEarningsDateEstimate: true`，尚未官方確認）。Q4 2026 EPS 共識 2.95（對照 2025 Q4 實際 2.53，YoY 約 +16.6%）。
- **財報超預期紀錄**：過去 8 季 non-GAAP EPS 皆高於共識，平均超預期約 14.8%（範圍 +4.4% 至 +23.7%）。
- **2026 Q3 特殊費用**：450M USD，性質 DATA_UNAVAILABLE。其一次性與否，將直接影響 GAAP 淨利與 forward GAAP 比較基礎。
- **收購整合**：2026 Q1 約 528M USD 收購，商譽與無形資產增加；標的、營收貢獻與整合進度 DATA_UNAVAILABLE。
- **管理層指引**：yfinance 未提供公司指引文字，指引數字 DATA_UNAVAILABLE。
- **庫存與應收動向**：存貨與應收增速高於營收，需留意下季是否去化（影響 FCF 持續性）。
- **Ion 平台與服務收入**：依 business summary 為成長方向，但無分部數據可驗證。

## Red flags

- 2026 Q3 GAAP 淨利年減 25.8%，且 450M USD 特殊費用性質不明（DATA_UNAVAILABLE）。
- Yahoo Reported EPS（Q3 2026 為 3.00）與 GAAP 淨利推算值差距大：GAAP 淨利 522.8M / 約 358M 股 ≈ 1.46 USD；扣除特殊費用後正常化淨利 876.05M（yfinance Normalized Income）/ 358M ≈ 2.45 USD。約 0.5 USD 的差距無法從現有資料對帳，需以公司財報核對。
- 估值極高：forward P/E 34.9x、EV/EBITDA 32.9x、PEG 4.24、P/B 9.45x。
- 2026 前三季買回 4.42B USD，超過 FCF 2.87B USD；現金加長期投資由 9.03B 降至 6.80B。
- 2026 Q3 營運現金流受營運資金推動：其他流動負債增加 595M USD、應計費用由 505M 增至 988M USD，屬時點性，下季可能回吐。
- 應收帳款 YoY +31.4% 明顯高於 2026 Q3 營收 YoY +21.7%；存貨 YoY +19.4% 亦略高於營收成長，存貨 DIO 約 204 天（以 TTM COGS 3.80B 估算）。
- SBC TTM 835M USD（約 7.2% 營收）；扣除後 FCF 約 2.76B USD。
- 市值股數口徑不一致（346.6M vs 353.3M），影響市值與估值倍數約 2%。
- 內部人持續賣出（6 個月約 29.7M USD，Executive Chair 為主），未見公開市場買進；10b5-1 計畫資訊 DATA_UNAVAILABLE。
- 2026 Q1 稅率 12.2%、Q2–Q3 約 21.5%–21.9%，稅率波動可能使淨利率不穩定。
- 利息收入下降（季度利息收入由 2025 Q3 95.5M 降至 2026 Q3 75.8M），隨現金減少持續下滑。

## Metrics table

金額單位：USD（B = 十億，M = 百萬）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（B USD） | 11.58 | +21.7%（2026 Q3 YoY） | DATA_UNAVAILABLE | 強勁成長 |
| 營收 FY2025（B USD） | 10.06 | +20.5% | DATA_UNAVAILABLE | 強勁成長 |
| 營收 3 年 CAGR（2022–2025） | 17.4% | n/a | DATA_UNAVAILABLE | 高成長 |
| 毛利率 FY2025 | 66.0% | −1.5pp | DATA_UNAVAILABLE | 高毛利，略降 |
| 毛利率 2026 Q3 | 68.4% | +2.0pp（vs 2025 Q3 66.4%） | DATA_UNAVAILABLE | 改善 |
| 營業利益率 FY2025 | 29.3% | +1.2pp | DATA_UNAVAILABLE | 優 |
| 營業利益率 2026 Q3（報告口徑） | 19.4% | 含 450M 特殊費用 | DATA_UNAVAILABLE | 需釐清 |
| 淨利率 TTM | 25.5% | n/a | DATA_UNAVAILABLE | 優 |
| GAAP 淨利 2026 Q3（M USD） | 522.8 | −25.8% | DATA_UNAVAILABLE | 轉弱 |
| ROE（info） | 17.9% | n/a | DATA_UNAVAILABLE | 良好 |
| ROIC FY2025（分析員估算） | 14.9% | n/a | DATA_UNAVAILABLE | 良好 |
| FCF TTM（B USD） | 3.60 | 2025 FY 2.49 | DATA_UNAVAILABLE | 強 |
| FCF margin TTM | 31.1% | FY2025 24.7% | DATA_UNAVAILABLE | 強 |
| FCF / NI TTM | 1.22 | FY2025 0.87 | DATA_UNAVAILABLE | 健康（TTM） |
| SBC TTM（B USD） | 0.84（約 7.2% 營收） | FY2025 0.79 | DATA_UNAVAILABLE | 偏高 |
| 現金及短期投資（B USD） | 4.04 | −31.9%（vs 2025-12-31 5.93） | DATA_UNAVAILABLE | 流動性下降 |
| 有息負債 | 0 | n/a | DATA_UNAVAILABLE | 極佳 |
| 流動比率 | 3.33x | n/a | DATA_UNAVAILABLE | 極佳 |
| 總負債 / 權益 | 0.20x | n/a | DATA_UNAVAILABLE | 極佳 |
| 資本支出 TTM（B USD） | 0.49（約營收 4.2%） | FY2025 0.54 | DATA_UNAVAILABLE | 偏低，留意 |
| 買回股票 2026 前三季（B USD） | 4.42 | 2025 全年 2.30 | DATA_UNAVAILABLE | 積極回購 |
| 股利殖利率 | 0% | n/a | DATA_UNAVAILABLE | 無股利 |
| 內部人淨賣出 6 個月（M USD） | 約 29.7（市值 0.02%） | n/a | DATA_UNAVAILABLE | 持續減持 |
| Trailing P/E | 52.7x | n/a | DATA_UNAVAILABLE | 偏高 |
| Forward P/E | 34.9x | n/a | DATA_UNAVAILABLE | 偏高 |
| EV/EBITDA（info） | 32.9x | n/a | DATA_UNAVAILABLE | 偏高 |
| P/FCF TTM | 42.0x | n/a | DATA_UNAVAILABLE | 偏高 |
| P/S | 13.1x | n/a | DATA_UNAVAILABLE | 偏高 |
| P/B | 9.45x | n/a | DATA_UNAVAILABLE | 偏高 |
| PEG | 4.24 | n/a | DATA_UNAVAILABLE | 偏高 |
| 分析師均價目標（USD） | 487.85（+11.9%） | n/a | DATA_UNAVAILABLE | 上行空間有限 |
| 分析師評級（1=強力買進，5=賣出） | 1.72（32 位） | n/a | DATA_UNAVAILABLE | 偏多共識 |
| Beta | 1.43 | n/a | DATA_UNAVAILABLE | 高於大盤 |
| 空單占流通股比例 | 2.13% | n/a | DATA_UNAVAILABLE | 低 |
| 股價 vs 52 週高點 | −27.8%（現價 436.00） | 52 週 −24.5% | DATA_UNAVAILABLE | 修正中 |

FUNDAMENTALS REPORT COMPLETE
