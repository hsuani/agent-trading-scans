# Fundamentals — HPE as of 2026-12-03

## Executive summary
HPE 的營運動能明顯轉強: FY25 營收 34.30B USD、yfinance info 推算 TTM 營收 46.74B USD（revenueGrowth +50.3%，為 FY26 Q4 yoy 反推值），季度毛利率由 Q3 FY25 的 29.2% 升至 Q3 FY26 的 40.1%，7/31 淨負債已由 FY25 的 16.59B USD 降至 14.03B USD，TTM FCF 約 4.2B USD。風險面在於 GAAP 獲利品質偏弱（FY25 GAAP 淨利僅 0.057B USD，非 GAAP 調整項合計 -1.83B USD）、有形淨值為負（-2.94B USD）、存貨在三季內增加 86%，且 6 個月內內部人淨賣出 39.6M USD。估值方面，yfinance 的 forward P/E 7.7x、EV/EBITDA 8.9x、P/FCF 約 14x 看似偏低，但 trailing P/E 在不同資料來源間差距很大（yfinance 14.96x vs GAAP 約 23.9x），在 GAAP 獲利可延續被確認之前，「便宜」的結論僅能視為暫定。

資料時點: 本報告以 2026-12-03 為分析基準日。價格快取時點為 2026-12-02 17:03 UTC（現價 45.88–45.94 USD）。最近一次財報（FY26 Q4，期末 2026-10-31）已於 2026-11-23 公布，早於基準日，未使用任何 2026-12-03 之後的資料。yfinance 年度報表仍只到 FY25（2025-10-31），季度報表到 2026-07-31（Q3 FY26）；FY26 全年數字僅能由 info 欄位反推。

## Revenue & profitability

**年度營收與成長（USD B）**

| 年度（10 月結） | 營收 | YoY | GAAP 毛利率 | GAAP 營業利益率 | GAAP 淨利率 |
|---|---|---|---|---|---|
| FY22 | 28.50 | n/a | 33.4% | 2.7% | 3.0% |
| FY23 | 29.14 | +2.2% | 35.1% | 7.2% | 7.0% |
| FY24 | 30.13 | +3.4% | 32.8% | 7.3% | 8.6% |
| FY25 | 34.30 | +13.8% | 30.3% | -1.3% | 0.2% |
| FY26 TTM（info 反推） | 46.74 | +36%（對 FY25） | n/a | n/a | n/a |

- 3 年營收 CAGR（FY22→FY25）為 6.4%。工具無 FY21 資料，無法計算 4–5 年 CAGR。
- FY25 營收跳升與資產負債表吻合: 商譽與無形資產由 FY24 的 18.60B USD 增至 FY25 的 30.14B USD，且 FY25 Q3 現金單季減少 7.06B USD、同期發行債務 5.08B USD。這與大型併購的時點吻合（推測；工具輸出未列出併購名稱，需與 10-K 核對）。
- 分部: longBusinessSummary 列出五大分部（Server、Hybrid Cloud、Networking、Financial Services、Corporate Investments and Other）。工具未提供分部營收與利潤，分部結構的變化為 n/a。

**季度趨勢（USD B，GAAP，營業利益依 yfinance 的 Operating Income 欄位）**

| 季度（期末） | 營收 | YoY | 毛利率 | 營業利益率 | 普通股淨利 | 稀釋 EPS (GAAP) | FCF |
|---|---|---|---|---|---|---|---|
| Q3 FY25（2025-07-31） | 9.14 | n/a | 29.2% | 4.7% | 0.28 | 0.21 | 0.73 |
| Q4 FY25（2025-10-31） | 9.68 | n/a | 33.5% | 4.2% | 0.15 | 0.11 | 1.82 |
| Q1 FY26（2026-01-31） | 9.30 | n/a | 35.9% | 6.3% | 0.42 | 0.31 | 0.61 |
| Q2 FY26（2026-04-30） | 10.68 | n/a | 36.5% | 7.7% | 0.60 | 0.44 | 0.83 |
| Q3 FY26（2026-07-31） | 12.21 | +33.7% | 40.1% | 12.0% | 1.51 | 1.06 | 0.90 |
| Q4 FY26（2026-10-31，反推） | 約 14.55 | +50.3% | n/a | n/a | n/a | n/a（調整後 EPS 1.43，見 Key catalysts） | 約 1.96 |

- 營收 TTM（Q4 FY25–Q3 FY26）為 41.87B USD；加上反推的 Q4 FY26 後，FY26 全年約 46.74B USD，與 info.totalRevenue 一致。
- 毛利率連續四季改善，Q3 FY26 的 40.1% 為本次資料中的最高點。
- Q3 FY26 的 GAAP 淨利（1.51B USD）含 +373M USD 的 Total Unusual Items（yfinance 季度欄位），正常化淨利為 1.21B USD。Q3 的 GAAP EPS 1.06 因此不能視為核心獲利的代表值。

**獲利能力**

- TTM（至 Q3 FY26）: 毛利 15.38B USD（毛利率 36.7%）；EBIT（yfinance 定義）3.28B USD（7.8%）；GAAP 營業利益 2.60B USD（6.2%）；普通股淨利 2.68B USD（淨利率 6.4%）；GAAP 稀釋 EPS 合計 1.92 USD。
- ROE: info.returnOnEquity 為 16.9%；以 TTM 普通股淨利 2.68B USD 除以 7/31 股東權益 26.51B USD 計算約 10.1%。FY25 普通股淨利為 -0.059B USD，ROE 為負。
- ROIC（估計）: TTM EBIT 3.28B × (1 - 25.6%，FY25 稅率) ≈ NOPAT 2.44B USD；投入資本 = 有息負債 20.24B + 股東權益 26.51B - 現金 6.22B = 40.54B USD，ROIC 約 6.0%。此為估計值，非工具直接輸出。
- 品質提醒: FY25 yfinance 正常化淨利為 1.42B USD，GAAP 淨利僅 0.057B USD，差額來自 Total Unusual Items -1.83B USD。Q4 FY25 單季 unusual 為 -413M USD，Q1 FY26 為 -117M USD，Q2 FY26 為 -78M USD，Q3 FY26 為 +373M USD。GAAP 與調整後數字的差距長期偏大，需在讀 EPS 時區分口徑。

## Cashflow & balance sheet

**現金流（USD B）**

| 年度 | 營業現金流 | 資本支出 | FCF | FCF 利潤率 | FCF / 普通股淨利 |
|---|---|---|---|---|---|
| FY22 | 4.59 | 3.12 | 1.47 | 5.2% | 1.69x |
| FY23 | 4.43 | 2.83 | 1.60 | 5.5% | 0.79x |
| FY24 | 4.34 | 2.37 | 1.97 | 6.6% | 0.77x |
| FY25 | 2.92 | 2.29 | 0.63 | 1.8% | n/m（淨利近乎 0） |
| TTM（至 Q3 FY26） | 約 6.57（info 反推含 Q4） | 2.54 | 4.16 | 9.9% | 1.49x（對 TTM GAAP 淨利 2.79B） |

- info.freeCashflow 為 4.29B USD，FCF 利潤率 9.2%（以 info.totalRevenue 46.74B USD 計）。
- FCF 在 FY25 大幅下滑，主要原因是營業現金流由 FY24 的 4.34B USD 降至 2.92B USD。TTM 已回到約 4.2B USD，但 9M FY26 的季度 FCF 波動大（Q1 0.61B、Q2 0.83B、Q3 0.90B），不宜以單一季度外推。
- FCF / 淨利 TTM 1.49x，高於 0.9 的健康門檻；但 FY23–FY24 的比值約 0.8，屬於中間值。

**資產負債表（USD B）**

| 項目 | FY25（10-31） | 7/31/2026 | 變化 / 備註 |
|---|---|---|---|
| 現金及約當現金 | 5.77 | 6.22 | +0.44 |
| 有息負債總額 | 24.08 | 20.24 | -3.83（9M 淨還債 2.1B） |
| 淨負債 | 16.59 | 14.03 | -2.56；info 口徑 12.89（totalDebt 18.65 - totalCash 5.75，期末未明） |
| 股東權益 | 24.69 | 26.51 | +1.83 |
| 有形淨值 | -5.45 | -2.94 | 仍為負值 |
| 商譽＋無形資產 | 30.14 | 29.45 | 佔總資產約 35% |
| 存貨 | 6.35 | 11.82 | +86%（三季） |
| 應收帳款 | 4.92 | 5.82 | +18% |
| 流動比率 | 1.01x | 1.11x | info 口徑 1.05x |
| 速動比率 | n/a | n/a | info 0.46x |
| 負債 / 權益 | 0.98x | 0.76x | info debtToEquity 67.5%（0.68x） |

- 淨負債 / EBITDA: 以 7/31 淨負債 14.03B USD 除以 info TTM EBITDA 8.40B USD，約 1.7x；FY25 以正常化 EBITDA 6.21B USD 計為 2.7x。槓桿有下降趨勢。
- 利息覆蓋: TTM 淨利息費用約 0.46B USD（季度 net interest 加總），TTM EBIT 3.28B USD，覆蓋倍數約 7.1x。
- 資產負債表的 Other Non Current Assets 與 Other Non Current Liabilities 在 2025-10-31 與其他季度的數字差距很大（1.54B vs 13.8B；0.79B vs 8.7B），疑為分類口徑變化，本報告不以此兩欄作結論。

## Capital allocation & insider signal

**資本配置**

- 資本支出: 佔營收比由 FY22 的 11.0% 降至 FY25 的 6.7%；TTM 為 6.1%。但季度絕對值回升（Q1 FY26 0.57B、Q2 0.58B、Q3 0.75B USD），與 AI 系統與資料中心相關投入的增加方向一致（推測；分部資料缺）。
- 股息: FY25 現金股息合計 0.80B USD（普通股 0.68B + 特別股 0.11B）。FY25 FCF 0.63B USD，覆蓋率 0.79x，未被 FCF 完全覆蓋；TTM FCF 4.16B USD 對 TTM 股息約 0.86B USD，覆蓋率約 4.9x。info 的 payoutRatio 為 28.7%，dividendRate 0.68 USD，dividendYield 1.46%。
- 回購: FY25 回購 0.20B USD；9M FY26 回購 0.45B USD（Q1 0.158、Q2 0.154、Q3 0.135）。
- 股本: 普通股數由 10/31/25 的 1,318.3M 股增至 7/31/26 的 1,328.1M 股（+0.7%）；FY25 股票基礎報酬（SBC）0.64B USD，約為營收 1.9%。回購規模不足以抵銷發行與 SBC，淨稀釋仍存在。
- 負債與特別股: 9M FY26 債務償還 4.69B USD、發行 2.55B USD，淨還債約 2.1B USD。FY24 發行特別股 1.46B USD，之後每季支付特別股股息約 29M USD。

**內部人交易（yfinance insider，基準日前 6 個月，2026-06-02 至 2026-12-02）**

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-06-03 | Reiner Gary M | Director | 市場賣出 @54.77 | 20,000 | 1.10 |
| 2026-06-22 | Karros Kirt P | Officer and Treasurer | 市場賣出 @48.50 | 18,785 | 0.91 |
| 2026-07-22 | Karros Kirt P | Officer and Treasurer | 市場賣出 @47.02 | 23,675 | 1.11 |
| 2026-09-11 | Neri Antonio F | CEO | 市場賣出 @60.44 | 250,000 | 15.11 |
| 2026-09-14 | Reiner Gary M | Director | 市場賣出 @56.91 | 17,000 | 0.97 |
| 2026-09-29 | Rahim Rami | Officer | 市場賣出 @61.42 | 34,456 | 2.12 |
| 2026-10-05 | Neri Antonio F | CEO | 市場賣出 @68.31 | 250,000 | 17.08 |
| 2026-11-16 | Rahim Rami | Officer | 市場賣出 @46.34 | 25,555 | 1.18 |

- 市場賣出合計 8 筆，639,471 股，約 39.6M USD；市場買入 0 筆。
- 非市場交易（不計入淨買賣）: 2026-07-02 Rahim 以 41.23 價格行使衍生性證券 1,122,365 股（exercise，非市場買入）；2026-07-07 Rahim 贈與 655,427 股；2026-07-20 Karros 行使 40,282 股；2026-06-30 與 2026-09-30 董事股票獎勵各約 1,700–1,800 股（合計約 3,500 股）。
- 規模: 39.6M USD 約為市值 60.46B USD 的 0.07%，量小。但 CEO Neri 在 9/11 與 10/5 分別以 60.44 與 68.31 USD 賣出 500,000 股，合計約 32.2M USD，佔 6 個月賣出金額的約 81%。目前股價 45.94 USD，較 10/5 的賣出價低約 33%。
- 內部人持股比例 0.26%（yfinance heldPercentInsiders）。
- 機構持股 89.9%（2,197 家）。前十大: BlackRock 10.2%（135.4M 股，季增 +1.0%）、Vanguard（合計約 11.5%，合併兩個實體）、State Street 5.1%、Capital World Investors 4.05%（季減 9.7%）、JPMorgan 3.8%（季增 25.7%）、Elliott Investment Management 2.03%（27.0M 股，季減 16.3%）。Elliott 減碼為值得留意的訊號。
- 做空比例: short percent of float 4.06%。

**治理（yfinance 風險分數，1 為最低，10 為最高）**: overallRisk 6、compensationRisk 9（高）、auditRisk 2、boardRisk 1、shareHolderRightsRisk 6。薪酬風險分數偏高。

## Valuation

- 價格與市值: 現價 45.94 USD（快取 2026-12-02）；市值 60.46B USD（45.94 USD × 1,316M 股，已驗證與 info.marketCap 一致）；企業價值 EV 74.37B USD。
- 交叉驗證: TTM GAAP 稀釋 EPS 1.92 USD × 約 1.40B 稀釋股數 ≈ 2.69B USD，與普通股淨利 2.68B USD 相符，確認 GAAP EPS 口徑。
- P/E 分歧: yfinance trailingPE 14.96x（隱含 EPS 約 3.07 USD）與 GAAP TTM 1.92 USD 所算的 23.9x 差距大。earnings_dates 中的季度 EPS 為調整後口徑（例如 Q2 FY26 調整後 0.79 USD，GAAP 0.44 USD），因此 yfinance 的 trailing P/E 很可能使用調整後 EPS，但 Q3 FY26 調整後 EPS 在工具中為 n/a，無法完整重算。
- Forward P/E 7.73x（隱含 forward EPS 約 5.94 USD），與 priceEpsCurrentYear 反推的 5.2x 不一致，且 forward P/E 與 PEG（4.11x）同時出現，表示 yfinance 的前瞻數字需要獨立驗證。下一季 Q1 FY27 的一致預期 EPS 為 1.36 USD，年化約 5.4 USD，與 forward EPS 的數量級相近。
- EV/EBITDA 8.85x（EV 74.37B / TTM EBITDA 8.40B）。
- P/FCF 14.1x（市值 60.46B / info FCF 4.29B）；以 TTM 季度 FCF 4.16B USD 計為 14.5x。
- P/S 1.29x（市值 / TTM 營收 46.74B）；P/B 2.19x（每股淨值 20.94 USD）。
- 價格位置: 50 日均線 55.89 USD（現價低於 17.8%）；200 日均線 43.33 USD（現價高於 6.0%）；52 週區間 19.84–73.56 USD（現價距高點 -37.6%、距低點 +131%）。近 10 日平均量 24.3M 股，3 個月平均量 21.3M 股。Beta 1.47。
- 分析師: 21 位，目標價均值 64.77 USD（+41%）、中位數 65.00 USD、高點 88.00、低點 50.00；recommendationMean 1.96（buy 區間）。

## Key catalysts

- **Q4 FY26 財報（2026-11-23 已公布）**: 調整後 EPS 1.43 USD，一致預期 1.29 USD，超出 11.0%。這是最近一次的正面事件，但工具中未有營收與毛利細節，Q4 FY26 的 GAAP 數字需等 10-K（預計 2026-12 前後）確認。
- **下一次財報**: 估計 2027-03-02（yfinance 為估計日）；Q1 FY27 一致預期調整後 EPS 1.36 USD。
- **除息**: yfinance exDividendDate 約 2026-12-10；最近一次股息 0.143 USD，年化股息 rate 0.68 USD。
- **FY26 年報**: 截至基準日，yfinance 年報仍為 FY25。FY26 全年資料（含 Q4 GAAP 數字與分部）是下一個資訊更新點。
- **併購整合與分部**: 商譽與無形資產大幅增加，後續的整合進度、分部營收轉移與潛在減損為需追蹤的項目。工具未提供分部數字，此項為 n/a。
- **股價區間**: 股價在 50 日均線下方，但仍在 200 日均線之上，近期波動大。內部人於高檔（60–68 USD）的賣出，與目前價位的對比會是市場情緒的觀察點。

## Metrics table

金額單位: USD（B = 十億美元，M = 百萬美元）。估計值（標示「估計」）為分析師經驗判斷，非工具輸出。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY25（USD B） | 34.30 | +13.8% | 約 +5%（估計） | 成長強於同業（估計） |
| 營收 TTM FY26，info 反推（USD B） | 46.74 | +50.3%（Q4 yoy 反推） | n/a | 動能強，需 10-K 確認 |
| 毛利率 TTM | 36.7% | Q3 yoy +10.9pt | 約 25–35%（估計） | 改善中 |
| GAAP 營業利益率 TTM | 6.2% | FY25 -1.3%（FY24 7.3%） | 約 8–12%（估計） | 偏弱 |
| GAAP 淨利率 TTM | 6.4% | FY25 0.2% | 約 6–8%（估計） | 改善中，FY25 為紅旗 |
| ROE（info） | 16.9% | FY25 約 -0.2% | 約 12–18%（估計） | 尚可 |
| ROIC（估計） | 約 6.0% | n/a | 約 8–12%（估計） | 偏弱 |
| FCF 利潤率 TTM（info） | 9.2% | FY25 1.8% | 約 5–8%（估計） | 良好 |
| FCF / 淨利 TTM | 1.49x | FY24 0.77x | >0.9 為健康 | 健康 |
| 淨負債（USD B，7/31） | 14.03 | FY25 16.59（-2.56） | n/a | 改善 |
| 淨負債 / EBITDA | 約 1.7x | FY25 約 2.7x（正常化） | 約 1.5–2.5x（估計） | 中性 |
| 流動比率（7/31） | 1.11x | FY25 1.01x | 約 1.3–1.5x（估計） | 偏緊 |
| 負債 / 權益（7/31） | 0.76x | FY25 0.98x | 約 0.5–0.8x（估計） | 中性 |
| 有形淨值（USD B） | -2.94 | FY25 -5.45 | 通常為正（估計） | 紅旗（但改善） |
| 資本支出 / 營收 TTM | 6.1% | FY25 6.7%，FY22 11.0% | 約 3–5%（估計） | 偏高 |
| 股息覆蓋（TTM FCF / 股息） | 約 4.9x | FY25 0.79x | >1.5x | 健康（TTM） |
| 股本變化（自 FY25 年底） | +0.7% | SBC 1.9% 營收 | 近零（估計） | 輕微稀釋 |
| 內部人 6 個月淨買賣 | 淨賣出 39.6M USD，買入 0 | 佔市值 0.07% | n/a | 淨賣出，量小 |
| Trailing P/E（yfinance） | 14.96x | GAAP 口徑約 23.9x | 約 20–25x（估計） | 來源不一致，待驗證 |
| Forward P/E（yfinance） | 7.73x | n/a | 約 15–20x（估計） | 看似偏低，需驗證 |
| EV/EBITDA（TTM） | 8.85x | n/a | 約 12–16x（估計） | 偏低 |
| P/FCF（TTM） | 14.1x | n/a | 約 20–25x（估計） | 偏低 |
| P/S（TTM） | 1.29x | n/a | 約 1.0x（估計） | 中性 |
| P/B | 2.19x | n/a | 約 2–3x（估計） | 中性 |
| PEG（yfinance） | 4.11x | n/a | n/a | 不可靠（EPS 成長率口徑混亂） |
| 分析師目標價均值 | 64.77 USD（+41%） | n/a | n/a | 共識偏多 |
| Beta | 1.47 | n/a | 約 1.0–1.2（估計） | 波動偏高 |

## Red flags
- GAAP 獲利品質: FY25 GAAP 淨利 0.057B USD，非 GAAP 調整項合計 -1.83B USD；Q3 FY26 的 GAAP EPS 1.06 含 +373M USD 非經常性項目。
- 有形淨值為負（-2.94B USD），商譽與無形資產佔總資產約 35%（29.45B / 83.60B USD），若併購資產表現不如預期，有減損風險。
- 存貨於 FY25 年底至 Q3 FY26 增加 86%（6.35B 至 11.82B USD），應收帳款同步增加；營運資本的占用需要在 Q4 與 FY26 年報中確認。
- FY25 FCF 0.63B USD 未覆蓋股息（覆蓋率 0.79x）；TTM 雖已覆蓋，但 FCF 季度波動大。
- 6 個月內 CEO 與多位董事/高管淨賣出，金額 39.6M USD；雖佔市值比例低，但 CEO 在 60–68 USD 區間的賣出與目前 45.94 USD 的價位形成對照。
- Elliott Investment Management 季減 16.3%（持股 2.03%），Capital World Investors 季減 9.7%；兩大機構同期減碼。
- 薪酬風險分數 9/10（yfinance），治理面的薪酬條件需留意。
- 估值資料不一致: trailing P/E（14.96x vs 約 23.9x）與 forward P/E（7.7x）的來源差距大，PEG 不可靠，估值結論的信心有限。
- 資料缺口: 分部營收與利潤 n/a；FY26 年報未入庫；Q3 FY26 的調整後 EPS 在 earnings_dates 為 null；速動比率與部分資產負債表欄位（Other Non Current Assets/Liabilities）在不同期間口徑不一致。

**資料來源與核對說明**: 本報告所有金額與比率來自 pipeline/tools/yf 輸出（info、financials、quarterly_fin、balance_sheet、quarterly_bs、cashflow、quarterly_cf、earnings_dates、insider、major_holders、inst_holders）。Q4 FY26 營收與 FCF 為由 info.totalRevenue、freeCashflow 減去 9M 季度加總所得的反推值，已以 info.revenueGrowth（+50.3%）交叉核對一致。市值以 price × sharesOutstanding 重算驗證。ROIC 與各項估計倍數為分析師計算或估計，已於表中標示。

FUNDAMENTALS REPORT COMPLETE
