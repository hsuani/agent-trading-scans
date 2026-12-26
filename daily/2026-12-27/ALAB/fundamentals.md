# Fundamentals — ALAB as of 2026-12-27

資料來源: pipeline/tools/yf (source = cache, 快取時間 2026-12-26 12:49 UTC)。Yahoo 直連主機於本環境遭 proxy 403 阻擋, 故價格與基本面皆來自快取。幣別: USD。本報告金額以 USD M (百萬美元) 或 USD B (十億美元) 表示, 不換算 億。最新已揭露季度為 2026-09-30 (FQ3 2026, 2026-11-03 公布)。未發生 post-date 資料 (最晚資料點為 2026-12-01 的 Form 4 交易)。

## Executive summary
Astera Labs (ALAB) 營收在 FY2025 (USD 852.5M, +115.1% YoY) 與 2026 前三季快速放大, 最新單季 FQ3 2026 營收 USD 584.9M (+153.6% YoY), GAAP 毛利率 72.3%、營業利益率 30.6%, TTM 自由現金流 USD 344.7M, 淨現金約 USD 1,333M, 財務體質在資產負債表面上非常穩健 (流動比率 8.0x, 負債權益比 2.25%)。然而估值極高: 追蹤 P/E 81.8x、EV/EBITDA 84.5x、P/FCF 約 105x, 股價 USD 207.05 相較 52 週高點 USD 499.48 已回撤 58.5%, 股價也低於 50 日與 200 日均線。盈餘品質需留意: TTM 淨利 USD 461.3M 大於稅前利潤 USD 447.1M (Q2 出現 USD 50.3M 稅務利益), 且 FCF/NI 僅 0.75, 同時毛利率連續三季下滑、存貨與應收帳款顯著增加、6 個月內內部人賣出 USD 252.7M 且無任何買入; 估值與盈餘品質結論為「財務健康、但估值昂貴且盈餘有雜訊」。

## Revenue & profitability

### 營收與成長
| 年度 (FY, 12/31) | 營收 (USD M) | YoY |
|---|---|---|
| FY2022 | 79.9 | n/a |
| FY2023 | 115.8 | +44.9% (估算) |
| FY2024 | 396.3 | +242.2% |
| FY2025 | 852.5 | +115.1% |

- 3 年 CAGR (FY2022→FY2025): 約 120.1%; 2 年 CAGR (FY2023→FY2025): 約 171.3%。
- 季度營收: FQ3 2025 USD 230.6M → FQ4 2025 USD 270.6M → FQ1 2026 USD 308.4M → FQ2 2026 USD 392.4M → FQ3 2026 USD 584.9M。FQ3 2026 單季 QoQ 約 +49.1%, YoY +153.6% (info.revenueGrowth 為 1.537, 與計算一致)。
- TTM 營收 (FQ4 2025 至 FQ3 2026) 約 USD 1,556.3M (info.totalRevenue 1,556.2M)。
- 業務組合: info.longBusinessSummary 描述產品包含 PCIe/CXL smart DSP retimers、Ethernet smart cable modules、CXL memory 控制器、smart fabric switches 與 COSMOS 軟體, 客戶為 hyperscalers 與 system OEM。yfinance 未提供分產品或分地區營收, 分部營收占比 = DATA_UNAVAILABLE。

### 獲利能力 (損益表)
| 期間 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|
| FY2022 | 73.5% | -75.3% | -73.0% (-58.3/79.9) |
| FY2023 | 68.9% | -25.5% | -22.7% (-26.3/115.8) |
| FY2024 | 76.4% | -29.3% | -21.0% (-83.4/396.3) |
| FY2025 | 75.7% | 20.3% | 25.7% |
| FQ3 2025 | 76.2% | 24.0% | 39.5% (含稅務利益) |
| FQ4 2025 | 75.6% | 24.8% | 16.6% |
| FQ1 2026 | 76.2% | 20.0% | 26.0% |
| FQ2 2026 | 73.3% | 22.7% | 39.0% (含 USD 50.3M 稅務利益) |
| FQ3 2026 | 72.3% | 30.6% | 31.3% |
| TTM | 73.9% | 25.5% | 29.6% (461.3/1,556.3) |

- 營業費用快速放大: FQ3 2026 營業費用 USD 243.7M, YoY +102.4%; R&D USD 171.0M, YoY +116.7%。FY2025 R&D USD 304.0M (占營收 35.7%)。
- 毛利率趨勢: 自 FQ1 2026 的 76.2% 降至 FQ3 2026 的 72.3%, 三季內下滑約 3.9 個百分點。原因未由工具數據揭露 (DATA_UNAVAILABLE), 屬需追蹤項目。
- ROE: info.returnOnEquity 28.2% (Yahoo 定義, 可能以平均權益計算); 以 TTM 淨利 USD 461.3M 除以期末權益 USD 1,999.5M 估算約 23.1%。
- ROIC (估算, 本報告自算): TTM EBIT USD 397.1M × (1 - 25.57% FY2025 有效稅率) ≈ USD 295.6M, 除以期末投入資本 (權益 + 總負債 - 現金) USD 666.3M, 約 44%。此值受大量現金抵銷影響, 僅供參考。
- EBITDA: TTM info.ebitda USD 412.6M (EBITDA margin 約 26.5%); FY2025 Normalized EBITDA USD 180.3M。

## Cashflow & balance sheet

### 現金流量
| 指標 | FY2024 | FY2025 | TTM (FQ4'25–FQ3'26) |
|---|---|---|---|
| 營業現金流 (USD M) | 136.7 | 319.3 | 436.8 |
| 資本支出 (USD M) | -34.2 | -37.5 | -92.1 |
| 自由現金流 FCF (USD M) | 102.4 | 281.8 | 344.7 |
| FCF 利潤率 | 25.8% | 33.1% | 22.1% |
| FCF / 淨利 | n/a (NI 為負) | 1.29 | 0.75 |
| OCF / 淨利 | n/a (NI 為負) | 1.46 | 0.95 |
| 股權激勵 SBC (USD M) | 234.6 | 160.0 | 236.9 (占 TTM 營收 15.2%) |

- FCF / NI 的 TTM 數值 0.75 低於健康門檻 0.9。FY2025 高於 1 主要受 SBC 與營運資金變動支撐, 但 TTM 的淨利受稅務利益放大, 因此比率被壓低。
- SBC 調整後 FCF (TTM FCF 扣除 SBC) 約 USD 107.8M, 與 USD 344.7M 的帳面 FCF 有明顯差距, 這是 AI 基礎設施高成長公司常見的股權激勵依賴。
- 資料雜訊: info.freeCashflow 為 USD 131.4M, 與由季度 OCF 與 CapEx 自算的 USD 344.7M 不一致, 本報告採用自算值, 並標註差異。

### 資產負債表 (最新: FQ3 2026, 2026-09-30)
| 項目 | FQ3 2026 (USD M) | FQ3 2025 (USD M) | 變化 |
|---|---|---|---|
| 現金及短期投資 | 1,378.2 | 1,134.4 | +21.5% |
| 其中: 現金及約當現金 | 209.4 | 140.4 | |
| 總資產 | 2,300.3 | 1,401.2 | +64.2% |
| 流動資產 | 1,955.2 | 1,290.2 | |
| 流動負債 | 243.6 | 101.0 | +141.2% |
| 存貨 | 200.9 | 51.7 | +288.6% |
| 應收帳款 (AR) | 284.3 | 42.9 | +562.7% |
| 商譽 | 91.6 | n/a | 新增 (2026 年併購) |
| 總負債 | 300.9 | 129.5 | +132.3% |
| 股東權益 | 1,999.5 | 1,271.7 | +57.2% |
| 有息負債 (info.totalDebt) | 45.0 | n/a (FY2025 為 4.1) | |

- 淨現金: 現金及短期投資 USD 1,378.2M - 有息負債 USD 45.0M ≈ USD 1,333M。注意 Q3 2026 季度資產負債表未單獨揭露總負債欄位, 上列 USD 45.0M 來自 info.totalDebt, 季度 DATA 為 n/a。
- 流動比率 8.03x (info.currentRatio 8.027 一致); 速動比率 7.04x。
- 負債權益比: info.debtToEquity 2.25 (Yahoo 以百分比呈現, 即 2.25%); 有息負債 USD 45.0M / 權益 USD 1,999.5M = 2.25%, 數值一致。
- 營運資金壓力: 應收帳款 DSO 由 FQ3 2025 約 17 天升至 FQ3 2026 約 45 天 (以季末 AR / 季營收 × 92 天估算); 存貨 DIO 約 114 天 (以季末存貨 / 季 COGS × 92 天估算)。
- 併購: FY2025 購併支出 USD 28.8M; 2026 年前三季 Net Business Purchase 合計約 USD 69.2M (Q1 USD 65.0M、Q2 USD 4.2M), 形成 USD 91.6M 商譽。

## Capital allocation & insider signal

### 資本配置
- 資本支出: FY2024 USD 34.2M → FY2025 USD 37.5M; FQ3 2026 單季 USD 45.3M, YoY 約 +268% (FQ3 2025 USD 12.3M), 占 FQ3 營收約 7.7%。CapEx 進入快速擴張期。
- 股票回購: FY2024 USD 1.1M, FY2025 為 0。無股利 (trailingAnnualDividendRate 0, payoutRatio 0)。
- 股本稀釋: 流通股數由 FY2024 162.0M 增至 FY2025 170.2M (+5.0%), 至 FQ3 2026 為 174.8M (年內 +2.7%)。FY2024 有 USD 672.2M 股權募資 (Issuance of Capital Stock), FY2025 無股權募資。
- 股利覆蓋率: 不適用 (無股利)。

### 內部人交易 (過去 6 個月: 2026-06-27 至 2026-12-26)
| 內部人 | 職位 | 賣出筆數 | 賣出金額 (USD M) |
|---|---|---|---|
| ALBA MANUEL | Director (間接持有 "I") | 4 | 132.5 |
| GAJENDRA SANJAY | President | 2 | 50.7 |
| MOHAN JITENDRA | CEO | 2 | 50.7 |
| DYCKERHOFF STEFAN A | Director | 4 | 15.6 |
| MAZZARA PHILIP | General Counsel | 2 | 3.2 |
| COTA GERMAINE | Officer | 2 | 0.02 |
| 合計 | | 16 | 252.7 |

- 買入: 0 筆, USD 0。6 個月內無任何公開市場買入。
- 規模: 賣出總額 USD 252.7M 約占市值 USD 36.19B 的 0.70%。
- 觀察: 2026-08-17 CEO 與 President 各賣出 90,630 股; 2026-11-16 兩人各賣出 96,089 股, 股數完全相同, 與 Dyckerhoff 每月約 12,499 股的規律性賣出, 可能為預定交易計畫 (10b5-1), 但 yfinance 未揭露計畫標記, 此點 = DATA_UNAVAILABLE。
- 股價區間: 2026-07 賣出價約 USD 430–468; 2026-11 賣出價約 USD 202–211, 與目前股價接近。
- 董事 ALBA MANUEL 以間接 ("I") 持有名義賣出, 金額最大, 性質 (基金或家族實體) 未揭露。
- 大股東: 機構持股 74.4%, 內部人持股 10.1% (heldPercentInsiders); 最大機構 FMR 9.03% (季度持股 -36.5%), BlackRock 8.73% (+11.5%), Vanguard 合計約 8.8%。機構家數 1,395。
- 放空: 放空股數 9.82M, 占流通股 (float) 7.36%, 放空回補天數 (short ratio) 1.91 日。

## Valuation

### 估值倍數 (價格 USD 207.05, 市值 USD 36.19B, EV USD 34.86B)
| 倍數 | 數值 | 計算說明 |
|---|---|---|
| 追蹤 P/E (trailing) | 81.8x | 207.05 / TTM EPS 2.53 |
| 預估 P/E (forward) | 28.6x | 207.05 / forward EPS 7.23 |
| P/S (TTM) | 23.3x | 市值 36.19B / TTM 營收 1.556B |
| EV/Revenue (TTM) | 22.4x | |
| EV/EBITDA (TTM) | 84.5x | EV 34.86B / TTM EBITDA 0.413B |
| P/FCF (TTM) | 105.0x | 市值 36.19B / TTM FCF 0.345B (info 數值 131.4M 則為 275.5x) |
| P/B | 18.1x | 每股淨值 USD 11.44 |
| PEG | 0.76 | info.pegRatio |

- 股價位置: 收盤價 USD 207.05 較 50 日均線 USD 225.38 低 8.1%, 較 200 日均線 USD 267.27 低 22.5%; 52 週區間 USD 97.89–499.48, 目前位於 52 週區間約 (207.05-97.89)/(499.48-97.89) = 27% 位置, 距高點 -58.5%。
- 日內: 前收 USD 211.97, 日內 -3.10%, 日高 USD 211.88 / 日低 USD 204.68。info 之 bid USD 209.25 / ask USD 237.50 價差異常寬, 屬報價品質警示。
- 分析師目標價: 平均 USD 326.30 (+57.6% 相對現價)、最高 USD 465.00、最低 USD 200.00, 共 24 位分析師, recommendationKey = buy。此為外部共識, 非本報告判斷。
- Beta: 3.934 (高波動)。
- 同業中位數 (估計, 非工具資料): 半導體 (AI 基礎設施 / 連接晶片) 同業 forward P/E 約 25–35x、EV/EBITDA 約 25–35x、P/S 約 8–12x、P/FCF 約 30–45x。以上為粗估區間, yfinance 未提供同業中位數 = DATA_UNAVAILABLE。

### 估值結論 (事實層面)
- 以 TTM 指標衡量, ALAB 處於極高倍數區間; 以 forward P/E 衡量, 倍數約為 TTM 的三分之一, 反映市場預期 EPS 將大幅成長。forward EPS 7.23 對應的是 yfinance 的 forward 估計, 其定義 (GAAP 或非 GAAP) 未揭露。
- 目前 GAAP 與 yfinance 所列季度 EPS 不完全可比: 最新季 EPS 實際值 USD 1.32 (vs 預估 USD 1.19), 但 GAAP 淨利 USD 182.9M 除以約 182M 稀釋股數僅約 USD 1.00, 故 earnings_dates 所列 EPS 很可能為調整後 (non-GAAP) 數字。

## Key catalysts
- 上一次財報: 2026-11-03 (FQ3 2026), EPS USD 1.32 vs 預估 USD 1.19, 超預期 +10.7%; 營收 USD 584.9M。
- 下一次財報: yfinance 列出 2027-02-09 (FQ4 2026), EPS 預估 USD 1.65; 日期尚未官方確認 (n/a 之確認狀態 = DATA_UNAVAILABLE)。
- 盈餘超預期紀錄: yfinance 所列 12 個季度 (2024-05 至 2026-11) 全部 EPS 超出預估, 超預期幅度 +10.7% 至 +315%; 近 4 季幅度為 +12.6%、+13.5%、+15.6%、+10.7%。
- 公司指引 (guidance): yfinance 未提供管理層下季營收或毛利率指引文字 = DATA_UNAVAILABLE。
- 分部與客戶: 無分產品、分客戶 (hyperscaler 集中度) 數據 = DATA_UNAVAILABLE。
- 併購與產品: 2026 年 H1 完成約 USD 69M 併購 (商譽 USD 91.6M); 產品線擴張 (CXL、Ethernet、COSMOS) 為 info 所列業務描述, 量化貢獻未揭露。
- 治理事件: info.overallRisk 7、auditRisk 7、boardRisk 7、shareHolderRightsRisk 8 (Yahoo 風險分數, 1 最低 10 最高)。

## Metrics table
單位: 營收、利潤、現金流欄位為 USD M; 市值與 EV 為 USD B; 比率與百分比無單位。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD M, FQ3 2026) | 584.9 | +153.6% | n/a | 高成長 |
| 營收 (USD M, FY2025) | 852.5 | +115.1% | n/a | 高成長 |
| 毛利率 (FQ3 2026) | 72.3% | -3.9pp (vs FQ1 2026 76.2%) | 約 60–70% (估計) | 高於同業但連續下滑 |
| 營業利益率 (TTM) | 25.5% | n/a | 約 20–30% (估計) | 中上 |
| 淨利率 (TTM) | 29.6% | n/a | 約 15–25% (估計) | 受稅務利益放大, 品質待確認 |
| ROE (info) | 28.2% | n/a | 約 15–20% (估計) | 優 |
| ROIC (本報告估算) | 約 44% | n/a | 約 10–15% (估計) | 優 (受現金抵銷) |
| FCF 利潤率 (TTM) | 22.1% | n/a | 約 15–25% (估計) | 中上 |
| FCF / NI (TTM) | 0.75 | n/a | 約 0.9 以上 (健康門檻) | 偏弱 |
| SBC / 營收 (TTM) | 15.2% | n/a | 約 5–10% (估計) | 偏高 |
| 流動比率 | 8.03x | n/a | 約 2–3x (估計) | 極佳 |
| 負債權益比 | 2.25% | n/a | 約 20–50% (估計) | 極佳 |
| 淨現金 (USD B) | 1.33 | n/a | n/a | 充裕 |
| DSO (天, FQ3 2026) | 約 45 | 約 17 (FQ3 2025) | n/a | 惡化 |
| DIO (天, FQ3 2026) | 約 114 | n/a | n/a | 偏高 |
| 資本支出 / 營收 (FQ3 2026) | 7.7% | CapEx YoY +268% | 約 3–6% (估計) | 投資加速 |
| 股利殖利率 | 0% | n/a | 約 0.5–1.5% (估計) | 不適用 |
| 內部人淨賣出 (6 個月, USD M) | -252.7 (買入 0) | n/a | n/a | 負面訊號 |
| 追蹤 P/E | 81.8x | n/a | 約 35–45x (估計) | 昂貴 |
| 預估 P/E | 28.6x | n/a | 約 25–35x (估計) | 合理偏高 |
| EV/EBITDA (TTM) | 84.5x | n/a | 約 25–35x (估計) | 昂貴 |
| P/FCF (TTM) | 105.0x | n/a | 約 30–45x (估計) | 昂貴 |
| P/S (TTM) | 23.3x | n/a | 約 8–12x (估計) | 昂貴 |
| 市值 (USD B) | 36.19 | n/a | n/a | 中大型 |
| 股價 vs 52 週高點 | -58.5% | n/a | n/a | 大幅回撤 |
| Beta | 3.93 | n/a | 約 1.0–1.5 (估計) | 極高波動 |

## Red flags
- 盈餘品質: TTM 淨利 USD 461.3M 高於稅前利潤 USD 447.1M, 原因為 TTM 稅務利益約 USD 14.2M (FQ2 2026 單季利益 USD 50.3M, 有效稅率 -49%)。稅務利益通常屬一次性, 會使 TTM EPS (2.53) 與淨利率失真。
- FCF / NI 0.75 (TTM) 低於 0.9 門檻; SBC 占營收 15.2%, 扣除 SBC 後 FCF 僅約 USD 108M。
- 毛利率下滑: FQ1 2026 76.2% → FQ3 2026 72.3%, 原因未揭露。
- 營運資金惡化: 存貨 USD 51.7M → USD 200.9M (+289%); 應收帳款 USD 42.9M → USD 284.3M (+563%); DSO 由約 17 天升至約 45 天, DIO 約 114 天。
- 費用與資本支出快速擴張: 營業費用 YoY +102%, R&D YoY +117%, CapEx YoY +268%, 若營收增速放緩, 固定成本壓力將放大。
- 估值極端: 追蹤 P/E 81.8x、EV/EBITDA 84.5x、P/FCF 約 105x; 即使 forward P/E 28.6x 仍需兌現預估成長。
- 股價動能: 股價較 50 日與 200 日均線分別低 8.1% 與 22.5%, 距 52 週高點 -58.5%, Beta 3.93。
- 內部人訊號: 6 個月內 16 筆賣出、合計 USD 252.7M, 買入 0 筆; 高階主管 (CEO、President) 在 2026-08 與 2026-11 有相同股數賣出, 是否為預定計畫未揭露。
- 股東治理風險: Yahoo 風險分數 overallRisk 7、shareHolderRightsRisk 8 (偏高)。
- 資料品質警示:
  - 價格來源為 cnyes 快取, 非即時 Yahoo 報價; fast_info 之 50/200 日均線與 52 週欄位為 null / NaN, 均線取自 info。
  - info 之 bid USD 209.25 / ask USD 237.50 價差異常。
  - info.freeCashflow (USD 131.4M) 與季度自算 FCF (USD 344.7M) 不一致。
  - FQ3 2026 季度總負債 / 有息負債為 n/a; 有息負債 USD 45.0M 取自 info.totalDebt。
  - 季度 EPS 為調整後口徑 (非 GAAP), 與 info.trailingEps 口徑不同。
  - 所有 Yahoo 直連呼叫 (cookie / crumb) 失敗, 資料全數來自快取。
- 未揭露項目 (DATA_UNAVAILABLE): 分產品營收、分客戶集中度、管理層指引文字、同業中位數、6 個月內賣出是否屬 10b5-1 計畫、下次財報日期之官方確認。

FUNDAMENTALS REPORT COMPLETE
