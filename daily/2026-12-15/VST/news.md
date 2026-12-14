# News — VST as of 2026-12-15

## 資料來源與限制

- `pipeline/tools/yf VST news` 失敗（沙箱 proxy 對 Yahoo Finance 回 403），無法取得 yfinance 新聞清單。
- `pipeline/tools/yf VST info` 取得的是快取資料（cached_at 2026-12-14 09:47 UTC），價格與估值以此為準，非即時報價。
- WebSearch 索引在 2026-11 中之後明顯稀疏。搜尋 "Vistra December 2026"、"Vistra shares fall December 2026" 等查詢，皆未找到 2026-12 的公司專屬新聞。以下「近 14 天」公司新聞在可驗證範圍內為空。
- `federalreserve.gov` 無法解析（DNS 失敗，沙箱網域未開放），12/9 FOMC 內容改以二手來源確認，未能與 Fed 原文核對。
- 本報告所有金額以 USD 表示（B = 十億美元，M = 百萬美元）。未涉及 TWD / KRW。

## Top company-specific headlines (last 14d / 30d)

近 14 天（2026-12-01 至 2026-12-15）未找到已驗證的公司專屬新聞。唯一可驗證的近期市場事件是價格變動，列於下方。

- 2026-12-11 — VST 收盤 $125.45，單日 -4.69%（前收 $131.62，yfinance 快取 regularMarketTime 換算）。原因未查到。Impact: neutral（原因不明，需補查）。
- 2026-11-16 — 股價盤中跌約 2.5% 至約 $129.7，跌破 50 日與 200 日均線（MarketBeat 快訊）。Impact: bearish（技術面，無基本面新聞）。
- 2026-11-18 — 收盤 $125.58（MarketBeat 快訊）。Impact: neutral，價格仍在 11 月中旬低點附近。

以下為 30 天以外的背景事件（2026-11-15 之前），供基本面對照：

- 2026-11-06 — Q3 2026 財報：Ongoing Operations Adjusted EBITDA $2,378M，年增超過 50%；2026 年 Adjusted EBITDA 指引中位數上修至 $7.1–7.5B；Adjusted FCFbG 指引 $4.3–4.7B；首次公布 2027 年指引，Adjusted EBITDA $7.7–8.5B；董事會新增 $1.5B 股票回購授權（預計 2028 年底前動用完畢）。來源：Vistra 新聞稿（finviz / stockhub 轉載）。Impact: bullish，獲利與指引上修，屬本期最重要的基本面訊號。
- 2026-11-04 — KeyBanc 由 overweight 下調至 sector weight，單日股價下跌約 13.9%（單一來源，Trefis 與 MarketBeat 未交叉驗證）。Impact: bearish，評級下調加上價格大幅下跌。
- 2026-10 — Cogentrix Energy 收購完成，新增約 5,500 MW 天然氣發電（Q3 新聞稿與多家媒體）。成交價各來源不一（約 $4.0B 與約 $4.7B），以財報為準。Impact: bullish，提供天然氣容量與 Meta 合約的避險。
- 2026-10-15 — 贖回 $1B Series A 特別股（每股 $1,000 清償價）。發行 $850M Series A junior subordinated notes due 2057。Impact: neutral，資本結構調整。
- 2026-10-16 — CIBC 首次覆蓋，給予 Outperformer（單一來源）。Impact: neutral to bullish。
- 2026-01（約）— Meta 20 年期核能 PPA，三座核電廠合計超過 2,600 MW（2,176 MW 運轉中 + 433 MW uprate）。Impact: bullish，長期合約化收入，為 AI 資料中心負載的直接受惠證據。
- 2026-02（約，Q4 2025 財報會議）— Amazon Web Services 20 年期核能 PPA，Comanche Peak 1,200 MW。Impact: bullish，與 Meta 合約合計支撐 AI 負載敘事。
- 2026-09（約）— Luminant 子公司簽署 20 年期協議，供應最多 207 MW 給 Odessa 天然氣電廠旁的資料中心專案（D Magazine）。Impact: bullish，小型但屬天然氣併網資料中心案例。

## Sector macro

- 2026-12-09 — FOMC 升息 25bp，聯邦基金目標區間升至 4.00%–4.25%，投票 12-0（Central Banking 與其他二手來源；Fed 原文無法驗證）。Central Banking 另載 dot plot 中位數預期 2027 年再升息兩次，之後轉為降息。Kevin Warsh 為 Fed 主席。Impact on IPP: bearish。VST 債務約 $21.8B（yfinance totalDebt），利率上升會提高再融資與新建電廠成本；公用事業與 IPP 的估值對長天期利率敏感。
- 2026-07-14 — PJM 2028/29 Base Residual Auction 結果：出清價落在 FERC 批准的上限，總量較可靠度需求短缺 6,831 MW，共取得 138,318 MW UCAP 與需量反應。PJM 執行長表示資料中心需求「遠超過」新供給。Impact on IPP: bullish，容量價格維持高位，但短缺與成本轉嫁引發費率與政策風險。
- 2026-06-18 — FERC 對全美六大 RTO/ISO 發出 show cause orders，要求重新檢視 50 MW 以上「大型負載」（資料中心、先進工業設施等）的併網程序，初步認定現行規則可能不公平、不合理或有歧視。回覆期限為 2026-08-17。Impact: mixed。加速併網有利於資料中心需求；但若限縮共置（co-location）或 behind-the-meter 安排，會壓縮 IPP 直接供應大型負載的模式。8 月後的 RTO 回覆與 FERC 後續裁決未能查到。
- 2026-06（FERC 同期）— FERC 核准 PJM Expedited Interconnection Track 與 SPP Conditional High Impact Large Load Service（非確定性輸電服務，最長七年，直到升級完成）。Impact: mixed，縮短資料中心接入時程，但提供的是非確定性服務。
- 2025-12-18 — FERC 對 PJM 共置負載的命令（背景）。要求 PJM 建立共置與 behind-the-meter 服務規則；2026-07 Willkie 報導指 FERC 部分批准 PJM 的共置框架，並要求後續修訂。Impact: mixed，明確的規則方向對既有電廠與資料中心合約有利，但細節仍待定案。
- ERCOT / Texas PUC（2026 年 3 至 7 月）— PGRR 145 批次研究（Batch Zero）延長非首批資料中心的併網時程；NOGRR 282 要求大型運算負載在電網短暫擾動時維持併網（ride-through）。Vistra 已就兩案提交意見，其中反對將財務保證由 $100,000/MW 降至 $50,000/MW。一來源指 PUC 已核准 ride-through 規則，日期未確認。Impact on VST Texas segment: mixed，併網延後會減少近期 Texas 資料中心需求，ride-through 要求則可能提高資料中心成本與電網可靠度價值。
- ERCOT 2026 批發電價平均約 $30/MWh（單一來源）。Impact: bearish，限制 merchant 電廠在 Texas 的價格上行空間。

## Peer signals

- CEG（Constellation）— 未找到 2026-12 的新聞或價格變動。PJM 2028/29 拍賣中 CEG 取得 18,025 MW（Utility Dive 報導，年度對應需核實）。CEG 有 Microsoft 與 Meta 的 20 年期核能合約（Motley Fool，2026-09）。
- TLN（Talen）— 未找到 2026-12 的新聞。2026-11 報導指其 Susquehanna 核電與天然氣電廠布局，並提及對 Amazon 的高度客戶集中。監管對資料中心 PPA 的審查仍是風險。
- NRG、PSEG — 分析師在 PJM 拍賣後列為受惠者，未找到 2026-12 的具體新聞。
- 2025 年 FERC 駁回 Talen–Amazon 共置擴容協議（Reuters，屬歷史事件，列為背景）。

## Forward calendar (next 14d)

- 2026-12-17（推估）— FERC 月度 open meeting（通常為每月第三個週四），可能有大型負載、PJM 共置或 RM26-4 的相關議程。日期與議程待確認。
- 2026-12-22 — 除息日，每股 $0.231（yfinance corporateActions）。機械性除息，約 0.18% 的價格調整。
- 2026-12-31 — 2026 會計年度結束，年底前回購進度與 2027 年指引的細節可能在後續揭露。
- 未查到 14 天內已排定的 PJM、ERCOT PUC 或 Texas 立法的具體表決日。
- 參考（超出 14 天）：2027-01 FOMC（日期待確認）；約 2027-01-01 股利發放日（yfinance dividendDate）；約 2027-02-24/25 Q4 2026 財報（yfinance 估計與 marketbeat 一致，屬估計）。

## Valuation context (yfinance cache)

- 價格 $125.45，市值 $42.6B（125.45 × 339.4M 股 ≈ $42.6B，已驗算），企業價值 $64.2B。
- 52 週區間 $110.89–$182.56，距高點約 -31%。
- trailing P/E 16.95，forward P/E 12.83；forward EPS $9.78。TTM 淨利 $2.52B / 339.4M 股 ≈ EPS $7.4（已驗算）。
- 分析師 23 家，平均目標價 $197.49，中位數 $191，區間 $106–$270，recommendationMean 1.36（strong buy）。

## Net read

近 14 天沒有可驗證的公司專屬新聞，新聞面的實際訊號是 11 月以來的股價走弱與 12 月 11 日單日 -4.7% 的原因不明。基本面新聞整體偏多：Q3 EBITDA 年增逾五成、2026 指引中位數上修、2027 首次指引與 Cogentrix 的併入、$1.5B 回購授權，以及 Meta 與 Amazon 的長期核能合約，都支撐 AI 資料中心負載的敘事。PJM 2028/29 拍賣出清於上限，也支持 IPP 容量價格。逆風來自三方面：12/9 Fed 升息（二手來源，若屬實會推高 VST 的利率成本）、Texas 批發電價偏弱（約 $30/MWh）、以及 FERC 大型負載與共置規則尚未定案，可能限縮直接供應模式。綜合判斷，headline 傾向為偏多但動能偏弱（mixed，中等幅度），且近期價格下跌的原因需要在下一輪新聞掃描中補查，尤其是 12/11 的 -4.7%。本報告不提供交易建議。

NEWS REPORT COMPLETE
