# Fundamentals — EQIX as of 2026-12-19

資料來源: pipeline/tools/yf (EQIX info / fast_info / financials / quarterly_fin / balance_sheet / quarterly_bs / cashflow / quarterly_cf / earnings_dates / insider / major_holders)。Yahoo 直連於本次 sandbox 多數 403, 資料多數走 repo cache (`"source": "cache"`), 屬預期狀況。金額單位: 年度與 TTM 損益表、資產負債表、現金流量表為 USD M; 市值與企業價值為 USD B。未使用 億。REIT 專屬指標 (FFO/AFFO, occupancy, same-store growth) 工具未提供, 以 DATA_UNAVAILABLE 標示。

## Executive summary
EQIX 的營運面持續改善: FY2025 營收 USD 9,217M (YoY +5.4%), 毛利率由 FY2024 的 48.9% 升至 51.1%, 最近一季 (2026-09-30) 營收 YoY +11.0%, 且 EPS 大幅優於預期。財務健康度的壓力主要來自資本支出: TTM 資本支出 USD 5,828M 已超過 TTM 營運現金流 USD 4,171M, TTM 自由現金流為 -USD 1,657M, 股利 (TTM USD 2,008M) 無法由 FCF 覆蓋, 而需持續舉債 (Total debt USD 26,411M, 約 4.9x 淨負債/EBITDA)。估值以 GAAP 口徑計算相當高 (trailing P/E 64.0x, EV/EBITDA 27.3x, P/B 7.1x), 即使以 NI + D&A 推估的 P/FFO proxy 約 30x 仍屬高檔, 若不加入對 AFFO 與 occupancy 的驗證, 無法判斷是否存在估值折價。

## Revenue & profitability

**營收成長 (USD M)**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 (Yahoo Operating Income) | 淨利率 | 正規化 EBITDA 利潤率 |
|---|---|---|---|---|---|---|
| FY2022 | 7,263 | n/a | 48.4% | 16.9% | 9.7% | 40.6% |
| FY2023 | 8,188 | +12.7% | 48.4% | 17.7% | 11.8% | 41.3% |
| FY2024 | 8,748 | +6.8% | 48.9% | 18.6% | 9.3% | 42.9% |
| FY2025 | 9,217 | +5.4% | 51.1% | 21.3% | 14.6% | 45.8% |

- 3 年 CAGR (FY2022–FY2025): **+8.3%**; 2 年 CAGR (FY2023–FY2025): +6.1%。5 年 CAGR 無法計算 (yfinance FY2021 欄位為 null)。
- 最近季度: 2026-09-30 季營收 USD 2,571M vs 2025-09-30 季 USD 2,316M, YoY **+11.0%**。TTM 營收 (四季加總) USD 10,060M; Yahoo info totalRevenue 為 USD 10,147M, revenueGrowth 10.4%。兩者差異來自季度口徑與 TTM 計算, 以下以季度加總為主。
- 分部 (segment) 資料: info.longBusinessSummary 未列分部營收, DATA_UNAVAILABLE。

**獲利能力**

- FY2025 淨利 USD 1,350M (FY2024 USD 815M, FY2024 含 USD 233M 資產減損 (Yahoo Impairment Of Capital Assets))。TTM 淨利 USD 1,648M (與 info netIncomeToCommon 一致)。
- TTM 毛利率 51.6%、營業利益率 23.9%、淨利率 16.4%、正規化 EBITDA 利潤率 47.6% (TTM 正規化 EBITDA USD 4,788M; Yahoo TTM EBITDA USD 4,690M)。
- ROE (TTM): 11.4% (TTM 淨利 / 平均股東權益)。
- ROIC (估計): 約 6.0% = TTM EBIT USD 2,447M × (1 − 8.9% 稅率) / 期末投入資本 USD 37,184M。這是本報告自行估算值, 非資料來源直接提供。
- 盈餘品質: 淨利低於 EBITDA 主要因折舊攤銷 (FY2025 D&A USD 2,066M) 與利息費用 (FY2025 USD 527M)。

## Cashflow & balance sheet

**現金流 (USD M)**

| 年度 | 營運現金流 (OCF) | 資本支出 (Capex) | FCF (OCF − Capex) | FCF 利潤率 | FCF / 淨利 |
|---|---|---|---|---|---|
| FY2022 | 2,963 | 2,278 | +685 | 9.4% | 0.97x |
| FY2023 | 3,217 | 2,781 | +436 | 5.3% | 0.45x |
| FY2024 | 3,249 | 3,066 | +183 | 2.1% | 0.22x |
| FY2025 | 3,911 | 4,311 | **−400** | −4.3% | −0.30x |
| TTM (至 2026-09-30) | 4,171 | 5,828 | **−1,657** | −16.5% | −1.01x |

- FCF / 淨利比值 (目標 >0.9): FY2025 為 −0.30x, TTM 為 −1.01x, 遠低於健康門檻。OCF / 淨利 TTM 為 2.53x, 顯示 OCF 高於淨利主要來自 D&A 與 SBC (FY2025 SBC USD 498M), 但 capex 吃掉大部分現金。
- 資本支出佔營收: FY2022 31.4% → FY2025 46.8% → TTM 57.9%。Capex / D&A (FY2025): 2.09x, 表示目前處於擴建期。
- Yahoo info.freeCashflow 為 USD 3,178M, 與報表推算 TTM FCF −1,657M 嚴重不符, 本報告採報表推算值。這點列為資料品質問題 (見文末)。

**資產負債表 (USD M; 最近季為 2026-09-30, 年度為 2025-12-31)**

| 項目 | 2026-09-30 (最近季) | 2025-12-31 (FY) | 備註 |
|---|---|---|---|
| Total debt | 26,411 | 22,726 | 2022-12-31 為 16,470 |
| 現金及約當現金 + 短期投資 | 3,597 | 3,227 | 不含短期投資之現金 2,362 (最近季) |
| 淨負債 (本報告計算: Total debt − 現金與短期投資) | 22,814 | 19,499 | Yahoo 報告 Net Debt 為 20,285 (最近季) / 17,185 (FY) |
| 股東權益 | 14,537 | 14,156 | BVPS 146.86 (info) |
| 流動比率 | 1.29x | 1.32x | 流動資產 5,757 / 流動負債 4,452 (最近季) |
| Debt / Equity | 1.82x | 1.61x | Yahoo info debtToEquity 181.5% |
| Total debt / 總資產 | 59.4% | 56.6% | 總資產 44,445 (最近季) |
| 淨負債 / EBITDA | 4.9x (TTM, 本報告口徑) | 4.6x (FY2025, 本報告口徑, 除以正規化 EBITDA 4,218) | Yahoo 口徑 20,285 / 4,690 = 4.3x (TTM); FY2025 Yahoo 口徑 4.1x |
| 利息保障倍數 (TTM EBIT / 利息費用) | 4.05x | 3.9x (FY2025 EBIT 2,035 / 利息 527) | TTM 利息費用 USD 604M |

- REIT 結構性槓桿較高, 但淨負債/EBITDA 由 FY2022 的約 3.7x (10,856/2,948) 擴大到目前約 4.9x, 槓桿有上升趨勢。
- 負債到期結構、利率組合、固定/浮動比例: DATA_UNAVAILABLE。
- 商譽與無形資產 (Goodwill + intangibles) 最近年度為 USD 7,300M, 佔總資產約 18%, 減損風險需留意 (FY2024 已認列 USD 233M 減損)。

## Capital allocation & insider signal

**資本配置 (USD M)**

| 項目 | FY2022 | FY2023 | FY2024 | FY2025 | TTM |
|---|---|---|---|---|---|
| 資本支出 | 2,278 | 2,781 | 3,066 | 4,311 | 5,828 |
| 股利支出 | 1,152 | 1,375 | 1,643 | 1,856 | 2,008 |
| 股利 / OCF | 39% | 43% | 51% | 47% | 48% |
| 股利 / FCF | 168% | 315% | 898% | 不適用 (FCF 為負) | 不適用 (FCF 為負) |
| 淨舉債 (Net issuance of debt) | 1,149 | 753 | 1,628 | 2,956 | n/a |
| 股票發行 (Issuance of capital stock) | 796 | 734 | 1,673 | 99 | 0 (季度) |
| 收購 (Purchase of business) | 1,109 | 136 | 98 | 311 | n/a |
| 股份買回 | 未見 | 未見 | 未見 | 未見 | 未見 |

註: 淨舉債數值取自年度現金流量表 Net Issuance Payments of Debt, 已逐欄核對年度順序 (2025 / 2024 / 2023 / 2022)。

- 股利: info dividendRate USD 20.64/年 (季度 USD 5.16), 殖利率 1.97% (5 年平均 1.90%)。最近一次除息日 2026-11-18, 發放日 2026-12-16 (皆早於 as-of 日期)。
- 股利覆蓋: 以 GAAP 淨利計算支付率 Yahoo 報 121.1% (本報告以 trailing EPS 16.41 計算為 125.8%, 口徑差異)。以 OCF 計約 48%, 但以 FCF 計為負, 股利實際由舉債與資本市場融資支應。
- 股份數: 92.6M (FY2022) → 98.2M (FY2025) → 99.0M (最近季), 年化稀釋約 2.0%。
- 股份買回: 現金流量表未見回購項目, 資本配置以再投資與股利為主。
- 資本支出方向: FY2025 USD 4,311M 為四年新高, TTM 達 USD 5,828M, 尚未見 capex 下降跡象 (指引 DATA_UNAVAILABLE)。

**內部人交易 (last 6 months: 2026-06-19 至 2026-12-19)**

- 6 個月內共 9 筆出售, 合計 5,336 股, 金額 USD 5.46M; 無公開市場買入。
- 主要出售人: 董事 Christopher B. Paisley USD 4.22M; 高階主管 Kurt Pletcher USD 0.57M、Michael Shane Paladin USD 0.52M、Raouf F. Abdel USD 0.16M。
- 另有 3 筆無金額欄位之申報 (合計 1,056 股, 原始資料未註明性質, 可能為股權授予或稅務扣繳, 未確認)。
- 全期資料 (2025-02-19 至 2026-12-02): 80 筆出售合計 81,777 股 / USD 75.3M, 0 筆公開市場買入, 2 筆贈與 (0 金額)。
- 規模: 6 個月出售金額 / 市值 (USD 103.9B) = 約 0.005%, 相對市值極小。內部人合計持股 0.29%。
- 判讀: 出售為持續性, 但金額相對市值極小, 且無買入。出售是否屬 10b5-1 計畫無法由資料判斷 (DATA_UNAVAILABLE)。

## Valuation

**價格基準**: last price USD 1,049.55 (fast_info, cache 2026-12-18 12:27 UTC); previous close USD 1,034.40。52 週區間 USD 740.33–1,128.68, 現價距 52 週高點 −7.0%, 距 200 日均線 USD 1,034.20 +1.5%, 距 50 日均線 USD 1,009.48 +4.0%。市值 USD 103.9B (1,049.55 × 98.99M 股, 與 Yahoo marketCap 吻合); 企業價值 USD 128.0B。

**倍數 (Yahoo info 與本報告計算)**

- Trailing P/E: 64.0x (EPS 16.41; 與 1,049.55 / 16.41 吻合)
- Forward P/E: 51.5x (forward EPS 20.37); current-year EPS 18.74 對應 56.0x
- P/S (TTM): 10.2x
- EV/EBITDA (TTM, Yahoo EBITDA 4,690): 27.3x
- P/OCF (TTM): 24.9x
- P/FCF: n/m (TTM FCF 為負); 若採 Yahoo freeCashflow 3,178 則為 32.7x, 但該值未能與報表 reconcile
- P/B: 7.1x
- P/FFO proxy: 約 30x。為本報告推估, 非公司定義: 以 FY2025 淨利 USD 1,350M + D&A USD 2,066M = USD 3,416M, 除以期末股數 98.2M 得約 USD 34.8/股。此 proxy 未扣除不動產出售利益、且 D&A 含非不動產攤銷, 僅供量級參考。
- PEG: 2.2 (Yahoo)
- 分析師: 32 位, mean target USD 1,230.44, 相對現價 +17.2%; recommendationKey 為 strong_buy (外部共識, 非本報告意見)。

**與產業中位數比較 (以下為粗估, 非工具提供, 標註為 estimate)**

- 資料中心/特殊型 REIT 常以 P/FFO 與 EV/EBITDA 比較, 中位數粗估 P/FFO 約 15–20x, EV/EBITDA 約 20–25x, 殖利率約 3.5–4.5%, 淨負債/EBITDA 約 5–6x。以上為 estimate, 需由 FFO 數據驗證。
- GAAP trailing P/E 對 REIT 參考價值有限, 此處僅供對照。

## Key catalysts

- **下次財報**: 預估 2027-02-10 (Yahoo isEarningsDateEstimate = true, 屬未確認日期); 下季 EPS 共識 USD 4.28。
- **最近財報 (2026-10-28)**: Reported EPS USD 5.22 vs 估計 USD 3.96, 超出 +31.9%。
- **近四季 EPS 驚喜**: 2026-02 季 −13.0%、2026-04 季 −3.8%、2026-07 季 +6.3%、2026-10 季 +31.9%, 平均 +5.3%, 波動大。
- **指引/Guidance**: DATA_UNAVAILABLE (工具未提供)。
- **資本支出與融資**: TTM capex USD 5,828M 與舉債擴張是最大變數, 後續若 AI 相關需求轉為營收, 可能改善 FCF; 反之則槓桿持續上升。
- **股利**: 季度 USD 5.16, 前次除息 2026-11-18 (已過)。
- **空頭部位**: sharesShort 1,972,911 股 (約 2.28% of float, 約 2.5 日回補天數), 較前一期 1,773,799 股增加約 11.2% (資料日期約 2026-11-30)。
- **治理風險分數 (Yahoo 1–10 scale)**: overallRisk 3、boardRisk 8、compensationRisk 7。
- **機構持股**: 機構持股 1,999 家 (institutionsCount)。

## Metrics table

金額單位: USD M 除非另註 (市值與 EV 為 USD B)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (FY2025, USD M) | 9,217 | +5.4% | n/a | 成長穩定, 中等速度 |
| 營收 (Q3 2026, USD M) | 2,571 | +11.0% | n/a | 加速 |
| 營收 3Y CAGR (FY22–25) | 8.3% | n/a | 約 5–7% (estimate) | 優於估計中位數 |
| 毛利率 (FY2025) | 51.1% | +2.2pp | 約 50–60% (estimate) | 持平至略優 |
| 營業利益率 (TTM, Yahoo 口徑) | 23.9% | n/a | 約 20–30% (estimate) | 中性 |
| 淨利率 (TTM) | 16.4% | n/a | n/a | 改善 (GAAP 口徑) |
| ROE (TTM) | 11.4% | n/a | 約 8–12% (estimate) | 中性 |
| ROIC (本報告估計) | 約 6.0% | n/a | 約 5–7% (estimate) | 接近資本成本估計, 價差有限 |
| EBITDA 利潤率 (TTM 正規化) | 47.6% | FY2025 45.8% vs FY2024 42.9% (+2.9pp) | n/a | 改善 |
| FCF (TTM, USD M) | −1,657 | 由正轉負 (FY2024 +183 → TTM −1,657) | 正值 (estimate) | 弱 |
| FCF 利潤率 (TTM) | −16.5% | n/a | 約 5–15% (estimate) | 弱 |
| FCF / 淨利 (TTM) | −1.01x | n/a | >0.9 健康門檻 | 不健康 |
| 淨負債 / TTM EBITDA | 4.9x | 由 FY22 約 3.7x 升至 | 約 5–6x (estimate) | 中性偏高 |
| Total debt (最近季, USD M) | 26,411 | +16.2% vs FY2025 (22,726) | n/a | 擴張中 |
| 流動比率 | 1.29x | 由 1.32x 微降 | n/a | 可接受 |
| Debt / Equity | 1.82x | n/a | 約 1.5–2.0x (estimate) | 偏高, REIT 常見 |
| 利息保障倍數 (TTM) | 4.05x | n/a | 約 3–4x (estimate) | 可接受 |
| 資本支出 / 營收 (TTM) | 57.9% | 由 FY2025 46.8% 升 | n/a | 擴建期, 壓縮 FCF |
| 股利殖利率 | 1.97% | n/a | 約 3.5–4.5% (estimate) | 偏低 |
| 股利支付率 (Yahoo, GAAP 基礎) | 121.1% | n/a | n/a | 偏高, 無 FCF 覆蓋 |
| 股份稀釋 | 約 2.0%/年 (FY22–25) | n/a | n/a | 稀釋中 |
| Trailing P/E | 64.0x | n/a | n/a (REIT 之 GAAP P/E 不具代表性) | 偏高 |
| Forward P/E | 51.5x | n/a | n/a | 偏高 |
| EV/EBITDA (TTM) | 27.3x | n/a | 約 20–25x (estimate) | 偏高 |
| P/FFO proxy (本報告推估) | 約 30x | n/a | 約 15–20x (estimate) | 偏高, 需驗證 |
| P/FFO 官方值 | DATA_UNAVAILABLE | n/a | 約 15–20x (estimate) | 無法判定 |
| AFFO / 官方 FFO | DATA_UNAVAILABLE | n/a | n/a | 無法判定 |
| Occupancy / utilization | DATA_UNAVAILABLE | n/a | n/a | 無法判定 |
| Same-store growth | DATA_UNAVAILABLE | n/a | n/a | 無法判定 |
| 內部人 6 個月淨買賣 | 淨賣 USD 5.46M (9 筆) | n/a | n/a | 持續出售, 規模小 |
| 空頭部位 (% float) | 2.28% | 股數 +11.2% | n/a | 低 |
| Beta | 0.965 | n/a | n/a | 低波動 |
| 52 週漲跌 | +38.4% | n/a | n/a | 強勢, 距高點 −7.0% |

## Red flags

- **自由現金流為負**: TTM FCF −USD 1,657M, FCF / 淨利 −1.01x, 股利 USD 2,008M 由舉債與股權融資支應。
- **資本支出持續擴大**: capex 佔營收由 31.4% (FY2022) 升至 57.9% (TTM), 報酬率 (ROIC 約 6%) 尚未明顯超出資金成本估計, 擴建的回收速度需驗證。
- **槓桿上升**: Total debt 由 USD 16,470M (FY2022) 增至 USD 26,411M (最近季), 淨負債/EBITDA 約 4.9x, Debt/Equity 1.82x。
- **GAAP 股利支付率超過 100%**: Yahoo 121.1%, 以 trailing EPS 計算約 126%。
- **估值高**: trailing P/E 64.0x, EV/EBITDA 27.3x, P/B 7.1x, P/FFO proxy 約 30x; 估值已反映大量成長預期。
- **股份持續稀釋**: 年化約 2.0%, 股權融資金額於 FY2025 降至 USD 99M, 但仍需 monitor。
- **內部人持續出售**: 6 個月 USD 5.46M, 全期 USD 75.3M, 0 筆買入; 金額相對市值小。
- **REIT 核心指標缺失**: FFO/AFFO、occupancy、same-store growth、指引、債務到期結構均為 DATA_UNAVAILABLE, 本報告無法完整驗證 REIT 的營運品質。
- **盈餘品質**: FY2024 含 USD 233M 減損; 季度 EPS 驚喜波動大 (−13.0% 到 +31.9%), 單季數據不宜直接外推。

## 資料品質與日期檢查

- 所有數值來自 yfinance cache (source = cache), 屬預期狀況。未發現 as-of (2026-12-19) 之後的財務數據被採用; 唯一未來日期為下次財報預估 2027-02-10 (標示為估計)。
- info 的 bid (1,036.69) 高於 ask (977.79), 報價不合理, 本報告以 fast_info last price USD 1,049.55 為準。
- info.freeCashflow USD 3,178M 與報表推算 TTM FCF −USD 1,657M 不符, 本報告採報表推算, 原因待確認。
- Yahoo Net Debt (FY2025 USD 17,185M; 最近季 USD 20,285M) 與本報告以 Total debt − 現金與短期投資 計算之值 (FY2025 USD 19,499M; 最近季 USD 22,814M) 不一致, 定義差異未能確認, 本報告兩者並列。
- earnings_dates 的 Reported EPS 最近四季合計 USD 17.86, 與 Yahoo trailingEps 16.41 不一致, 推測為不同口徑 (非 GAAP), 未能驗證。
- major_holders 中 institutionsPercentHeld 為 101.0%, 超過 100%, 屬資料異常, 不採用。
- Yahoo TTM 營收 (USD 10,147M) 與季度加總 (USD 10,060M) 差異約 0.9%, 本報告以季度加總為主。
- 分析師目標價與推薦屬外部共識, 非本報告判斷。本報告不提供交易建議。

FUNDAMENTALS REPORT COMPLETE
