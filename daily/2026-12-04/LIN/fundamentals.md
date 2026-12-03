# Fundamentals — LIN as of 2026-12-04

## Executive summary
Linde plc (LIN) 財務體質穩健: 2026 年前三季營收與調整後 EPS 持續成長（Q3 adjusted EPS 4.59，年增約 9%），毛利率維持在 47% 上下，EBITDA margin（TTM）約 38%。風險在於現金流轉換率偏低（TTM FCF / NI 約 0.72）、淨負債與 2025 年以來的舉債同步擴張、以及股價對應 GAAP trailing P/E 35.2x、EV/EBITDA 19.1x、P/FCF 約 47x，估值明顯高於工業氣體同業估計區間。整體判定：財務健全但估值偏貴，估值吸引力不足；本報告不提供交易建議。

資料時點說明: 價格與市場資料取自 repo 快取（fast_info source=cache, cached_at 2026-12-03T06:55Z；info regularMarketTime 對應 2026-12-02 收盤）。財務報表最新一期為 2026-09-30 季報（Q3 2026，2026-10-29 發布）。無任何資料晚於 2026-12-04。

## Revenue & profitability

**營收（USD B）**: 2022 年 33.36 → 2023 年 32.85 → 2024 年 33.01 → 2025 年 33.99。2022–2025 三年 CAGR 約 0.6%，2023–2025 兩年 CAGR 約 1.7%，屬低成長的成熟工業氣體營收基本盤。TTM（2026Q4-2025 至 2026Q3）營收 36.24B，較 2025 全年 +6.6%。2026 Q3 營收 9.40B，年增 +9.2%，為近期成長加速的主因（含 Q2 9.29B 亦明顯高於 Q1 8.78B）。

**分部（segment）**: yfinance 未提供分部營收結構，公司 longBusinessSummary 僅描述產品與地區（美國、巴西、墨西哥、加拿大、德國、英國、東歐、中國、澳洲、南韓、印度）。分部營收占比: DATA_UNAVAILABLE。

**獲利能力（USD B，除非另註）**

| 年度 | 營收 | 毛利率 (GP/Rev) | 營業利益率（報告值） | 淨利率 | Diluted EPS (GAAP) |
|---|---|---|---|---|---|
| 2022 | 33.36 | 41.7% | 16.1% | 12.4% | 8.23 |
| 2023 | 32.85 | 46.8% | 24.4% | 18.9%* | 12.59 |
| 2024 | 33.01 | 48.1% | 26.2% | 19.9%* | 13.62 |
| 2025 | 33.99 | 48.8% | 26.3% | 20.3% | 14.61 |

*2023/2024 淨利率由 Net Income 6.199B / 6.565B 除以營收計算。2022 淨利 4.15B 含重大非經常性項目（Total Unusual Items 約 -1.07B），2022 數字偏低不代表常態。

- 毛利率由 2022 年 41.7% 連續擴張至 2025 年 48.8%，為明顯改善趨勢。
- 2026 Q3 毛利率 47.2%，較 2025 Q3 的 49.2% 下滑約 2.0 個百分點，為近期需留意的變化點。
- 2026 Q3 報告營業利益 2.15B（營業利益率 22.9%），對比 2025 Q3 2.37B（27.5%），降幅明顯；yfinance 另列 "Operating Income" 2.55B（27.1%），兩者差額約 0.40B，應與特殊項目（Other Income Expense Q3 2026 為 -0.35B）有關，但工具未明確分拆，標記為待查。
- Q3 2026 GAAP 淨利 1.69B，年減 -12.3%（Q3 2025 為 1.93B）；Q3 2026 GAAP diluted EPS 3.66，同期調整後 EPS（earnings_dates Reported EPS）為 4.59，兩者差距約 0.93，顯示非經常性項目影響顯著。

**ROE / ROIC**
- ROE（info）17.7%；以 2025 年平均權益 38.17B 計算約 18.1%。
- ROIC（derived）: 2025 EBIT 9.36B × (1 − 22.4% 稅率) = NOPAT 約 7.27B；除以 invested capital 65.23B，約 11.1%。

## Cashflow & balance sheet

**現金流（USD B）**

| 指標 | 2022 | 2023 | 2024 | 2025 | TTM（至 2026Q3） |
|---|---|---|---|---|---|
| Operating CF | 8.86 | 9.31 | 9.42 | 10.35 | 10.71 |
| Capex | 3.17 | 3.79 | 4.50 | 5.26 | 5.63 |
| FCF（OCF − Capex，derived） | 5.69 | 5.52 | 4.93 | 5.09 | 5.08 |
| FCF margin | 17.1% | 16.8% | 14.9% | 15.0% | 14.0% |
| FCF / NI | 1.37 | 0.89 | 0.75 | 0.74 | 0.72 |

- FCF 使用 OCF 減 Capital Expenditure 的 derived 值。yfinance info 的 freeCashflow 為 4.19B，與 derived 5.08B 差距約 0.89B，未能從工具輸出解釋，兩者並列，以 derived 為主要參考。
- FCF / NI 自 2023 年起連續低於 0.9 門檻（2025 為 0.74，TTM 為 0.72），現金轉換率為明顯弱點。2022 年 1.37 為低基期 NI 所致，不具代表性。
- Capex 占營收比重由 2022 年 9.5% 升至 2025 年 15.5%，capex / D&A（2025）約 1.40x，屬擴張性投資期（計劃細節與 guidance: DATA_UNAVAILABLE）。
- 2025 年 Net income（Cashflow 來源）7.06B 含非控制權益，與 Net Income 6.90B 之差為 Minority Interests。

**資產負債表（USD B）**

| 項目 | 2024 年底 | 2025 年底 | 2026 Q3（09-30） |
|---|---|---|---|
| Cash & equivalents | 4.85 | 5.06 | 3.95 |
| Total debt | 22.61 | 28.07 | 26.70 |
| Net debt | 16.77 | 21.93 | 22.76 |
| Total equity（含 NCI） | 39.49 | 39.74 | 41.00 |
| Stockholders equity | 38.09 | 38.25 | 39.42 |
| Goodwill | 25.94 | 27.93 | n/a（季表未取得） |
| Total assets | 80.15 | 86.82 | 88.08 |
| Current ratio | n/a | 0.88（推算：13.33 / 15.20） | 0.86（info；Q3 current assets 13.42 / current liabilities 15.64 推算 0.858） |

- Net debt / EBITDA：TTM 以 info EBITDA 13.82B 計算約 1.65x；以 2025 年 GAAP EBITDA 13.12B 計算約 1.67x，屬中等槓桿。
- Debt / Equity（info）65.1%；以 Q3 2026 total debt / total equity 計約 65%。
- Interest coverage（2025）：EBIT 9.36B / Interest Expense 0.46B 約 20.2x，償債能力充足。
- Tangible book value 為 -1.55B（2025 年底），商譽 27.9B 占總資產約 32%，有形資產淨值為負，需注意。
- Working capital 為 -1.87B（2025 年底），流動比率 0.86、速動比率 0.64，短期流動性偏緊但與工業氣體長期合約、高現金收入的商業模式一致。
- 現金 3.95B（Q3 2026）較 2025 年底減少，總負債自 2024 年底 22.6B 增至 2026 Q3 26.7B，債務擴張趨勢需追蹤。
- 債務到期結構、利率組合: DATA_UNAVAILABLE。

## Capital allocation & insider signal

**資本配置（USD B）**

| 項目 | 2022 | 2023 | 2024 | 2025 | TTM |
|---|---|---|---|---|---|
| Dividends paid | 2.34 | 2.48 | 2.66 | 2.81 | 2.91 |
| Share repurchase | 5.17 | 3.96 | 4.48 | 4.60 | 4.02 |
| Net debt issuance（Issuance − Repayment） | 1.43 | 0.51 | 3.54 | 2.87 | n/a |

- 股利: 季度股利 1.60 USD（最近一次 ex-date 2026-12-03，payable 2026-12-17），annual dividendRate 6.40 USD，殖利率 1.22%；payout ratio（info）41.8%；股利 / 2025 GAAP NI 約 41%。TTM dividend coverage（FCF / 股利）約 1.74x，股利有充足自由現金流支撐。
- 買回: 2025 年 4.60B、TTM 4.02B；以 2026Q3 TTM 計 buyback + dividend 合計 6.93B，超過同期 FCF 5.08B 約 1.36 倍，差額主要由舉債支應（2025 年 debt 由 22.6B 升至 28.1B）。這是本報告最主要的資本配置風險點。
- 股本: 流通股數由 2022 年 492.5M 降至 2026Q3 459.1M，三年約 -5.8%，年均約 -2%；2026 前三季 -1.0%，買回對 EPS 有實質助益，但主要靠舉債而非 FCF。
- 2026 Q3 季內 FCF 1.78B 為近期最強一季，OCF 3.17B，支撐回升。

**內部人交易（最近六個月，2026-06-04 至 2026-12-04）**

| 日期 | 人員 | 職位 | 股數 | 金額（USD M） | 性質 |
|---|---|---|---|---|---|
| 2026-11-02 | Guillermo Bichara | Officer（EVP & CLO） | 9,350 | 4.85 | 公開市場賣出 @518.91 |
| 2026-11-02 | Guillermo Bichara | Officer | 26,155 | 4.53 | 選擇權行使（exercise @173.13），非市場買入 |
| 2026-08-18 | Paula Reynolds | Director | 100 | 0.05 | 公開市場買進 @479.12 |
| 2026-06-08 | Stefanos Innocenzi | Officer | 4,035 | n/a | 無價格資料，性質未明（多半為股權獎勵） |

- 窗口內公開市場賣出約 USD 4.85M，公開市場買進約 USD 0.05M，淨賣出約 USD 4.80M。
- 相對市值 USD 240.2B，淨賣出占比約 0.002%，規模極小，不構成明顯內部人看空訊號。
- 窗口外參考: 2026-03-10 Sean Durbin 賣出約 USD 3.11M、Bichara 賣出約 USD 2.09M；2026-05-15 Robert Wood 賣出約 USD 2.64M。2026-03-09 有大量無價格紀錄的股權獎勵（CEO Sanjiv Lamba 33,922 股等）。
- 整體來看，內部人以行權後賣出為主，公開市場買進僅董事一筆小額。訊號為中性偏弱。

**股東結構**: 機構持股 90.4%（3,396 家）、內部人持股 0.25%。前十大機構合計約 35%（BlackRock 7.8%、Vanguard Capital 6.2%、State Street 4.2%、Capital Research 3.7%、Invesco 3.1%、Vanguard PM 2.7%、Geode 2.5%、T. Rowe Price 2.3%、JPMorgan 1.5%、FMR 1.5%）。Short interest 7.41M 股，佔流通股 1.6%，較前月 6.20M 增加約 19.6%，short ratio 3.6 天，屬低檔。

## Valuation

以 price 523.16 USD（2026-12-02 收盤附近）計算:

- 市值 240.2B USD（sharesOutstanding 459.1M × 523.16）；EV 264.5B USD（info），由 mkt cap + debt 26.70B − cash 3.95B 推算約 262.9B，差距為少數權益等調整。
- Trailing P/E（GAAP, info EPS 14.87）: 35.2x。
- Trailing P/E（調整後，依 earnings_dates 最近四季 Reported EPS 4.33 + 4.50 + 4.59 + 4.20 = 17.62）: 約 29.7x。
- Forward P/E（info forwardEps 19.57，NTM）: 26.7x；FY2026 consensus EPS 17.91 → 29.2x。
- PEG（info）: 2.04。
- EV/EBITDA（info EBITDA 13.82B）: 19.1x；以季度 EBITDA 加總 13.41B 計約 19.7x。
- P/FCF（TTM derived FCF 5.08B）: 47.3x；以 info freeCashflow 4.19B 計 57.3x。
- P/S（TTM）: 6.6x。
- P/B: 6.1x（bookValue 85.87 USD）。
- 股利殖利率 1.22%。

**與同業比較（sector median 為估計，非工具數據）**: 工業氣體/特用化學同業的 forward P/E 中位數估計約 20x 左右、EV/EBITDA 約 13x 左右、P/S 約 3x、P/FCF 約 30x 左右。LIN 在所有倍數上均高於此估計，溢價主要來自毛利率與 EBITDA margin 的長期穩定度、以及產業龍頭地位。

**分析師共識（27 位）**: 推薦均值 1.66（Buy 區間）；目標價 mean 557.2、median 565、high 601、low 420。相對現價 523.16，平均目標隱含 +6.5% 上行空間，低標為 -19.7%。

**技術位置（僅供估值脈絡參考）**: 現價高於 50 日均線 502.25（+4.2%）與 200 日均線 499.72（+4.7%），距 52 週高點 548.2 約 -4.6%，52 週低點 387.78，52 週漲幅 +28.0%，同期 S&P 500 約 +8.1%。Beta 0.68。

## Key catalysts

- **下一次財報**: 2027-02-04（約 13:00 UTC），對應 Q4 2026 與全年 FY2026 結果；Q4 EPS 估計 4.67。
- **近期財報**: Q3 2026（2026-10-29）調整後 EPS 4.59，優於估計 4.52（+1.6%）；Q2 2026（2026-07-31）4.50 優於 4.49；Q1 2026（2026-05-01）4.33 優於 4.27。earnings_dates 列表（2021 年起）所有季度皆為正向 surprise，多數落在 0.3% 至 2.7% 之間，盈餘品質穩定。
- **股利**: 2026-12-03 已除息（季股 1.60 USD），2026-12-17 發放，屬已發生事件。
- **Guidance**: 公司最新 guidance 文字與數字: DATA_UNAVAILABLE。
- **分部/地區結構變化**: DATA_UNAVAILABLE。
- **資本支出與大型專案**: capex 持續上升（2026 TTM 5.63B），新建專案進度與回報率 DATA_UNAVAILABLE。
- **資料差異提醒**: yfinance 的 trailing EPS 14.87 與季度 GAAP diluted EPS 加總 15.05 不一致；info EBITDA 與季度加總不一致。以上差異已於各段標註，不影響方向性判斷。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 36.24 | +6.6%（vs FY2025） | 約 +3% 至 +5%（估計） | 成長正常，優於同業估計 |
| Q3 2026 營收（USD B） | 9.40 | +9.2% | n/a | 成長加速 |
| 2022–2025 營收 CAGR | 約 0.6% | n/a | 約 2%（估計） | 長期偏低 |
| 2022–2025 EPS CAGR（GAAP） | 約 21.1% | n/a | n/a | 2022 基期低，參考性有限 |
| 2023–2025 EPS CAGR（GAAP） | 約 7.7% | n/a | n/a | 穩定 |
| 調整後 EPS（Q3 2026） | 4.59 | +9.0% | n/a | 穩健 |
| 毛利率（2025 FY） | 48.8% | +0.7 pp（vs 2024 48.1%） | 約 30%–35%（估計） | 優於同業估計 |
| 毛利率（Q3 2026） | 47.2% | -2.0 pp（vs Q3 2025 49.2%） | n/a | 需留意下滑 |
| 營業利益率（2025 FY，報告值） | 26.3% | +0.1 pp | 約 15%（估計） | 優於同業估計 |
| 營業利益率（Q3 2026，報告值） | 22.9% | -4.6 pp（vs 27.5%） | n/a | 需追查特殊項目 |
| 淨利率（TTM） | 19.3% | 約 -1 pp（與 2025 FY 20.3% 比） | 約 8%（估計） | 優於同業估計 |
| ROE（info） | 17.7% | n/a | 約 12%（估計） | 優於同業估計 |
| ROIC（derived, 2025） | 11.1% | n/a | 約 8%–10%（估計） | 略優於 WACC 估計 |
| EBITDA margin（TTM, info） | 38.1% | n/a | 約 20%（估計） | 優於同業估計 |
| OCF（TTM, USD B） | 10.71 | 約 +3.5%（vs 2025 FY 10.35） | n/a | 穩定 |
| FCF（TTM derived, USD B） | 5.08 | 約 -0.2%（vs 2025 FY 5.09） | n/a | 持平 |
| FCF margin（TTM） | 14.0% | 約 -1.0 pp | 約 8%–10%（估計） | 優於同業估計 |
| FCF / NI（TTM） | 0.72 | 2025 為 0.74 | 約 0.9（估計） | 低於健康門檻 |
| Capex / 營收（TTM） | 15.5% | 2022 為 9.5% | 約 8%–10%（估計） | 投資偏重 |
| Net debt（Q3 2026, USD B） | 22.76 | 較 2025 年底 +0.8 | n/a | 中性偏弱 |
| Net debt / EBITDA（TTM） | 1.65x | n/a | 約 2x（估計） | 槓桿中等 |
| Debt / Equity（info） | 65.1% | n/a | 約 60%（估計） | 中性 |
| Current ratio（Q3 2026） | 0.86 | n/a | 約 1.3（估計） | 偏弱，但屬產業特性 |
| Quick ratio（info） | 0.64 | n/a | 約 1.0（估計） | 偏弱 |
| Tangible book value（2025, USD B） | -1.55 | 2024 為 +0.83 | 正值（估計） | 負值，需注意 |
| Interest coverage（2025） | 20.2x | n/a | 約 8x（估計） | 充足 |
| 股利殖利率 | 1.22% | n/a | 約 1.5%（估計） | 偏低，但股利覆蓋充足 |
| Dividend coverage（FCF / 股利，TTM） | 1.74x | n/a | n/a | 充足 |
| 股東總回報 / FCF（TTM） | 1.36x | n/a | n/a | 超出 FCF，靠舉債補足 |
| 流通股數變化（2026 年初至 Q3） | 459.1M | -1.0% | n/a | 買回持續 |
| 內部人淨交易（6 個月） | 淨賣出約 USD 4.80M | n/a | n/a | 規模小，中性偏弱 |
| Trailing P/E（GAAP） | 35.2x | n/a | 約 22x（估計） | 偏貴 |
| Trailing P/E（調整後，derived） | 29.7x | n/a | 約 22x（估計） | 偏貴 |
| Forward P/E（NTM） | 26.7x | n/a | 約 20x（估計） | 偏貴 |
| EV/EBITDA（TTM） | 19.1x | n/a | 約 13x（估計） | 偏貴 |
| P/FCF（TTM derived） | 47.3x | n/a | 約 30x（估計） | 偏貴 |
| P/S（TTM） | 6.6x | n/a | 約 3x（估計） | 偏貴 |
| P/B | 6.1x | n/a | 約 3x（估計） | 偏貴 |
| PEG | 2.04 | n/a | 約 1.5（估計） | 偏貴 |
| 分析師平均目標價 | 557.2 USD（+6.5%） | n/a | n/a | 小幅上行 |
| 分析師推薦均值 | 1.66（Buy） | n/a | n/a | 偏多 |
| Beta | 0.68 | n/a | 約 1.0（估計） | 低波動 |
| 機構持股比例 | 90.4% | n/a | n/a | 高 |
| Short interest / 流通股 | 1.6% | 月增約 +19.6% | n/a | 低 |

## Red flags
- FCF / NI 連續低於 0.9（2025 為 0.74，TTM 為 0.72），現金轉換能力弱於健康門檻。
- 2026 TTM 股東總回報（buyback 4.02B + 股利 2.91B = 6.93B）超過 FCF 5.08B，差額靠舉債支應；total debt 由 2024 年底 22.6B 升至 2026 Q3 26.7B，net debt 由 16.8B 升至 22.8B。
- Q3 2026 GAAP 淨利年減 -12.3%，報告營業利益率由 27.5% 降至 22.9%，毛利率年減約 2.0 個百分點，需追查特殊項目與非經常性損益（Other Income Expense -0.35B）。
- 估值偏高: GAAP trailing P/E 35.2x、EV/EBITDA 19.1x、P/FCF 約 47x、P/B 6.1x，對成長速度（長期營收 CAGR 約 1%、調整後 EPS 年增約 9%–10%）而言溢價明顯。
- 有形資產淨值為負（-1.55B），商譽 27.9B 占總資產約 32%，若未來出現減損，帳面權益與 ROE 會受壓。
- 流動比率 0.86、速動比率 0.64、營運資金為負，短期流動性偏緊。
- 資本支出占營收 15.5%、capex / D&A 約 1.40x，擴張期內 FCF 恐持續受壓。
- 資料一致性: yfinance info freeCashflow（4.19B）與 derived FCF（5.08B）差距約 0.89B；info EBITDA（13.82B）與季度 EBITDA 加總（13.41B）差距約 0.41B；trailing EPS（14.87）與季度 GAAP EPS 加總（15.05）不一致。以上未能於工具輸出內解釋，需下游在引用時注意來源。
- 分部結構、guidance 文字、債務到期結構為 DATA_UNAVAILABLE，無法評估這些面向的變化。
- 內部人交易規模小，但 CLO Bichara 於 2026-11-02 同時行權與賣出，為近期最明確的內部人動向。

FUNDAMENTALS REPORT COMPLETE
