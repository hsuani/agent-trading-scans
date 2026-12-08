# Fundamentals — AMD as of 2026-12-08

資料說明：價格為 2026-12-07 收盤 428.69 USD（quote_source / history_source = cache，屬 repo 快取的正常結果）。財務報表為 yfinance 快取（最新季為 2026-09-30 季，即 Q3'26）。已核對 symbol = AMD、流通股數 1.655B 與 TTM EPS 4.68 × 股數 ≈ TTM 淨利 7.6B 互相吻合。金額統一以 USD B / M 表示。未取得公司最新 guidance 文字（本次無新聞搜尋工具）。無資料超出 2026-12-08 之日期。

## Executive summary
AMD 財務體質穩健：TTM 營收約 45.4B USD（單季 YoY +44.7%）、TTM GAAP 淨利率 16.8%、淨現金約 6.9B USD、流動比率 2.72、FY2025 FCF 6.74B USD 遠高於淨利。估值則明顯偏高：GAAP trailing P/E 91.6x、EV/EBITDA 62.5x、P/FCF 約 96x，僅 forward P/E 24.3x 較合理（forward 基準未由 yfinance 揭露，可比性有限）。需追蹤的風險是 Q3'26 現金流大幅轉弱（單季 FCF 僅 0.55B USD）、負債一季內翻倍至 8.9B USD、以及六個月內約 220M USD 的內部人賣出。

## Revenue & profitability

- 營收（USD B）：FY2022 23.60 → FY2023 22.68（-3.9%）→ FY2024 25.79（+13.7%）→ FY2025 34.64（+34.3%）。3 年 CAGR（2022→2025）約 13.6%。
- 季度動能加速：Q3'26 營收 13.38B，對比 Q3'25 的 9.25B 為 +44.7% YoY；季增 Q2'26 11.54B → Q3'26 13.38B 為 +15.9%。Q4'25 10.27B、Q1'26 10.25B、Q2'26 11.54B、Q3'26 13.38B。
- 毛利率：FY2022 44.9% → FY2023 46.1% → FY2024 49.3% → FY2025 49.5%；季度由 Q3'25 51.7% 升至 Q3'26 53.9%，TTM 約 53.7%（計算值）。
- 營業利益率：FY2024 8.1% → FY2025 10.7%；TTM 17.7%（yfinance operatingMargins 17.8%）。Q3'26 營業利益 2.83B USD，營業利益率 21.2%。
- 淨利：FY2025 4.34B USD（淨利率 12.5%）；TTM 7.62B USD（淨利率 16.8%，yfinance profitMargins 16.77%）。
- ROE：yfinance 11.96%（計算值：TTM 淨利 7.62B / Q3'26 股東權益 68.39B ≈ 11.1%）。ROIC 估算約 11%（TTM EBIT 8.05B × (1-15%) / 投入資本 [股東權益 68.39B + 總負債借款 8.92B - 現金 15.78B] ≈ 6.8B / 61.5B，稅率為估計假設）。
- 研發（R&D）：FY2025 8.09B USD，佔營收 23.4%，較 FY2024 的 6.46B 增 25.3%。
- 盈餘品質注意：Q3'26 GAAP 淨利 2.43B 中，其他非營業項目為 -0.90B USD，稅務為 0.56B USD 的利益（tax provision 為負），單季 GAAP 盈餘含一次性波動。前三季 reported（非 GAAP）EPS 分別為 1.37（Q1）、1.66（Q2）、2.09（Q3），加總 5.12，高於 yfinance TTM EPS 4.68 所示的 GAAP 基準，顯示兩者口徑不同。

## Cashflow & balance sheet

現金流：
- FY2025 營業現金流 7.71B USD、資本支出 0.97B USD、FCF 6.74B USD（FY2024 為 2.41B USD，年增約 180%）。
- FCF / 淨利：FY2025 為 1.55；TTM 為 0.93（季度 FCF 加總 TTM FCF 7.06B USD，對比 TTM 淨利 7.62B USD），高於 0.9 健康門檻，但剛好在邊緣。
- yfinance TTM freeCashflow 為 7.36B USD，與季度加總 7.06B USD 有約 0.3B 差異，來源口徑未確認，以季度加總為保守值。
- Q3'26 警訊：營業現金流僅 1.20B USD（淨利 2.43B 的 49%），FCF 僅 0.55B USD（FCF / 淨利 = 0.23）。原因可由營運資本推測：存貨 Q2'26 8.47B → Q3'26 11.46B（+35.4% QoQ）、應收帳款 7.28B → 9.21B（+26.5% QoQ）。
- FCF 率：FY2025 FCF / 營收 19.5%；TTM 15.5%。

資產負債表（Q3'26，2026-09-30）：
- 現金及短期投資 15.78B USD；總債務 8.92B USD（Q2'26 為 4.28B USD，單季增加約 4.6B USD，其中 Q3 發行債務 4.73B USD，還款 0.88B USD）。
- 淨現金：約 6.86B USD（15.78 - 8.92）。yfinance totalCash 15.78B、totalDebt 9.21B，淨現金 6.57B USD，差異來自債務口徑（含租賃負債）。
- 流動比率 2.72（流動資產 39.47B / 流動負債 14.49B）；速動比率 yfinance 1.73。
- 負債 / 股東權益：約 13.0%（Q3'26，8.92 / 68.39）；yfinance debtToEquity 13.47 相符。
- 股東權益 68.39B USD；有形帳面價值 27.83B USD（yfinance 口徑之 Tangible Book Value，Q3'26）。商譽 25.47B USD。
- 總資產 94.81B USD（Q3'26）。
- 負債趨勢：Q3'26 總負債 26.42B USD（Q2'26 為 17.24B USD），為本季最需關注的資產負債表變化。

## Capital allocation & insider signal

資本配置：
- 資本支出：FY2022 0.45B → FY2023 0.55B → FY2024 0.64B → FY2025 0.97B USD，佔營收 2.8%；TTM 約 2.07B USD（佔營收 4.6%），Q3'26 單季 0.65B USD，資本支出加速中。
- 股票買回：FY2022 4.11B → FY2023 1.41B → FY2024 1.59B → FY2025 1.92B USD；TTM 約 2.22B USD，Q3'26 單季 1.50B USD（為近 5 季最高）。
- 股利：無（dividendYield 0，payoutRatio 0）。
- 併購：FY2025 購併支出 1.76B USD（FY2024 0.55B USD）。
- SBC（股權激勵）：FY2025 1.64B USD，買回金額 1.92B USD，買回對 SBC 覆蓋約 1.2 倍；流通股數由 2025-12-31 的 1.630B 股增至 2026-09-30 的 1.640B 股（+0.6%），稀釋可控。
- 結論：買回為主要資本回饋方式，Q3'26 加速，但同季同時大幅舉債（債務增加 4.6B USD），買回與借款同時擴大需留意。

內部人交易（近 6 個月，2026-06-08 至 2026-12-08）：
- 賣出（Sale）17 筆，合計約 220M USD，股數 448,134 股。
  - Lisa Su（CEO）4 筆，約 148M USD。
  - Forrest Norrod 4 筆，約 31M USD。
  - Mark Papermaster 4 筆，約 24M USD。
  - Jean Hu（CFO）1 筆，約 7M USD；Paul Grasby 1 筆，約 8M USD；Ava Hahn 3 筆，約 2M USD。
- 衍生性證券行權（Conversion of Exercise）6 筆，約 163,129 股，金額約 3M USD。
- 贈與（Stock Gift）5 筆，約 127,340 股，金額 0。
- 無文字說明的紀錄 23 筆，合計 863,668 股、無金額，性質無法判定，本報告未納入賣出計算。
- 無公開市場買進紀錄。
- 規模比較：賣出 220M USD 約佔市值 709.5B USD 的 0.03%；內部人持股 yfinance heldPercentInsiders 僅 0.45%。整體為淨賣出，但規模小、且多數與選擇權行權或既定計畫相關（此為推測，無法由工具確認 10b5-1 計畫）。

機構持股：
- 機構持股比例 75.3%（5,253 家）。前幾大持有人：BlackRock 9.21%（152.5M 股）、Vanguard Capital Management 6.45%、State Street 4.55%、Invesco 3.26%、FMR 3.22%（季度持股增加 108.5%）、Geode 2.44%。
- 空單：短空股數 49.0M 股，佔流通股 2.97%，屬可控水準。

## Valuation

以 2026-12-07 收盤價 428.69 USD 計算（市值 709.5B USD、企業價值 696.5B USD）：

- P/E（trailing，GAAP TTM EPS 4.68）：91.6x
- P/E（forward，forwardEps 17.61）：24.3x。yfinance 未揭示 forward EPS 基準期間與口徑，若為 non-GAAP 則與 trailing GAAP 不可直接比較。
- PEG（yfinance）：13.85，偏高（但 forward 增長假設來源未明）。
- EV / EBITDA（TTM EBITDA 11.14B USD）：62.5x
- P / FCF（TTM FCF 7.36B USD，yfinance 口徑）：96.4x；FCF yield 約 1.0%。
- P / S（TTM 營收 45.44B USD）：15.6x
- P / B（股東權益 68.39B USD）：約 10.4x（yfinance priceToBook 10.28）
- 股價相對位置：52 週高 658.52（2026-10-06）、低 188.22；現價距高點 -34.9%，距低點 +127.8%。MA20 478.2、MA50 526.9、MA200 441.5；現價低於 MA20 約 10.4%、低於 MA50 約 18.6%、低於 MA200 約 2.9%。RSI14 42.9，Beta（yfinance）2.57。
- 分析師共識：49 位，recommendationMean 1.35（strong_buy 區間），目標均價 646.82 USD（較現價 +50.9%）、中位數 650、最高 1,250、最低 500。目標價全數高於現價。

同業中位數（估計，非工具輸出）：半導體同業 trailing P/E 約 35x、forward P/E 約 25x、EV/EBITDA 約 22x、P/S 約 7x（以一般市場經驗估計，數值僅供量級參考）。AMD 在 trailing 指標上明顯高於同業估計，forward P/E 則接近同業估計。

## Key catalysts

- 下次財報：yfinance 顯示 2027-02-02（Q4'26 季度，EPS 一致預期 2.93 USD）。日期尚未經公司確認。
- 最近一季（2026-11-03，Q3'26）：reported EPS 2.09 vs 預估 1.95，超預期 +7.4%；營收 13.38B USD（YoY +44.7%）。
- 前幾季超預期紀錄：2026-08-04 Q2 EPS 1.66 vs 1.61（+3.2%）；2026-05-05 Q1 EPS 1.37 vs 1.29（+5.8%）。近三季皆超預期。
- 營收結構（yfinance 公司簡介）：Data Center、Client and Gaming、Embedded 三大事業部；AI 加速器（Instinct）與 EPYC 伺服器 CPU 屬數據中心主要動能。本次未取得各事業部營收拆分，segment 比重：n/a。
- 最新 guidance：DATA_UNAVAILABLE（本次無新聞搜尋工具，無法確認管理層最新展望數字）。
- 其他：Q3'26 大舉借款（4.73B USD）與資本支出加速，若用於產能或併購，將在後續財報中體現；存貨與應收帳款增速若持續高於營收，為營運風險。

## Metrics table

金額單位：USD B（除非另註 M / %）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY2025（USD B） | 34.64 | +34.3% | 約 +10%（估計） | 優於同業 |
| 營收 Q3'26 單季（USD B） | 13.38 | +44.7% | 約 +10%（估計） | 強 |
| 毛利率 FY2025 | 49.5% | +0.2pp | 約 55%（估計） | 偏低 |
| 毛利率 Q3'26 | 53.9% | +2.2pp | 約 55%（估計） | 改善中 |
| 營業利益率 TTM | 17.7% | 估計由 FY24 8.1% 升 | 約 20%（估計） | 中性 |
| 淨利率 TTM（GAAP） | 16.8% | n/a | 約 15-20%（估計） | 中性 |
| ROE（yfinance） | 11.96% | n/a | 約 15%（估計） | 偏低 |
| ROIC（估算） | 約 11% | n/a | 約 12%（估計） | 中性 |
| FCF FY2025（USD B） | 6.74 | +180% | n/a | 強 |
| FCF / 淨利 FY2025 | 1.55 | n/a | 約 0.9（估計） | 健康 |
| FCF / 淨利 TTM | 0.93 | n/a | 約 0.9（估計） | 健康但邊緣 |
| FCF / 淨利 Q3'26 | 0.23 | n/a | 約 0.9（估計） | 紅旗 |
| 流動比率 Q3'26 | 2.72 | n/a | 約 2.0（估計） | 健康 |
| 淨現金 Q3'26（USD B） | 6.86 | QoQ 由 8.84 降至 6.86（-22%） | n/a | 健康但縮減 |
| 總債務 Q3'26（USD B） | 8.92 | +108.5% QoQ | n/a | 紅旗 |
| 負債 / 股東權益 Q3'26 | 13.0% | QoQ 由 6.4% 升（Q2'26 42.76 / 672.24） | 約 30%（估計） | 健康 |
| 資本支出 FY2025（USD B / 佔營收） | 0.97 / 2.8% | +53% | 約 5%（估計） | 偏低（投資節奏溫和） |
| 股票買回 FY2025（USD B） | 1.92 | +21% | n/a | 中性 |
| 股利殖利率 | 0% | n/a | 約 0.5%（估計） | 不配息 |
| 內部人賣出 6M（USD M） | 220 | n/a | n/a | 紅旗（規模小） |
| 內部人持股 | 0.45% | n/a | 約 1-3%（估計） | 偏低 |
| P/E trailing（GAAP） | 91.6x | n/a | 約 35x（估計） | 偏高 |
| P/E forward | 24.3x | n/a | 約 25x（估計） | 接近同業 |
| EV / EBITDA TTM | 62.5x | n/a | 約 22x（估計） | 偏高 |
| P / FCF TTM | 96.4x | n/a | 約 30x（估計） | 偏高 |
| P / S TTM | 15.6x | n/a | 約 7x（估計） | 偏高 |
| Beta | 2.57 | n/a | 約 1.2（估計） | 高波動 |
| 分析師目標均價（USD） | 646.82（+50.9%） | n/a | n/a | 共識偏多 |

## Red flags
- Q3'26 現金流轉弱：營業現金流 1.20B USD、FCF 0.55B USD，FCF / 淨利僅 0.23；存貨與應收帳款單季分別增 35.4% 與 26.5%，營運資本吸收現金。
- 負債單季翻倍：總債務由 4.28B USD 升至 8.92B USD（+108.5%），Q3 發行債務 4.73B USD；需確認借款用途（產能、併購或營運資金）。
- 估值極高：GAAP trailing P/E 91.6x、EV/EBITDA 62.5x、P/FCF 約 96x，對任何獲利放緩的情境敏感。
- 盈餘品質：Q3'26 GAAP 淨利含其他非營業損失 -0.90B USD 與稅務利益 0.56B USD，單季 GAAP 盈餘不宜直接外推。
- 內部人淨賣出：6 個月約 220M USD 賣出（CEO Lisa Su 約 148M USD），無公開市場買進；規模占市值約 0.03%，但方向為賣出。
- 技術面弱勢：現價低於 MA20、MA50、MA200，距 52 週高點 -34.9%；Beta 2.57，ATR14 約 40.5 USD（占現價約 9.5%）。
- 盈餘口徑混用：trailing EPS 為 GAAP 基準，reported EPS 與 forward EPS 為 non-GAAP 或 consensus 基準，估值比較需留意口徑差異。
- 資料缺口：無 segment 營收拆分、無最新 guidance 文字、無同業實際中位數（上表為估計值）。
FUNDAMENTALS REPORT COMPLETE
