# Fundamentals — MOD as of 2026-12-24

## Executive summary
MOD（資料中公司名稱為 Modexus Solutions, Inc.，前身 Modine Manufacturing，2026-11 更名，來源為 yfinance info.longBusinessSummary）FY26（截至 2026-03-31）營收 31.81 億 USD、年增 23.1%，但淨利率已從 FY25 的 7.1% 降至 3.8%，TTM 自由現金流約為 -9.9M USD，最近一季 (2026-09 季) OCF 為 -98.5M USD，財務體質屬於「成長快、獲利薄、現金流轉負、槓桿上升中」。估值面，TTM GAAP P/E 106.6x、EV/EBITDA 28.8x、P/S 3.7x、P/B 11.0x，全面高於工業同業估計中位數，唯一較可看的 forward P/E 23.9x 因 forwardEps 口徑存疑而無法採信；分析師共識為 hold、目標價均值 264.2 USD 僅較現價高約 4%。本報告為基本面評估，不含交易建議。

**資料完整度警示**: Yahoo Finance 在本次執行中多個端點回傳 403（fc.yahoo.com、query2.finance.yahoo.com、guce.yahoo.com），fast_info 的 market_cap、shares、50/200d MA 等欄位為 null，部分資料來自 cache（source=cache，cached_at 2026-12-24T13:41 UTC）。以下數字以 yfinance 實際回傳為準，無法取得者標示 n/a 或 DATA_UNAVAILABLE。

## Revenue & profitability
**營收趨勢 (FY 結束於 3 月，單位 USD M)**

| 年度 | 營收 | YoY | 毛利 | 毛利率 | 營業利益(reported) | 營益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|---|---|
| FY23 (2023-03) | 2,297.9 | n/a | 389.4 | 16.9% | 150.4 | 6.5% | 153.1 | 6.7% |
| FY24 (2024-03) | 2,407.8 | +4.8% | 525.6 | 21.8% | 240.7 | 10.0% | 161.5 | 6.7% |
| FY25 (2025-03) | 2,583.5 | +7.3% | 643.8 | 24.9% | 283.5 | 11.0% | 184.0 | 7.1% |
| FY26 (2026-03) | 3,181.1 | +23.1% | 731.1 | 23.0% | 342.4 | 10.8% | 121.5 | 3.8% |

- 3 年 CAGR（FY23→FY26）約 11.5%（自行計算）。FY26 的跳升與 FY26 併購支出 182.4M USD（Purchase of Business）及商譽由 165.6M 增至 292.1M 相關，有機與併購成長無法從資料區分（資料缺口）。
- TTM 營收（2025-12 至 2026-09 四季加總）為 3,627.9M USD，與 info.totalRevenue 3,627.9M 一致；2026-09 季營收 994.4M，較 2025-09 季 738.9M 年增 +34.6%，與 info.revenueGrowth 0.346 吻合。
- 季度毛利率轉弱：2026-09 季毛利率 20.7%（205.4 / 994.4），較 2025-09 季 22.3%（164.9 / 738.9）下降約 1.6 個百分點。TTM 毛利率 21.7%。
- 淨利走弱：2026-09 季淨利 30.0M USD，較 2025-09 季 44.4M 下滑 32.4%（info.earningsGrowth -0.325）。2025-12 季淨利為 -47.4M，主要因 Other Non Operating Income Expenses 為 -117.0M（資料未說明項目內容）。
- TTM 淨利 129.8M USD（-47.4 + 73.3 + 73.9 + 30.0），TTM 淨利率 3.6%。
- 營業利益 TTM（reported 口徑，四季加總）365.8M，TTM 營益率 10.1%；info.operatingMargins 為 11.3%，兩者口徑不同，報告以加總為準。
- ROE 11.4%（info.returnOnEquity）；FY26 以平均股東權益計算約 11.5%（121.5 / 1,052.4）。
- ROIC 約 13.9%（FY26 年末）至 15.7%（平均投入資本），由 NOPAT = 342.4 × (1 - 0.339) 推算，屬自行估算。
- 分部營收：yfinance 未提供分部數據。從 officers 職稱與 longBusinessSummary 可見業務包含 Data Centers、Commercial HVAC、Powertrain cooling（汽車熱管理）、battery thermal management 等。**分部營收與占比：DATA_UNAVAILABLE**。

## Cashflow & balance sheet
**現金流 (USD M)**

| 年度 | OCF | 資本支出 | FCF | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| FY23 | 107.5 | 50.7 | 56.8 | 2.5% | 0.37 |
| FY24 | 214.6 | 87.7 | 126.9 | 5.3% | 0.79 |
| FY25 | 213.3 | 84.0 | 129.3 | 5.0% | 0.70 |
| FY26 | 248.7 | 143.3 | 105.4 | 3.3% | 0.87 |

- FY26 FCF/NI 為 0.87，未達 0.9 健康門檻；FY23–FY25 皆低於 0.9，FCF 品質長期偏弱。
- **季度現金流急轉**: 2026-09 季 OCF -98.5M、FCF -140.6M；2026-06 季 OCF 41.4M、FCF -5.0M；2026-03 季 FCF 152.8M。TTM OCF 162.5M、TTM 資本支出 172.4M，TTM FCF 約 -9.9M（由季度加總自行計算）。
- **FCF 口徑衝突**: info.freeCashflow 為 -109.0M，與季度加總的 -9.9M 不符，資料來源可能不同步，本報告以季度加總為主並標示此差異。
- 營運資金吃緊: 存貨由 2026-03 的 506.1M 增至 2026-09 的 697.5M（+37.8%），為 2026-09 季 OCF 轉負主因之一（自行判讀，資料未說明原因）。

**資產負債表 (USD M，最新為 2026-09-30)**
- 現金及約當現金 150.6M（2026-03 為 73.5M）。
- 總債務 724.3M（2026-03 為 436.3M，半年增加約 288M）。
- 淨負債 573.7M（2026-03 為 362.8M，增加 58%）。
- 股東權益 1,230.8M；總資產 3,105.7M。
- 流動比率 2.17（流動資產 1,816.9 / 流動負債 835.6），與 info.currentRatio 2.174 一致；速動比率 info 為 1.21。
- 負債權益比（總債務 / 權益）約 0.59（自行計算），info.debtToEquity 為 70.0（口徑含租賃或其他項目，兩者皆列示）。
- 淨負債 / EBITDA（info.ebitda 493.8M）約 1.16x；TTM EBIT 利息保障倍數約 7.6x（EBIT 246.1 / 利息 32.4）。
- 利息費用 TTM 約 32.4M，有上升趨勢（2025-09 季 8.3M → 2026-09 季 8.5M，但 2026-06 季 6.4M 略低）。

## Capital allocation & insider signal
**資本配置**
- 資本支出：FY23 50.7M → FY24 87.7M → FY25 84.0M → FY26 143.3M，佔營收由 2.2% 升至 4.5%，為明顯的擴產期（與 Data Centers 相關擴產推論，資料未明說）。
- 併購：FY24 支出 198.2M、FY26 支出 182.4M，併購為營收成長主要外部來源之一。
- 庫藏股：FY23 9.0M、FY24 17.7M、FY25 30.9M、FY26 7.0M；TTM 合計 67.0M，其中 2026-06 季單季 64.6M。在 FCF 為負的期間回購，資金來源為舉債或現金，需注意。
- 股利：yfinance dividendYield 0.0、payoutRatio 0.0、無 dividendRate，目前無配息。info.fiveYearAvgDividendYield 3.03% 為歷史數字，exDividendDate 為 2008 年，不代表現行股利，股息覆蓋率 n/a。
- 股本：2025-03 季 52.4M（Ordinary Shares）→ 2026-09 季 53.2M，約增加 1.5%，為輕度稀釋；FY26 股權激勵 SBC 22.1M。

**內部人交易（yfinance insider，近 6 個月 = 2026-06-24 至 2026-12-24）**
- 窗口內公開市場買進：0 筆。
- 窗口內公開市場賣出：1 筆，Brian Jon Agen（VP & Chief HR Officer）2026-09-10 以 180.30 USD 賣出 4,306 股，金額約 0.78M USD。
- 窗口內其他交易為選擇權行使（CEO Neil Brinker 2026-12-18 以 16.73 USD 行使 38,652 股；Agen 2026-09-10 行使 5,269 股）及董事/高管股票獎勵（Stock Award，2026-05 至 2026-12 多筆，價格 0.00）。
- 窗口前大額賣出（2026-06-01 至 06-18）：合計約 27.05M USD，包括 Agen 38,282 股約 11.30M USD、McGinnis 38,082 股約 10.86M USD、Ashleman 15,000 股約 4.33M USD。
- 量級：窗口內賣出 0.78M USD 占市值 13.49B USD 約 0.006%；6 月大額賣出約 27.05M USD 占市值約 0.2%。市值比例小，但 6 月高階主管集中出售為方向性負面訊號。
- 2025 年 2 月至 2026 年 2 月另有 CFO Lucareli、董事 Williams、Garimella 等多筆賣出；唯一大額買進為 2025-03 董事 Wulfsohn 買進 2,530 股約 0.20M USD。

## Valuation
**估值倍數（price 253.65 USD，來源 fast_info / info，為 cache 價格）**
- 市值 13.49B USD（info.marketCap 13,494,722,560；53.2M 股 × 253.65 USD 交叉驗證一致）。
- 企業價值 EV 14.22B USD（info.enterpriseValue）。
- P/E：
  - trailing（GAAP）106.6x，受 2025-12 季淨損影響而失真。
  - 以 TTM adjusted EPS 加總（1.19 + 1.71 + 1.53 + 1.35 = 5.78，來源 earnings_dates 的 Reported EPS）推算約 43.9x（自行計算）。
  - forward 23.9x（forwardEps 10.59）。**注意**：forwardEps 10.59 與已報 FY27 上半年 adjusted EPS 合計 2.88（1.53 + 1.35）差距大，需 H2 單季平均約 3.9 才能達成，口徑需確認（可能為 FY28 或資料錯誤）。在確認前不採信 forward P/E。
- EV/EBITDA 28.8x（info.enterpriseToEbitda，EBITDA 493.8M）。
- P/S 3.7x（TTM）；EV/Revenue 3.9x。
- P/FCF：TTM FCF 為負，n/m；以 FY26 FCF 105.4M 計約 128x。
- P/B 11.0x（每股帳面價值 23.14 USD）。
- 股價位階（ta snapshot，as_of 2026-12-23）：52 週高 323.25、低 87.84；現價較高點 -21.5%、較低點 +188.8%。50 日 MA 160.9、200 日 MA 210.9（現價分別高於 58% 與 20%）。RSI14 為 81.1，屬超買區；1 個月報酬 +84.6%、12 個月 +85.1%（技術面僅作估值背景，非本報告重點）。
- 分析師共識（info）：6 位分析師，recommendationKey = hold，目標價均值 264.2 USD、最高 267.35、最低 250.0；均值較現價僅 +4.2%。
- 同業中位數（估計，非工具資料）：工業/建築產品與 HVAC 同業 forward P/E 約 20–30x、EV/EBITDA 約 15–20x、P/S 約 1.5–3x、P/B 約 2–4x、毛利率約 25–30%、ROE 約 12–18%。以上為估計值，僅供量級比較。

## Key catalysts
- **下次財報**: 2027-02-03（yfinance earnings_dates），該季 EPS 估計 1.28 USD。
- **上一季**: 2026-11-03 報告 2026-09 季，adjusted EPS 1.35 USD，低於估計 1.52（-11.4%），為近 8 季中少見的未達標。前幾季 2026-07 季為 +20.0%、2026-05 季為 +10.0%、2026-02 季為 +19.7%。
- **實際獲利端的警訊**: 2026-09 季 GAAP 淨利 30.0M USD、OCF -98.5M，雖 adjusted EPS 未達標，GAAP 與 adjusted 的落差需於財報中釐清。
- **公司更名**: 2026-11 由 Modine Manufacturing 更名為 Modexus Solutions, Inc.（來源為 yfinance 資料，建議核對 SEC 申報與 ticker 映射）。
- **分部與指引**: 分部營收、管理層未來指引 **DATA_UNAVAILABLE**（yfinance 未提供，且 Yahoo 端點受限）。
- **內部人 / 持股變化**: 機構持股人數 750，前列包括 FMR（3.09%，2026-09 季增持 55.8%）、Capital Research Global Investors（2.89%）、Paradigm（2.73%）。空方部位 shortPercentOfFloat 6.35%，前月 short 股數 2.44M。

## Metrics table
單位：USD（營收、利潤、現金流以 USD M 或 B 標示於數值內）；倍數為 x，比率為 %。「同業中位數（估計）」為估計值，非工具資料。

| Metric | Latest | YoY | 同業中位數（估計） | Verdict |
|---|---|---|---|---|
| 營收 FY26 (USD B) | 3.18 B | +23.1% | 成長約 5–8%（估計） | 高於同業，含併購 |
| 營收 TTM (USD B) | 3.63 B | +34.6%（2026-09 季） | — | 成長快 |
| 毛利率 TTM | 21.7% | 2026-09 季 20.7%，較去年 -1.6pp | 25–30% | 偏低且走弱 |
| 營益率 TTM（加總） | 10.1% | FY26 10.8% vs FY25 11.0% | 12–15% | 中等偏低 |
| 淨利率 TTM | 3.6% | FY26 3.8% vs FY25 7.1% | 8–10% | 偏弱 |
| ROE | 11.4% | FY26 約 11.5% | 12–18% | 略低於同業 |
| ROIC（FY26 自算） | 約 13.9% | — | 約 10–12% | 尚可 |
| FCF 利潤率 FY26 | 3.3% | FY25 5.0% | 約 8% | 偏弱 |
| FCF / NI FY26 | 0.87 | FY25 0.70 | >0.9 健康 | 未達門檻 |
| TTM FCF (USD M) | -9.9（自算）/ info -109.0 | 口徑衝突 | — | 轉負，需追蹤 |
| 流動比率 | 2.17 | — | 約 1.8 | 健康 |
| 負債權益比（總債務/權益） | 0.59 | 2025-03 約 0.39 | 約 0.6 | 中性，上升中 |
| 淨負債 (USD M) | 573.7 | 2026-03 為 362.8（半年 +58%） | — | 快速增加 |
| 淨負債 / EBITDA | 1.16x | — | 約 2.0x | 仍可控 |
| 利息保障倍數 (TTM EBIT/利息) | 7.6x | — | 約 6x | 健康 |
| 資本支出 / 營收 FY26 | 4.5% | FY25 3.3% | 約 3% | 擴產期偏高 |
| 庫藏股 TTM (USD M) | 67.0 | FY26 僅 7.0 | — | 在 FCF 為負時回購，需留意 |
| 股利 | 無（yfinance 0.0） | — | 約 1–2% | n/a 覆蓋率 |
| 內部人 6 個月淨交易 | 淨賣 0.78M USD（1 筆），買進 0 | 6 月前另有約 27M USD 賣出 | — | 偏負面（量級小） |
| P/E trailing GAAP | 106.6x | — | 約 25–30x | 失真，不採信 |
| P/E TTM adjusted（自算） | 約 43.9x | — | 約 25–30x | 偏貴 |
| P/E forward | 23.9x（口徑存疑） | — | 約 20–30x | 無法確認 |
| EV/EBITDA | 28.8x | — | 約 15–20x | 明顯偏貴 |
| P/S (TTM) | 3.7x | — | 約 1.5–3x | 偏貴 |
| P/FCF | n/m（TTM 為負）/ 約 128x（FY26） | — | 約 25–35x | 偏貴 |
| P/B | 11.0x | — | 約 2–4x | 極高 |
| 分析師目標價均值 | 264.2 USD（+4.2%） | — | — | 共識 hold，上行空間有限 |
| Beta | 1.81 | — | 約 1.0–1.2 | 波動大於大盤 |
| 分部營收 | DATA_UNAVAILABLE | — | — | — |

## Red flags
- **現金流轉負**: 2026-09 季 OCF -98.5M、FCF -140.6M，TTM FCF 約 -9.9M；FY26 FCF/NI 0.87 未達 0.9。
- **淨負債快速上升**: 2026-03 至 2026-09 淨負債由 362.8M 增至 573.7M（+58%），總債務由 436.3M 增至 724.3M；同期仍執行 64.6M 庫藏股（2026-06 季）。
- **存貨與營運資金**: 存貨半年增加 37.8%（506.1M → 697.5M），需確認是否為需求前置或存貨積壓。
- **毛利與淨利同步承壓**: 2026-09 季毛利率較去年 -1.6pp、淨利 -32.4%，並出現 adjusted EPS 未達標（-11.4%）。
- **GAAP 與 adjusted 落差大**: TTM GAAP EPS 約 2.4 vs adjusted 加總 5.78；2025-12 季 Other Non Operating -117.0M 未說明，需追溯 10-Q/10-K 項目。
- **估值極度拉伸**: 現價較 50 日 MA 高 58%、RSI 81、1 個月 +85%；EV/EBITDA 28.8x、P/B 11.0x；分析師目標價均值僅高現價 4%，共識為 hold。
- **forwardEps 口徑存疑**: forwardEps 10.59 與 FY27 上半年實績 2.88 差距大，forward P/E 不可直接引用。
- **併購依賴**: FY26 併購支出 182.4M，商譽由 165.6M 增至 292.1M（FY23→FY26），有機成長無法從資料確認。
- **內部人**: 2026-06 月約 27M USD 的高階主管與董事賣出；窗口內無公開市場買進。
- **資料品質**: Yahoo 端點大量 403，fast_info 之 market_cap、shares、50/200d MA 為 null；info.heldPercentInstitutions 為 100.7%（超過 100%，資料異常）；公司名稱與 ticker 在 2026-11 更名，需核對 ticker 映射與 SEC 申報一致性。
- **資料缺口**: 分部營收、管理層指引、現行股利政策、完整資產負債表細項（應收、應付）無法取得，相關判讀僅依可取得數字。

FUNDAMENTALS REPORT COMPLETE
