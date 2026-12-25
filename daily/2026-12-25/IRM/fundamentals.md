# Fundamentals — IRM as of 2026-12-25

資料說明：價格 $115.06 取自 yfinance cache（cached_at 2026-12-24，來源 cnyes feed），最新財報為 2026-09-30 季（FY2026 Q3，已於 2026-11-05 公布）。內部人交易資料最新至 2026-12-01。未發現晚於 2026-12-25 的資料。單位：USD B（十億美元）；每股數字為 USD。派生數字（如比率、CAGR）為由工具原始數值推算，已標示「推算」。WebSearch 在本次執行中不可用，最新管理層指引 (guidance) 與 FFO/AFFO、分部營收為 DATA_UNAVAILABLE。

## Executive summary
IRM 營收維持雙位數成長（TTM $7.80B，YoY +13.5%），但財務健康度偏弱：FY2025 FCF 為 -$1.01B、股東權益為 -$1.39B（2026-09-30）、淨負債/EBITDA 約 6.6x（推算）、流動比率 0.555，且股息（FY2025 現金股利 $0.92B）大於營運現金流扣除資本支出後的金額，需靠舉債支應。估值偏貴：trailing P/E 75.2x、forward P/E 42.4x、EV/EBITDA 20.8x，分析師均值目標 $137.83（較現價 +19.8%）。整體判讀：財務健康度「偏弱」、估值「偏貴、安全邊際不足」，本報告不提供交易建議。

## Revenue & profitability
**營收趨勢（USD B，來源 financials / quarterly_fin 之 Operating Revenue）**
- FY2022 $5.10B → FY2023 $5.48B → FY2024 $6.15B → FY2025 $6.90B；FY2022–25 CAGR 約 10.6%（推算）。
- YoY：FY2023 +7.4%、FY2024 +12.2%、FY2025 +12.2%（推算）。
- 季度：2026-09-30 季 $1.99B，對比 2025-09-30 季 $1.75B，YoY +13.5%（推算，與 info revenueGrowth 0.135 一致）。TTM 營收 $7.80B（info totalRevenue 7,798,994,944）。
- 分部：yfinance 未提供分部拆分；longBusinessSummary 指出業務涵蓋 information management、digital solutions、data centers、asset lifecycle management，但無金額，分部占比 n/a。

**獲利能力**
- 毛利率（Gross Profit / Revenue，推算）：FY2022 57.1% → FY2023 57.0% → FY2024 56.2% → FY2025 55.4%，連續下滑；TTM info grossMargins 53.9%；2026-09-30 季 53.5%（去年同季 54.9%）。
- 營業利益率（Operating Income / Revenue，推算）：FY2022 20.5%、FY2023 20.3%、FY2024 19.7%、FY2025 20.3%；TTM info operatingMargins 20.8%，大致持平。
- 淨利率：FY2025 NI to common $0.145B（推算 2.1%）；TTM netIncomeToCommon $0.459B（推算 5.9%，與 info profitMargins 0.0588 一致）。FY2022 淨利 $0.557B 含非經常性項目，淨利率 10.9%，不具可比性。
- ROE：n/a（股東權益為負，比率不具意義）。ROA（info）4.7%。
- ROIC（推算）：FY2025 EBIT $1.058B × (1 - 27.9% 稅率) ÷ 投入資本 $15.45B ≈ 4.9%。
- EBITDA：info ebitda $2.64B（EBITDA margin 33.8%）；季度 Normalized EBITDA TTM 合計 $2.71B（推算）。

## Cashflow & balance sheet
**現金流量（USD B）**
| 期間 | 營運現金流 (OCF) | 資本支出 (Capex) | 自由現金流 (FCF, yf 定義) | 股利支付 |
|---|---|---|---|---|
| FY2022 | 0.928 | 0.884 | +0.044 | 0.724 |
| FY2023 | 1.114 | 1.345 | -0.232 | 0.738 |
| FY2024 | 1.197 | 1.854 | -0.657 | 0.790 |
| FY2025 | 1.340 | 2.347 | -1.007 | 0.919 |
| TTM（季度加總，推算） | 1.704 | 2.336 | -0.632 | 1.022 |

- FCF margin FY2025：-14.6%（推算）；OCF margin 19.4%（推算）。
- FCF / NI：FY2025 為 -1,007 / 145 = 負值，不具參考性（推算）。OCF / NI FY2025 約 9.3x，主因 D&A $1.06B 高於淨利，屬非現金費用結構。
- 注意：info freeCashflow 為 -$0.452B，與季度 FCF 加總 -$0.632B 不一致，本報告以季度 / 年度原始現金流量表為準，差異來源未明。

**資產負債表（USD B，2026-09-30 季）**
- 總負債 $23.32B，總資產 $22.32B，負債超過資產約 $1.00B（推算；總權益含少數股權 -$1.00B）。
- 股東權益 -$1.39B（2025-09-30 為 -$0.88B，持續惡化）；有形帳面價值 -$7.88B；每股帳面價值 -$4.66（info bookValue）。
- 總債務 $20.16B（YoY +9.1%，推算）；現金 $0.19B；淨負債 $17.78B。
- 淨負債 / TTM Normalized EBITDA：約 6.6x（推算）。
- 利息保障倍數（TTM EBIT / 利息費用）：約 1.65x（推算）；利息費用 FY2025 $0.85B，FY2022 $0.50B（+70%）。
- 流動比率 0.555（info；2026-09-30 流動資產 $2.10B / 流動負債 $3.79B，推算）；營運資金 -$1.69B。
- 負債權益比：n/a（股東權益為負）。
- 融資活動：FY2025 發行債務 $18.40B、償還 $16.02B，屬大規模再融資滾動。2026 年 Q2 單季償還 $6.75B、發行 $6.96B。

## Capital allocation & insider signal
**資本配置**
- 資本支出：FY2022 $0.88B → FY2025 $2.35B（FY2025 YoY +26.6%，推算）；Capex / 營收由 17.3% 升至 34.0%（推算），對應資料中心等成長投資。
- 股利：每股年化 $3.97（info dividendRate），殖利率 3.57%（info；以 $115.06 現價推算為 3.45%）。FY2025 現金股利 $0.92B，年增 +16.5%。
- 股利覆蓋：OCF / 股利 FY2025 為 1.46x（推算）；FCF / 股利為負，股利由舉債與資本市場融資支應。info payoutRatio 2.26（盈餘配發率 226%）。
- 買回：現金流量表無 repurchase 項目，本期無實質買回（n/a）。
- 股本：2022 年 290.8M 股 → 2025 年 295.8M 股 → 2026-09-30 297.8M 股，年化增加約 0.6%（推算），以股權激勵與發行為主。

**內部人交易（2026-06-25 至 2026-12-25，來源 insider）**
- 公開市場賣出 15 筆，合計 $33.19M；買進 0 筆。
  - CEO William Meaney：6 筆賣出合計 $26.19M，多為每月約 38,474 股，同時伴隨 $37.00 選擇權履約（Conversion of Exercise）後賣出之模式，屬例行性計畫式出售（推算）。
  - Mark Kidd（officer）：4 筆合計 $3.25M。
  - Greg McIntosh（officer）：5 筆合計 $3.75M。
- 董事 Walter Rakowich 於 2026-11-12 贈與 5,000 股（無金額）。
- 規模：$33.19M ÷ 市值 $34.27B ≈ 0.10%（推算）；占內部人持股 0.87%（info heldPercentInsiders）之比例需 n/a 的股數資料，無法精確推算。
- 判讀：淨賣出、無買進，偏中性偏空；但賣出模式與選擇權履約相連，規模相對市值很小，訊號強度有限。

**機構與股東結構（info / major_holders / inst_holders，2026-09-30 季）**
- 機構持股 88.1%（1,599 家）；內部人持股 0.87%。
- 前三大：BlackRock 10.91%、Vanguard Portfolio Management 8.59%、Vanguard Capital Management 6.38%；前十大合計約 45%（推算）。
- 做空：6.70M 股，占流通股 3.06%，回補天數 3.64 日；較上月 7.04M 減少約 4.8%（推算）。

**治理（info）**：overallRisk 2、auditRisk 1、boardRisk 3、compensationRisk 5、shareHolderRightsRisk 5（yfinance 評分，數值越高風險越高）。

## Valuation
- 現價 $115.06；市值 $34.27B；企業價值 EV $54.96B（info）。52 週區間 $80.72–$134.68；52 週漲幅 +40.3%；現價較 52 週高點 -14.6%，較 50 日均線 $110.06 高 +4.5%，較 200 日均線 $116.73 低 -1.4%（推算）。
- trailing P/E 75.2x（$115.06 ÷ TTM EPS $1.53，推算吻合）。
- forward P/E 42.4x（forwardEps $2.716）。注意：trailing EPS 為 GAAP 口徑，forward EPS 疑為調整後口徑，forward EPS 較 TTM 高 77.5%（推算），兩者不可直接比較。
- EV/EBITDA 20.8x（info）；EV/Revenue 7.05x；P/S 4.39x。
- P/FCF：n/a（FCF 為負）。P/B：n/a（帳面權益為負，info priceToBook -24.7 無意義）。PEG 22.5（info，參考價值低）。
- 股息殖利率：3.45%–3.57%（視價格基準）。
- 分析師（12 位）：均值目標 $137.83（+19.8%）、最高 $155.00（+34.7%）、最低 $124.00（+7.8%）；recommendationMean 1.71（買進區間）。
- 同業中位數為估計值（依一般市場認知，非工具輸出）：Specialty REIT 以 P/FFO 為主，P/E 多為 n/m；EV/EBITDA 中位數估計約 16–20x；殖利率估計約 4%–5%。IRM 之 EV/EBITDA 20.8x 處於估計區間上緣，P/E 明顯高於一般 REIT 估計水準，但因 FFO 資料缺失無法完成 P/FFO 比較。

## Key catalysts
- 已發生：2026-11-05 公布 2026-09-30 季，EPS $0.64 vs 估計 $0.61，超出 +4.6%；近四季皆超出預期（+4.6%、+7.5%、+15.8%、+3.8%）。
- 已發生：2026-12-15 除息（yfinance exDividendDate）；股利發放日估計 2027-01-06（dividendDate 1799193600 推算），需確認。
- 下一次財報：2027-02-11（yfinance 列示，EPS 估計 $0.69；日期為 yfinance 數據，待公司正式公告確認）。
- 管理層最新指引：DATA_UNAVAILABLE（WebSearch 不可用，且 yfinance 無 guidance 欄位）。
- 分部轉變與資料中心資本支出進度：分部資料 n/a；Capex 連年加速（FY2025 +26.6%）為主要觀察指標。
- 再融資：2026 年債務滾動規模大（季度償還 $6.75B），利率與信用利差變化直接影響利息費用（TTM 利息 $0.90B）。

## Metrics table
單位：USD B（除非另標示，每股為 USD，比率為 x 或 %）

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.80 | +13.5% | 估計 n/a | 偏強：雙位數成長 |
| 營收 FY2025 (USD B) | 6.90 | +12.2% | n/a | 偏強 |
| 營收 CAGR FY22–25（推算） | 10.6% | — | n/a | 偏強 |
| 毛利率 TTM | 53.9% | 下滑（FY22 57.1% → FY25 55.4%） | n/a | 偏弱：持續下滑 |
| 營業利益率 TTM | 20.8% | 持平 | n/a | 中性 |
| 淨利率 TTM（推算） | 5.9% | 不可比（FY25 2.1%） | n/a | 中性偏弱 |
| ROE | n/a（權益為負） | n/a | n/a | n/a |
| ROIC（推算，FY25） | 4.9% | — | 估計 6–8% | 偏弱：低於估計資本成本區間 |
| FCF (TTM, 季度加總, USD B) | -0.63 | 惡化（FY25 -1.01） | 估計為正 | 偏弱 |
| FCF margin FY25（推算） | -14.6% | 惡化 | 估計正值 | 偏弱 |
| OCF TTM (USD B) | 1.70 | — | n/a | 中性 |
| 資本支出 / 營收 FY25（推算） | 34.0% | 17.3% (FY22) | n/a | 偏弱：投資期現金消耗 |
| 股利覆蓋 OCF/股利 FY25（推算） | 1.46x | — | 估計 1.5–2.5x | 偏弱 |
| 淨負債 (USD B) | 17.78 | 2025-09 為 16.00（+11.1%） | n/a | 偏弱 |
| 淨負債 / EBITDA（推算） | 6.6x | — | 估計 5–6x | 偏弱：槓桿偏高 |
| 利息保障倍數 TTM（推算） | 1.65x | — | 估計 3x+ | 偏弱 |
| 流動比率 | 0.555 | 2025-12 為 0.739 | 估計 1.0–1.5x | 偏弱 |
| 股東權益 (USD B) | -1.39 | 2025-09 為 -0.88 | 估計為正 | 偏弱：負權益惡化 |
| P/E trailing | 75.2x | — | n/m（REIT 以 P/FFO） | 偏貴 |
| P/E forward | 42.4x | — | 估計 n/m | 偏貴 |
| EV/EBITDA | 20.8x | — | 估計 16–20x | 偏貴 |
| P/S | 4.39x | — | 估計 5–7x | 中性 |
| 股息殖利率 | 3.45%–3.57% | — | 估計 4%–5% | 中性偏低 |
| 內部人淨買賣（6 個月） | 淨賣出 $33.19M，買進 0 | — | 估計 n/a | 中性偏空 |
| 分析師均值目標 upside | +19.8% | — | — | 偏多（分析師視角） |

## Red flags
- FCF 連續四年為負（FY2022 轉負至 FY2025 -$1.01B），TTM 季度加總 -$0.63B；資本支出占營收 34%，成長投資依賴舉債。
- 股東權益為負且持續惡化（-$0.88B → -$1.39B，2025-09 至 2026-09）；負債超過資產約 $1.00B。
- 槓桿與償債能力偏弱：淨負債 / EBITDA 約 6.6x，利息保障倍數約 1.65x，流動比率 0.555。
- 股利大於 FCF，info payoutRatio 226%；股利靠舉債支應，是股利可持續性的主要風險。
- 毛利率連續三年下滑（57.1% → 53.9% TTM）。
- 估值偏貴：trailing P/E 75.2x、EV/EBITDA 20.8x；forward EPS 口徑與 trailing 不一致，P/E 比較易失真。
- 內部人淨賣出 $33.19M（CEO 占 $26.19M），無買進；規模相對市值小，但方向一致。
- 資料缺口：FFO/AFFO、分部營收、管理層指引、ROE 均 n/a；info freeCashflow 與季度加總不一致（-$0.45B vs -$0.63B），需人工確認。
- 價格基準：現價 $115.06 來自 cache（2026-12-24），非即時報價。

FUNDAMENTALS REPORT COMPLETE
