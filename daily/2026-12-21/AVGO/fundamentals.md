# Fundamentals — AVGO as of 2026-12-21

## Executive summary
AVGO 基本面屬高成長且高獲利: 財年 FY2025 (截至 2025-10-31) 營收 63.9B USD (+23.9% YoY), GAAP 淨利率 36.2%, FCF 26.9B USD 約為淨利的 1.16 倍; FY2026 季營收明顯加速 (Q3 FY26 營收 29.6B USD, +85.5% YoY), 淨負債由 FY2025 的 49.0B USD 降至快取中最新資產負債表的 28.8B USD。估值仍偏高: 以 non-GAAP 近四季 EPS 合計 11.72 計 trailing P/E 約 33.4x, EV/EBITDA 29.7x, P/FCF 約 41–56x; 以 consensus epsCurrentYear 19.75 計前瞻 P/E 約 19.8x。6 個月內部人合計賣出約 530.5M USD、無公開市場買進; 51 位分析師中 48 位為買入或強買, 平均目標價 502.07 USD (較 391.05 高 28.4%)。結論: 財務體質健康, 估值偏高但有成長支撐, 本報告不提供交易建議。

## 資料範圍與口徑
- 股價與 info 欄位: 最新報價 391.05 USD (regularMarketTime 換算約 2026-12-18 收盤, cached_at 2026-12-20)。資料來源為快取 (source: cache), 屬正常。
- 年度損益 / 資產負債 / 現金流: 僅到 FY2025 (2025-10-31)。
- 季度損益 / 現金流: 最新到 2026-07-31 (Q3 FY26)。
- info 的 TTM 欄位 (totalRevenue, freeCashflow, totalCash, totalDebt 等) 對應 FY2026 (lastFiscalYearEnd 2026-10-31), 含 Q4 FY26 (2026-12-09 公布)。
- 全部資料日期皆不晚於 2026-12-21; 唯一的未來日期為下次財報預定日 2027-03-03 (isEarningsDateEstimate: false), 屬排程資訊。
- 金額單位: 全部為 USD, 以 B (十億美元) 或 M (百萬美元) 標示; 本報告不涉及 TWD/KRW。
- 工具說明: 任務書列出的 kind (statements / ratings / holders) 在 pipeline/tools/yf.py 不存在, 改用 financials / balance_sheet / cashflow / quarterly_fin / quarterly_cf / earnings_dates / insider / rec_summary / recommendations。major_holders / inst_holders 未取得, 持股集中度僅引用 info 的 heldPercentInsiders / heldPercentInstitutions。
- 分部營收: info.longBusinessSummary 只描述 Semiconductor Solutions 與 Infrastructure Software 兩大分部, 無分部營收數字, 分部占比 n/a。

## Revenue & profitability

### 營收成長 (USD B)
| 財年 | 營收 | YoY |
|---|---|---|
| FY2022 | 33.203 | n/a |
| FY2023 | 35.819 | +7.9% |
| FY2024 | 51.574 | +44.0% |
| FY2025 | 63.887 | +23.9% |

- FY2022–FY2025 3 年 CAGR 約 24.4%。FY2023–FY2025 2 年 CAGR 約 33.6%。
- 季度: Q3 FY25 15.952 → Q4 FY25 18.015 → Q1 FY26 19.311 → Q2 FY26 22.187 → Q3 FY26 29.591。Q3 FY26 YoY +85.5%。
- 由 info totalRevenue 106.53B USD (FY26 TTM) 減去 Q1–Q3 FY26 合計 71.089B, 推算 Q4 FY26 營收約 35.4B USD, 相對 Q4 FY25 18.015B 約 +96.7%, 與 info revenueGrowth 0.967 吻合 (推算值)。
- FY26 TTM 營收 106.53B USD, 較 FY25 +66.7%。

### 獲利能力 (財年 GAAP)
| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 毛利率 | 66.5% | 68.9% | 63.0% | 67.8% |
| 營業利益率 | 43.0% | 45.9% | 29.1% | 40.8% |
| 淨利率 | 34.6% | 39.3% | 11.4% | 36.2% |
| 淨利 (USD B) | 11.495 | 14.082 | 5.895 | 23.126 |

- FY2024 淨利大幅下滑, 主因收購 VMware 之後的無形資產攤銷 (FY24 攤銷 3.244B USD 為 D&A 項目, 折舊攤銷合計 10.01B) 與特殊費用 1.533B USD。FY2025 回升。
- 季度 GAAP 毛利率 Q3 FY26 69.1%、Q2 FY26 69.5%、Q1 FY26 68.1%; 營業利益率 Q3 FY26 54.3%、Q2 FY26 48.9%、Q1 FY26 44.9%。
- Q4 FY25 淨利 8.518B USD 高於營業利益 7.654B USD, 應有稅務項目影響 (數據未拆解)。
- info TTM 口徑: 毛利率 74.1%、營業利益率 51.7%、淨利率 42.7%、EBITDA 利潤率 60.0%。
- ROE: FY2025 以平均股東權益計算為 31.0% (23.126 / 平均 74.485B); info returnOnEquity 為 46.9% (TTM, 口徑不同)。
- ROIC: FY2025 NOPAT 約 19.30B USD (EBIT 25.939B × (1 − 稅率 25.57%)), 平均投入資本 140.8B USD, 約 13.7%。
- 標準化 EBITDA FY2025 35.322B USD, 利潤率 55.3%。

## Cashflow & balance sheet

### 現金流品質 (USD B)
| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營業現金流 | 16.736 | 18.085 | 19.962 | 27.537 |
| 資本支出 | 0.424 | 0.452 | 0.548 | 0.623 |
| FCF | 16.312 | 17.633 | 19.414 | 26.914 |
| FCF 利潤率 | 49.1% | 49.2% | 37.6% | 42.1% |
| FCF / 淨利 | 1.42 | 1.25 | 3.29 (淨利被攤銷壓低) | 1.16 |

- FY2025 營業現金流與 FCF 關係: 27.537 − 0.623 = 26.914, 與 FCF 欄位吻合。OCF/淨利 1.19。
- 季度 FCF / 淨利: Q4 FY25 0.88、Q1 FY26 1.09、Q2 FY26 1.10、Q3 FY26 1.04; 近四季合計 FCF 39.40B / 淨利 38.27B = 1.03。
- SBC (股票報酬) FY2025 7.568B USD, 占營收 11.8%; FCF 扣除 SBC 後約 19.35B USD。這是品質面需留意的扣除項。
- info 的 freeCashflow 為 33.23B USD, operatingCashflow 為 47.24B USD, 兩者差距 (約 14B) 無法由資本支出解釋, 與季度加總不一致 (見 Red flags)。

### 資產負債表
| 項目 (USD B) | FY2025 (2025-10-31) | 最新 (info, 2026-10-31) |
|---|---|---|
| 現金 | 16.178 | 29.608 |
| 總負債 | 65.136 | 58.382 |
| 淨負債 | 48.958 | 28.774 |
| 淨負債 / EBITDA | 1.39x (標準化 EBITDA) | 0.45x (TTM EBITDA 63.88) |
| 流動比率 | 1.71x (31.573 / 18.514) | 2.94x |
| 負債 / 股東權益 | 0.80x (65.136 / 81.292) | 0.52x (info debtToEquity 51.9%) |
| 股東權益 | 81.292 | 約 112.6 (由 P/B 16.61 與股價推算) |
| 總資產 | 171.092 | n/a |
| 商譽 + 無形資產 | 130.074 (占總資產 76.0%) | n/a |
| 有形淨值 | -48.782 | n/a |

- FY2025 利息支出 3.210B USD, EBIT / 利息 約 8.1x。
- 債務規模: FY2024 發行債務 39.954B USD (VMware 收購融資), FY2025 償還 18.478B USD、發行 15.666B USD, 淨償還 2.812B USD; 最新總債務 58.382B USD 仍高, 但淨負債已明顯下降。
- 有形淨值為負 (-48.8B USD), 資產品質以商譽與無形資產為主, 減損風險需追蹤。

## Capital allocation & insider signal

### 資本配置 (USD B)
| 項目 | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 前三季 (季度) |
|---|---|---|---|---|---|
| 資本支出 | 0.424 | 0.452 | 0.548 | 0.623 | 0.250 + 0.231 + 0.532 = 1.013 |
| 股利支出 | 7.032 | 7.645 | 9.814 | 11.142 | 3.086 + 3.092 + 3.103 = 9.281 |
| 庫藏股買回 | 8.455 | 7.685 | 12.392 | 6.310 | 7.850 + 0.600 + 0 = 8.450 |

- 資本支出占營收由 FY2022 的 1.3% 降至 FY2025 的 0.98%; 但 Q3 FY26 單季升至 1.8%, 需留意是否轉為上升趨勢。
- 股利: 季股息 0.72 USD (年化 dividendRate 2.88 USD, 殖利率 0.74%)。FY2025 股利支出 YoY +13.5%。FCF / 股利: FY2025 2.42x; 近四季合計 3.26x, 股利有充足覆蓋。
- 股東報酬: FY2025 股利 + 買回合計 17.45B USD, 占 FCF 的 64.8%。
- 股數: FY2025 流通股 4.741B, 目前 info sharesOutstanding 4.784B, 仍略為增加。買回金額 (FY25 6.31B) 低於 SBC (FY25 7.57B), 買回並未完全抵銷股權稀釋。
- 手動驗算: TTM GAAP EPS 9.36 × 4.784B 股 ≈ 44.8B USD, 與 info netIncomeToCommon 45.47B USD 相近。

### 內部人交易 (視窗 2026-06-21 至 2026-12-21, 來源: insider)
| 日期 | 內部人 (職位) | 類型 | 股數 | 金額 (USD) | 價格 (USD) |
|---|---|---|---|---|---|
| 2026-12-14 | SAMUELI HENRY (董事) | 公開市場賣出 | 70,182 | 25.0M | 349.46–365.17 |
| 2026-12-14 | SAMUELI HENRY (董事) | 公開市場賣出 | 631,624 | 225.0M | 349.35–365.77 |
| 2026-07-10 | BRAZEAL MARK DAVID (法務長) | 公開市場賣出 | 25,000 | 10.03M | 401.33 |
| 2026-07-08 | BRAZEAL MARK DAVID (法務長) | 公開市場賣出 | 25,000 | 9.48M | 379.19 |
| 2026-07-08 | DELLY GAYLA J (董事) | 公開市場賣出 | 1,890 | 0.73M | 385.38 |
| 2026-06-29 | PAGE JUSTINE F. (董事) | 公開市場賣出 | 1,602 | 0.60M | 373.86 |
| 2026-06-25 | BRAZEAL MARK DAVID (法務長) | 公開市場賣出 | 25,000 | 9.68M | 387.00 |
| 2026-06-24 | SAMUELI HENRY (董事) | 公開市場賣出 | 654,241 | 250.0M | 377.61–388.17 |

- 公開市場賣出合計: 1,434,539 股, 約 530.5M USD (賣出 1,356,047 股 / 500.0M USD 來自 SAMUELI HENRY)。
- 公開市場買進: 視窗內無。 (YOU HARRY L 買進 1,000 股於 2026-06-11, 落在視窗外)。
- 非市場交易, 未計入賣出: SAMUELI HENRY 贈與 75,313 股 (2026-12-14) 與 336,893 股 (2026-06-24); DELLY GAYLA J 贈與 500 股 (2026-07-10)。O'Toole 50,000 股獎勵 (2026-06-15) 為授予, 非市場交易。
- 規模: 530.5M USD / 市值 1,870.8B USD = 約 0.03%。占市值比例極小, 但方向為單邊賣出。
- 解讀: 大額賣出集中於董事 SAMUELI HENRY, 且賣價 349–388 USD 低於目前股價 391.05 USD。是否屬 10b5-1 預定計畫: n/a (資料未提供)。
- 持股: 內部人持股 1.96% (heldPercentInsiders), 機構持股 79.6% (heldPercentInstitutions)。
- 前期 (2025-12) 另有 CEO TAN HOCK E 於 2025-12-18 與 2025-12-23 合計賣出約 230,000 股, 不在本次視窗, 僅供背景參考。

## Valuation

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| 市值 | 1,870.8B USD | 391.05 × 4.784B 股 |
| 企業價值 (EV) | 1,899.5B USD | 市值 + 總債務 58.4B − 現金 29.6B |
| Trailing P/E (GAAP) | 41.8x | info, EPS 9.36 |
| Trailing P/E (non-GAAP 近四季) | 約 33.4x | 近四季 EPS 2.05 + 2.44 + 3.32 + 3.91 = 11.72 |
| 前瞻 P/E (採用) | 約 19.8x | info epsCurrentYear 19.75 (priceEpsCurrentYear 19.80) |
| 前瞻 P/E (info forwardPE) | 12.7x | forwardEps 30.69, 與季度共識不一致, 不採用 |
| 前瞻 P/E (季度共識年化) | 約 22.9x | 下季 EPS 估計 4.26 × 4 = 17.04 |
| PEG | 0.95 | info pegRatio |
| EV/EBITDA (TTM) | 29.7x | EV 1,899.5B / EBITDA 63.88B |
| P/S (TTM) | 17.6x | 市值 / TTM 營收 106.53B |
| P/FCF | 約 41–56x | 市值 / FCF (推算 TTM OCF−CapEx ≈ 45.9B: 約 41x; info freeCashflow 33.2B: 約 56x) |
| P/B | 16.6x | info priceToBook |
| 股息殖利率 | 0.74% | info dividendYield |

- 板塊中位數 (估計, 非資料來源, 粗略先驗): 半導體大型股 trailing P/E 約 35x、前瞻 P/E 約 25x、EV/EBITDA 約 22x、P/S 約 9x、P/FCF 約 35x。
- 解讀: 以前瞻 P/E 看, 估值未明顯偏離板塊; 以 EV/EBITDA、P/S、P/FCF 看, 估值仍高於估計板塊中位數, 定價需依賴 FY2027 成長兌現。
- 股價位置: 391.05 USD, 距 52 週高點 495.0 USD (歷史高點) 約 −21%; 距 52 週低點 278.0 USD 約 +41%; 高於 50 日均線 334.78 與 200 日均線 368.24。Beta 1.503。

## Key catalysts
- 除息: 2026-12-21 (即分析日), 每股 0.72 USD (info corporateActions 與 exDividendDate 一致)。股利發放日 dividendDate 約 2026-12-31 (由 epoch 換算)。
- 最近一季財報: 2026-12-09 公布 Q4 FY26, EPS 3.91 vs 預估 3.83, 超出 2.14%。
- 過去 8 季 EPS 全數優於預估: 超出幅度分別為 6.11%、0.59%、1.60%、4.38%、1.32%、1.74%、2.53%、2.14% (由舊到新, 平均約 2.6%)。
- 下次財報: 2027-03-03 (排程), 下季 EPS 預估 4.26。
- 指引 (guidance) 文字: 資料未提供, n/a。
- 分部轉變: 分部營收未提供, n/a。AVGO 業務描述提及 AI networking 與 VMware 基礎架構軟體, 量化影響 n/a。
- 分析師: 目標價 中位數 490 USD (+25.3%), 最高 690 USD (+76.4%), 最低 350 USD (−10.5%)。

## Analyst ratings (來源: rec_summary, recommendations)
| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 本月 (0m) | 8 | 40 | 3 | 0 | 0 |
| −1 月 | 8 | 39 | 3 | 0 | 0 |
| −2 月 | 8 | 40 | 2 | 0 | 0 |
| −3 月 | 7 | 40 | 3 | 0 | 0 |

- 推薦均值 1.27 (info recommendationKey: strong_buy, 1 為最強買進)。
- 評等分布 51 家中 48 家買入或強買, 無賣出評等, 近四個月結構穩定。
- 目標價: 均值 502.07 USD (+28.4%)、中位數 490.00 USD (+25.3%)。
- 注意: info numberOfAnalystOpinions 為 47, rec_summary 合計為 51, 兩者口徑不同。

## Metrics table
| Metric | Latest | YoY | Sector median (估計) | Verdict |
|---|---|---|---|---|
| 營收 (FY2025, USD B) | 63.887 | +23.9% | n/a | 高成長 |
| 營收 (Q3 FY26, USD B) | 29.591 | +85.5% | n/a | 加速 |
| 營收 TTM (FY26, USD B) | 106.53 | +66.7% | n/a | 高成長 |
| 毛利率 (FY2025) | 67.8% | +4.8pp | 約 60% | 優 |
| 營業利益率 (FY2025, GAAP) | 40.8% | +11.7pp | 約 20% | 優 |
| 淨利率 (FY2025, GAAP) | 36.2% | +24.8pp | 約 15% | 優 |
| ROE (FY2025, 平均權益) | 31.0% | n/a | 約 15% | 優 |
| ROIC (FY2025) | 約 13.7% | n/a | 約 12% | 中上 |
| FCF 利潤率 (FY2025) | 42.1% | +4.5pp | 約 25% | 優 |
| FCF / 淨利 (FY2025) | 1.16 | 由 3.29 降至 1.16 | 約 1.0 | 健康 |
| 淨負債 / EBITDA (最新 TTM) | 0.45x | 由 1.39x (FY25) 降 | 約 1.0x | 健康 |
| 流動比率 (最新) | 2.94x | n/a | 約 1.8x | 優 |
| 負債 / 股東權益 (最新) | 0.52x | n/a | 約 0.6x | 中性 |
| 股息覆蓋 (FCF / 股利, FY2025) | 2.42x | n/a | n/a | 充足 |
| 股息殖利率 | 0.74% | n/a | 約 0.9% | 低 |
| SBC / 營收 (FY2025) | 11.8% | n/a | 約 5% | 偏高, 需留意 |
| 內部人 6 個月淨買賣 | 淨賣 530.5M USD | n/a | n/a | 偏負面訊號 |
| Trailing P/E (non-GAAP 近四季) | 約 33.4x | n/a | 約 35x | 中性 |
| 前瞻 P/E (epsCurrentYear) | 約 19.8x | n/a | 約 25x | 中性偏低 |
| EV/EBITDA (TTM) | 29.7x | n/a | 約 22x | 偏高 |
| P/S (TTM) | 17.6x | n/a | 約 9x | 偏高 |
| P/FCF | 約 41–56x | n/a | 約 35x | 偏高 |
| 分析師評等 (買入以上占比) | 48 / 51 (94%) | n/a | 約 60% | 強 |
| 目標價均值 vs 現價 | 502.07 vs 391.05 (+28.4%) | n/a | n/a | 有上行空間 (分析師觀點) |

## Red flags
- 估值偏高: EV/EBITDA 29.7x、P/S 17.6x、P/FCF 約 41–56x, 定價隱含 FY2027 成長持續兌現。
- 商譽與無形資產占總資產 76%, 有形淨值為負 (−48.8B USD, FY2025), 收購減損與再融資風險需追蹤。
- SBC 占營收 11.8%, 買回金額 (FY25 6.31B) 低於 SBC (7.57B), 股數仍在增加 (4.741B → 4.784B)。
- 內部人 6 個月公開市場賣出 530.5M USD, 無買進; 賣出集中於董事 SAMUELI HENRY, 且賣價低於目前股價。
- 資料一致性問題:
  - info forwardEps 30.69 與季度共識 (下季 4.26) 及 epsCurrentYear 19.75 不一致, 故前瞻 P/E 採用 19.8x 而非 12.7x。
  - info trailingEps 9.36 (GAAP) 與季報 EPS 合計 11.72 (推定為 non-GAAP) 口徑不同, 已分別列示。
  - info freeCashflow 33.2B 與 operatingCashflow 47.2B 之間差距約 14B, 無法由資本支出解釋, P/FCF 以範圍表示。
  - info numberOfAnalystOpinions 47 與 rec_summary 合計 51 不一致。
- 利潤波動: FY2024 GAAP 淨利率僅 11.4%, 顯示攤銷與特殊項目對 GAAP 獲利影響大。
- 利息負擔: FY2025 利息支出 3.21B USD, 雖 EBIT / 利息 約 8.1x, 仍是固定成本。
- 資料缺口: 分部營收、指引文字、主要股東 (major_holders / inst_holders 未取得)、FY2026 年度完整三大報表 (僅有 info TTM 欄位) 皆 n/a。

FUNDAMENTALS REPORT COMPLETE
