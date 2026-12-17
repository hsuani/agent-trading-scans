# Fundamentals — QUBT as of 2026-12-17

## Executive summary
QUBT (Quantum Computing Inc.) 財務體質的流動性與資產面很強: Q3 FY2026 (2026-09-30) 現金及短期投資 901.6M USD、總負債 47.7M USD、總債務 24.7M USD, 淨現金約 876.9M USD, 股價 5.05 USD 約為每股淨值 6.96 USD 的 0.73x (P/B 0.73)。然而獲利面與現金流極弱: TTM 營收 18.9M USD、營業虧損 -94.4M USD、淨虧損 -32.5M USD、TTM FCF -61.1M USD, 毛利率已轉負 (TTM -8.2%), 且 2025 年底至 2026 年 9 月股本增加約 21%。估值方面, 以營收計 P/S 60.5x、EV/Revenue 約 14.2x, 以 EBITDA、P/E 計皆為負值 (n/m), 估值是否具吸引力高度取決於對未來營收放量與毛利轉正的假設, 現有財報無法直接支持。

資料說明: 本報告使用 yf CLI 快取 (source: cache), 並以季報為主要依據。所有 USD 金額以 M (百萬美元) 或 B (十億美元) 標示。

## Revenue & profitability (單位: USD M)

**營收與成長**
- 年度營收 (Operating Revenue): FY2022 0.136M, FY2023 0.358M, FY2024 0.373M, FY2025 0.682M。FY2025 YoY 約 +82.8%。
- 3 年 CAGR (FY2022→FY2025) 約 71.1%; 2 年 CAGR (FY2023→FY2025) 約 38.0%。營收基數極小, 高成長率的參考價值有限。
- 季度營收加速明顯: Q4 FY2025 0.198M、Q1 FY2026 3.691M、Q2 FY2026 5.551M、Q3 FY2026 9.500M。Q3 FY2026 對 Q3 FY2025 (0.384M) 為 +2374% (即 yfinance `revenueGrowth` 欄位 23.74 所指, 非一般百分比)。
- TTM 營收 18.94M (= 0.198 + 3.691 + 5.551 + 9.500, 與 info.totalRevenue 吻合)。
- 分部營收: 工具無分部資料; longBusinessSummary 列出量子電腦 (EQC、Emucore、Neurawave)、LiDAR、量子光學感測與量子網路等產品線, 但未提供各產品線營收占比 → DATA_UNAVAILABLE。

**獲利能力**
- 毛利 (Gross Profit): FY2022 0.075M (55.1%)、FY2023 0.162M (45.3%)、FY2024 0.112M (30.0%)、FY2025 0.067M (9.8%)。毛利率連年下滑。
- 季度毛利率: Q4 FY2025 -49.5%、Q1 FY2026 -19.5%、Q2 FY2026 -21.0%、Q3 FY2026 +4.5% (毛利 0.428M)。Q3 出現轉正, 但單季數字尚不足以判斷趨勢。Q3 營業成本 (Cost of Revenue) 9.072M 幾乎等於營收 9.500M。
- 營業損失 (Operating Income): FY2024 -25.9M、FY2025 -51.1M (YoY 惡化約 97%)。季度: Q4 FY2025 -22.2M、Q1 FY2026 -20.6M、Q2 FY2026 -23.0M、Q3 FY2026 -28.6M。TTM -94.4M。
- 營業利益率 TTM 約 -498% (計算值); info.operatingMargins 為 -4.544 (即 -454%), 兩者定義不同, 以季報加總為準。
- 營業費用持續上升: Q3 FY2026 研發 (R&D) 8.3M、SG&A 20.7M (其中行銷 5.3M、G&A 15.4M), Q3 SG&A 較 Q2 增加約 54%。
- 淨利: FY2024 -68.5M、FY2025 -18.7M。FY2025 淨虧損較小主要因為利息收入 (FY2025 利息收入 20.7M) 與證券處分利得 (Other Income 11.75M) 抵銷部分營業虧損。TTM 淨利 -32.5M, 淨利率約 -172% (與 info.profitMargins -1.716 吻合)。
- 季度淨利: Q4 FY2025 -1.6M、Q1 FY2026 -4.1M、Q2 FY2026 -11.8M、Q3 FY2026 -15.1M。淨虧損隨營運費用擴張而放大, 利息收入 (Q3 FY2026 約 13.0M) 仍未能抵銷。
- ROE: 以 TTM 淨利 / Q3 FY2026 股東權益 (1,579.8M) 計算約 -2.1%; info.returnOnEquity 為 -0.026 (分母或期間定義不同)。
- ROIC (估算): TTM 營業利益 / (股東權益 + 總債務 - 現金) = -94.4 / 702.8 ≈ -13.4%。此為本報告自行估算, 非 yfinance 欄位。
- EPS: info.trailingEps -0.13、forwardEps -0.307 (即 epsForward)、epsCurrentYear -0.267。以 Q3 FY2026 淨利 -15.1M 除以流通股數 226.9M 約為 -0.067, 與季度 EPS 表 (Q3 FY2026 Reported EPS -0.06) 相近。

## Cashflow & balance sheet (單位: USD M)

**現金流品質**
- 營業現金流 (OCF): FY2022 -15.4、FY2023 -18.3、FY2024 -16.2、FY2025 -30.3。
- 資本支出 (Capex): FY2025 -6.7, TTM 約 -15.1 (Q4 FY2025 -1.2、Q1 FY2026 -1.8、Q2 FY2026 -2.7、Q3 FY2026 -9.4)。Q3 資本支出大幅增加, 為 2026 年最新一季的新動向。
- 自由現金流 (FCF = OCF + Capex): FY2025 -37.0M; TTM 約 -61.1M (OCF TTM -46.0M 與 info.operatingCashflow 吻合; info.freeCashflow 為 -62.4M, 與季報加總差約 1.3M)。
- FCF margin TTM: 約 -323%。FCF / 淨利比值不適用 (兩者皆為負值)。依 OCF 加總, 現金流為負且 Q3 FY2026 OCF -11.7M、FCF -21.2M 較前季惡化。
- 股票型薪酬 (SBC): FY2025 8.7M, Q3 FY2026 2.1M; 非現金費用對 OCF 有一定墊高效果。

**資產負債表 (Q3 FY2026, 2026-09-30)**
- 現金及短期投資: 901.6M (較 2025-12-31 的 1,117.3M 減少約 215.7M, 9 個月降幅 -19.3%)。
- 總債務 (Total Debt): 24.7M (較 2025-12-31 的 1.8M 明顯上升; 季報 Total Debt 於 Q2 FY2026 為 21.1M, Q1 FY2026 為 3.7M)。債務增加來源工具未揭露 → 需後續確認。
- 淨現金 (Cash - Total Debt): 約 876.9M。
- 流動比率 (Current Ratio): 934.4 / 17.5 ≈ 53.4x (與 info.currentRatio 53.365 吻合), 短期償債壓力極低。
- 負債/股東權益 (D/E): 約 1.6% (24.7 / 1,579.8)。注意 info.debtToEquity 為 1.729, 單位為百分比 (即 1.73%), 非 173%。
- 總資產 1,627.5M、股東權益 1,579.8M、總負債 47.7M。股東權益於 Q4 FY2025 因股權募資由 877.9M 跳升至 1,598.3M。
- 累積虧損 (Retained Earnings): -250.1M (Q3 FY2026), 較 2025-12-31 的 -219.2M 持續擴大。
- 商譽與無形資產 (年報): 2.1M (FY2025) — 規模小, 商譽減損風險低。

## Capital allocation & insider signal

**資本配置**
- 股利: 無 (info.dividendYield 0.0, trailingAnnualDividendRate 0.0; 近三年現金股利僅 FY2023 0.865M、FY2024 0.215M, FY2025 為 0)。
- 庫藏股: FY2025 0、FY2024 -4.1M (報表欄位 Repurchase Of Capital Stock, 性質未明), Q1–Q3 FY2026 無資料或 0。
- 股權募資是主要資金來源: FY2025 Issuance of Capital Stock 1,475.1M (Q3 FY2025 474.9M、Q4 FY2025 718.6M), FY2024 106.8M, FY2023 24.7M。
- 股本擴張: 流通股數由 2025-09-30 的 186.9M 增至 2026-09-30 的 226.9M, 增加約 21.4%; 2026 年 Q1–Q3 季度股本續有增加但幅度漸緩 (Q3 FY2026 Issuance of Stock 0.355M)。
- 投資活動: FY2025 投資活動現金流 -788.3M, 顯示大規模資金轉為短期投資 (cash & equivalents 與 short-term investments 分列造成的報表調整, 需留意)。
- 資本支出: 年度 FY2022–FY2025 由 0.87M 增至 6.69M; 2026 年 Q3 單季 9.4M, 為近期明顯上升。

**內部人交易 (過去 6 個月: 2026-06-17 至 2026-12-17)**
- 公開市場買入: 無紀錄。
- 公開市場賣出: 過去 6 個月無紀錄。
- 唯一的 6 個月內紀錄為 CEO HUANG YUPING 於 2026-08-20 的獎勵授予 / 衍生性證券轉換 (共 584,897 股, 紀錄內價格顯示 8.95 與 8.14 USD, 名目價值約 4.8M–5.2M USD), 性質為薪酬相關, 並非市場買賣; 同一日紀錄重複出現 4 筆, 實際股數 (是否重複計算) 無法由工具確認。
- 近期其他紀錄: 2026-05-28 CEO、COO、CPO 股票獎勵 (價格 0); 2026-04-13 五位董事獲股票獎勵 (每位 22,123 股, 價格 6.78); 2026-03-10/11 General Counsel ROBERTS 轉換 400,000 股 (03-10) 與賣出 78,262 股 (03-11, 7.85 USD, 約 0.61M USD)。
- 歷史大額賣出 (2025): CEO HUANG YUPING 於 2025-09-04 以 14.42 USD 賣出 1,000,000 股 (約 14.4M USD); CFO BOEHMLER 於 2025-06-11/12 共約 318,886 股 (約 5.5M USD); 董事 TURMELLE 於 2025-06-09 賣出 200,986 股 (約 2.8M USD)。
- 市值相對規模: 2025-09 CEO 單筆賣出約為市值 (1,146M USD) 的 1.3%; 過去 6 個月無可量化的淨賣出 / 淨買入金額。
- 內部人持股比例 (heldPercentInsiders): 12.1%。
- 解讀: 近半年內部人以獎勵與轉換為主, 無明顯公開市場賣壓或買進訊號; 2025 年的大額賣出發生在股價 14–16 USD 區間, 目前股價 5.05 USD 已低於該區間。

## Valuation (股價 5.05 USD, 市值 1,146.0M USD; 股價為 2026-12-16 收盤附近資料)

- 市值: 1,146.0M USD (= 5.05 × 226.93M 股, 與 info.marketCap 1,146,005,376 吻合)。
- 企業價值 (EV): 約 269–272M USD (依 Q3 FY2026 總債務 24.7M 計為 269.1M; info.enterpriseValue 271.7M 使用 27.3M 債務)。
- P/E (trailing): 負值, n/m。P/E (forward): -16.5x (依 forwardEps -0.307), n/m。
- EV/Revenue (TTM): 約 14.2–14.3x。
- EV/EBITDA: 以營業 EBITDA (營業利益 -94.4 + D&A 12.7 = -81.7M) 計為負值, n/m。info.enterpriseToEbitda -3.6 所用 EBITDA (-75.0M) 因包含利息收入, 不宜作為估值依據。
- P/S (TTM): 60.5x。
- P/FCF: 負值 (TTM FCF -61.1M), n/m。
- P/B: 0.73x (每股淨值 6.96 USD)。股價低於淨資產 (但淨資產大部分為現金)。
- 同業中位數 (sector median): DATA_UNAVAILABLE — 工具未提供量子電腦同業的估值中位數, 無法比較。
- 技術位置 (供參考): 52 週區間 3.98–14.45 USD, 現價 5.05 USD 位於區間低段; 50 日均線 5.97、200 日均線 8.10, 股價位於兩條均線之下。Beta 3.98。
- 分析師 (6 位): 目標價 最低 10.0 / 平均 16.67 / 中位 16.0 / 最高 24.0 USD, recommendationMean 1.67 (評等 buy)。目標價中位數較現價約高 217%, 但分析師資料可能滯後。

## Key catalysts
- 上一季財報: 2026-11-09 (Q3 FY2026), 報告 EPS -0.06 (Yahoo 估計 -0.06, 表內 Surprise 欄位顯示 -8.0%, 與估計值相同的數字之間存在定義差異)。
- 下一次財報: 2027-03-01 (yfinance 標示 isEarningsDateEstimate = True, 為估計日期; 估計 EPS -0.08)。
- 營收動能: Q3 FY2026 營收 9.5M 創下新高, 毛利在近五季資料中首次轉正 (0.4M), 是否持續為下一季關鍵觀察點。
- 現金消耗: Q3 FY2026 FCF -21.2M, 若維持該季速度 (年化約 -84.6M), 以目前現金 901.6M 計算約可支撐 10.7 年; 但資本支出與營運費用仍在上升, 實際消耗速度需以後續季報為準。
- 股本稀釋: 2026 年股本持續增加 (流通股 226.9M, 較 2025-09 增加 21.4%), 後續募資與稀釋風險仍在。
- 空頭部位: sharesShort 69.3M, 占流通股約 30.6% (shortPercentOfFloat 34.5%), shortRatio 8.5 天 (截至 2026-11-30 資料)。
- 分部與產品: 工具未提供分部營收, 無法判斷 EQC、LiDAR、量子感測各自貢獻。DATA_UNAVAILABLE。
- 公司治理: info.overallRisk 9 (滿分 10), auditRisk 10、compensationRisk 10 (Yahoo 治理評分, 數值越高風險越大)。

## Metrics table

單位: 營收、獲利、現金流、資產、市值、EV 以 USD M (百萬美元) 表示; 市值 USD B 為 1.146B。金額以 USD 計, 不涉及 億 換算。

| Metric | Latest (單位 / 期間) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD M, FY2025) | 0.682 | +82.8% | DATA_UNAVAILABLE | 成長快但基數極小 |
| 營收 (USD M, Q3 FY2026) | 9.500 | +2374% (vs Q3 FY2025 0.384) | DATA_UNAVAILABLE | 營收動能明顯, 但基數低 |
| 營收 TTM (USD M) | 18.94 | n/a | DATA_UNAVAILABLE | 規模仍小 |
| 毛利率 (Q3 FY2026) | +4.5% | 由 FY2025 Q4 的 -49.5% 轉正 | DATA_UNAVAILABLE | 首次轉正, 待確認 |
| 毛利率 (FY2025) | 9.8% | 由 FY2024 30.0% 下降 | DATA_UNAVAILABLE | 轉弱 |
| 營業利益率 (TTM, 計算) | -498% | n/a | DATA_UNAVAILABLE | 極弱 |
| 淨利率 (TTM) | -172% | n/a | DATA_UNAVAILABLE | 極弱 |
| 淨利 (USD M, TTM) | -32.5 | n/a | DATA_UNAVAILABLE | 虧損擴大 |
| ROE (TTM, 計算) | -2.1% | n/a | DATA_UNAVAILABLE | 負值 |
| ROIC (TTM, 估算) | -13.4% | n/a | DATA_UNAVAILABLE | 負值 |
| 營業現金流 (USD M, TTM) | -46.0 | n/a | DATA_UNAVAILABLE | 持續流出 |
| 自由現金流 (USD M, TTM) | -61.1 | n/a | DATA_UNAVAILABLE | 持續流出 |
| FCF margin (TTM) | -323% | n/a | DATA_UNAVAILABLE | 極弱 |
| FCF / 淨利 | n/m (兩者皆為負) | n/a | DATA_UNAVAILABLE | 不適用 |
| 現金及短期投資 (USD M, 2026-09-30) | 901.6 | 較 2025-12-31 減少 215.7 | DATA_UNAVAILABLE | 資產面強 |
| 總債務 (USD M, 2026-09-30) | 24.7 | 較 2025-12-31 的 1.8 增加 | DATA_UNAVAILABLE | 低, 但上升中 |
| 淨現金 (USD M, 2026-09-30) | 876.9 | n/a | DATA_UNAVAILABLE | 強 |
| 流動比率 (x) | 53.4 | n/a | DATA_UNAVAILABLE | 極強 |
| D/E (計算) | 1.6% | n/a | DATA_UNAVAILABLE | 極低 |
| 股東權益 (USD M, 2026-09-30) | 1,579.8 | 較 2025-09-30 的 877.9 增加 | DATA_UNAVAILABLE | 主要來自股權募資 |
| 流通股數 (M 股) | 226.9 | +21.4% (vs 2025-09-30 186.9) | DATA_UNAVAILABLE | 稀釋明顯 |
| 資本支出 (USD M, TTM) | -15.1 | Q3 單季 -9.4, 較前季大增 | DATA_UNAVAILABLE | 支出上升 |
| 股利 / 庫藏股 | 0 / FY2025 無 | n/a | DATA_UNAVAILABLE | 無股東回報 |
| 內部人淨買賣 (6 個月) | 無公開市場交易; 2026-08-20 CEO 獎勵 / 轉換 584,897 股 | n/a | DATA_UNAVAILABLE | 中性 |
| 內部人持股 | 12.1% | n/a | DATA_UNAVAILABLE | 持股比例高 |
| 市值 (USD B) | 1.146 | n/a | DATA_UNAVAILABLE | 小型股 |
| EV (USD M) | 269–272 | n/a | DATA_UNAVAILABLE | 小於市值 (淨現金) |
| P/E (trailing) | n/m (負值) | n/a | DATA_UNAVAILABLE | 無法評估 |
| P/E (forward) | -16.5x (n/m) | n/a | DATA_UNAVAILABLE | 無法評估 |
| EV/Revenue (TTM) | 14.2–14.3x | n/a | DATA_UNAVAILABLE | 極高 |
| EV/EBITDA | n/m (負值) | n/a | DATA_UNAVAILABLE | 無法評估 |
| P/S (TTM) | 60.5x | n/a | DATA_UNAVAILABLE | 極高 |
| P/FCF | n/m (負值) | n/a | DATA_UNAVAILABLE | 無法評估 |
| P/B | 0.73x | n/a | DATA_UNAVAILABLE | 低於淨值 |
| Beta | 3.98 | n/a | DATA_UNAVAILABLE | 波動極高 |
| 空頭占流通股 | 34.5% (69.3M 股) | 空單量較前月微增 | DATA_UNAVAILABLE | 空頭擁擠 |

## Red flags
- 獲利與現金流全面為負: TTM 營業利益 -94.4M USD、淨利 -32.5M USD、FCF -61.1M USD; 營業虧損於 FY2025 年增約 97%, 且 2026 年季度營業虧損逐季擴大 (Q1 -20.6M → Q3 -28.6M)。
- 毛利率連年下滑並於 2025 年 Q4 至 2026 年 Q2 為負: 毛利由 FY2022 的 55.1% 降至 FY2025 的 9.8%; Q3 FY2026 轉正至 4.5%, 但僅為單季, 且營業成本幾乎等於營收。
- 股本稀釋: 流通股 2025-09 至 2026-09 增加 21.4%, 以股權募資支應營運, FY2025 股權募資 1,475.1M USD。
- 現金快速減少: 9 個月內現金及短期投資減少 215.7M USD (19.3%), 且 Q3 FY2026 單季資本支出大增至 9.4M USD。
- 總債務於 2026 年明顯上升: 由 2025-12-31 的 1.8M 增至 2026-09-30 的 24.7M, 來源與條款工具無法揭露, 需確認。
- 累積虧損擴大: Retained Earnings 由 -219.2M (2025-12-31) 降至 -250.1M (2026-09-30)。
- 估值與基本面脫節: P/S 60.5x、EV/Revenue 約 14.2x, 而股價 5.05 USD 仍低於 200 日均線 8.10 USD, 且僅為 52 週高點 14.45 USD 的約 35%, 反映市場對營收放量能否轉為獲利的高度不確定。
- 空頭擁擠: 空單占流通股 34.5%, shortRatio 8.5 天, Beta 3.98, 股價波動風險高。
- 治理風險評分高: Yahoo overallRisk 9 (滿分 10)、auditRisk 10、compensationRisk 10。
- 資料品質問題 (需下游注意):
  1. 年度資產負債表 (balance_sheet) 欄位日期為 FYE 2025-09-30, 且股數 (15.3M) 與季報 (186.9M) 不一致, 本報告以季報為準, 年報 BS 數字未採用。
  2. info.enterpriseToEbitda -3.6 所用 EBITDA (-75.0M) 含利息收入, 與營業 EBITDA (-81.7M) 定義不同。
  3. info.debtToEquity 1.729 為百分比單位, 實際為約 1.7%。
  4. info.revenueGrowth 23.74 為 Q3 單季 YoY (+2374%), 非年度成長率。
  5. info.operatingMargins -4.544 與季報加總 -4.98 不同, 定義差異。
  6. info.trailingEps -0.13 與季報淨利 / 股數推估值不完全一致。
  7. 分部營收、同業估值中位數、5 年以上歷史資料均不可得 → DATA_UNAVAILABLE。
  8. 資料時間: 價格快取時間戳為 2026-12-17 12:53 UTC, regularMarketTime 為 2026-12-16; 無 2026-12-17 之後的財務數據。

FUNDAMENTALS REPORT COMPLETE
