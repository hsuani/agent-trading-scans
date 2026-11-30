# Fundamentals — CEG as of 2026-12-01

資料時點說明：本報告以 2026-12-01 為 as-of 日期。工具資料來自 repo 快取 prices/yf/CEG.json（_refreshed_at 2026-11-30 19:00 UTC），最新價格為 2026-11-30 收盤附近（info.regularMarketTime 對應 2026-11-30），並非 12-01 收盤。財報最新至 2026-09-30 季（Q3'26）。info 中之 派息日 2026-12-04 與 下次財報 2027-02-24 屬預定日程，非已發生資料，僅供參考。

幣別與單位：本報告所有金額為 USD，以 B（billion USD）與 M（million USD）表示。股數單位為 M 股。

## Executive summary
CEG 是美國主要核能發電商之一，2026 年 Q1 起因併購而大幅擴張（總資產由 57.25B USD 增至 99.19B USD，股數由約 312M 增至約 352M，淨負債由 5.35B USD 增至 22.78B USD），財務體質由「低槓桿」轉為「高槓桿、高成長」結構。獲利面 Q3'26 EPS 與營收大幅成長（營收 YoY +45.4%），但 TTM FCF 僅約 1.34B USD，FCF/NI 僅 0.31，遠低於 0.9 健康標準，且現金僅 0.60B USD，流動性偏薄。估值上 trailing P/E 19.2x、forward P/E 17.9x、EV/EBITDA 11.3x，相對估計的公用事業/獨立發電商中位數並不貴，分析師共識評等偏多（mean 1.64，23 位分析師），股價目前位於 52 週區間低段、低於 50 日與 200 日均線。

## Revenue & profitability

**營收趨勢（annual，USD B）**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| FY2022 | 24.44 | n/a | 8.7% | -1.7% | -0.7% |
| FY2023 | 24.92 | +2.0% | 13.0% | 9.6% | 6.5% |
| FY2024 | 23.57 | -5.4% | 25.4% | 20.6% | 15.9% |
| FY2025 | 25.53 | +8.3% | 18.4% | 16.4% | 9.1% |

- 3 年營收 CAGR（FY22→FY25）：約 1.5%，成長幅度低，2021 年財報欄位為 null 故無法計算 4 年期。
- 淨利 CAGR（FY23→FY25）：約 19.5%（FY23 NI 1.62B → FY25 NI 2.32B）。
- FY2025 Diluted EPS 7.40，與 NI 2,319M / Diluted Shares 314M ≈ 7.39 吻合。

**季度趨勢與併購效果（quarterly，USD B）**

| 季度 | 營收 | 毛利 | 營業利益 | 淨利（GAAP） | GAAP Diluted EPS | Diluted 股數 |
|---|---|---|---|---|---|---|
| Q3'25 | 6.57 | 1.49 | 1.46 | 0.93 | 2.97 | 313M |
| Q4'25 | 6.07 | 0.99 | 0.81 | 0.43 | 1.38 | 313M |
| Q1'26 | 11.12 | 2.99 | 2.27 | 1.59 | 4.49 | 354M |
| Q2'26 | 7.50 | 1.23 | -0.05 | 0.51 | 1.42 | 360M |
| Q3'26 | 9.55 | 3.16 | 2.46 | 1.84 | 5.19 | 354M |

- Q3'26 營收 YoY +45.4%（9.55 vs 6.57）、營業利益 YoY +68.9%（2.46 vs 1.46）。
- TTM（Q4'25–Q3'26）營收 34.25B，與 info.totalRevenue 34,250M 一致。TTM 毛利 8.37B（毛利率 24.4%）、營業利益 5.49B（營業利益率 16.0%）、淨利 4.37B（淨利率 12.8%，與 info.profitMargins 12.76% 一致）。
- 注意：info.grossMargins 25.2%、info.operatingMargins 17.9% 與季度加總之 24.4%、16.0% 有定義差異，本報告採季度加總值。
- Q2'26 營業利益為 -0.05B，但 GAAP 淨利為 +0.51B，Yahoo Normalized Income 為 -0.22B，代表該季 GAAP 獲利含約 0.73B USD 之非經常性或非營業項目。獲利品質以 Normalized 口徑觀察時波動大。
- Q1'26 之 EPS 與 Yahoo earnings_dates 所列 Reported EPS 2.74（GAAP 為 4.49）口徑不同，earnings_dates 疑為調整後 EPS。
- Diluted 股數由 313M 增至 354–360M，反映併購增發股份，EPS 成長率需以股數稀釋效果一併看待。

**獲利能力指標**

- ROE（ending equity）：FY2025 16.0%（2,319 / 14,517）；FY2025 以平均權益計 16.8%；TTM 13.4%（4,370 / 32,712，期末權益已含併購增加之權益）。info.returnOnEquity 為 18.3%，口徑不明，本報告不採用。
- ROIC（近似）：TTM 約 7.4%（營業利益 5.49B × (1 − 25%) / 期末投入資本 55.5B，其中 投入資本 = 總負債 23.39B + 總權益 32.71B − 現金 0.60B）。25% 為近似稅率假設。FY2025 近似為 11.3%（EBIT 4.02B × (1 − 33.8%) / 期末投入資本 23.5B）。投入資本由 23.5B USD 膨脹至約 55.5B USD，ROIC 被併購拉低。

**營收組合**：info.longBusinessSummary 列示五大區域（Mid-Atlantic、Midwest、New York、ERCOT、Other Power Regions），總裝置容量約 31,676 MW（核能、風能、太陽能、天然氣、水力）。yfinance 不提供各區段營收與毛利拆分，**區段營收 = DATA_UNAVAILABLE**。

## Cashflow & balance sheet

**現金流量（USD B）**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 | TTM（至 Q3'26） |
|---|---|---|---|---|---|
| 營業現金流 OCF | -2.35 | -5.30 | -2.46 | 4.24 | 5.78 |
| 資本支出 Capex | -1.69 | -2.42 | -2.57 | -2.95 | -4.45 |
| FCF（OCF + Capex） | -4.04 | -7.72 | -5.03 | 1.29 | 1.34 |
| FCF 利潤率 | -16.5% | -31.0% | -21.3% | 5.0% | 3.9% |
| FCF / NI | NM | NM | NM | 0.56 | 0.31 |
| OCF / NI | NM | NM | NM | 1.83 | 1.32 |

- FY2022–FY2024 OCF 連續為負，主因 Change in Other Working Capital 大幅流出（FY2024 為 -10.88B），yfinance 未細分來源，常見於能源交易保證金或抵押品變動，**需確認**。FY2025 營運資金變動僅 -0.007B，OCF 轉為正值。
- TTM FCF / NI 為 0.31，低於 0.9 健康標準。FCF 利潤率 3.9% 偏低，TTM 資本支出 4.45B 吃掉 TTM OCF 5.78B 的約 77%。
- **資料衝突**：info.freeCashflow 為 -5.37B，與季度 OCF 與 Capex 加總之 +1.34B 相反。本報告採季度加總值，info 欄位標記為未對齊。

**資產負債表（USD B）**

| 指標 | FY2025（12/31） | Q3'26（09/30） | 變動 |
|---|---|---|---|
| 總資產 | 57.25 | 99.19 | +73% |
| 現金及約當現金 | 3.64 | 0.60 | -83% |
| 總負債（Total Debt） | 8.99 | 23.39 | +160% |
| 淨負債（Net Debt） | 5.35 | 22.78 | +326% |
| 總權益（含 MI） | 14.85 | 33.04 | +123% |
| 商譽 Goodwill | 0.42 | 11.50 | +11.08 |
| 淨 PPE | 22.47 | 41.74 | +86% |
| 流動資產 | 12.12 | 18.92 | +56% |
| 流動負債 | 7.94 | 12.73 | +60% |

- 流動比率（Current Ratio）：FY2025 1.53，Q3'26 1.49，info.currentRatio 1.486，一致。
- Debt / Equity（總負債 / 總權益含 MI）：FY2025 60.5%，Q3'26 70.8%，info.debtToEquity 70.8 一致。
- 淨負債 / EBITDA：FY2025 約 0.85x（淨負債 5.35B / Normalized EBITDA 6.26B）；以 info.ebitda 9.48B 計 TTM 約 2.4x。
- 現金僅 0.60B，佔總負債約 2.6%，短期流動性緩衝薄；Q3'26 流動資產 18.92B，yfinance 未列 Q3 流動資產細項（FY2025 應收帳款 3.58B、存貨 1.74B 可供參考）。
- 股數：FY2025 312M，Q1'26 362M，Q3'26 352M（較 Q1 減少 2.8%，回購所致）。

## Capital allocation & insider signal

**資本配置**

- 資本支出：FY2022 1.69B → FY2023 2.42B → FY2024 2.57B → FY2025 2.95B，TTM 4.45B。Q1'26 1.28B、Q2'26 1.25B、Q3'26 0.94B，單季資本支出仍在高位。
- 股票回購（Repurchase of Capital Stock）：FY2023 0.99B、FY2024 1.00B、FY2025 0.40B；2026 Q3 單季 1.03B（yfinance 季度資料），為近年最高單季回購。
- Q3'26 之 FCF 2.49B 同時覆蓋回購 1.03B 與股利 0.15B，並未依賴新增負債（當季淨債務發行為 -1.35B，即淨還債）。
- 股利：FY2025 派發 0.49B；TTM 派發 0.58B（季配 0.15B）；info.dividendRate 1.71 USD/年、殖利率 0.72%、payoutRatio 13.4%（依 earnings 計）。TTM 股利以 FCF 覆蓋倍數 2.3x。最近一次除息日 2026-11-16，每股 0.427 USD。
- 併購：資料中 Q1'26 投資現金流出 -3.73B，其中資本支出 -1.28B，其餘約 -2.46B 非資本支出項目，**yfinance 未標示併購金額**。資產負債表商譽由 0.42B 躍升至 11.5B，與併購一致。併購對象名稱（Calpine）為工具資料以外之公開資訊，本報告未以工具資料驗證。

**內部人交易（最近 6 個月，2026-06-01 至 2026-11-30）**

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額 |
|---|---|---|---|---|---|
| 2026-08-11 | Roger W. Crandall | Director | 公開市場買入 @ 278.62 | 1,500 | 417,931 USD（0.42M） |
| 2026-08-04 | Roger W. Crandall | Director | 股票獎勵（Grant）@ 267.25 | 462 | 123,470 USD（0.12M） |

- 6 個月內公開市場買進 1,500 股（約 0.42M USD），賣出 0 股，淨買入約 0.42M USD。
- 相對市值 84.14B，淨買入占比約 0.0005%，規模極小，不具統計意義。
- 該筆買入價 278.62 高於目前股價 239.30 約 16.4%（目前股價較買價低 14.1%）。
- 歷史：最近一筆大額賣出為 2025-02-20 Matthew N. Bauer 賣出 4,000 股（約 1.24M USD）。2026-02 多位高階主管之股份變動（無價格資訊，可能為既得股或扣繳），超出 6 個月窗口，且 yfinance 未標示交易性質，不納入淨額計算。
- 內部人持股比例 heldPercentInsiders 0.35%；機構持股 85.1%（2,536 家機構）。
- 十大機構（2026-09-30）：BlackRock 7.36%、Vanguard Capital Management 6.20%、State Street 5.80%、Vanguard Portfolio Management 4.66%、Capital International Investors 4.10%（季增 +13.9%）、ECP ControlCo 4.03%、Invesco 3.08%、Morgan Stanley 2.69%、Geode 2.22%、FMR 1.79%。

## Valuation

**股價與市場位置**

- 最新價 239.30 USD（regularMarketPrice，2026-11-30）；前收 238.10；日內 236.61–241.75。
- 市值 84.14B（info.marketCap）；企業價值 EV 106.83B；流通股數 351.6M。
- 52 週區間 228.63–380.78，股價距高點 -37.2%、距低點 +4.7%；52 週漲跌幅 -33.7%（同期 S&P 500 +7.1%）。
- 50 日均線 264.68（股價低 9.6%）、200 日均線 277.75（股價低 13.8%）。
- Beta 1.127。
- 空方部位：Short interest 11.93M 股，依 info.shortPercentOfFloat 為 3.8%，shortRatio 3.15 日。

**估值倍數**

| 指標 | 數值 | 計算 / 來源 |
|---|---|---|
| Trailing P/E | 19.2x | 239.30 / TTM EPS 12.44 |
| Forward P/E | 17.9x | 239.30 / Forward EPS 13.40 |
| PEG | 0.58x | info.pegRatio |
| P/S（TTM） | 2.46x | 市值 84.14B / 營收 34.25B |
| P/B | 2.57x | 市值 84.14B / 期末權益 32.71B |
| P/FCF（TTM） | 約 62.9x | 市值 84.14B / TTM FCF 1.34B（若採 info.freeCashflow 為負值則無意義） |
| EV/EBITDA | 11.3x | EV 106.83B / EBITDA 9.48B |
| EV/Revenue | 3.12x | EV 106.83B / 營收 34.25B |

**分析師共識**（23 位）：recommendationKey = buy，recommendationMean 1.64（1 為 Strong Buy、5 為 Sell）。評等分布：Strong Buy 6、Buy 14、Hold 5、Sell 0。目標價：平均 339.68（+41.9%）、中位數 346（+44.6%）、最高 399（+66.7%）、最低 240（+0.3%）。

**相對同業（估計，非工具資料）**：公用事業 / 獨立發電商（Utilities - Independent Power Producers）之中位數為估計值，依一般市場經驗：trailing P/E 約 18–22x、EV/EBITDA 約 10–13x、P/S 約 2–3x。CEG 之 P/E 與 EV/EBITDA 落於估計區間內，P/S 位於區間中段偏上，P/FCF 因 FCF 偏低而明顯偏高。

## Key catalysts

- **最近財報（2026-11-09）**：Q3'26 調整後 EPS 5.06 vs 預估 3.89，超預期 +30.1%。
- 前次財報（2026-08-06）：Q2'26 EPS 2.55 vs 預估 2.28，超預期 +11.7%；2026-05-11（Q1'26）2.74 vs 2.60，超預期 +5.3%。近四季皆為正向超預期。
- **下次財報**：2027-02-24（Yahoo 日程，預估 FY26 Q4 EPS 2.57；屬預定日程）。
- **除息 / 派息**：除息日 2026-11-16（已發生，每股 0.427 USD）；派息日 2026-12-04（預定日程）。
- **公司指引（guidance）**：yfinance 不提供管理層指引，**DATA_UNAVAILABLE**。
- **區段變化**：營收區段拆分不可得，DATA_UNAVAILABLE；僅能由 Q3'26 營收 YoY +45.4% 與商譽、PPE 大幅增加推論併購效應已反映於財報。
- 其他：Q2 以後股數穩定於 352–360M，回購持續中。

## Metrics table

金額單位：USD（B = billion USD，M = million USD）。股數單位：M 股。比率單位：%、x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（TTM，USD B） | 34.25 | n/a（TTM 前值 DATA_UNAVAILABLE） | 約 3–5% 成長 | 季度 YoY +45.4%，併購拉動，偏強 |
| 營收 Revenue（FY2025，USD B） | 25.53 | +8.3% | 約 3–5% | 成長回升，但 3 年 CAGR 僅 1.5% |
| 毛利率 Gross margin（TTM） | 24.4% | FY25 18.4%（FY24 25.4%，-7.0pp） | 約 20–30%（估計） | 季度加總口徑，中位水準 |
| 營業利益率 Operating margin（TTM） | 16.0% | FY25 16.4%（FY24 20.6%） | 約 12–18%（估計） | 持平略弱於 FY24 |
| 淨利率 Net margin（TTM） | 12.8% | FY25 9.1%（FY24 15.9%） | 約 8–12%（估計） | 優於估計中位數 |
| ROE（TTM，期末權益） | 13.4% | FY25 16.0% | 約 10–12%（估計） | 併購後被稀釋，仍不低 |
| ROIC（近似，TTM） | 約 7.4% | FY25 約 11.3% | 約 6–8%（估計） | 投入資本擴張後偏低 |
| OCF（TTM，USD B） | 5.78 | FY25 4.24（FY24 -2.46） | n/a | 由負轉正，但波動大 |
| FCF（TTM，USD B） | 1.34 | FY25 1.29（FY24 -5.03） | n/a | 偏低，與 info.freeCashflow 衝突 |
| FCF 利潤率（TTM） | 3.9% | FY25 5.0% | 約 5–10%（估計） | 偏弱 |
| FCF / NI（TTM） | 0.31 | FY25 0.56 | 約 0.7–1.0（估計） | 低於 0.9 健康標準，紅旗 |
| 總負債 Total debt（Q3'26，USD B） | 23.39 | FY25 8.99（+160%） | n/a | 大幅增加 |
| 淨負債 Net debt（Q3'26，USD B） | 22.78 | FY25 5.35（+326%） | n/a | 大幅增加，需關注再融資 |
| 淨負債 / EBITDA（TTM） | 約 2.4x | FY25 約 0.85x | 約 3x（估計） | 尚可，但較 FY25 明顯上升 |
| 現金 Cash（Q3'26，USD B） | 0.60 | FY25 3.64（-83%） | n/a | 流動性緩衝薄，紅旗 |
| 流動比率 Current ratio | 1.49x | FY25 1.53x | 約 1.0–1.3x（估計） | 健康 |
| Debt / Equity（含 MI） | 70.8% | FY25 60.5% | n/a | 槓桿上升 |
| 資本支出 Capex（TTM，USD B） | 4.45 | FY25 2.95（+15%） | n/a | 投資期，持續高檔 |
| 回購 Buyback（Q3'26，USD B） | 1.03 | FY25 0.40 | n/a | 近期加速，由 FCF 覆蓋 |
| 股利 Dividends（TTM，USD B） | 0.58 | FY25 0.49（TTM 較 FY25 +19%） | n/a | FCF 覆蓋 2.3x |
| 股息殖利率 Dividend yield | 0.72% | n/a | 約 3%（估計） | 偏低 |
| Diluted 股數（Q3'26，M） | 354 | FY25 314（+13%） | n/a | 併購稀釋，EPS 成長需扣除 |
| Trailing P/E | 19.2x | n/a | 約 18–22x（估計） | 中性 |
| Forward P/E | 17.9x | n/a | 約 18–22x（估計） | 略低於估計中位數 |
| EV/EBITDA（TTM） | 11.3x | n/a | 約 10–13x（估計） | 中性 |
| P/S（TTM） | 2.46x | n/a | 約 2–3x（估計） | 中性偏高 |
| P/FCF（TTM） | 約 62.9x | n/a | n/a | 偏貴，FCF 偏低所致 |
| 內部人淨買入（6 個月，USD M） | +0.42 | n/a | n/a | 規模極小，信號中性 |
| 分析師評等 Mean | 1.64（Buy） | n/a | 約 2.0–2.5（估計） | 偏多 |
| 分析師目標價中位數 | 346（+44.6%） | n/a | n/a | 空間大，但與 52 週區間差距大 |
| 股價 vs 200 日均線 | -13.8% | n/a | n/a | 技術面偏弱 |
| Beta | 1.13 | n/a | 約 0.6–0.9（估計） | 波動高於一般公用事業 |

## Red flags
- FCF / NI 僅 0.31（TTM），遠低於 0.9 健康標準；TTM FCF 僅 1.34B，股利 FCF 覆蓋 2.3x 尚可，但 FCF 扣除資本支出後的餘裕不足以支應大額回購（Q3'26 回購 1.03B 單季即接近 TTM FCF 之 77%）。
- 淨負債由 5.35B 增至 22.78B（+326%），淨負債 / EBITDA 約 2.4x，且資本支出仍維持 TTM 4.45B 高檔，再融資與利率風險上升。
- 現金僅 0.60B，佔總負債 2.6%，流動性緩衝薄。
- 資料衝突：info.freeCashflow -5.37B 與季度加總 +1.34B 方向相反，未能於工具資料內對齊，應由下游分析師確認。
- Q2'26 營業利益為負（-0.05B），Normalized Income -0.22B，GAAP 獲利含大量非經常性項目；EPS 口徑（GAAP vs Yahoo 調整後）不一致，獲利品質需逐季核對。
- FY2022–FY2024 OCF 連續為負，大部分來自營運資金流出，來源未在 yfinance 中揭露（需確認保證金 / 抵押品或其他項目）。
- 股價年度跌幅 -33.7%，低於 50 日與 200 日均線，為市場對併購後資產品質或盈餘可持續性之定價反映（推論，非工具資料直接揭示）。
- 股數稀釋約 13%（312M → 352M），每股指標需扣除稀釋效果。
- 治理風險評分（Yahoo）：overallRisk 7、boardRisk 8、shareholderRightsRisk 8（以 1–10 計，越高越差）。
- 內部人買賣資料僅有一筆 6 個月內公開市場買入，且 yfinance 無段落說明 2026-02 高階主管股份變動性質，內部人信號資料稀薄。
- 區段營收、公司指引、併購金額、資本結構再融資條款：DATA_UNAVAILABLE，本報告無法評估。

FUNDAMENTALS REPORT COMPLETE
