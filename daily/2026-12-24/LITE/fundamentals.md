# Fundamentals — LITE (Lumentum Holdings Inc.) as of 2026-12-24

## Executive summary
LITE 的營運面明顯反轉: FY26 (6月結束) 營收 3.01B USD、2026-09 季營收 1.26B USD (YoY +136.5%)，毛利率由 FY25 的 28.0% 升至 2026-09 季的 51.0%，OCF 滾動 12 個月 961.2M USD。但 GAAP 帳面嚴重失真: FY26 因約 7.74B USD 非經常性費用 (性質資料未揭露) 認列淨損 -6.94B USD，TTM ROE 為 -245.8%；扣除該項後正常化淨利 TTM 約 850M USD。估值以任何口徑都偏貴 (調整後 TTM P/E 約 54x、P/FCF 約 164x、EV/EBITDA 約 50x)，僅前瞻 P/E 16.0x 較便宜，但依賴 forward EPS 40.16 的前提，而與 yfinance 另一個 FY EPS 估值 25.07 差距很大。資產負債表方面，Sep-2026 的流動負債中 current debt 1.36B USD 已超過現金及約當現金 1.27B USD，再融資與股權稀釋 (流通股數 YoY 約 +30%) 為主要風險。

## Revenue & profitability

**營收 (USD, 原始值來自 yfinance `financials`，單位換算為 B)**

| 期間 | 營收 (B USD) | YoY | 毛利率 | 營業利益率 |
|---|---|---|---|---|
| FY23 (2023-06) | 1.77B | n/a | 32.2% | -5.0% |
| FY24 (2024-06) | 1.36B | -23.1% | 18.5% | -26.6% |
| FY25 (2025-06) | 1.65B | +21.0% | 28.0% | -11.7% |
| FY26 (2026-06) | 3.01B | +83.2% | 41.7% | +17.8% |

- 3 年 CAGR (FY23→FY26): 約 19.5%；2 年 CAGR (FY24→FY26): 約 48.9%。yfinance 無 FY22 資料，無法算 4-5 年 CAGR。
- 季度趨勢 (quarterly_fin): 2025-09 季 0.53B → 2025-12 季 0.67B → 2026-03 季 0.81B → 2026-06 季 1.01B → 2026-09 季 1.26B。2026-09 季 YoY +136.5%、QoQ +25.5%。TTM 營收 3.74B USD (與 `info.totalRevenue` 一致)。
- 分部營收: n/a (DATA_UNAVAILABLE)。`longBusinessSummary` 僅描述產品線 — 組件 (semiconductor laser chips、laser sub-assemblies、line subsystems、wavelength management) 與系統 (optical modules、optical circuit switches、industrial lasers)，無分部金額。
- 指引 (guidance): n/a (DATA_UNAVAILABLE)，工具未提供新聞稿或管理層指引。

**獲利能力**

- 毛利率季度走勢: 2025-09 34.0% → 2025-12 36.1% → 2026-03 44.2% → 2026-06 47.4% → 2026-09 51.0%，連續五季擴張。`info.grossMargins` (TTM) 47.97%。
- 營業利益率: TTM 23.4% (2026-09 季 28.0%)，與 `info.operatingMargins` 23.35% 一致。
- 淨利率: FY26 GAAP 淨利 -6,935.1M USD (淨利率 -230%)。FY26 "Total Unusual Items" -7,741M USD，其中 "Other Special Charges" 7,756.6M USD、2026-06 季單季 -7,759.5M USD。yfinance 未揭露此項性質，需由 10-K/8-K 核實。
- 正常化淨利 (yfinance `Normalized Income`): FY26 558.2M USD (淨利率 18.5%)；TTM 以季度加總 850.5M USD (淨利率 22.7%)。
- 同期研發 (R&D) 急增: 2026-09 季 R&D 191.8M USD，對比 2025-09 季 81.4M USD (+136%)，占營收 15.2%。SG&A 2026-09 季 99.3M USD。
- ROE: GAAP TTM -245.8% (yfinance `returnOnEquity`，受一次性費用拖累，無參考價值)；以正常化 TTM 淨利 850.5M USD 除以 2026-09 股東權益 4,572.6M USD 約 18.6%。
- ROIC (估計): 以 2026-09 TTM 營業利益 874.1M USD 除以 invested capital 5,972.2M USD，稅前約 14.6%；以 21% 稅率概估稅後約 11.5% (本報告估計值，非 yfinance 欄位)。

## Cashflow & balance sheet

**現金流 (USD)**

| 期間 | OCF | Capex | FCF | FCF 利潤率 |
|---|---|---|---|---|
| FY23 | 179.8M | 128.5M | 51.3M | 2.9% |
| FY24 | 24.7M | 137.0M | -112.3M | -8.3% |
| FY25 | 126.3M | 231.0M | -104.7M | -6.4% |
| FY26 | 751.4M | 451.3M | 300.1M | 10.0% |
| TTM (至 2026-09) | 961.2M | 604.9M | 356.3M | 9.5% |

- FCF / NI: FY26 GAAP NI 為負，比率無意義 (n/m)。以正常化 NI 計: FY26 FCF/NI = 300.1 / 558.2 ≈ 0.54x (低於 0.9 健康門檻)；OCF/正常化 NI = 751.4 / 558.2 ≈ 1.35x。TTM OCF/正常化 NI ≈ 961.2 / 850.5 ≈ 1.13x。
- 注意: `info.freeCashflow` 顯示 142.85M USD，與季度 FCF 加總 356.3M USD 不一致，本報告採季度加總值，差異需以來源核對。
- 季度 FCF: 2025-09 -18.3M → 2025-12 43.1M → 2026-03 79.1M → 2026-06 196.2M → 2026-09 37.9M (2026-09 季 OCF 267.7M 被 Capex 229.8M 吃掉大半)。

**資產負債表 (2026-09-30，最新季)**

| 項目 | 金額 (USD) | 備註 |
|---|---|---|
| 現金及約當現金 | 1.27B | 2026-06 為 2.04B、2026-03 為 2.62B |
| 現金 + 短期投資 | 1.98B | `info.totalCash` 1,979.6M |
| 總負債 (total debt) | 1.43B | 2025-09 為 3.28B、2026-03 為 3.31B |
| 流動債務 (current debt) | 1.36B | 大於現金及約當現金 |
| 長期債務 | 39.3M | 其餘債務已轉為流動 |
| 淨負債 (yfinance `Net Debt`) | 127.4M | 若計入短期投資則為淨現金約 549M (1.43B − 1.98B) |
| 流動資產 / 流動負債 | 3.85B / 2.39B | 流動比率 1.61x |
| Quick ratio | 1.14x | `info.quickRatio` |
| Debt / Equity | 31.3% | `info.debtToEquity` 31.28% |
| 股東權益 | 4.57B | 2026-06 為 4.64B |
| 有形淨值 (TBV) | 3.21B | 2025-12 為負值 (-611M) |
| 商譽 | 1.07B | 無形資產另 294M |
| 存貨 / 應收 | 807.7M / 725.7M | 存貨天數 (以 2026-09 季 COGS 估) 約 119 天，較 2025-09 的約 137 天改善 |

- 流動性: 現金 + 短期投資 1.98B 對 current debt 1.36B 覆蓋 1.46x，但 2026-09 季單季現金及短期投資由 2.74B 降至 1.98B (-759M)，主因償債 498M 與 Capex 230M。
- 債務組合: FY26 償還 1,377.1M USD、舉借 1,302.6M USD，淨償還 74.5M。2026-09 季再償還 498M。

## Capital allocation & insider signal

**資本配置**

- Capex: FY26 451.3M USD，YoY +95% (FY25 為 231.0M)，占營收 15.0%；2026-09 季 Capex 229.8M，YoY 約 +202% (2025-09 季為 76.2M)。Capex / D&A (267.0M) 約 1.69x，正處於擴產期。在建工程 (CIP) 由 2025-09 的 174.3M 升至 2026-09 的 448.4M，與產能擴張一致。
- 股票回購: FY26 -102.0M USD (FY23 為 -175.6M，FY24-25 無)。
- 股利: 無 (`dividendYield` 0)，股利覆蓋率不適用。
- 股權稀釋 (重要): 流通股數 FY25 (2025-06) 69.8M → FY26 (2026-06) 88.6M → 2026-09 90.58M，較 FY25 增加約 30%。FY26 股權相關現金流入約 2.00B USD (yfinance 標示為 "Issuance Of Capital Stock")，且 2026-06 季 APIC 由 3.60B 升至 12.43B USD，同季 retained earnings 由 -0.63B 降至 -7.80B。yfinance 未說明此季權益變動的完整交易結構 (含是否為債轉股)，需以 10-K 核實。

**內部人交易 (過去 6 個月，2026-06-24 至 2026-12-24，yfinance `insider`)**

- 公開市場買入: 0 筆。
- 公開市場賣出: 21 筆，合計約 65.4M USD，共約 77,617 股 (2026-08-18 至 11-25)。占市值 (58.40B USD) 約 0.11%，占流通股數約 0.09%。
- 主要賣方: Vincent D. Retort (2026-08-18 至 08-25，合計約 33.0M USD 為最大單筆，其中 38,663 股於 08-25 以 842–860 成交)；Jae Kim (GC，約 10.2M USD 於 08-25 賣出 12,000 股)；Wupen Yuen (多次，每筆約 1–2M USD，2026-08 至 11 月持續)；Michael Hurlston (CEO，每筆約 0.5M USD，8-27 與 11-17 各一筆)；董事 Paul Lundstrom 11-18 賣 1,000 股 (約 0.58M USD)。
- 解讀: 8 月至 9 月的賣出成交價約 824–989 USD，現價 643.99 USD 低約 22%–35%；11 月的賣出價約 448–579 USD，反而低於現價。12 月前後股價波動劇烈，內部人賣出時點分散於不同價位。8 月的賣出與 8 月 17–25 日大量 Stock Award 同期，可能部分屬於歸屬後的稅務或計畫性賣出，但 yfinance 未標示 10b5-1 計畫，無法判定。
- 另有大量 Stock Award (grant) 紀錄 (如 2026-12-21 CEO Hurlston 187,253 股，2026-08-17 多人 RSU/PSU 授予)，屬薪酬性質，不列入買賣淨額。
- 內部人持股 0.35%，機構持股 95.1% (2,013 家)。

**機構持股與空單 (2026-09-30 13F 資料)**

- 前三大: BlackRock 10.72% (9.74M 股)、Vanguard 兩個實體合計約 11.55% (6.41% + 5.14%)、State Street 4.27%。FMR 持股 YoY -20.1%，Janus Henderson 持股 YoY +368.6%。
- 空單: 6.77M 股，占流通股數 7.47%、占流通籌碼 (float) 7.49%；前月 8.11M 股，減少約 16.5%；shortRatio (days to cover) 1.11。

## Valuation

**價格與市值 (USD)**

- 現價: 643.99 USD (ta `snapshot` as_of 2026-12-23；yfinance `info` 快取時間 2026-12-24；2026-12-24 盤前 644.00，與前收盤幾乎持平)。
- 市值: 58.40B USD；企業價值 (EV): 57.86B USD；流通股數 90.68M。
- 52 週區間: 317.44–1,143.00 USD；現價較高點 -43.7%、較低點 +102.9%。

**估值倍數**

- P/E (TTM, GAAP): n/a (EPS -88.57，受一次性費用影響)。
- P/E (TTM, 季度 EPS 加總): 過去四季 reported EPS 1.67 + 2.37 + 3.23 + 4.57 = 11.84，P/E 約 54.4x。
- P/E (forward): 16.0x (`info.forwardPE`，依 `forwardEps` 40.16)。注意 yfinance 另有 `epsCurrentYear` 25.07 (P/E 約 25.7x)，兩者差距約 60%，前瞻 EPS 的定義與來源需確認，不宜單獨採信 16.0x。
- EV/EBITDA: 50.3x (`info.enterpriseToEbitda`，EBITDA 1,150.3M)；以季度 Normalized EBITDA 加總 1,225.1M 計約 47.2x。
- P/FCF (TTM): 約 164x (市值 / 356.3M)。
- P/S (TTM): 15.6x (`info.priceToSalesTrailing12Months`)。
- P/B: 12.8x (bookValue 50.47 USD)；P/TBV 約 18.2x (市值 / 3.21B)。
- 同業中位數: 以下為估計值 (非 yfinance 資料)，依光通訊 / 資料中心光學同業的一般區間粗估，僅供參考。

**分析師共識 (25 家)**
- 目標價: 平均 1,027.07 USD、中位數 1,132 USD、最高 1,400 USD、最低 638 USD。平均目標較現價 +59.5%；最低目標價與現價幾乎相同。
- 評等平均 1.52 (`averageAnalystRating` 1.5 - Buy)。

**技術面 (ta snapshot / levels，僅作背景)**
- MA: 50 日 652.13 (現價 -1.2%)、200 日 810.26 (現價 -20.5%)。RSI14 52.9；MACD 柱狀體 +16.5；布林 %B 0.72。
- 動能: 1 個月 +18.3%、3 個月 -30.7%、6 個月 -25.3%、12 個月 +65.2%。
- 波動: Beta 1.759；20 日年化波動 80.5%；ATR14 49.7 USD (約現價 7.7%)。
- 關鍵價位 (歷史樞紐): 支撐 594.84 (2026-07-29)、784.47 (2026-08-24)、506.69 (2026-11-05)；壓力 897.00 (2026-07-23)、978.40 (2026-10-29)、999.68 (2026-08-17)。

## Key catalysts
- 下次財報: 2027-02-02 (yfinance `earnings_dates` 估計日，`isEarningsDateEstimate` = true)，預估 EPS 6.04 USD。
- 近期財報表現: 2026-11-02 公布 EPS 4.57 vs 預估 4.22 (+8.2%)；2026-08-11 EPS 3.23 vs 2.97 (+8.8%)；2026-05-05 EPS 2.37 vs 2.27 (+4.6%)；2026-02-03 EPS 1.67 vs 1.41 (+18.6%)。最近 8 季皆超預期。
- Capex 擴產 (CIP 448M、Capex 季度加速): 產能落地時程與資本支出回收為後續觀察重點。
- 資本結構: current debt 1.36B 的再融資或償還進度、權益稀釋後續。
- 一次性費用: 7.74B 非經常性費用的性質與是否再發生，會直接影響 GAAP 盈餘判讀。
- 指引與分部: n/a (DATA_UNAVAILABLE)。
- 治理: Yahoo 風險評分 overallRisk 7/10、compensationRisk 7/10 (1-10 制，數值越高風險越大)。

## Metrics table

金額單位: USD，B = 十億、M = 百萬。同業中位數欄為估計值。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY26 (B USD) | 3.01B | +83.2% | 約 +10–15% | 高成長 |
| 營收 2026-09 季 (B USD) | 1.26B | +136.5% | n/a | 高成長，動能強 |
| 毛利率 2026-09 季 | 51.0% | +17.0pp (vs 34.0%) | 約 35–45% | 優於同業 (估) |
| 營業利益率 TTM | 23.4% | FY25 為 -11.7% | 約 10–15% | 優於同業 (估) |
| 淨利率 TTM (GAAP) | -175.8% | n/a | 約 5–10% | 紅旗 (一次性費用) |
| 淨利率 TTM (正常化) | 22.7% | n/a | 約 5–10% | 優於同業 (估) |
| ROE TTM (GAAP) | -245.8% | n/a | 約 10–15% | 紅旗，無參考價值 |
| ROE TTM (正常化, 估) | 約 18.6% | n/a | 約 10–15% | 中性偏好 |
| ROIC 稅前 (估) | 約 14.6% | n/a | 約 8–12% | 中性偏好 |
| FCF 利潤率 TTM | 9.5% | FY26 為 10.0% (FY25 為 -6.4%) | 約 10–15% | 中性 |
| OCF / 正常化 NI TTM | 約 1.13x | n/a | >0.9 健康 | 健康 |
| FCF / 正常化 NI FY26 | 約 0.54x | n/a | >0.9 健康 | 偏弱 |
| 淨負債 (2026-09) | 127.4M (計入短投為淨現金 549M) | 2025-09 為 2.47B | 約 0.5–1.5x EBITDA | 尚可，但流動債務高 |
| 流動債務 / 現金及約當現金 | 1.07x (1.36B / 1.27B) | n/a | <1.0x | 紅旗 |
| 流動比率 | 1.61x | n/a | 約 1.5–2.0x | 中性 |
| Debt / Equity | 31.3% | 2025-09 約 420% | 約 30–60% | 改善，中性 |
| Capex / 營收 FY26 | 15.0% | FY25 為 14.0% | 約 8–12% | 偏高，擴產中 |
| 股票回購 FY26 | 102.0M | FY25 為 0 | n/a | 規模小 |
| 股利 | 無 | n/a | 視同業 | 不適用 |
| 流通股數 | 90.58M | 較 FY25 +29.8% | 約 +2–5%/年 | 稀釋 紅旗 |
| 內部人淨買賣 6 個月 | 淨賣 約 65.4M USD (0 筆買入) | n/a | n/a | 偏空 (占市值 0.11%，規模小) |
| P/E TTM (季度 EPS 加總) | 約 54.4x | n/a | 約 25–35x (估) | 偏貴 |
| P/E forward | 16.0x (依 EPS 40.16) | n/a | 約 25–30x (估) | 偏便宜，但前提需核實 |
| EV/EBITDA TTM | 50.3x | n/a | 約 15–25x (估) | 偏貴 |
| P/FCF TTM | 約 164x | n/a | 約 20–30x (估) | 偏貴 |
| P/S TTM | 15.6x | n/a | 約 3–5x (估) | 偏貴 |
| P/B | 12.8x | n/a | 約 3–5x (估) | 偏貴 |
| 分析師平均目標價 | 1,027.07 USD (+59.5%) | n/a | n/a | 共識偏多 (評等 1.52) |
| 空單占流通籌碼 | 7.49% | 前月 8.11M 股，減 16.5% | 約 3–5% (估) | 偏高，略降 |
| Beta | 1.76 | n/a | 約 1.0–1.2 (估) | 高波動 |
| 股價 vs 52 週高點 | -43.7% (1,143 → 643.99) | n/a | n/a | 大幅回檔 |
| 股價 vs 200 日均線 | -20.5% | n/a | n/a | 長期趨勢偏弱 |

## Red flags
- GAAP 帳面嚴重失真: FY26 淨損 -6.94B USD，其中 7.74B 為非經常性費用，性質未揭露；GAAP ROE -245.8% 與 EPS -88.57 不宜直接用於估值。
- 流動債務 1.36B USD 大於現金及約當現金 1.27B USD，2026-09 季現金及短期投資較 2026-06 季減少 759M USD，需關注再融資條件與利息成本。
- 股權稀釋: 流通股數 YoY 約 +30%，FY26 權益相關現金流入約 2.0B USD，2026-06 季 APIC 增加約 8.8B USD，交易結構需以 10-K 核實。
- FCF 仍薄弱且波動: FY24、FY25 為負，TTM FCF 356.3M USD (9.5%)，Capex 仍在加速 (2026-09 季占營收 18.2%)；FY FCF/正常化 NI 僅 0.54x。
- 估值極端: 調整後 TTM P/E 約 54x、P/FCF 約 164x、EV/EBITDA 約 50x、P/S 15.6x，獲利需持續高速成長才能支撐。
- 前瞻 EPS 口徑不一: forward EPS 40.16 (P/E 16.0x) 與 epsCurrentYear 25.07 (P/E 約 25.7x) 差距大，前瞻估值有可信度風險。
- 內部人於 2026-08 至 11 月持續賣出 (合計約 65.4M USD)，8–9 月賣價約 824–989 USD，現價較其低約 22%–35%；11 月賣價約 448–579 USD。規模占市值僅 0.11%，但方向一致為淨賣。
- 技術面與波動: 價格較 52 週高點回落 43.7%、低於 200 日均線 20.5%、3 個月動能 -30.7%；Beta 1.76、年化波動 80.5%，ATR 約現價 7.7%。
- 研發與 SG&A 同步擴張 (R&D 2026-09 季 YoY +136%)，若營收增速放緩，營業槓桿會反向運作。
- 治理風險評分偏高 (overallRisk 7/10、compensationRisk 7/10)。

## 資料註記
- 資料來源: `pipeline/tools/yf` (info、financials、quarterly_fin、balance_sheet、quarterly_bs、cashflow、quarterly_cf、earnings_dates、insider、major_holders、inst_holders) 與 `pipeline/tools/ta` (snapshot、levels)。yfinance 的 cookie/crumb 取得失敗，多數欄位來自快取 (`source: cache`)；`yf fast_info` 因代理 403 無法取得即時資料，改以 `info` 與 ta snapshot 交叉核對，價格一致為 643.99 USD。
- 時效: 最新財報為 2026-09-30 季；持股為 2026-09-30 13F；內部人交易至 2026-12-21 (grant)。下次財報 2027-02-02 為估計日。無 2026-12-24 之後的資料。
- 資料缺口: 分部營收、管理層指引、7.74B 非經常性費用的性質、FY22 以前財報、2025-03 與 2025-06 季部分欄位為 null，均以 n/a 或 DATA_UNAVAILABLE 標示。
- 單位: 原始 USD 數字已換算為 B/M，全文未使用億。
- 數字核對: 市值 643.99 × 90.68M ≈ 58.4B USD (吻合)；2026-09 季 NI 360.3M ÷ 季 EPS 4.57 ≈ 78.8M 股，與季度加權股數區間吻合；TTM 營收 665.5 + 808.4 + 1,006.3 + 1,262.6 = 3,742.8M USD (吻合 info)。
- 本報告為基本面研究，未提供交易建議。

FUNDAMENTALS REPORT COMPLETE
