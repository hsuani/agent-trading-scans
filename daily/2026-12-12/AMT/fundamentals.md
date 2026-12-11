# Fundamentals — AMT as of 2026-12-12

## Executive summary
AMT（American Tower，電信塔 REIT）財務體質以現金流為主要支撐：TTM FCF 約 3.96B USD（FCF margin 約 36%），TTM 股利覆蓋約 1.21x；但 Net debt / EBITDA 約 4.9x、總債務約 45.3B USD（含租賃）、流動比率僅 0.35，槓桿與再融資壓力仍是主要風險。估值以 GAAP 指標計為 trailing P/E 26.5x、EV/EBITDA 19.3x、P/S 7.9x，相對一般 REIT 偏高；因 AFFO / P/FFO 資料缺失，無法做 REIT 慣用的估值校準，估值吸引力只能部分判斷。整體結論：現金流品質良好、槓桿偏高、估值偏貴，但分析師共識偏多（平均目標價 217.1 USD，較現價高約 15%）。

資料說明：本次 yfinance 端點多數走快取（cache）回退，info / fast_info 的 cached_at 為 2026-12-11 11:13 UTC；價格與技術指標 as_of 為 2026-12-10（ta 輸出）。最新財報為 2026-09-30 季（Q3 2026，於 2026-10-27 公布）；未發現晚於 2026-12-12 的財務數據，僅有已公告的除息日（2026-12-29）為未來事件。

全文金額統一以 USD 表示，單位為 B（十億美元）或 M（百萬美元）；本報告未涉及 TWD / KRW，無需換算為億。

## Revenue & profitability
**營收與成長**
- 年度營收（Operating Revenue）：2022 年 9.65B、2023 年 10.01B、2024 年 10.13B、2025 年 10.64B。
- 2022–2025 三年 CAGR 約 3.3%；2025 年 YoY 約 +5.1%。yfinance 無 2021 年完整資料，故無 5 年 CAGR。
- TTM 營收 11.01B（Q4'25 2.74B + Q1'26 2.74B + Q2'26 2.75B + Q3'26 2.79B）。
- 最新季 Q3 2026 營收 2.79B，YoY +2.5%。注意：yfinance 季報中 2025-12-31 與 2026-03-31 兩季營收同為 2,737.5M，疑似資料重複，需以公司原始財報複核。
- 業務組合：yfinance `longBusinessSummary` 僅描述為全球最大獨立電信塔 REIT 之一，擁有超過 147,000 座通訊站點，以及 CoreSite 美國資料中心網路；分區（美國 / 亞洲 / 歐洲 / 拉美 / 非洲）營收占比與分部資料 n/a。

**獲利能力**
- 毛利率（Gross Profit / Revenue）：2022 年 73.4%、2023 年 74.4%、2024 年 74.6%、2025 年 74.2%，穩定。
- 營業利益率（Operating Income / Revenue）：2022 年 30.3%、2023 年 35.3%、2024 年 45.5%、2025 年 46.3%，2024 年後明顯改善。
- 淨利率：2025 年 GAAP 淨利 2.53B（淨利率 23.8%）。TTM 淨利 3.31B，淨利率約 30.1%（與 yfinance profitMargins 0.30097 吻合）。2024 年 Net Income From Continuing Operations 為 3.26B，非持續營運項目為 -0.98B（與 2024 年 Sale of Business 2.16B 相關）。
- EPS 交叉驗證：TTM EPS 7.10 × 流通股 463.8M ≈ 3.29B，與 TTM 淨利 3.31B 誤差小於 1%，數字內部一致。
- ROE：yfinance returnOnEquity 32.96%，其分母為含非控制權益的總權益（約 10.06B USD）。若以普通股權益（Common Stock Equity 3.52B USD，Q3'26）計算，ROE 約 94%，因普通股權益極薄而失真，僅供參考。
- ROIC（估算）：2025 年 EBIT 4.40B × (1 - 稅率 13.7%) / 投入資本 40.87B ≈ 9.3%。

**GAAP 淨利波動**：季度 EPS 歷史波動大。例如 2025 年 Q2（2025-07-29 公布）EPS 0.78 相對估計 1.66 為 -53%；2026 年 Q2（2026-07-28 公布）EPS 1.87 相對估計 1.55 為 +21%。波動主要受資產減損、證券與資產處分損益影響（2025 年 Gain On Sale Of Security 為 -0.81B USD，Impairment 為 0.10B USD）。

## Cashflow & balance sheet
**現金流品質**
- 2025 年營運現金流 5.46B USD，資本支出 1.68B USD，FCF（yfinance 定義：OCF - Capex）3.78B USD，FCF margin 35.5%。
- 2025 年 FCF / 淨利 = 1.50x。TTM FCF 3.96B（OCF 5.71B - Capex 1.75B）/ TTM 淨利 3.31B = 1.20x，高於 0.9 健康門檻。
- 注意：yfinance info.freeCashflow 為 3.02B USD，與本報告以季報推算的 TTM FCF 3.96B 不同，兩者定義差異未明，下游應留意。
- REIT 慣用的 AFFO / FFO 在 yfinance 中無資料，n/a。

**資產負債表**（最新為 2026-09-30）
- 總債務（含租賃負債）：45.29B USD；其中租賃負債約 7.72B。
- 現金及約當現金：1.87B USD。
- Net debt（yfinance 定義：總債務扣除租賃後減現金）：35.71B USD（YE2025 為 35.75B）。
- Net debt / TTM normalized EBITDA（季報合計 7.32B USD）：約 4.9x；以 yfinance info.ebitda 7.08B USD 計為 5.0x。
- 利息保障倍數：2025 年 EBIT 4.40B / 利息費用 1.36B = 3.2x；Q3'26 單季為 3.5x。
- 流動比率：Q3'26 為 3.15B / 8.93B = 0.35；YE2025 為 0.40。低於 1 的主因是流動負債含一年內到期債務（Current Debt And Capital Lease Obligation 由 YE2025 的 3.97B 升至 Q3'26 的 6.01B，+51%），再融資需求值得追蹤。
- 負債 / 權益（yfinance debtToEquity 463.8%）：以總權益計約 4.6x；以普通股權益計約 12.9x。非控制權益約 6.7B USD，屬於 AMT 以外股東權益。
- 有形淨值（Tangible Book Value）為 -23.1B USD（YE2025），反映大量商譽與無形資產。

## Capital allocation & insider signal
**資本配置**
- 資本支出：2022 年 1.87B、2023 年 1.80B、2024 年 1.59B、2025 年 1.68B，呈下降後回升；yfinance 不區分維護性與成長性資本支出，n/a。
- 股利：2025 年現金股利 3.16B USD；TTM 股利 3.27B（Q4'25–Q3'26 合計）。TTM FCF / 股利 = 1.21x，覆蓋尚可。
- GAAP payout ratio 99.6%（yfinance payoutRatio），受 REIT 大額折舊影響，不宜直接解讀為股利不可持續。目前每股年化股利 7.16 USD（季 1.79 USD），殖利率 3.81%（5 年平均 3.03%）。
- 買回：2025 年買回 0.36B USD；2026 年前三季季度買回合計 0.50B USD（Q1 0.18B、Q2 0.03B、Q3 0.30B）。流通股數由 YE2025 的 466.3M 降至 Q3'26 的 464.2M。
- 負債端：2025 年淨償還債務 0.37B USD（發行 9.08B、償還 9.45B）；Q3 2026 單季發行 2.54B、償還 2.08B，債務屬滾動再融資。

**內部人交易（過去 6 個月，2026-06-12 至 2026-12-12）**
- 公開市場賣出（Sale）：3 筆，合計 1.32M USD（Font Juan Hernandez 0.11M、Dowling Ruth T 0.31M、Meyer Robert Joseph Jr 0.89M）。
- 公開市場買入（Purchase）：1 筆，Kalathur Rajesh（董事）0.50M USD。
- 淨額：-0.82M USD，占市值（87.2B USD）約 -0.00094%，規模極小，訊號意義有限。
- 不計入：股票授予（Stock Award）與禮物（Stock Gift）。
- 窗口外背景：2026 年 2–3 月 CEO / CFO / COO 行使選擇權後賣出合計約 20.8M USD（Vondran 6.3M、Noel 7.9M、Smith 6.6M），已超出 6 個月窗口，僅作背景參考。
- 內部人持股比例 0.1%（yfinance heldPercentInsiders），持股分散、以機構為主（機構持股 98.0%，機構數 2,423）。
- 前十大機構（2026-09-30 申報）合計約 42.0%：BlackRock 9.79%、Vanguard Capital 6.58%、Vanguard Portfolio 6.01%、State Street 4.79%、Geode 3.07%、Cohen & Steers 2.62%（季減 11.8%）、FMR 2.55%、Lazard 2.36%（季增 30%）、JPMorgan 2.28%（季增 19%）、Invesco 1.97%。
- 空單：Shares Short 6.64M 股，占流通股約 1.65%（float），Short Ratio 2.47 日。

## Valuation
**估值倍數**（以 2026-12-10 收盤價 188.02 USD 計）
- 市值：87.2B USD；企業價值（EV）：136.9B USD。
- Trailing P/E：26.5x（TTM EPS 7.10）；Forward P/E：26.9x（Forward EPS 7.00，較 TTM 約 -1.4%）。
- EV/EBITDA：19.3x（yfinance）；以季報推算 TTM normalized EBITDA 7.32B 計為 18.7x。
- P/S（trailing）：7.9x；P/FCF（TTM FCF 3.96B）：22.0x；以 yfinance freeCashflow 3.02B 計為 28.9x。
- P/B：24.8x（以普通股每股淨值 7.58 USD 計），因權益極薄，此倍數參考價值有限。
- PEG：5.08（yfinance pegRatio），以成長率衡量估值偏貴。
- P/AFFO / P/FFO：n/a（yfinance 無資料），無法與 REIT 同業做慣用比較。
- 與板塊比較（估計值，非 yfinance 資料）：一般 REIT / 電信塔同業 EV/EBITDA 約 18–22x、殖利率約 3%、P/S 約 8x 左右，AMT 大致落在區間內至偏高端。板塊中位數為估計，請勿作精確比較。
- 分析師：24 位覆蓋，recommendationMean 1.5（Strong Buy）；目標價平均 217.1 USD、中位數 217.0 USD、最高 260.0 USD、最低 188.0 USD（與現價相同）。平均目標價隱含上行約 15.5%。
- 價格位置：現價 188.02 USD，52 週區間 160.06–202.50 USD，距 52 週高點 -7.2%、距低點 +17.5%；Beta 0.835；ATR14 4.49 USD（約 2.4%）。
- 技術面參考（ta，as_of 2026-12-10）：MA20 185.53、MA50 183.03、MA200 178.24，價格位於三條均線之上；RSI14 54.0；MACD 0.94 高於 signal 0.58（柱狀為正）；BB %B 0.67；6 個月動能 -0.7%、12 個月 +4.7%。

## Key catalysts
- 股利：每股 1.79 USD，除息日 2026-12-29（已於 corporateActions 公告）；下次股利支付日 2027-02-01（yfinance dividendDate）。
- 最近財報：Q3 2026（2026-10-27 公布），EPS 實際 1.64 vs 估計 1.63，小幅優於預期。2026 年 Q1、Q2 與 2025 年 Q4 均明顯超預期（+17% 至 +21%）；但 2025 年 Q1、Q2 大幅低於預期（-34%、-53%），2025 年 Q3 為 +10%，歷史波動大。
- 下次財報：2027-02-23（yfinance 標示為估計日期，isEarningsDateEstimate = True），該季 EPS 預估 1.65。
- 公司指引（guidance）：yfinance 無 FY2026 / FY2027 指引數據，n/a。
- 結構性事件：2024 年出售 ATC India 業務（Sale of Business 2.16B USD，相關非持續營運損失 -0.98B）已完成；2026 年一年內到期債務升至 6.01B USD，需追蹤再融資條件與利率。
- 資料中心（CoreSite）與電信塔業務的分拆、資本回收或資產出售：yfinance 無相關公告資料，n/a。

## Metrics table
單位：USD（B = 十億美元，M = 百萬美元）。本表所有金額欄位皆為 USD，未涉及 TWD / KRW。

| Metric (USD) | Latest | YoY | Sector median (估計) | Verdict |
|---|---|---|---|---|
| 年度營收 FY2025 (B) | 10.64B | +5.1% | n/a | 穩定成長 |
| TTM 營收 (B) | 11.01B | n/a | n/a | 成長放緩 |
| 營收 3 年 CAGR 2022–2025 | 3.3% | n/a | 約 3–5%（估計） | 中等 |
| 季營收 Q3 2026 (B) | 2.79B | +2.5% | n/a | 放緩 |
| 毛利率 FY2025 | 74.2% | -0.4 pt | 約 70%（估計） | 優 |
| 營業利益率 FY2025 | 46.3% | +0.8 pt | 約 30–40%（估計） | 優 |
| 淨利率 TTM | 30.1% | n/a | 約 20–30%（估計） | 優 |
| ROE（以總權益，yfinance） | 33.0% | n/a | 約 10%（估計） | 優（分母口徑特殊） |
| ROIC（估算） | 9.3% | n/a | 約 6–8%（估計） | 中上 |
| FCF margin TTM | 36.0% | n/a | 約 20–30%（估計） | 優 |
| FCF / 淨利 TTM | 1.20x | n/a | 約 1.0x（估計） | 健康 |
| 營運現金流 TTM (B) | 5.71B | n/a | n/a | 穩定 |
| 資本支出 FY2025 (B) | 1.68B | +5.7% | n/a | 持平 |
| 總債務含租賃 Q3'26 (B) | 45.29B | +0.6% | n/a | 高 |
| 現金 Q3'26 (B) | 1.87B | -4.0% | n/a | 尚可 |
| Net debt (B) | 35.71B | +1.2% | n/a | 高 |
| Net debt / EBITDA | 4.9x | n/a | 約 5–6x（估計） | 中性偏優 |
| 利息保障倍數（EBIT / 利息）FY2025 | 3.2x | n/a | 約 3x（估計） | 偏低 |
| 流動比率 Q3'26 | 0.35 | 較 YE25 的 0.40 下降 | 約 1.0x（估計） | 弱（結構性） |
| 負債 / 權益（總權益） | 4.6x | n/a | 約 2–3x（估計） | 偏高 |
| 股利覆蓋（TTM FCF / 股利） | 1.21x | n/a | 約 1.2x（估計） | 尚可 |
| GAAP payout ratio | 99.6% | n/a | n/a | 需以 AFFO 驗證（資料缺） |
| 殖利率 | 3.81% | n/a | 約 3%（估計） | 略優 |
| 買回 FY2025 (B) | 0.36B | 由 0 增 | n/a | 小幅 |
| 內部人淨買賣 6 個月 (M) | -0.82M | n/a | n/a | 訊號中性 |
| Trailing P/E | 26.5x | n/a | 不適用（GAAP） | 偏高 |
| Forward P/E | 26.9x | n/a | n/a | 偏高 |
| EV/EBITDA | 19.3x | n/a | 約 18–22x（估計） | 中性偏高 |
| P/FCF (TTM) | 22.0x | n/a | 約 20x（估計） | 中性 |
| P/S (trailing) | 7.9x | n/a | 約 8x（估計） | 中性 |
| PEG | 5.08 | n/a | n/a | 偏貴 |
| 分析師平均目標價 | 217.1 USD（上行約 +15.5%） | n/a | n/a | 共識偏多 |

## Red flags
- 槓桿：Net debt / EBITDA 約 4.9x，利息保障 3.2x；Q3'26 利息費用較 Q4'25 增 6.3%，利率環境仍是壓力。
- 短期債務上升：一年內到期債務由 3.97B USD 增至 6.01B USD（+51%），流動比率 0.35，需檢視到期結構與再融資成本。
- 權益結構：普通股權益僅約 3.52B USD，有形淨值為 -23.1B USD；ROE 與 P/B 等指標失真，不宜單獨作為判斷依據。
- GAAP 獲利波動：季 EPS 受減損與證券處分損益影響極大（2025 年 Q2 EPS 0.78，相對估計 -53%）；Forward EPS 預估 7.00 USD 低於 TTM 7.10 USD，yfinance 盈餘年增率 -9.9%。
- 估值偏高：trailing P/E 26.5x、PEG 5.08、EV/EBITDA 19.3x；若成長放緩（Q3 營收 YoY 僅 +2.5%、淨利 YoY -10.3%），存在估值修正風險。
- 股利：GAAP payout ratio 99.6%，雖 FCF 覆蓋約 1.2x，但 AFFO 無資料，無法確認股利是否由 REIT 核心營運現金流充分覆蓋。
- 資料品質：季報營收於 2025-12-31 與 2026-03-31 重複（2,737.5M）；yfinance FCF（3.02B）與本報告推算 TTM FCF（3.96B）差異約 0.94B USD；FFO / AFFO / 指引 / 分部資料缺失；本次以快取資料為主，需在下游複核。
- 持股集中：前十大機構合計約 42%，Cohen & Steers 季減 11.8%，屬機構調倉行為，需留意大宗賣壓。
- 內部人交易：6 個月內淨賣出 0.82M USD（規模小），但 2026 年初 CEO / CFO / COO 大額選擇權行使後賣出（合計約 20.8M USD），需留意行政團隊持續減持的趨勢。

FUNDAMENTALS REPORT COMPLETE
