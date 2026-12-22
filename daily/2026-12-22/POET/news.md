# News — POET as of 2026-12-22

資料限制說明:
- `pipeline/tools/yf POET news` 回傳 ConnectionError (proxy 403),無法取得 yfinance 新聞清單。本報告以 WebSearch 為主要來源。
- `pipeline/tools/yf POET info` 可用,但為快取資料 (cached_at 2026-12-22 13:55 UTC),價格為前一交易日收盤與盤前數字。
- WebSearch 結果中,2026-12 月內的 POET 公司公告未找到 (DATA_UNAVAILABLE)。最新的公司公告為 2026-11-16 Q3 財報。
- 股數與市值來源互相矛盾: yfinance 約 174.2M 股 / 市值約 710.8M USD;WebSearch 來源稱 132.29M 股 / 約 567.5M USD。本報告以 yfinance 為主,未能確認。
- 無法存取 federalreserve.gov (DNS/網路封鎖),聯準會 12/9 決議無法直接核實。

## Top company-specific headlines (last 14d)

| 日期 | 事件 | 來源 | 影響 | 理由 |
|---|---|---|---|---|
| 2026-12-04 | 社群 FOMO 報導,股價一週內上漲約 36%,當時價格約 4.88 USD | 24/7 Wall St. (247wallst.com, 2026-12-04) | 中性 | 屬短期情緒與動能報導,未有基本面新資訊 |
| 2026-12-10 | 股價回落至約 3.91 USD | WebSearch 彙整 (價格引用) | 偏空 | 由 4.88 附近回落,短線動能轉弱 |
| 2026-12-16 | 股價約 3.74 USD,報導稱股價低於帳上現金;現金與短期投資約 774.37M USD,市值約 651.6M USD (依該來源股數) | 24/7 Wall St. (2026-12-16) | 中性偏多 | 市值低於現金是估值支撐,但營收極小、虧損大 |
| 2026-12-18 | 收盤 4.29 USD,單日 +1.7%;一週 +10.0%,年初至今 -32.2% | WebSearch 彙整 | 中性 | 反彈但仍處長期下跌趨勢 |
| 2026-12-21 (快取) | 正常盤收盤 4.08 USD,-4.9%;盤前 3.83 USD,-6.1% | yfinance info (快取) | 偏空 | 短線賣壓,盤前延續下跌,原因未確認 |
| 2026-11-16 | Q3 2026 財報: 營收 1.03M USD (+244% YoY、+80% QoQ),淨損 7.6M USD (EPS -0.04),現金 774.3M USD | Morningstar/GlobeNewswire (WebSearch) | 偏多 (營收) / 偏空 (虧損) | 營收基數極小,但成長率高;現金充裕降低融資壓力 |
| 2026-11-16 | 管理層表示: 產能約擴 10 倍 (晶圓與引擎組裝);9 家活躍客戶中 7 家預計 2027 年量產;積壓訂單 (含 2026 年目標 30,000 顆引擎) 預計 2027 Q2 前出貨 | WebSearch 彙整 (Q3 財報) | 偏空 | 出貨時程由 2026 延至 2027 Q2,2026 營收預期下修風險 |
| 2026-11-16 | 與一家 Tier 1 雷射公司簽署外部光源引擎開發協議;收到既有客戶 2.4M USD 採購訂單 | WebSearch 彙整 (Q3 財報) | 偏多 | 客戶與訂單擴張,但金額小 |
| 2026-11-02 | CFO 更迭: Giovanni Pacelli 接任 CFO,Thomas Mika 任期至 2026-12-02 | BNN Bloomberg / StockAnalysis 新聞稿 | 中性 | 例行交接,無實質營運訊號 |
| 2026 (早期) | Lumilens 供應與共同開發協議、LITEON 光學模組合作 (2026-03-16)、Lessengers 1.6T 2xDR4 合作、POET Infinity 超過 5M USD 生產訂單 (2H26 出貨) | WebSearch 彙整 (barchart、nasdaq 新聞稿) | 偏多 | 生態系與客戶擴張,但多為 14 天窗口之外 |

DATA_UNAVAILABLE: 2026-12 月內無公司正式公告 (如 8-K、SEDAR+ 或 GlobeNewswire 新聞稿) 可確認。無法確認 12/21 股價下跌的具體原因。

## Sector macro

- 2026-12-09 — FOMC 會議。WebSearch 結果指 Fed 官方聲明為升息 25 bp 至 4.00%–4.25% (12-0 投票),Advisor Perspectives 亦報導升息,並稱市場定價 2027 年再升息兩次。但另一來源 (Schwab) 描述 10 月為維持利率,且 2026 年的升息順序無法完全對齊。**衝突,未能直接核實 Fed 原文** (federalreserve.gov 無法存取)。對 POET 影響: 利率上行壓抑高 beta 成長股與小型股估值;POET 市值低於現金、無實質獲利,對折現率敏感。
- 2026-12 (近期) — AI 光互連 / CPO 供需敘事持續。Goldman Sachs 估計 AI 光網路 TAM 由 2026 約 15B USD 增至 2028 約 154B USD (CPO 約 59%);Morgan Stanley 認同長期邏輯但預期近期 CPO 放量較慢。對 POET 影響: 偏多 (長期題材),但 CPO 近期放量慢於預期則為風險。來源日期不明確,為 WebSearch 彙整,需以原文日期為準。
- 2026-06 至 2026-07 — 光學股高波動。Applied Optoelectronics、Lumentum、Coherent 在 2026 年中大幅上漲後,2026-07-02 無個股催化劑下共同重挫 (AAOI -17%、LITE 與 COHR 各約 -10%)。對 POET 影響: 同類題材股的系統性拋售風險,POET 亦於 "optics" 籃子內交易。
- 供應鏈 — 報導指上游基板供應可能限制光學元件產能 (Lumentum 相關分析)。對 POET 影響: 偏空 (產能瓶頸可能延後 POET 2027 量產)。來源為分析性評論,未確認。

## Peer signals

- LITE (Lumentum) — 2026 年中 CEO 表示光學零件「完全售罄」至 2029 年初,並稱 CPO 由展望轉為合約積壓 (來源 Stocktwits/Zacks 彙整,日期多為 2026 年中)。對 POET 為正面需求訊號,但 LITE 規模與 POET 差距極大,需求並不等同 POET 獲利。
- COHR (Coherent) — 資料中心與通訊營收約 16.2 億 USD (占 79%),積壓約 85 億 USD,預期年底超過 100 億 USD (WebSearch 彙整,期間未確認)。對 POET 偏正面 (同業需求健康)。
- AAOI (Applied Optoelectronics) — 2026 年中獲得 200M+ USD 1.6T 資料中心收發器訂單,但 2026-07-02 單日 -17%。對 POET 為題材連動指標,波動同向。
- Ciena、Fabrinet、MRVL、AVGO — 在 CPO / 光學生態系中被列為受惠者 (WebSearch 彙整)。無 2026-12 具體事件可確認。
- LITEON (2301.TW) 與 Lessengers — 為 POET 的合作夥伴 (非直接競爭者)。2026-03 起的合作進度無 12 月新訊號。

## Forward calendar (next 14d)

- 2026-12-22 至 2027-01-05 — 年末假期與低流動性期間,新聞量通常偏低,價格波動可能受小量交易放大。
- 2026-12-31 — 2026 會計年度結束 (依 yfinance lastFiscalYearEnd/nextFiscalYearEnd 推算)。
- 2027-01 初 — 無 POET 官方財報日期確認。
- 2027-01-26/27 — 聯準會下次 FOMC 會議 (依 Advisor Perspectives 報導)。14 天窗口外,但為重要宏觀事件。
- 2027-03 (估計) — yfinance 顯示 earningsTimestamp 約 2027-03-03,標記為估計值 (isEarningsDateEstimate = true),Q4/FY2026 財報可能落在此附近。非確定,需以公司公告為準。
- 持續事件 — Thomas Mika 任期於 2026-12-02 結束 (已過),CFO 交接完成。

## Net read

整體頭條傾向為**混合偏空,幅度中等**。正面因素包括: 營收年增 244% 的高成長 (基數極小)、現金約 7.74 億 USD 高於市值 (yfinance 口徑為 7.11 億 USD),以及 LITE/COHR 等同業需求強勁,CPO 長期題材仍有效。負面因素更重: 2026 年出貨與量產時程延後至 2027 Q2 以後,TTM 營收僅約 2.44M USD、淨虧損約 7,391 萬 USD (現金流為 -6,308 萬 USD),EPS 預估為負,以及股價自 52 週高點 20.81 USD 下跌約 80%,近期又出現 12 月 4 日後自 4.88 USD 回落至 4.08 USD 的動能反轉。宏觀上,FOMC 若確為 2026-12-09 升息,將對高 beta 小型成長股形成估值壓力,且光學族群已出現過無催化劑的大幅拋售。12 月內未找到新的公司公告,因此近期價格變動主要屬於情緒與題材交易。資料限制: 股數/市值來源矛盾、yfinance 新聞端點不可用、Fed 原文無法核實,上述判斷應視為初步讀數。

NEWS REPORT COMPLETE
