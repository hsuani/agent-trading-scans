# News — ASML as of 2026-12-14

> 資料來源限制說明: `pipeline/tools/yf ASML news` 因 Yahoo 端點被 agent proxy 回 403 失敗，無法取得 yfinance 新聞流。本報告的公司新聞改以 WebSearch 補足，部分條目**日期未能確認**，已於表格中標示。`yf ASML info` 可用（cache 時間 2026-12-13），價格與估值數字取自該 cache。未找到 2026-12-14 之後的資料，依規定視為未知。

## 價格與估值快照 (yf info cache)

| 項目 | 數值 | 單位 / 備註 |
|---|---|---|
| 最近收盤 (2026-12-12 regular session) | 1,313.11 | USD |
| 單日漲跌 | +66.10 / +5.30% | USD |
| 市值 | 506.1 | USD B（1,313.11 × 385.4M 股 ≈ 506B，已手算核對） |
| 52 週區間 | 1,010.01 – 1,999.96 | USD |
| 50 日 / 200 日均線 | 1,515.9 / 1,592.7 | USD，現價仍低於兩條均線 |
| Trailing P/E / Forward P/E | 32.4 / 20.5 | 倍 |
| Analyst 平均目標價 | 2,066.9 | USD（16 家，recommendationKey: strong_buy） |
| Beta | 1.37 | — |

注意: yfinance 的 `totalRevenue` (39.47) 與 `netIncomeToCommon` (13.47) 標示 financialCurrency 為 EUR，但 `currency` 為 USD，單位混合，本報告不直接引用這兩個絕對值，只引用公司自身公告的 EUR 數字。

## Top company-specific headlines (last 14d)

- 2026-12 上旬（確切日期未確認，約 12-10 前後） — ASML 公布 / 上修 2026 Q4 指引: 第四季淨銷售額指引 €14.2–15.2B（約 USD 15.9–17B，AK&M 12-10 報導），毛利率約 57%。Impact: **bullish**。這是本段最重要的訊號，指引高於 Q3 實際的 €11.7B，且超出市場原先預期。來源: WebSearch 彙整 (AK&M, Seeking Alpha / Taiwan News 對 Q3 結果之轉述)。
- 2026-12-07 — ASML 買回股份申報: 11/30–12/4 每日買回，價格約 €1,206–1,247。Impact: **neutral 偏多**。公司持續回購顯示管理層對估值有信心，但規模不大（yf 顯示 short ratio 約 1.1，short % of float 0.55%）。來源: WebSearch（finviz 轉述 ASML 申報）。
- 2026-12 (日期未確認) — CFO 表示更新後指引已納入 Musk Terafab 相關需求（Newsquawk 轉述 earnings call）。Impact: **bullish**。需求來源集中度上升，也是風險點（單一客戶/題材依賴）。來源: Newsquawk。
- 2026-12 (日期未確認) — CEO 表示 2027 年預計出貨約 65 台 Low-NA EUV（原預期 67 台），目標 2027 再增加約 30%。Impact: **bullish**。EUV 出貨量指引小幅低於先前預期，但增長軌跡仍向上。來源: Newsquawk 摘要 earnings call。
- 2026-12 (日期未確認) — 彭博報導 ASML 計畫對員工發放一次性 €20,000 獎金，於 2030 年初歸屬。Impact: **neutral**。屬人才留任訊號，財務影響有限。來源: Bloomberg 經 Newsquawk。
- 2026-12 (日期未確認) — The Information 報導 ASML 計畫提高半導體設備價格，TSMC 表示抗拒。Impact: **mixed**。提價若成立有利毛利率，但客戶端反彈是風險。來源: The Information 經 Newsquawk（未能直接開啟原文）。
- 2026-12 (日期未確認) — Intel 決定將 ASML 設備用於 Panther Lake 筆電晶片製程。Impact: **bullish**。non-TSMC 客戶的 EUV / DUV 採用，有助分散客戶集中度。來源: WebSearch 彙整。
- 2026 年中 / 下旬（見 Sector macro 之 MATCH Act 段） — ASML 在 CEO / CFO 公開表態中指出中國限制若擴大，中國會加速自研設備，但不會完全阻止其發展。Impact: **neutral**。來源: Bloomberg (2026-10) 經 WebSearch。
- 2026-12-12 — 股價單日 +5.3%（yf regular session close 1,313.11）。**因果未能確認**：WebSearch 無法找到 12-12 當日的具體新聞，不宜將其歸因於上列任何一則。Impact: 待確認。

**濾除的雜訊**: 盤中價格波動敘述、分析師評級微調、LinkedIn 重複轉發的指引內容（與 Newsquawk 重複）。

## Sector macro

- 2026-10 (Q3 earnings 前後) 至今 — **MATCH Act (HR 8170)** 眾議院版本仍在 House Foreign Affairs 委員會；參議院版在 Banking 與 Foreign Relations 委員會。草案內容: 禁止對 SMIC、Huawei、Hua Hong、CXMT、YMTC 等 "covered facilities" 出口 DUV immersion，並禁止既有機台的維修、軟體更新與備品；要求荷蘭與日本在 150 天內同步或面臨單邊執法。Impact on 半導體設備 / ASML: **bearish（若通過）**。中國於 ASML 2025 Q4 系統銷售占比 36%，若服務條款被切斷，影響最大的是 installed base 服務收入而非新機出貨。**目前僅為法案，非法律**；修正案內容有矛盾報導（是否刪除 cryogenic etch 條款不確定），需以 congress.gov 為準。來源: WebSearch 彙整 (Tom's Hardware, Yahoo Finance, TrendForce 2026-04)，部分日期與現況不符。
- 2026-12 (日期未確認) — 中國商務部持續反對美國擴大晶片設備限制；荷蘭政府據報希望將 MATCH Act 移出議程。Impact on ASML: **mixed**。政治層面的荷蘭與中國反對，降低法案快速通過的機率，但不排除以行政命令方式推進。來源: WebSearch 彙整（未找到 12 月當月的官方聲明原文）。
- 2026 年中 — AEI 研究指出，中國廠商正以較舊世代 DUV 設備製造接近前沿的晶片。Impact on ASML: **mixed**。短期可能使中國對 DUV 的需求更持久（對 ASML 有利），但長期會推動中國自研設備替代。來源: AEI paper (日期標示有矛盾，謹慎看待)。
- 2026 全年 — 先進製程 EUV 供給受限，TSMC 表示 "tool inflation is real"。Impact on ASML: **bullish**。設備價格與需求同步上升，支撐 ASML 定價權。來源: WebSearch 彙整 (TrendForce 2026-07/10 報導)。
- 2026 — TSMC 2026 capex 指引維持 US$60–64B；券商對 2027 capex 估計 US$77–90B 區間（2026-10 後之估計，未有 TSMC 正式 2027 指引）。Impact on ASML: **bullish**。上游資本支出是 ASML 訂單的直接來源；TSMC 的 2027 指引要到 2027-01 財報才會出現。來源: WebSearch 彙整 (TrendForce, Motley Fool, Digg 聚合)。

## Peer signals

- TSMC (TSM) — 2026 capex 指引維持 US$60–64B；2027 capex 市場估計約 US$77–90B，2nm 與 CoWoS 產能擴充。訊號偏多，為 ASML EUV 需求的主要驗證。
- Lam Research / Applied Materials / KLA — 本輪未能取得 2026-12 的具體價格或指引新聞（WebSearch 結果多為 2025 年舊聞），**資料缺口**。不宜依此推論同業同向走勢。
- Intel — 採用 ASML 設備於 Panther Lake 製程（日期未確認），對 ASML 為 bullish 的客戶多元化訊號。
- 中國本土設備商 (Naura、AMEC 等) — 無本輪直接資料，屬 MATCH Act 與自研替代路線的間接風險。

## Forward calendar (next 14d, 2026-12-14 至 2026-12-28)

- 2026-12 中下旬 — 美國期權 3 月 / 季度到期日前後（12-18 為第三個週五，依日曆推估），可能影響高 beta 半導體股波動。預期影響: 中性，短期波動放大。
- 2026-12 下旬 — 年底假期流動性偏低，Euronext Amsterdam 與 NASDAQ 量能可能縮減。預期影響: 中性，放大單日價格跳動。
- 2026-12 — 美國國會通常進入年底休會，MATCH Act (HR 8170) 在 14 日內通過兩院的機率低。預期影響: 中性偏多（法案風險暫時降溫），仍需以 congress.gov 確認。
- 2026-12 — ASML 本季無已知財報日（yfinance 估計下一次 earnings 約 2027-01-28，不在 14 日視窗內）。ASML 官方 Q4 2026 財報日期未能於本輪查證。

## Net read

新聞面整體偏多，且以基本面為主。ASML 於 Q3 2026 出現超預期的營收與毛利率，Q4 指引進一步上修至 €14.2–15.2B 並給出約 57% 毛利率，全年 2026 指引也上調至 €44–45B；管理層同時表示 2027 年供給將跟不上 2028 年客戶需求，並正在評估擴大 2028 產能（超過先前 30% 的擴充幅度），這些都是支持估值中長期成長的訊號。公司也出現多個客戶與價格端的正面訊號（Intel Panther Lake、Musk Terafab、提價計畫）。主要負面風險為 MATCH Act 若最終通過，將切斷中國既有 installed base 的服務與備品，並可能讓中國自研替代加速；此風險目前屬立法草案，時間點與範圍仍有矛盾報導。另外，Musk Terafab 等單一客戶需求的集中度上升，也是需要留意的結構性變數。股價 2026-12-12 單日 +5.3%，但仍低於 50 日與 200 日均線，距 52 週高點 1,999.96 約 34%，Forward P/E 約 20.5，分析師平均目標價 2,066.9 USD。整體 headline 傾向: **bullish，幅度中等偏強**（基本面驅動），但 MATCH Act 與單一客戶集中風險使尾部風險不可忽略。注意: 本報告有數個關鍵條目日期未能確認（yf 新聞流被 403 阻擋），若後續能取得 yf news 或可開啟的新聞來源，應補正日期並重新檢核 12-12 的單日漲幅原因。

NEWS REPORT COMPLETE
