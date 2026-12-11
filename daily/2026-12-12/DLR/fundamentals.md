# Fundamentals — DLR as of 2026-12-12

> 資料來源: pipeline/tools/yf 快取 (cache, 2026-12-11 11:14 UTC); 未發現 post-date 資料。最新季為 2026-09-30 (Q3 2026); 2026-06-30 欄位於 yfinance 多數報表為 null, TTM 以 info 欄位或季度加總補足。
> 單位: 本報告為 USD, 以 B (十億美元) / M (百萬美元) 表示; 全文不混用其他單位。股本以 M shares 表示。
> 估算值 (計算值或 sector median 估算) 均已標註; 非 yfinance 原始欄位。

## Executive summary
DLR 2025 年營收 6.11B USD (YoY +10.0%), 最新季 (2026-09-30) 營收 1.90B USD (YoY +20.6%), 成長動能強; 但 2025 年 GAAP 淨利 1.31B USD 含約 1.00B USD 證券利得, 正常化淨利僅 0.59B USD, 且 2026-09-30 淨負債升至 18.69B USD (YoY +25.2%)、現金由 3.30B USD 降至 0.80B USD, 財務健全度判定為 中等偏弱 (高成長伴隨高槓桿與流動性偏緊, 扣除開發性資本支出後 FCF 為負)。
估值偏高: trailing P/E 66.6x, forward P/E 55.9x, EV/EBITDA 25.0x, 股價 161.80 USD 低於 50 日 (175.15) 與 200 日 (183.94) 均線; 分析師平均目標價 223.70 USD (33 位, 較現價 +38.2%), 但 GAAP 盈餘與現金流指標皆未支持低估論點。

## Revenue & profitability

**營收趨勢 (USD, B)**

| 年度 | 營收 Operating Revenue | YoY | 毛利 Gross Profit | 毛利率 | 營業利益 | 營業利益率 |
|---|---|---|---|---|---|---|
| 2022 | 4.69B | n/a | 2.67B | 57.0% | 0.66B | 14.1% |
| 2023 | 5.48B | +16.7% | 2.88B | 52.6% | 0.73B | 13.3% |
| 2024 | 5.56B | +1.4% | 3.04B | 54.7% | 0.76B | 13.6% |
| 2025 | 6.11B | +10.0% | 3.39B | 55.4% | 0.92B | 15.1% |

- 3 年營收 CAGR (2022→2025): 約 9.2% (2021 年資料為 null, 無法計算 4-5 年 CAGR)。
- 季度趨勢: 2025-06-30 1.49B → 2025-09-30 1.58B → 2025-12-31 1.63B → 2026-03-31 1.64B → 2026-09-30 1.90B (2026-06-30 為 null)。最新季 YoY 為 +20.6% (1.90B / 1.58B), 與 info 欄位 revenueGrowth +20.7% 一致。
- TTM 營收 7.08B USD (info totalRevenue)。
- 業務構成: info 僅描述為 data center / colocation / interconnection 服務, 300+ 設施、55+ metros、30+ 國家; yfinance 不提供分部營收拆分, 無法量化 segment mix (記為 n/a)。

**獲利能力**
- GAAP 淨利 (Net Income Common Stockholders): 2022 0.34B, 2023 0.91B, 2024 0.56B, 2025 1.27B USD。2025 淨利率 20.7%, 但 2025-06-30 季度含 0.93B USD 證券利得 (Gain On Sale Of Security), 不具經常性。
- 正常化淨利 (Normalized Income, yfinance 估算): 2024 0.32B, 2025 0.59B USD, 淨利率約 5.8% 與 9.7%。
- 最新季 (Q3 2026) 淨利 0.20B USD (Net Income 195.3M), 淨利率 10.3%; 季度營業利益率 18.0% (342.7M / 1,902.4M)。
- info 欄位 TTM: profitMargins 13.1%, grossMargins 57.0%, operatingMargins 18.9%, ebitdaMargins 47.6%。
- ROE: info returnOnEquity 3.34% (TTM)。本分析以 2025 年 NI common (1.27B) / 平均 common equity (21.40B) 計算為 5.9%; 以正常化淨利計為 2.8%。
- ROIC (本分析估算): 2025 營業利益 0.92B × (1 − 有效稅率 2.4%) ÷ 平均 invested capital 38.96B ≈ 2.3%。REIT 以 GAAP 為基礎之報酬率偏低, 與 EPS 結構性受折舊 (D&A 1.89B USD, 2025) 壓抑一致。
- EPS 趨勢 (trailing EPS 2.43 USD, forward EPS 2.89 USD); 季度 EPS 見 Key catalysts。

## Cashflow & balance sheet

**現金流 (USD, B)**

| 年度 | 營運現金流 OCF | 投資物業採購 (capex) | FCF (OCF − capex, 本分析定義) | 股利支付 |
|---|---|---|---|---|
| 2022 | 1.66B | 2.64B | −0.98B | 1.45B |
| 2023 | 1.63B | 3.53B | −1.89B | 1.52B |
| 2024 | 2.26B | 2.83B | −0.57B | 1.63B |
| 2025 | 2.41B | 3.18B | −0.77B | 1.73B |

- OCF 2022→2025 CAGR 約 13.3%; 2025 OCF YoY +6.7%。
- FCF 定義說明: yfinance 之 "Free Cash Flow" 欄位數值等於 OCF (2025 為 2.41B), 未扣除投資物業採購。info 的 freeCashflow (TTM 3.93B USD) 大於 info 的 operatingCashflow (TTM 2.70B USD), 內部不一致, 本報告不採用。
- FCF margin (本定義, 2025): −12.6%; OCF margin 2025: 39.5%。
- FCF / NI 比值: OCF / NI common 2025 = 1.90x; OCF / 正常化淨利 2025 = 4.06x。兩者皆 > 0.9, 但主要因 REIT 折舊 (D&A 1.89B) 遠大於 GAAP 淨利, 此比值對 REIT 不具判讀力; 扣除開發性資本支出後 FCF 為負。
- 季度: Q3 2026 OCF 0.38B USD (Q1 2026 為 0.53B USD); Q3 2026 投資物業採購 1.38B USD。

**資產負債表 (USD, B)**

| 項目 | 2025-09-30 | 2025-12-31 | 2026-03-31 | 2026-09-30 |
|---|---|---|---|---|
| Total Assets | 48.73 | 49.41 | 48.86 | 56.52 |
| Investment Properties | 26.02 | 26.43 | 26.86 | 34.65 |
| Cash & Equivalents | 3.30 | 3.45 | 2.43 | 0.80 |
| Total Debt | 19.51 | 19.66 | 19.22 | 20.69 |
| Net Debt | 14.93 | 14.95 | 15.57 | 18.69 |
| Stockholders' Equity | 23.03 | 22.93 | 23.37 | 28.11 |
| Current Assets | 4.91 | 5.16 | 4.30 | 2.61 |
| Current Liabilities | 4.23 | 4.68 | 3.86 | 6.14 |

- 淨負債 / normalized EBITDA: 2025 年 5.07x (14.95B / 2.95B); TTM (Q4 2025 至 Q3 2026 季度正常化 EBITDA 合計 3.22B) 為 5.80x (本分析計算)。
- 利息: 2025 年利息支出 0.44B USD, normalized EBITDA / 利息 約 6.7x; 2024 年約 5.7x, 利息覆蓋改善。Q3 2026 利息支出 0.09B USD (Q3 2025 為 0.11B USD, −17.9%)。
- 負債權益比: info debtToEquity 69.1 (yfinance 以百分比表示, 即約 0.69x); 本分析以 Q3 2026 Total Debt 20.69B / Stockholders' Equity 28.11B 計為 0.74x。
- 流動比率: info currentRatio 0.575 (quick 0.574) 與 Q3 2026 資產負債表計算值 0.43x (CA 2.61B / CL 6.14B) 不一致; 本報告採計算值並註明差異。Q3 2025 計算值為 1.16x。營運資金 (Working Capital) Q3 2026 為 −3.52B USD。
- 流動性: Q3 2026 現金 0.80B USD 對應 Current Debt 1.64B USD, 現金覆蓋比 0.49x (2025-09-30 為 2.9x)。
- 無形資產 (Goodwill + Intangibles) 11.92B USD, 占總資產 21.1%; Tangible Book Value 15.47B USD。
- 股東權益 Q3 2026 28.11B USD; Minority Interest 2.13B USD; Preferred Stock Equity 0.73B USD。

## Capital allocation & insider signal

**資本配置**
- 投資物業採購 (capex): 2022 2.64B, 2023 3.53B, 2024 2.83B, 2025 3.18B USD; Q3 2026 單季 1.38B USD, 顯示擴張仍在加速。
- 企業併購 (Purchase Of Business): 2022 2.23B, 2023 0.39B, 2024 0.82B, 2025 0.84B USD; 2026-06-30 季度 2.16B USD (季度 CF 資料)。
- 股權發行 (Issuance of Capital Stock): 2022 0.93B, 2023 2.21B, 2024 3.65B, 2025 1.11B USD; 2026 Q1 0.87B, Q3 0.46B USD。
- 股數 (Ordinary Shares, M): 2022 291.1 → 2023 311.6 → 2024 336.6 → 2025 343.6 → 2026-09-30 374.9。2026 YTD 增加 31.3M 股, 約 +9.1%。Q3 2026 vs Q3 2025 (343.0M) 為 +9.3%。
- 買回: 2022–2025 年皆為 0; 2021 年為 0.20B USD (最後一次紀錄)。
- 股利: 2022 1.45B → 2025 1.73B USD (CAGR 約 6.0%)。季股息 1.22 USD, 年化 4.88 USD, 殖利率 3.02% (info), 5 年平均 3.27%。
- 股利覆蓋: 2025 OCF / 股利支付 = 1.40x (2024 為 1.38x)。以本分析 FFO 估算 (見 Valuation) 覆蓋 1.28x。GAAP 口徑 payoutRatio 為 206% (info), 因 GAAP EPS 受折舊與一次性利得影響, 此指標不適合作為 REIT 股利安全性判斷。
- 特別股: 2025 年仍有 Preferred Stock 0.73B USD 權益 (股息約 0.04B USD/年)。

**內部人交易 (last 6 months, 2026-06-12 至 2026-12-12)**
- 期間內僅 1 筆: Director PATTERSON MARK R 於 2026-08-27 賣出 200 股 @ 193.96 USD, 金額約 0.039M USD。
- 期間內無內部人買進。
- 規模: 淨賣出 200 股 / 約 0.039M USD, 相對市值 62.29B USD 約 0.00006%, 可忽略。
- 持股比例: heldPercentInsiders 0.03% (info), 內部人持股極低。
- 6 個月以外的歷史紀錄 (僅供參考): CEO POWER ANDREW P 於 2025-09-15 賣出 58,000 股, 金額約 10.16M USD; Director PREUSSE 於 2025-12-01 賣出 4,166 股 (約 0.66M USD); CFO MERCIER 於 2024-12-12 賣出 2,518 股 (約 0.47M USD)。近一年內部人以賣出為主, 但多為 RSU/獎酬相關之一般性出售, 未見集中出清跡象。

**機構持股 (inst_holders, 2026-09-30 為主)**
- 機構家數 1,830 (info institutionsCount)。Top 10 合計約 53.4%。
- 前五大: BlackRock 11.42% (43.19M 股, +6.6% QoQ)、Vanguard PM 8.44% (+5.9%)、Cohen & Steers 7.05% (−8.7%)、Vanguard Capital 6.25% (+6.1%)、State Street 5.81% (+5.5%)。Norges Bank 5.10% (2026-06-30 資料, −12.3%)。
- info heldPercentInstitutions 為 100.2%, 超過 100%, 屬資料異常, 不採用。

## Valuation

**價格與市場 (cache, 2026-12-11)**
- 現價 161.80 USD (regularMarketPrice; 最新成交時間約 2026-12-10, 由 epoch 換算); 前收 170.56 USD, 單日 −5.14%。
- 日內區間 161.72–170.22 USD; 52 週區間 146.23–208.14 USD, 距高點 −22.3%, 距低點 +10.6%; 52 週漲幅 +7.4% (S&P 500 同期 +5.2%)。
- 50 日均線 175.15 USD, 200 日均線 183.94 USD; 現價位於兩條均線之下。
- 市值 62.29B USD (info marketCap); EV 84.13B USD (enterpriseValue)。以 161.80 × 378.3M shares (info sharesOutstanding) ≈ 61.2B USD, 與 62.29B 差異約 1.8%, 因 info 使用之 implied shares 為 385.0M, 可接受。
- Beta 1.02。

**估值倍數**

| 倍數 | 數值 | 計算基礎 |
|---|---|---|
| Trailing P/E | 66.6x | 161.80 / trailing EPS 2.43 |
| Forward P/E | 55.9x | 161.80 / forward EPS 2.89 |
| P/E (FY2026 EPS 3.29) | 49.2x | info priceEpsCurrentYear |
| EV/EBITDA | 25.0x | info enterpriseToEbitda (EBITDA 3.37B TTM) |
| EV/EBITDA (本分析) | 26.1x | 84.13B / TTM normalized EBITDA 3.22B |
| P/S (TTM) | 8.8x | info priceToSalesTrailing12Months |
| P/OCF (TTM) | 23.1x | 62.29B / TTM OCF 2.70B |
| P/B | 2.2x | 161.80 / BVPS 73.04 |
| P/FFO (本分析估算) | 約 24.9x | 161.80 / FFO 估算 6.49 USD/股 |

- FFO 估算方法 (非 NAREIT 官方 FFO, yfinance 未提供): 2025 NI 1.31B − 證券利得 1.00B + D&A 1.89B ≈ 2.21B USD; 以 2025 平均股數約 340M 計 ≈ 6.49 USD/股。
- 股利殖利率 3.02%, 以 FFO 估算之 payout 約 75%。
- PEG 欄位 (829.9) 數值異常, 不採用。
- 分析師: 33 位, recommendationMean 1.41 (strong buy), 目標價 mean 223.70 / median 225.0 / high 250.0 / low 190.0 USD。現價距 mean 目標 +38.2%。此為外部共識, 非本報告結論。

**相對估值 (sector median 為估算, 非資料來源)**
- 以 Specialty REIT / 資料中心 REIT 估算: P/FFO 約 20x、EV/EBITDA 約 20x、殖利率約 3.8%。DLR 估值倍數高於估算中位數, 反映市場對 AI / 資料中心成長的溢價。

## Key catalysts

- **除息**: 2026-12-15 ex-date, 每股 1.22 USD (info corporateActions 已公告)。派息日依 epoch 換算約 2027-01-15。
- **下次財報 (估計)**: 2027-02-11 (isEarningsDateEstimate = true), 一致預期 EPS 0.43 USD; 對比 2025 Q4 實際 EPS 0.40 USD, 預期 +7.5%。
- **最近兩季財報**:
  - 2026-10-29 (Q3 2026): 實際 EPS 0.61 vs 預期 0.57, 超出 +5.7%; 營收 1.90B USD, YoY +20.6%。
  - 2026-07-23 (Q2 2026): 實際 EPS 0.62 vs 預期 0.73, 低於 −15.0%。
- 近 8 季 EPS: 7 季超出預期, 1 季低於預期 (2026-07-23)。2025 年 Q2 與 Q3 超出幅度分別為 +26% 與 +47%, 但部分來自一次性項目。
- **指引 (guidance)**: yfinance 無 guidance 欄位, 記為 n/a。
- **業務 / 資本動態**: 2026 年 Q2 併購支出 2.16B USD, Q3 投資物業採購 1.38B USD, 2026 年內持續發行股權 (Q1 0.87B, Q3 0.46B USD)。擴張規模與負債、股權稀釋同步進行, 後續需觀察 2027 年 FFO 與槓桿是否回落。
- **Forward EPS 資料不一致**: epsCurrentYear 3.29 高於 forwardEps 2.89, 可能為當年度含一次性項目, 本報告不以單一數值作為估值基礎。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (USD) | 161.80 (cache, 2026-12-10) | 52 週 +7.4% | n/a | 股價低於 50/200 日均線 |
| 市值 (B USD) | 62.29 | n/a | n/a | 大型 REIT |
| 營收 TTM (B USD) | 7.08 | +20.7% (info revenueGrowth) | 約 6% (估算) | 強 |
| 營收 2025 (B USD) | 6.11 | +10.0% | 約 6% (估算) | 強 |
| 毛利率 2025 | 55.4% | +0.7 pp | n/a | 穩定 |
| 營業利益率 2025 | 15.1% | +1.5 pp | 約 20% (估算) | 偏低 (受折舊影響) |
| 淨利率 2025 (正常化) | 9.7% | +3.9 pp | 約 10% (估算) | 中性 |
| ROE (TTM, info) | 3.34% | n/a | 約 5% (估算) | 偏低 |
| ROIC 2025 (本分析估算) | 2.3% | n/a | 約 5% (估算) | 偏低 |
| OCF 2025 (B USD) | 2.41 | +6.7% | n/a | 正向 |
| FCF 2025, OCF − capex (B USD) | −0.77 | 2024 為 −0.57 | n/a | 負值, 依賴外部融資 |
| OCF / NI common 2025 | 1.90x | n/a | 約 1.5x (估算) | 不適合 REIT 判讀 |
| 淨負債 Q3 2026 (B USD) | 18.69 | +25.2% | n/a | 偏高 |
| 淨負債 / normalized EBITDA (TTM) | 5.80x | 2025 年 5.07x | 約 5.5x (估算) | 偏高 |
| 流動比率 Q3 2026 (計算) | 0.43x (info 0.575) | Q3 2025 1.16x | 約 1.0x (估算) | 偏弱 |
| 負債權益比 Q3 2026 | 0.74x (info 0.69x) | n/a | 約 1.0x (估算) | 中性 |
| 現金 Q3 2026 (B USD) | 0.80 | −75.7% | n/a | 偏低 |
| 利息覆蓋 2025 (normalized EBITDA / 利息) | 6.7x | 2024 為 5.7x | 約 4x (估算) | 尚可, 改善中 |
| 股利殖利率 | 3.02% | 5 年平均 3.27% | 約 3.8% (估算) | 略低於歷史 |
| 股利 / OCF 覆蓋 2025 | 1.40x | 2024 為 1.38x | 約 1.2x (估算) | 足夠 |
| 股數 (M) 2026-09-30 | 374.9 | +9.3% | 約 2% (估算) | 稀釋偏高 |
| Trailing P/E | 66.6x | n/a | 約 35x (估算) | 偏貴 |
| Forward P/E | 55.9x | n/a | 約 30x (估算) | 偏貴 |
| P/FFO (本分析估算) | 約 24.9x | n/a | 約 20x (估算) | 偏貴 |
| EV/EBITDA (info) | 25.0x | n/a | 約 20x (估算) | 偏貴 |
| P/OCF (TTM) | 23.1x | n/a | 約 17x (估算) | 偏貴 |
| P/S (TTM) | 8.8x | n/a | 約 6x (估算) | 偏貴 |
| P/B | 2.2x | n/a | 約 2.0x (估算) | 中性 |
| 分析師平均目標價 (USD) | 223.70 (+38.2%) | n/a | n/a | 外部共識偏多 |
| 內部人 6 個月淨交易 (M USD) | −0.039 (賣出) | n/a | n/a | 規模可忽略 |
| EPS 超出預期 (近 8 季) | 7 / 8 季超出 | n/a | n/a | 盈餘品質中上 |

## Red flags
- **淨負債快速擴張**: Q3 2026 淨負債 18.69B USD, 較 2025-12-31 增加 25.0%; TTM 淨負債 / normalized EBITDA 約 5.8x。
- **流動性偏緊**: 現金由 3.45B USD (2025-12-31) 降至 0.80B USD (2026-09-30); 流動比率計算值 0.43x; 營運資金 −3.52B USD。
- **自由現金流為負**: 2025 OCF 2.41B USD 低於投資物業採購 3.18B USD; 2022–2025 累計 FCF 皆為負, 擴張依賴資本市場融資。
- **股權稀釋**: 股數 2026 YTD 增加 9.1%, 2024 年股權發行 3.65B USD, 2025 年仍有 1.11B USD。每股盈餘成長需與稀釋抵銷。
- **GAAP 盈餘失真**: 2025 淨利 1.31B USD 含約 1.00B USD 證券利得; 正常化淨利僅 0.59B USD; GAAP payoutRatio 206%。
- **估值倍數高**: trailing P/E 66.6x, EV/EBITDA 25.0x, 股價低於 50/200 日均線, 估值對成長假設敏感。
- **季度盈餘波動**: 2026-07-23 季度 EPS 低於預期 15%; 2026 Q2 營收、現金流與資產負債欄位為 null, 季度趨勢連續性不足。
- **資料品質風險**: (a) info freeCashflow 與 OCF 內部不一致; (b) info currentRatio 與計算值不一致; (c) heldPercentInstitutions 100.2%; (d) forward EPS 低於 current-year EPS; (e) info shortInterest 4,546 股與機構持股比例不符, 不採用; (f) 2026-06-30 多數欄位 null。
- **流動性指標與盈餘訊號的分歧**: 盈餘面 (EPS 超出 7/8 季、營收 YoY +20.6%) 偏正向, 但現金流與槓桿指標偏負向, 建議交叉驗證 AFFO 與融資成本後再下判斷。

FUNDAMENTALS REPORT COMPLETE
