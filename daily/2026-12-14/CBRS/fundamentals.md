# Fundamentals — CBRS as of 2026-12-14

資料說明: 工具快取時間 2026-12-13。最新財報為 2026-09-30 季 (Q3 FY26, 2026-11-12 公布)。最新市價 105.31 USD 為 2026-12-11 (週五) 美股正規盤收盤附近 (依 regularMarketTime 推算)。2026-12-14 之後的資料一律視為未知, 未使用。金額單位: USD, 以 B / M 標示, 未使用億。部分 Yahoo 端點回傳 403 (fast_info 的 50/200 日均線為 null), 改以 info 欄位之 50 日 115.08 / 200 日 179.07 替代。

## Executive summary
CBRS (Cerebras Systems) 營收高速成長, TTM 營收 USD 755.8M, Q3 FY26 季 YoY +55.3%, 且持有淨現金 USD 5.91B, 短期流動性極佳。然而獲利與現金流明顯惡化: Q2 毛利率僅 14.2%、Q3 回升至 20.0% (Q4'25 為 41.0%), TTM 營業利益率 -99.3%, TTM FCF 約 USD -1.39B (資本支出 TTM USD 1.13B), 財務健康度屬於「流動性強、獲利與現金流弱」。估值 P/S 33.9x、forward P/E 56.4x 明顯偏高, 股價較 52 週高點 386.34 下跌 72.7%, 且 2026-06 至 2026-12 內部人合計出售約 USD 442.9M、無公開市場買進。

## Revenue & profitability
**營收趨勢 (USD M, 來源 financials 年度 / quarterly_fin 季度)**
- FY22 24.6 → FY23 78.7 → FY24 290.3 → FY25 510.0
- FY25 YoY +75.7%; FY24 YoY +268.6%; FY22–FY25 3 年 CAGR 約 175%
- 季度: Q4'25 171.4、Q1'26 193.4 (QoQ +12.8%)、Q2'26 180.1 (QoQ -6.9%)、Q3'26 210.8 (QoQ +17.1%, YoY +55.3%)
- TTM 營收 755.8 (與 info totalRevenue 755.77 吻合)
- 分部 (segment) 資料: info 摘要未揭露分部拆分, 產品線以 wafer-scale engine 系統 (rack 形式) 為主, 客戶涵蓋 hyperscaler、foundation model lab、主權 AI 專案; 客戶集中度 n/a。

**毛利率 (gross margin)**
- FY22 11.7% → FY23 33.5% → FY24 42.3% → FY25 39.0%
- 季度: Q4'25 41.0%、Q1'26 44.6%、Q2'26 14.2%、Q3'26 20.0%。近兩季明顯下滑, 原因在 quarterly 資料中未揭露 (Cost of Revenue Q2 154.6M、Q3 168.7M 皆大幅高於營收成長速度), 需追蹤。
- TTM 毛利率 29.6% (info grossMargins 0.297)

**營業利益與淨利**
- 營業利益率: FY23 -170.1%、FY24 -34.9%、FY25 -28.6%; TTM -99.3% (TTM 營業利益 USD -750M)
- Q2'26 營業虧損 USD -477.2M (營業費用 502.8M, 其中 R&D 320.2M、SG&A 182.6M), Q3'26 營業虧損 USD -224.1M
- Q2 營運費用急增, 與同季 Stock-Based Compensation USD 377.0M 高度相關 (CF 表), 推測為 IPO 後 RSU / 股權獎勵認列, 屬估計, 未經公司揭露確認
- TTM SBC 約 USD 558M, 相當於 TTM 營收的 74%
- FY25 持續營運淨利 USD +237.8M (淨利率 +46.6%) 但主要來自 USD 363.3M 證券處分利得 (非營業項目), 營業面仍虧損。
- TTM 淨利 (持續營運) USD -651.4M, 淨利率 -86.2% (info profitMargins -0.862); TTM 普通股東淨利 info 值 USD -639.6M
- FY25 普通股東淨利 USD +87.9M, 但扣除 USD 150.0M 特別股股利 (deemed dividend 性質) 後才得出, 不宜解讀為持續獲利

**ROE / ROIC**
- ROE (TTM 淨利 / 期末權益): 約 -7.0% (-639.6 / 9,158.9)。FY25 期末權益為負 (-578.7M), FY25 ROE n/m
- ROIC: 營業利益為負, ROIC n/m

**EPS 資料一致性註記**
- info trailingEps -5.17; forward EPS 1.87 (consensus); epsCurrentYear 0.277
- Q3 FY26 財報 reported EPS +0.12 (預估 -0.14), 但同季 GAAP 淨損 USD -161.2M。兩者方向相反, 推測 reported EPS 為非 GAAP 口徑, 未經 yfinance 證實, 需以公司 release 核對。

## Cashflow & balance sheet
**現金流 (USD M)**

| 期間 | OCF | Capex | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY22 | -164.4 | -10.5 | -174.9 | n/m | n/m |
| FY23 | -79.0 | -6.6 | -85.6 | n/m | n/m |
| FY24 | +452.0 | -23.4 | +428.5 | +147.6% | n/m (NI 為負) |
| FY25 | -10.1 | -382.7 | -392.8 | -77.0% | -1.65 (NI 含非營業利得) |
| Q3 FY26 | -341.4 | -497.2 | -838.6 | n/m | n/m |
| TTM | -264.7 | -1,127.7 | -1,392.4 | -184.2% | n/m |

- FY24 的正 FCF 主要來自營運資金變動 (+USD 443M, 其中其他營運資金 +678.5M, 推測為客戶預付款), FY24 之後已逆轉。
- FCF / 淨利比率為負值, 依健康度標準 (>0.9) 屬於不合格; 獲利與現金流品質低。
- 現金消耗速度: 以 TTM FCF 計算, 現有 cash & ST investments USD 7.36B 約可支撐 5 年; 以 Q3 單季 FCF 計算約 8.8 季。僅計 cash & equivalents (USD 3.07B) 則約 3.7 季。此為粗估, 未計入後續融資或資本支出承諾。

**資產負債表 (USD M)**

| 項目 | FY25 (12-31) | Q2 FY26 (06-30) | Q3 FY26 (09-30) |
|---|---|---|---|
| Cash & ST investments | 1,108.2 | 7,921.5 | 7,360.8 |
| 其中 cash & equivalents | 701.7 | 6,742.2 | 3,074.8 |
| Total debt (含租賃) | 261.8 | 1,487.1 | 1,450.2 |
| 淨負債 (net debt) | -846.4 (淨現金) | -6,434.4 (淨現金) | -5,910.6 (淨現金) |
| Total assets | 2,326.0 | 11,627.9 | 11,938.4 |
| Total equity | -578.7 | 9,154.6 | 9,158.9 |
| Current ratio | 2.15 | 5.82 (計算) | 5.27 |
| Debt / Equity | n/m (權益為負) | 16.2% (計算) | 15.8% |

- 2026 年 Q1 優先股餘額 USD 2,947M 於 Q2 歸零 (推測為 IPO 後轉換為普通股), 權益由負轉正; Q2 普通股發行 USD 6,232.5M。
- 負債增加: FY25 total debt 261.8M → Q1'26 新增借款 USD 1,004.6M → Q3'26 1,450.2M (含 capital leases USD 621.1M、current debt 706.5M、LT debt 122.6M)。借款用途與到期結構 n/a, 需看財報附註。
- 營運資產異動 (Q3 vs FY25): 應收帳款 231.8M (FY25 50.4M)、預付款項 453.1M (FY25 8.2M)、存貨 146.1M (FY25 63.6M)。Current deferred revenue 由 485.5M 降至 343.0M, Non-current deferred revenue 由 35.8M 增至 453.3M。合約負債結構轉變, 需確認是否與長期合約相關。
- Restricted cash Q3 USD 444.0M (Q2 684.7M), 不計入現金。

## Capital allocation & insider signal
**資本支出**
- Capex: FY24 USD 23.4M → FY25 USD 382.7M (16.3 倍) → TTM USD 1,127.7M (佔 TTM 營收 149%)。Q3 單季 USD 497.2M。
- Construction in progress: FY25 163.5M → Q3 FY26 1,098.7M, 顯示大規模產能建置中。
- 投資現金流 TTM 亦顯著為負 (Q3 單季 -3,582.3M, 其中 purchase of investment USD -3,844.7M)。

**股東回報與稀釋**
- 股利: 無 (dividendYield 0)。
- 回購: FY25 USD -38.1M (repurchase), 規模極小; 實際淨股本變動以發行為主。
- 股數: Q1'26 215.1M → Q2'26 228.2M → Q3'26 243.3M (兩季增加約 13%, 主因 IPO 與優先股轉換)。info sharesOutstanding 160.1M 為舊值, 估值採用 implied 243.0M。

**內部人交易 (2026-06-13 至 2026-12-13, insider 表格)**
- 買進: 0 筆公開市場買進。
- 賣出: 29 筆 (USD 442.9M 總額, 約佔目前市值 USD 25.59B 的 1.7%)。
- 依人別 (USD M): Sean Lie (CTO) 210.6、Dhiraj Mallick (COO) 105.3、Andrew Feldman (CEO) 67.9、Steven Vassallo (Director, 間接) 21.4、Eric Vishria (Director, 間接) 15.7、Susan Lior (Director) 11.6、Robert Komin (CFO) 6.6、Yagnesh Patel (CAO) 3.6。
- 賣出價格區間: 2026-06 約 USD 161–189; 2026-08/09 約 USD 194–240; 2026-11/12 約 USD 89–117。最大一筆為 2026-08-21 Lie 726,540 股 (USD 151.1M)、2026-09-29 Mallick 396,000 股 (USD 80.8M)。
- 贈與 (gift) 合計數筆, 計 Lie 約 0.3M 股以上、Feldman 50,000 股。
- 10% 以上股東 (Benchmark、Foundation Capital 相關實體) 於 2026-05-15 發生 derivative 證券轉換 (參考價 USD 279.72), 之後 insider 表未見其公開市場賣出紀錄。
- 解讀: 訊號明確偏向賣出, 且多在股價較高區間執行; 規模占市值比例不大, 但賣出集中於核心管理層。

**股權結構**
- 內部人持股 6.94%, 機構持股 67.66% (676 家), 前十大機構包括 FMR (6.79%, Q3 季增 +28.8%)、T. Rowe (5.69%, 季增 +345.6%)、Altimeter (3.72%)、Alpha Wave (3.29%, 季增 +931.9%)。機構於 2026-09-30 季為淨加碼, 最新動向需看 2026-12 之後 13F, 本報告未包含。
- 空單: 25.8M 股, 佔流通股 16.1%, 較前月 22.2M 增加約 16%; days to cover 1.98。

## Valuation
**估值倍數 (依 info, 價格 105.31, 市值 USD 25.59B, EV USD 19.68B)**
- P/E trailing: n/m (EPS -5.17)
- P/E forward: 56.4x (forward EPS 1.87); 以 epsCurrentYear 0.277 計算則為 379.6x, 兩者差距大, 需以 consensus 口徑再核對
- EV/EBITDA TTM: n/m (EBITDA USD -661.3M)
- P/FCF TTM: n/m (FCF 為負)
- P/S TTM: 33.9x; EV/Revenue TTM: 26.0x
- P/B: 2.79x (book value per share 37.78)
- 現金/股: 30.29 USD, 股價約 3.5 倍現金

**市場與分析師**
- 股價 105.31, 日內 +4.6%。低於 50 日均線 115.08 (-8.5%) 與 200 日均線 179.07 (-41.2%)。
- 52 週區間 77.84–386.34, 52 週報酬 -66.1%; 同期 S&P 500 +3.7%。
- 分析師 13 家, 平均推薦 1.38 (strong buy)。目標價 平均 200.92 / 中位 200 / 最高 280 / 最低 105。目標價平均相對現價 +90.8%, 但最低目標價與現價相同, 多數目標價是否已反映近期下跌存疑。

**相對同業 (sector median 為估計值, 非工具數據)**
- 美國半導體 (大中型) forward P/E 中位數估計約 30x; P/S 約 8–10x; 毛利率約 55%; 營業利益率約 25%。CBRS 估值倍數顯著高於此估計值, 獲利指標則顯著低於此估計值。

## Key catalysts
- **下次財報**: yfinance 估計 2027-03-18 (isEarningsDateEstimate = true), 該季 EPS 一致預估 0.07。
- **最近三季 EPS 皆高於預估**: 2026-06-23 -0.04 vs -0.15; 2026-08-12 -0.05 vs -0.18; 2026-11-12 +0.12 vs -0.14。但 reported EPS 與 GAAP 淨利口徑不一致 (見前文), 「beat」不代表 GAAP 獲利改善。
- **FY26 年底**: 2026-12-31, 屆時會有年度財報 (未來事件)。
- **Guidance**: 工具未提供公司指引, n/a。
- **產能與資本支出**: CIP 與 capex 快速擴張, 後續收入轉換速度與毛利率恢復為關鍵觀察點。
- **營運資金**: 預付款項、應收與 deferred revenue 結構變化需要在下季財報中確認。
- **股權與借款**: 2026-05 IPO 與轉換後的股數稀釋、Q1 新增借款的到期與利率, 以及 insider 持續賣出 (CTO/COO/CEO) 為事件風險。
- **空單**: 空單佔流通股 16.1% 且近月增加, 價格波動風險較高。

## Metrics table
單位: 金額 USD M 或 USD B (市值/EV); 倍數與比率為 x 或 %。

| Metric | Latest | YoY | Sector median (估計) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD M) | 755.8 | Q3 +55.3% | 約 +10–15% | 高成長 |
| 營收 FY25 (USD M) | 510.0 | +75.7% | — | 高成長 |
| 毛利率 TTM | 29.6% | FY25 39.0% (FY24 42.3%) | 約 55% | 偏低, 近季惡化 |
| 營業利益率 TTM | -99.3% | FY25 -28.6% (FY24 -34.9%) | 約 25% | 虧損 |
| 淨利率 TTM (持續營運) | -86.2% | — | 約 20% | 虧損 |
| ROE (TTM) | -7.0% | FY25 n/m | 約 15% | 負值 |
| ROIC | n/m | — | 約 15% | 負值 |
| OCF TTM (USD M) | -264.7 | FY25 -10.1 | — | 惡化 |
| Capex TTM (USD M) | 1,127.7 | FY25 382.7 (16.3x) | — | 大規模擴張 |
| FCF TTM (USD M) | -1,392.4 | FY25 -392.8 | 正值 | 惡化 |
| FCF margin TTM | -184.2% | FY25 -77.0% | 約 15–20% | 負 |
| FCF / NI | 負 (n/m) | FY25 -1.65 | >0.9 為健康 | 不合格 |
| 淨現金 (USD B) | 5.91 | FY25 0.85 | — | 佳 |
| Current ratio | 5.27 | FY25 2.15 | 約 2.0 | 佳 |
| Debt / Equity | 15.8% | FY25 n/m | 約 20–30% | 尚可 |
| 總負債 (含租賃, USD M) | 1,450.2 | FY25 261.8 | — | 增加快 |
| 股數 (implied, M) | 243.3 | Q1 215.1 (+13%) | — | 稀釋 |
| 內部人淨買賣 (6 個月) | 淨賣 USD 442.9M | 無買進 | — | 負向 |
| P/E trailing | n/m (EPS -5.17) | — | 約 30x | 不適用 |
| P/E forward | 56.4x | — | 約 30x | 偏貴 |
| EV/EBITDA TTM | n/m (EBITDA USD -661.3M) | — | 約 20x | 不適用 |
| P/FCF TTM | n/m | — | 約 30x | 不適用 |
| P/S TTM | 33.9x | — | 約 8–10x | 極貴 |
| EV/Revenue TTM | 26.0x | — | 約 8–10x | 極貴 |
| P/B | 2.79x | — | 約 4x | 略低於同業 |
| 52 週報酬 | -66.1% | S&P +3.7% | — | 大幅落後 |
| 分析師平均目標價 (USD) | 200.92 (現價 +90.8%) | — | — | 目標價可能落後 |

## Red flags
- 現金流惡化: TTM FCF USD -1.39B, Q3 單季 FCF USD -838.6M, capex 佔營收 149%。
- 毛利率崩落: Q2 14.2%、Q3 20.0%, 相較 Q4'25 41.0%、Q1'26 44.6% 下跌約 21–31 個百分點。
- SBC 規模: TTM SBC 約 USD 558M, 佔營收 74%, GAAP 獲利難以改善。
- FY25 淨利為正是非營業利得 (USD 363.3M) 所致, 營業面仍虧損, 不應作為獲利改善證據。
- 負債快速增加: total debt 由 261.8M 升至 1,450.2M (Q1 新增 1,004.6M), 其中 current debt 706.5M 需檢視到期與利率。
- EPS 口徑不一致: reported EPS 與 GAAP 淨利方向相反, 無法直接用於估值比較。
- 營運資金: 預付款項由 8.2M 升至 453.1M, 應收由 50.4M 升至 231.8M, 結構變化需追蹤。
- 內部人淨賣 USD 442.9M, 無公開市場買進, 賣出時點多在 IPO 後高價區。
- 股價下跌 72.7% 自 52 週高點, 低於 50/200 日均線; 空單佔流通股 16.1% 且增加。
- 稀釋: 兩季股數增加約 13%, 且 SBC 高。
- 估值: P/S 33.9x、forward P/E 56.4x, 與同業估計值相比顯著偏高。
- 資料缺口: 分部營收、客戶集中度、公司指引、beta、ROE/ROIC 原始值、同業實際倍數均 n/a 或為估計值。

FUNDAMENTALS REPORT COMPLETE
