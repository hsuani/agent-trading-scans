# Fundamentals — CBRS (Cerebras Systems Inc.) as of 2026-12-07

資料來源: `pipeline/tools/yf` 快取 (prices/yf/CBRS.json, _refreshed_at 2026-12-06 15:35 UTC)。報價 cnyes 快取 cached_at 2026-12-06 15:32 UTC。最新財報為 2026-09-30 季 (FY2026 Q3), 未引用 2026-12-07 之後資料。幣別 USD, 本報告 USD 金額統一以 B (十億) 或 M (百萬) 標示, 不使用億。

## Executive summary
Cerebras 營收高速成長 (2026 Q3 YoY +55.3%, TTM 營收約 7.56 億 USD), 但獲利與現金流仍深度為負 (TTM 營業損失約 7.5 億 USD, TTM FCF 約 -13.9 億 USD, 毛利率由 2026 Q1 的 44.6% 滑落至 Q3 的 20.0%), 財務體質屬於高風險成長型。資產負債表因 2026 年中大規模股權募資而有約 59 億 USD 淨現金, 短期流動性不成問題, 但 CapEx 與營運虧損消耗速度極快。估值上 forward P/E 約 56.7x、P/S 約 33.9x, 相對半導體同業明顯偏貴, 且股價 52 週跌幅達 -66.1%, 近期內部人在 $90–$115 區間持續出售。

## Revenue & profitability

**營收**
- 年度營收 (USD M): 2022 = 24.6、2023 = 78.7、2024 = 290.3、2025 = 510.0。
- 2025 YoY = +75.7%; 2024 YoY = +268.9%。
- 3 年 CAGR (2022→2025) ≈ +174.7%; 2 年 CAGR (2023→2025) ≈ +154.6%。
- 季度營收 (USD M): 2025 Q3 = 135.7、2025 Q4 = 171.4、2026 Q1 = 193.4、2026 Q2 = 180.1、2026 Q3 = 210.8。
- 2026 Q3 YoY = +55.3% (210.8 vs 135.7); TTM 營收 = 755.8 (與 info.totalRevenue 755.77 一致)。
- 2026 Q2 營收較 Q1 季減 6.9%, 成長並非單調。
- 業務摘要 (info.longBusinessSummary) 僅描述 AI 推論與訓練運算系統 (wafer-scale engine 與機架式系統), 客戶涵蓋 hyperscaler、foundation model lab、主權 AI 等。yfinance 未提供分部營收, 客戶集中度與分部 mix 皆為 n/a。

**毛利、營業利益、淨利 (季度, 由 quarterly_fin 推導)**

| 季度 | 營收 (USD M) | 毛利率 | 營業利益率 | 研發費用 (USD M) | 銷售及管理費用 (USD M) |
|---|---|---|---|---|---|
| 2025 Q3 | 135.7 | 40.6% | -19.5% | 57.3 | 24.3 |
| 2025 Q4 | 171.4 | 41.0% | -19.7% | 72.5 | 31.4 |
| 2026 Q1 | 193.4 | 44.6% | -7.8% | 75.5 | 25.7 |
| 2026 Q2 | 180.1 | 14.2% | -265.0% | 320.2 | 182.6 |
| 2026 Q3 | 210.8 | 20.0% | -106.3% | 177.8 | 88.4 |

- TTM 毛利率 = 29.6% (info.grossMargins 29.7%); TTM 營業利益 = -750.2 USD M (營業利益率 -99.3%, 與 info.operatingMargins -99.26% 一致)。
- 2026 Q2 營業費用暴增 (研發 320.2、SG&A 182.6 USD M), quarterly_cf 同季 stock-based compensation 為 377.0 USD M, 是營業虧損主因之一; 2026 Q3 SBC 為 155.1 USD M。
- 年度 2025 淨利 +237.8 USD M 並非營運獲利: 內含 363.3 USD M 的投資證券利得 (Gain On Sale Of Security), 扣除後 Normalized Income = -115.1 USD M; 2025 營業損失 = -145.9 USD M。
- 淨利 (季度, USD M): 2025 Q3 = -22.2、2025 Q4 = -25.6、2026 Q1 = -14.0、2026 Q2 = -450.5、2026 Q3 = -161.2。TTM 淨損失 ≈ -651.3 USD M, 淨利率 ≈ -86.2% (info.profitMargins -86.19%)。
- EPS: 2026 Q3 diluted EPS = -0.67 (-161.2 / 238.9M 加權股數, 手算吻合)。2026 Q2 EPS = -2.98, 但 Net Income Common Stockholders = -901.1 USD M 高於淨利 -450.5 USD M, 差額約 450.6 USD M 為優先股相關調整 (資料欄位不一致, 以 NI 與 EPS 為準做判讀需保留)。
- info.trailingEps = -5.17 與季度 EPS 加總不一致, 以 quarterly 資料為準並標示為資料品質疑慮。

**ROE / ROIC (由 yfinance 欄位推導, 僅供參考)**
- info.returnOnEquity、returnOnAssets: n/a。
- 以期末股東權益 9,158.9 USD M 計算 TTM ROE ≈ -7.1%; 2026 年中股權劇烈增加, 期末權益基數失真, 此數字僅供方向參考。
- ROIC: 以 invested capital = 股東權益 + 總負債 - 現金與短期投資 ≈ 3,248 USD M 估算, TTM 營業利益 -750.2 USD M 對應約 -23%。

## Cashflow & balance sheet

**現金流 (USD M)**

| 指標 | 2022 | 2023 | 2024 | 2025 | TTM (至 2026 Q3) |
|---|---|---|---|---|---|
| 營業現金流 (OCF) | -164.4 | -79.0 | 452.0 | -10.1 | -264.7 |
| 資本支出 (CapEx) | -10.5 | -6.6 | -23.4 | -382.7 | -1,127.7 |
| 自由現金流 (FCF) | -174.9 | -85.6 | 428.5 | -392.8 | -1,392.4 |

- FCF margin: TTM = -184.2% (FCF / TTM 營收 755.8); 2025 = -77.0%。
- FCF / NI: 淨利為負, 比率無意義 (n/a); 2025 年 FCF 為負而淨利為正, 亦非健康組合 (淨利含 363.3 USD M 非現金利得)。
- 2024 年 OCF 452.0 USD M 主要來自營運資金, 其中 Change In Other Working Capital = +678.5 USD M, 與當期遞延收入 (current deferred revenue 678.9 USD M) 高度相關, 顯示過去現金流高度依賴客戶預付款, 而非穩定獲利。
- 2026 Q3 季度: OCF -341.4 USD M、CapEx -497.2 USD M、FCF -838.6 USD M; 營運資金 Change In Working Capital = -432.3 USD M (預付資產 -363.7、存貨 -132.2、應收 -108.4)。

**資產負債表 (2026 Q3, USD B 或 USD M 如標示)**
- 現金與短期投資 (Cash, Cash Equivalents & Short Term Investments): 7.36 B USD (2026 Q2 為 7.92 B)。其中現金及約當現金 3,074.8 M, 受限制現金 444.0 M。
- 總負債中有息債務 (Total Debt): 1.45 B USD (current debt and capital lease 804.9 M + long-term debt and capital lease 645.3 M), 2025 年底僅 261.8 M, 2026 年 Q1 已躍升至 1.36 B; 其中短期占比高。
- 淨現金 (Cash minus Total Debt) ≈ 5.91 B USD。
- 總資產 11.94 B USD; 股東權益 9.16 B USD (2025 年底為 -578.7 M, 2026 年中大幅轉正, 反映優先股轉換與普通股發行)。
- Debt / Equity = 15.8% (info.debtToEquity 15.834%)。
- 流動比率 = 5.27 (流動資產 8,865.7 M / 流動負債 1,680.9 M, 與 info.currentRatio 吻合); 營運資金 7.18 B USD。
- 每股淨值 (BVPS) 約 37.7 USD (9,158.9 M / ~243M 股), P/B = 105.36 / 37.7 ≈ 2.79x, 與 info.priceToBook 2.79 吻合。
- 遞延收入 (客戶預付): 流動 343.0 M + 非流動 453.3 M = 796.3 M USD, 為重要營運負債。
- 存貨 146.1 M、應收帳款 321.5 M (2026 Q3)。

**流動性判讀**: 淨現金充裕, 但 TTM FCF 約 -13.9 億 USD 且 2026 Q3 單季 FCF -8.4 億 USD, 以 2026 Q3 單季 FCF -0.84 B 估算, 現金及短期投資 7.36 B 約可支撐 2 季左右 (此為粗估, 未考慮投資部位變現與新增融資)。

## Capital allocation & insider signal

**資本配置**
- CapEx 呈爆炸性成長: 2024 = 23.4 M、2025 = 382.7 M (+1,536% YoY)、TTM = 1,127.7 M (佔 TTM 營收 149%); 2026 Q3 單季 497.2 M。
- 股利: 無 (dividendYield 0%, payoutRatio 0%)。
- 回購: 2025 年 Repurchase of Capital Stock = -38.1 M; 2026 Q3 接近 0。回購對資本配置影響微不足道。
- 股權募資: 2026 Q2 Common Stock Issuance = 6,232.5 M USD, 2026 Q1 優先股發行 1,014.2 M 與可轉換借款 1,004.6 M (Issuance of Debt); 2026-05-15 Form 4 顯示 Benchmark、Foundation、Vassallo 等主要股東以 $279.7 轉換行權 (derivative conversion) 進行普通股轉換。
- 2026 Q3 投資活動現金流 -3,582.3 M, 其中購入投資 -3,844.7 M, 現金部位由 2026 Q2 的 7.92 B 轉為短期投資部位; 投資組合 (Financial Assets) 951.8 M。
- SBC 2025 = 49.8 M; 2026 Q2 = 377.0 M, 稀釋效應值得追蹤 (diluted average shares 由 2026 Q2 的 151.0M 增至 Q3 的 238.9M)。

**內部人交易 (6 個月窗口: 2026-06-07 至 2026-12-07)**

| 內部人 | 職位 | 股數 | 金額 (USD M) | 備註 |
|---|---|---|---|---|
| LIE SEAN | CTO | 1,081,367 | 210.6 | 多筆於 2026-08 至 2026-12 出售, 含 2026-12-01 @ $115–$117.5 |
| MALLICK DHIRAJ | COO | 532,535 | 105.3 | 2026-09 @ $194–$213 大額出售 |
| FELDMAN ANDREW D | CEO | 357,328 | 67.9 | 2026-08 與 2026-11 出售 |
| VASSALLO STEVEN | Director | 100,000 | 21.4 | 2026-08 與 2026-09 出售 |
| VISHRIA ERIC | Director | 68,268 | 15.7 | 2026-08 @ $224–$250 |
| SUSAN LIOR | Director | 125,571 | 11.6 | 2026-11-27 @ $89–$94 |
| KOMIN ROBERT PATRICK JR | CFO | 32,500 | 6.6 | 2026-09-29 @ $195–$212 |
| PATEL YAGNESH | Officer | 22,114 | 3.6 | 多筆零星出售 |

- 6 個月內 Sale 合計 29 筆, 2,319,683 股, 約 442.9 M USD; 公開市場買進 0 筆。另有 6 筆 Stock Gift (351,112 股, 無金額) 與 1 筆 Stock Award。
- 相對市值 25.6 B USD, 出售金額約 1.7%; 但方向為單向淨賣出, 且出售價格區間由 2026-08/09 的 $195–$250 滑落至 2026-11/12 的 $89–$117, 顯示內部人在股價腰斬後仍持續賣出。
- 排除 2026-05-15 之 $279.7 轉換 (Benchmark、Foundation、Vassallo 關聯實體, 約 250 萬股至 1,440 萬股不等的轉換列), 因非公開市場交易且窗口外。
- 大股東 (>10%) 持股: Benchmark Capital 與 Foundation Capital 關聯實體為主要持有人, 其持股仍在 Form 4 列示 (日期 2026-08 至 2026-06)。
- 持股結構 (major_holders): 內部人 6.94%, 機構 67.63%, 機構 float 佔比 72.68%, 機構數 670。
- 主要機構 (2026-09-30 13F): FMR LLC 6.79% (10.86M 股, 持股變動 +28.8%)、T. Rowe Price 5.69% (9.11M 股, pctChange 3.456)、Altimeter Capital -17.6%、Eclipse Operations -53.8%、Alpha Wave Global 3.29% (pctChange 9.32)、Capital World Investors 2.89%、Tiger Global 2.78%、Morgan Stanley 2.64%。

## Valuation

**股價與技術位置 (cache 報價, 2026-12-06 快照)**
- 現價 105.36 USD; 前收 128.03; 當日區間 105.00–117.98; 單日跌幅約 -17.7%。
- 50 日均線 123.86、200 日均線 181.81, 股價皆在其下方。
- 52 週高 386.34、低 77.84; 52 週變化 -66.1%。
- Beta: n/a。

**估值倍數**

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| 市值 (market cap) | 25.60 B USD | info.marketCap, 與 105.36 × ~243.0M 股吻合 |
| 企業價值 (EV) | 19.69 B USD | 市值 + 總負債 1.45 B - 現金與短期投資 7.36 B |
| Trailing P/E | n/a | trailingEps 為負 |
| Forward P/E | 56.7x | 105.36 / forwardEps 1.858 |
| P/S (TTM) | 33.9x | 25.60 B / TTM 營收 755.8 M |
| EV / Revenue (TTM) | 26.1x | info.enterpriseToRevenue |
| EV / EBITDA | n/a (負值) | info.ebitda = -661.3 M; 季度 EBITDA 加總 ≈ -891 M, 兩者不一致 |
| P / FCF | n/a (負值) | TTM FCF = -1,392 M |
| P / B | 2.79x | info.priceToBook |

- 估值解讀: TTM 獲利與 FCF 皆為負, 故以 forward P/E、P/S、EV/Revenue 估值。Forward P/E 56.7x 對應 info.forwardEps 1.86 USD (下一期分析師一致預估, 來源為 info, 未逐季驗證)。
- 分析師: 11 位, 評級 3 Strong Buy / 8 Buy / 0 Hold / 0 Sell / 0 Strong Sell (rec_summary 0m); 目標價均值 210.18、最高 280.00、最低 155.00。目標價均值相對現價隱含 +99.5% 空間, 但全數目標價皆高於現價, 且目標價可能反映 2026 年中股價 (~$200+) 時的估值基礎, 需視為落後指標。
- 同業中位數 (估計, 非 yfinance 資料): 半導體中位數 P/S 約 8–12x、Forward P/E 約 25–35x、毛利率約 55–60%、營業利益率約 20–30%。CBRS 估值倍數顯著高於此估計區間。

## Key catalysts

- 下次財報: 2027-03-18 (yfinance 日期, 預估 EPS 0.07 USD); 2026-11-12 為最近一次財報 (FY2026 Q3)。
- 最近財報 EPS 對照: earnings_dates 顯示 2026-11-12 報告 EPS 0.12 vs 預估 -0.14 (surprise +187.0%), 此為 yfinance 調整後口徑; 同季 GAAP diluted EPS 為 -0.67, 兩者口徑不同, 不宜直接比較。
- 2026-08-12 報告 EPS -0.05 vs 預估 -0.18 (surprise +74.6%); 2026-06-23 報告 EPS -0.04 vs 預估 -0.15 (surprise +74.0%)。連續多季 EPS 優於預估, 但預估本身仍為負值。
- 近期指引 (guidance) 文字: yfinance 未提供管理層指引原文, 無法引用, 標示 n/a。
- 其他催化劑: 2026 年中股權募資後的資本支出擴張 (CapEx 2026 Q3 單季 497 M) 與產能爬坡; 內部人持續出售; 機構持股 (FMR、T. Rowe) 變動; 遞延收入 (796 M) 的兌現節奏。

## Metrics table

金額單位: USD (B 或 M 如欄位標示)。「Sector median (estimate)」為半導體同業估計值, 非 yfinance 資料。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD M) | 755.8 | 2025 年全年 YoY +75.7% | 同業成長約 10–30% | 成長極高, 基數低 |
| 營收季度 YoY (2026 Q3, USD M) | 210.8 | +55.3% | n/a | 成長強勁 |
| 毛利率 TTM | 29.6% | 2026 Q3 單季 20.0% vs 2025 Q3 40.6% | 55–60% | 偏弱, 且季減明顯 |
| 營業利益率 TTM | -99.3% | 2025 年 -28.6% (-145.9 / 510.0) | 20–30% | 不健康 |
| 淨利率 TTM | -86.2% | n/a (2025 含非經常利得) | 15–25% | 不健康 |
| ROE (期末權益推導) | -7.1% | n/a | 15–25% | 不健康 |
| ROIC (推導) | 約 -23% | n/a | 15–20% | 不健康 |
| OCF TTM (USD M) | -264.7 | n/a | 正值 | 不健康 |
| FCF TTM (USD M) | -1,392.4 | 2025 年 -392.8 | 正值 | 不健康 |
| FCF margin TTM | -184.2% | n/a | 15–25% | 不健康 |
| FCF / NI | n/a (淨利為負) | n/a | >0.9 | 無法判讀 |
| CapEx / 營收 TTM | 149.2% | 2025 年 75.0% (382.7 / 510.0) | 5–15% | 極高, 擴張期 |
| 現金與短期投資 (B USD) | 7.36 | 2025 年底 1.11 | n/a | 充裕 |
| 有息負債 (B USD) | 1.45 | 2025 年底 0.26 | n/a | 快速上升 |
| 淨現金 (B USD) | 5.91 | n/a | n/a | 充裕 |
| Debt / Equity | 15.8% | n/a | 30–60% | 低 |
| 流動比率 | 5.27 | n/a | 2–3 | 強 |
| 股東權益 (B USD) | 9.16 | 2025 年底 -0.58 | n/a | 因募資轉正 |
| 股利殖利率 | 0% | n/a | 0.5–1% | 無配息 |
| 股權稀釋 (加權股數 Q2→Q3) | 151.0M → 238.9M | n/a | n/a | 稀釋顯著 |
| Trailing P/E | n/a | n/a | 25–35x | 無法評價 |
| Forward P/E | 56.7x | n/a | 25–35x | 偏貴 |
| P/S (TTM) | 33.9x | n/a | 8–12x | 明顯偏貴 |
| EV / EBITDA | n/a (EBITDA 為負) | n/a | 20–25x | 無法評價 |
| P/FCF | n/a (FCF 為負) | n/a | 25–35x | 無法評價 |
| P/B | 2.79x | n/a | 4–6x | 相對合理 |
| 市值 (B USD) | 25.60 | n/a | n/a | 中型 |
| 52 週股價變化 | -66.1% | n/a | n/a | 嚴重弱勢 |
| 內部人 6 個月淨買賣 (M USD) | -442.9 (淨賣出) | n/a | n/a | 持續賣出, 規模約市值 1.7% |
| 機構持股比例 | 67.6% | n/a | 60–80% | 正常 |
| 分析師評級 | 3 SB / 8 B / 0 H / 0 S | n/a | 約 Buy | 偏多 |
| 分析師目標價均值 | 210.18 | n/a | n/a | 高於現價約 +99.5%, 需保留 |

## Red flags

- 毛利率由 2026 Q1 的 44.6% 驟降至 Q2 的 14.2% 及 Q3 的 20.0%, 獲利結構急劇惡化, 原因 (產能、折舊、一次性成本) 在 yfinance 資料中無法確認。
- TTM FCF 約 -13.9 億 USD, 2026 Q3 單季 FCF -8.4 億 USD; 以目前淨現金 59 億 USD 計算, 現金消耗速度極快, 未來可能需要再融資或增加有息負債。
- 2025 年淨利 +237.8 M 含 363.3 M 投資利得, 並非營運獲利, 需避免誤判為獲利轉正。
- 2024 年正向 OCF 主要來自客戶預付款 (遞延收入) 增加, 收入與現金流品質需以預付款兌現節奏追蹤。
- 2026 Q2 SBC 高達 377.0 M USD, 稀釋與獲利扭曲風險同時存在; 2026 Q3 加權股數由 151.0M 增至 238.9M。
- 內部人 6 個月淨賣出約 442.9 M USD, 且出售價格由 $195–$250 向下延伸至 $89–$117, 內部人在股價大幅下跌後仍持續出售。
- 股價 52 週跌 -66.1%, 單日跌幅 -17.7% (以 cache 快照計), 技術面弱於 50/200 日均線。
- 資料品質問題:
  - info.sharesOutstanding = 160.1M 與資產負債表期末股數 243.3M 及市值推導股數 ~243M 不一致, 本報告採 243M 基礎。
  - info.trailingEps (-5.17) 與季度 EPS 加總不一致。
  - info.ebitda (-661.3 M) 與季度 EBITDA 加總 (~-891 M) 不一致。
  - 2026 Q2 Net Income Common Stockholders (-901.1 M) 與淨利 (-450.5 M) 之差約 450.6 M, 來源不明 (推測為優先股相關調整)。
  - 2026 Q3 quarterly_cf 之 Common Stock Issuance 欄位顯示 -1,000 M, 符號與期間定義疑似異常。
  - earnings_dates 之報告 EPS 為調整後口徑, 與 GAAP EPS 不可直接比較。
- 缺口: 無分部營收、客戶集中度、管理層指引文字、beta、ROE/ROIC 原始值、trailing P/E 與 EV/EBITDA 有效值。Quarterly 2025 Q1–Q2 資料缺失 (None), 無法完整計算 2025 年 TTM 季度趨勢。

FUNDAMENTALS REPORT COMPLETE
