# Fundamentals — NEE as of 2026-12-01

資料時點：價格為 repo cache（2026-11-30 19:01 UTC，regularMarketTime 2026-11-30）；財報為最新已揭露季度 2026-09-30（Q3 2026）與 FY2025 年報。未使用任何 2026-12-01 之後的資料。單位：USD，以 B（十億美元）與 M（百萬美元）標示，未混用億。

## Executive summary
NEE 財務體質偏槓桿且現金轉換偏弱：TTM FCF 為 USD 4.09B，僅覆蓋股利 0.80x，淨負債 USD 108.4B（淨負債/TTM EBITDA 約 6.4x），流動比率 0.53。GAAP 獲利在 Q3 2026 受約 USD 2.9B 非現金投資證券利得推升，改以 adjusted TTM EPS 4.02 計算，P/E 約 21.1x、forward P/E 19.4x，相對公用事業估計中位數為溢價（P/E、EV/EBITDA 皆高於估計區間），估值不便宜但也無明顯過熱訊號。分析師平均評級為 Buy（目標均價 USD 94.31，較現價 +11.1%），近六個月內部人僅一筆小額賣出、無公開市場買進。

## Revenue & profitability
**營收趨勢（USD B）**

| 期間 | 營收 | YoY |
|---|---|---|
| FY2022 | 20.96 | n/a |
| FY2023 | 28.11 | +34.2% |
| FY2024 | 24.75 | -12.0% |
| FY2025 | 27.41 | +10.7% |
| TTM（至 Q3 2026） | 28.83 | n/a |

- 3 年 CAGR（FY2022 至 FY2025）為 +9.4%。資料僅有 FY2022 起，無 FY2021 以前數字，無法計算 5 年 CAGR。
- 最新季 Q3 2026 營收 USD 8.09B，YoY +1.6%（vs Q3 2025 USD 7.97B），與 Yahoo info `revenueGrowth` 0.016 一致。成長已明顯減速（FY2025 為 +10.7%）。
- 2023 年 +34.2%、2024 年 -12.0% 的波動未在資料中找到解釋。
- 分部營收：info 僅描述 FPL（佛州電力）與 NEER（NextEra Energy Resources）兩大部門，未提供分部營收與獲利拆分。**分部營收組合：DATA_UNAVAILABLE**。

**獲利率**

| 年度 | 毛利率 | 營業利益率 | 淨利率（歸屬母公司） | EBITDA 利益率 |
|---|---|---|---|---|
| FY2022 | 48.4% | 17.0% | 19.8% | 43.9% |
| FY2023 | 63.9% | 35.0% | 26.0% | 59.6% |
| FY2024 | 60.1% | 28.8% | 28.1% | 56.7% |
| FY2025 | 62.3% | 29.3% | 24.9% | 58.5% |
| TTM（至 Q3 2026） | 60.2% | 30.0%（Yahoo） | 40.4%（含非現金利得，失真） | 58.5% |

- 毛利率（Gross Profit = 營收 − Cost of Revenue）對公用事業意義有限，僅供趨勢參考。
- 淨利率 TTM 40.4% 明顯高於 FY2025 的 24.9%，原因為 Q3 2026 GAAP 淨利 USD 4.78B（淨利率 59%）含大額非現金利得，見下方 Red flags。
- ROE：Yahoo TTM 14.1%；以 FY2025 淨利 USD 6.84B / 股東權益 USD 54.6B 計算為 12.5%。
- ROIC（自行估算）：FY2025 EBIT USD 9.10B × (1 − 25.57% 稅率) / 期末 Invested Capital USD 150.2B ≈ 4.5%（平均 IC 計算約 4.8%）。明顯低於一般公用事業 WACC 估計（約 6–7%，為估計值）。

**EPS**
- FY2025 GAAP Diluted EPS 3.28（淨利 USD 6.84B / 稀釋股數 2,083M，驗算一致）。
- TTM GAAP EPS 5.55（Q4'25 0.73 + Q1'26 1.04 + Q2'26 1.50 + Q3'26 2.28）。
- TTM adjusted EPS 4.02（Yahoo `earnings_dates` 之 Reported EPS：Q4'25 0.54、Q1'26 1.09、Q2'26 1.15、Q3'26 1.24，合計 4.02，與 info `epsCurrentYear` 4.02 一致）。

## Cashflow & balance sheet
**現金流（USD B）**

| 年度 | OCF | Capex | FCF（OCF − Capex） | 股利支付 | FCF/NI | FCF margin |
|---|---|---|---|---|---|---|
| FY2022 | 8.26 | 9.74 | -1.48 | 3.35 | n/m | -7.1% |
| FY2023 | 11.30 | 9.55 | 1.75 | 3.78 | 0.24 | 6.2% |
| FY2024 | 13.26 | 8.51 | 4.75 | 4.24 | 0.68 | 19.2% |
| FY2025 | 12.49 | 9.27 | 3.21 | 4.68 | 0.47 | 11.7% |
| TTM（至 Q3 2026） | 14.82 | 10.73 | 4.09 | 5.09 | 0.35 | 14.2% |

- FCF/NI 在 FY2025 為 0.47、TTM 為 0.35，均低於 0.9 健康門檻，現金轉換偏弱，主因為 FY2025 資本支出 USD 9.27B 占 OCF USD 12.49B 約 74%，吞噬大部分營運現金流。
- OCF FY2025 YoY -5.8%；Capex FY2025 YoY +8.9%。
- **Yahoo info `freeCashflow` 為 USD -21.21B，與季度現金流加總得出的 TTM FCF USD +4.09B 不一致**。本報告採用季度加總與年報推算值，不採用 info 欄位（見 Red flags）。

**資產負債表（Q3 2026，2026-09-30，USD B）**

| 項目 | 2025-12-31 | 2026-09-30 | 變化 |
|---|---|---|---|
| Total Debt | 95.62 | 113.93 | +19.2% |
| 其中 Long-term Debt | 89.56 | 97.13 | +8.5% |
| 其中 Current Debt | 6.06 | 16.81 | +177% |
| Cash | 2.81 | 5.58 | +98% |
| Net Debt | 92.81 | 108.35 | +16.8% |
| Common Stock Equity | 54.61 | 61.50 | +12.6% |
| Total Equity（含 NCI） | 66.48 | 74.34 | +11.8% |
| Non-controlling Interest | 11.87 | 12.84 | +8.2% |
| Current Assets | 13.58 | 18.59 | |
| Current Liabilities | 22.82 | 35.14 | |

- 流動比率（Current Ratio）0.53；Quick Ratio 0.35（Yahoo）；Working Capital USD -16.55B。
- Debt/Equity：Yahoo 定義（含 NCI）為 153%；僅以普通股權益計為 185%。
- 淨負債 / TTM EBITDA（季度加總 USD 16.86B）約 6.4x；以 FY2025 EBITDA USD 16.04B 計為 5.8x（以 Q3 2026 淨負債 / FY2025 EBITDA 計）。
- 利息保障倍數：FY2025 EBIT / Interest Expense = 9.10 / 4.57 = 2.0x。FY2025 利息費用 USD 4.57B，較 FY2024 USD 2.24B 增加 +104.6%。
- 現金部位 USD 5.58B（Q3 2026）。
- 資本支出累積：Construction in Progress 由 USD 24.56B（YE25）增至 USD 34.74B（+41.5%）；Net PPE 由 USD 156.2B 增至 USD 177.1B（+13.4%），顯示大型建設案仍在擴張，對未來折舊與融資需求形成壓力。

## Capital allocation & insider signal
**資本配置**
- Capex 趨勢：FY2022 9.74B → FY2023 9.55B → FY2024 8.51B → FY2025 9.27B（FY2025 +8.9% YoY）。
- 股利：年化 DPS USD 2.49（季股 USD 0.623），殖利率 2.93%（5 年平均 2.52%）。股利支付 FY2022 USD 3.35B → FY2025 USD 4.68B，CAGR +11.8%；FY2025 YoY +10.5%。
- 股利覆蓋：FCF 對股利覆蓋率 FY2025 0.69x、TTM 0.80x，**股利未被自由現金流覆蓋**，缺口由債務與股權籌資支應。以 adjusted EPS 計的 payout ratio 為 62%；以 GAAP TTM EPS 計為 45%（Yahoo payoutRatio 0.4389）。
- 買回：現金流量表 FY2022–FY2025 及季度資料中均無 Repurchase 科目，**買回：無（資料中無買回現金流）**。
- 股權稀釋：FY2025 發行股票現金收入 USD 2.04B；稀釋股數由 FY2024 2,059M 增至 FY2025 2,083M（+1.3%）；Q3 2026 基本股數 2,097M。
- 籌資結構：FY2025 淨債務發行 USD 13.72B（Net Issuance Payments of Debt）。

**內部人交易（以 2026-12-01 為基準）**
- 近 6 個月（2026-06-01 起）：1 筆賣出，CFO Michael Dunne，2026-11-02，6,888 股，USD 0.585M（每股 USD 85.00）。公開市場買進：0 筆。
- 近 6 個月賣出金額占市值（USD 178.0B）約 0.0003%，訊號強度極低。
- 近 12 個月（2025-12-01 起）：11 筆賣出，合計 218,757 股，USD 19.48M。其中 CEO John Ketchum 於 2026-02-09 以 99,603 股、USD 8.90M 賣出（先行權證轉換，履約價區間 USD 27.92–31.72）；Charles Sieving 於 2026-02-04 賣出 30,000 股、USD 2.70M（履約價 USD 45.65）。2026 年 2–3 月多數交易屬「選擇權轉換後賣出」，非主動減持，但仍屬淨賣出。
- 近 12 個月公開市場買進：0 筆。
- 內部人持股占比 0.25%（Yahoo `heldPercentInsiders` 0.00254）。

**機構持股（major_holders / inst_holders）**
- 機構持股 87.8%，機構數 3,792。
- 前四大：BlackRock 9.45%（198.2M 股，QoQ +6.1%）、Vanguard Capital Management 6.51%、State Street 5.90%、JPMorgan 5.71%（皆為 2026-09-30 申報）。

## Valuation
**現價與市值**
- 現價 USD 84.885（前收 USD 84.95）；52 週區間 USD 74.41–98.75；50 日均線 USD 81.24；200 日均線 USD 87.16（現價低於 200 日均線、高於 50 日均線）。
- 市值 USD 178.0B（流通股 2,097.3M × USD 84.885，驗算一致）；企業價值 EV USD 299.4B（含 NCI）。

**倍數**

| 指標 | 數值 | 計算依據 |
|---|---|---|
| P/E（GAAP TTM） | 15.3x | 84.885 / 5.55 |
| P/E（adjusted TTM） | 21.1x | 84.885 / 4.02 |
| Forward P/E | 19.4x | 84.885 / forward EPS 4.38 |
| PEG | 0.43 | Yahoo |
| P/S（TTM） | 6.2x | 市值 178.0B / 營收 28.83B |
| P/B | 2.9x | 84.885 / BVPS 29.32 |
| EV/EBITDA（TTM，季度加總 EBITDA 16.86B） | 17.8x | 299.4B / 16.86B |
| EV/EBITDA（FY2025 EBITDA 16.04B） | 18.7x | 299.4B / 16.04B |
| EV/EBITDA（Yahoo info，EBITDA 13.40B） | 22.3x | 僅供參考，與季度加總不一致，不採用 |
| P/FCF（TTM） | 43.5x | 市值 178.0B / TTM FCF 4.09B |
| P/FCF（FY2025） | 55.4x | 市值 178.0B / FY2025 FCF 3.21B |

- 估值比較：公用事業（regulated electric）同業中位數為估計值，**非本次資料提供**，僅列為參考：P/E 約 17–19x、forward P/E 約 16–18x、EV/EBITDA 約 11–13x、P/S 約 2.5–3.5x、股息殖利率約 3.5%、D/E（含 NCI）約 1.3–1.6x。以上數字依一般市場經驗估計，請勿視為實際數據。
- 相對估計中位數：NEE 在 P/E 與 EV/EBITDA 均為溢價，股息殖利率低於估計中位數。PEG 0.43 顯示以盈餘成長率計價偏低，但該成長率來自 GAAP / adjusted EPS 的快速回升，持續性待驗證。

**分析師評價（Yahoo recommendations / info）**
- 評級分布（0m）：Strong Buy 2、Buy 12、Hold 7、Sell 1、Strong Sell 0；平均評級 1.91（Buy）。
- 目標價：平均 USD 94.31（+11.1%）、中位數 USD 99.00（+16.6%）、最高 USD 117.00（+37.8%）、最低 USD 56.00（-34.0%）。
- 分析師人數：info `numberOfAnalystOpinions` 為 19，評級分布加總為 22，兩者口徑不一致（見 Data notes）。

## Key catalysts
- 上次財報：2026-10-21，Q3 2026 adjusted EPS USD 1.24，優於估計 USD 1.19（+4.2%）。前一季 2026-07-24 adjusted EPS USD 1.15，優於估計 USD 1.11（+3.7%）。
- 下次財報：2027-01-27（Yahoo `isEarningsDateEstimate` = true，為估計日期）；Q4 2026 adjusted EPS 估計 USD 0.57（去年同季實際 USD 0.54）。
- 股利：除息日 2026-11-27（已過）；發放日 2026-12-15（排程日期）。
- 管理層指引（guidance）：工具輸出無 guidance 欄位，**DATA_UNAVAILABLE**。
- 分部轉變：FPL 與 NEER 分部營收/獲利拆分 **DATA_UNAVAILABLE**；僅能由 CIP 與 Net PPE 快速成長推論資本投入重心仍偏向建設期。
- 利息費用趨勢：FY2025 利息費用 +104.6%，後續利率與再融資條件為重要觀察點。
- 內部人與機構：無內部人公開市場買進，前四大機構持股仍在增加（BlackRock QoQ +6.1%）。

## Metrics table
單位：USD B（十億美元）除非另註明。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（TTM，至 Q3 2026） | 28.83 | Q3 YoY +1.6%（FY2025 +10.7%） | n/a（估計成長約 3–6%） | 成長減速 |
| 3Y CAGR 營收（FY22–FY25） | +9.4% | n/a | 約 4–6%（估計） | 中性 |
| 毛利率（TTM） | 60.2% | 不適用 | n/a | 僅供參考 |
| 營業利益率（TTM，Yahoo） | 30.0% | FY2025 29.3% | 約 25–30%（估計） | 中性偏正 |
| 淨利率（FY2025，歸屬母公司） | 24.9% | FY2024 28.1%（-3.2pp） | 約 10–15%（估計） | 優於同業估計 |
| 淨利率（TTM，含非現金利得） | 40.4% | n/a | n/a | 失真，不採用 |
| ROE（Yahoo TTM） | 14.1% | FY2025 計算 12.5% | 約 9–11%（估計） | 優於估計 |
| ROIC（FY2025，自行估算） | 約 4.5% | n/a | 約 5–6%（估計） | 偏弱 |
| FCF（TTM） | 4.09 | FY2025 3.21（vs FY2024 4.75，-32%） | n/a | 偏弱 |
| FCF/NI（TTM） | 0.35 | FY2025 0.47 | >0.9 為健康 | 不健康 |
| FCF 對股利覆蓋（TTM） | 0.80x | FY2025 0.69x | 約 0.8–1.0x（估計） | 不足 |
| 淨負債（Q3 2026） | 108.35 | +16.8%（自 YE25） | n/a | 上升 |
| 淨負債 / TTM EBITDA | 6.4x | n/a | 約 5–6x（估計） | 偏高 |
| Debt/Equity（含 NCI，Yahoo） | 153% | n/a | 約 130–160%（估計） | 中性偏高 |
| 流動比率 | 0.53 | n/a | 約 0.7–1.0x（估計） | 偏低 |
| 利息保障倍數（FY2025 EBIT/利息） | 2.0x | 利息 +104.6% | 約 2.5–3.5x（估計） | 偏弱 |
| 股利殖利率 | 2.93% | 5Y 均值 2.52% | 約 3.5%（估計） | 低於估計 |
| Trailing P/E（GAAP） | 15.3x | n/a | 約 17–19x（估計） | 偏低（受利得影響） |
| Adjusted P/E（TTM） | 21.1x | n/a | 約 17–19x（估計） | 溢價 |
| Forward P/E | 19.4x | n/a | 約 16–18x（估計） | 溢價 |
| EV/EBITDA（TTM） | 17.8x | n/a | 約 11–13x（估計） | 溢價 |
| P/FCF（TTM） | 43.5x | n/a | n/a | 偏高 |
| P/S（TTM） | 6.2x | n/a | 約 2.5–3.5x（估計） | 溢價 |
| P/B | 2.9x | n/a | 約 1.6–2.0x（估計） | 溢價 |
| 分析師平均目標價 | USD 94.31（+11.1%） | n/a | n/a | 上行空間 |
| 內部人 6M 淨交易 | 賣出 USD 0.585M，買進 0 | 12M 賣出 USD 19.5M | n/a | 訊號弱 |

## Red flags
- **GAAP 獲利品質低**：Q3 2026 GAAP 淨利 USD 4.78B、GAAP EPS 2.28，但 adjusted EPS 僅 1.24。現金流量表調節項 Gain Loss On Investment Securities 為 USD -2.92B（非現金利得自淨利扣回），Q3 Operating Gains/Losses 合計 USD -3.34B。GAAP TTM EPS 5.55 高估核心獲利，本報告倍數以 adjusted 4.02 為主。
- **股利未被自由現金流覆蓋**：TTM FCF USD 4.09B vs 股利支付 USD 5.09B（0.80x）；FY2025 0.69x。缺口由債務與股權籌資補足（FY2025 股權發行 USD 2.04B）。
- **槓桿上升**：淨負債 9 個月內自 USD 92.8B 增至 USD 108.4B（+16.8%）；短期債務由 USD 6.1B 增至 USD 16.8B；流動比率 0.53。
- **利息費用急升**：FY2025 利息費用 USD 4.57B（+104.6%），利息保障倍數 2.0x。Q2 2026 利息費用 USD 0.49B、Q1 USD 1.29B，波動異常（見 Data notes）。
- **營收成長減速**：Q3 2026 YoY 僅 +1.6%，FY2025 為 +10.7%。
- **ROIC 偏低**：FY2025 自行估算約 4.5%，可能低於資金成本估計；ROE 高於 ROIC 反映高財務槓桿。
- **估值溢價**：adjusted P/E 21.1x、EV/EBITDA 17.8x、P/S 6.2x 相對公用事業估計中位數均為溢價。
- **股權稀釋**：FY2025 稀釋股數 +1.3%，發行股票 USD 2.04B。

## Data notes（資料品質與缺口）
- **Yahoo info `freeCashflow` USD -21.21B** 與季度 OCF − Capex 加總 USD +4.09B 不一致，已採用後者；info FCF 欄位不可用於 P/FCF。
- **Yahoo info `ebitda` USD 13.40B** 與季度 EBITDA 加總 USD 16.86B、FY2025 EBITDA USD 16.04B 不一致；EV/EBITDA 以後兩者為準。
- **Q3 2026 利息欄位異常**：Interest Expense 為 null，Net Interest Income 為 +USD 1.93B（Interest Income 1.93B），與 Q1/Q2 2026 的利息費用（USD 1.29B / 0.49B）方向相反。Q3 稅前所得 USD 5.03B 中約 USD 2.43B 高於 EBIT，此部分未能在資料中完整拆解，需人工核對。
- **FY2025 NI 符號異常**：`Net Income Including Noncontrolling Interests` USD 5.33B 低於歸屬母公司淨利 USD 6.84B（NCI 應為正值時方向相反）。本報告採用歸屬母公司淨利，並以 EPS × 稀釋股數（3.28 × 2,083M ≈ USD 6.83B）驗算。
- **分析師人數不一致**：info `numberOfAnalystOpinions` 19 vs 評級分布加總 22。
- **空頭部位欄位**：info `sharesShort` 16,117 與 `shortPercentOfFloat` 0.0 極不合理，判定為資料異常，未採用。
- 2025 年 Q1、Q2 季度財報在 quarterly 資料中為空值，無法計算 Q1/Q2 2026 的 YoY。
- 價格來源為 repo cache（fast_info feed = cnyes，source = cache），即時報價未取得；資料時點為 2026-11-30 19:01 UTC。
- 同業中位數（sector median）為估計值，非工具輸出。
- 無管理層指引、無分部營收、無 FY2021 以前財務數據：皆標示 DATA_UNAVAILABLE 或 n/a。

FUNDAMENTALS REPORT COMPLETE
