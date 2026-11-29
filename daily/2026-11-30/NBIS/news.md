# News — NBIS as of 2026-11-30

> 注意事項
> - 任務 DATE 為 2026-11-30，但今日為 2026-11-29。依日期紀律，本報告只納入 11-29 (含) 以前資訊，11-30 之後視為未知。
> - `pipeline/tools/yf NBIS news` 因代理 403 失敗，新聞以 WebSearch 補充，公司級新聞覆蓋可能不完整。`info` 指令正常。
> - 單位：USD 以 B/M 標示，本報告未使用 億。

## 基準數據 (yfinance info)
| 項目 | 數值 (USD) |
|---|---|
| 最新收盤 (yf regularMarketPrice) | $89.46 (前收 $84.99，+5.26%)，時間戳約 11-28/29，盤後已收 |
| 日內區間 | $83.88 – $89.88 |
| 52 週區間 | $73.52 – $299.86 |
| Market cap | 26.2B (隱含股數 292.9M) |
| Enterprise value | 34.9B |
| TTM revenue | 2.19B |
| Total debt / Total cash | 16.1B / 7.4B |
| Free cash flow (TTM) | -20.4B |
| 分析師評等 | 平均 1.77 (buy)，20 家；yf 目標價均值 231.6 疑似過期，需與 Citi 等個別目標價交叉確認 |
| Short % of float | 21.3% |

資料一致性提醒: trailingEps -0.26 與 netIncomeToCommon +122.9M 方向不一致，且 TTM FCF -20.4B 與 OCF +5.1B 差距極大 (CapEx 擴張所致)。引用時請以財報原文為準。

## Top company-specific headlines (last 14d)
- 2026-11-12 — Q3 2026 財報: 營收 $980.8M (+571% YoY)，調整後 EBITDA $465.8M，GAAP 繼續營業淨損 $37.5M。2026 營收指引落在原 $3.0–3.4B 區間低端；2026 CapEx 上修至 $27B (原 $20–25B)。股價當日跌約 16.8%，收於 $128.64 (來源 [Nebius Q3 新聞稿](https://nebius.com/newsroom/nebius-reports-third-quarter-2026-financial-results)、[stockanalysis](https://stockanalysis.com/news/nebius-q3-2026-earnings/)、[sec-api 分析](https://sec-api.io/insights/nebius-group-nbis-q3-2026-earnings-980-8m-revenue-38-7bn-rpo-and-a-12bn-to-13bn-2027-outlook-sec-filing-analysis))。Impact: bearish。營收動能強，但獲利與現金流被 CapEx 擴張與指引下修抵消。
- 2026-11-12 — 第三方資料中心交付延遲，導致 ARR $7B run-rate 目標延後至 2027-02 (來源 [blockspace](https://blockspace.media/insight/nebius-cuts-2026-revenue-outlook/))。Impact: bearish。延遲集中在 NBIS 無法控制的站點 (如 New Jersey)，兌現時點不確定。
- 2026-11-12 — 多家分析師下修目標價，至少 7 家。Citi 目標價由 $265 降至 $215，維持 Buy；Truist 重申 Buy (來源 [Motley Fool 11-13](https://fool.com/investing/2026/11/13/why-nebius-group-stock-plunged-again-today)、[Webull](https://www.webull.com/news/15911150097712128))。Impact: bearish。評等仍偏 Buy，但目標價大幅下修。
- 2026-11-05 — Bloomberg 報導 Microsoft 收緊對 Nebius、IREN、Nscale 資料中心專案的監督，並考慮是否新增 neocloud 合約；Nscale 方面 Microsoft 已放棄部分擴建選項。NBIS 當日約跌 14–17% (來源 [fourweekmba](https://fourweekmba.com/ai-microsoft-said-to-tighten-oversight-of-nebius-iren-nscale/)、[primexbt](https://primexbt.com/news/microsoft-tightens-oversight-of-neocloud-data-center-projects-as-nebius-and-iren/))。Impact: bearish。Microsoft 為 NBIS 最大合約客戶之一 (已揭露合約約 $17.4B)，其態度轉變直接威脅未來簽約動能。NBIS 回應稱延遲來自 NBIS 無法控制的站點，Microsoft 也參與規劃。
- 2026-11-11 至 11-18 — 同業 CRWV 財報後反彈，NBIS 亦短暫反彈，但未見公司層級催化劑 (來源 [Kalkine](https://kalkine.com.au/news/artificial-intelligence/why-has-coreweave-nasdaqcrwv-climbed-8-despite-a-247-surge-on-november-11))。Impact: neutral。屬情緒面反彈。
- 2026-11-13 至 11-28 — 公司層級未找到新公告。yf 最新收盤 $89.46 相較 11-12 收盤 $128.64 約下跌 30%，且低於 11-12 後的反彈高點，但**跌幅驅動因素未能查證**。這是本期最大資訊缺口，需補查 (例如 SEC 8-K、Nebius 新聞室、法律與融資公告)。Impact: unknown。

## Sector macro
- 2026-10 FOMC — 聯準會維持目標區間 3.75%–4.00%，兩位委員異議主張升息 25bp。市場於 10 月定價 12 月升息機率約 73% (來源 [Morningstar](https://www.morningstar.com/markets/what-expect-october-2026-fed-meeting)、[KPMG](https://kpmg.com/us/en/articles/2026/october-2026-fed-primer.html))。Impact on AI 基礎建設 / neocloud: bearish。高利率推高 WACC，NBIS 總債務 $16.1B、D/E 約 131%，融資成本敏感度高。資料為 10 月時點，之後可能變動。
- 2026-10 — Gartner 報導指出，預計 2030 年前超過 80% neocloud 業者將無法獨立營運，理由為成本壓力與缺乏差異化商業模式。同期 neocloud 股價修正 (來源: 單一二手來源，未經原文驗證)。Impact on sector: bearish，對估值結構與併購整合形成壓力。
- 2026-10 至 11 — AI 泡沫與 AI 基礎建設負債擴張之疑慮升溫，多份報導指 NBIS 自 2026 年中高點 (約 $299.86) 回落逾 60% (來源 [Webull/Nasdaq 彙整](https://www.nasdaq.com/articles/real-reason-ai-stock-falling-and-why-it-might-not-matter))。Impact: bearish，資金面風險偏好下降。
- 電力併網與資料中心交付延遲 — Microsoft 對 Nscale 的 power connection 延遲使供應推至 2030 年代。Impact: bearish，結構性瓶頸，影響 NBIS 第三方站點交付。

## Peer signals
- CRWV — 2026-11-10 Q3 營收 $3.66B (+168% YoY)，RPO 約 $132.5–133B，上修全年指引；11-11 大漲 24.7% 至 $60.77，11-12 隨 NVDA 相關股回落，11-13 約 $52.54。最後資料點 11-19 約 $51.84。淨損一說為 $709M (單一來源)。Note: 同為 neocloud，財報後與 NBIS 同步回落，屬同業情緒連動 (來源 [SiliconANGLE](https://siliconangle.com/2026/11/10/coreweave-arrests-stock-slide-after-posting-a-strong-earnings-beat-and-raising-its-full-year-guidance/)、[Investing Live](https://investinglive.com/stocks/coreweave-q3-beats-on-seven-key-metrics-lifts-full-year-revenue-and-run-rate-guidance/))。
- IREN — Microsoft 相關交付延遲，原因為 Microsoft 要求的網路設計變更，IREN 表示不會觸發財務罰則。11-05 跌約 17%，11-12 再跌約 7%。與 NBIS 同受 Microsoft 態度影響 (來源 [primexbt](https://primexbt.com/news/microsoft-tightens-oversight-of-neocloud-data-center-projects-as-nebius-and-iren/))。
- Applied Digital — 11-12 隨 NBIS 財報同步下跌 (來源 [Nasdaq](https://www.nasdaq.com/articles/why-nebius-stock-crashed-week))。
- Nscale (私有) — Microsoft 放棄部分擴建選項，為 neocloud 客戶集中度風險的直接證據。

## Forward calendar (next 14d, 截至 2026-12-13)
- 2026-12-08/09 — FOMC 會議 (單一來源為 12/8–9，另一來源 EY 日期為 12/9–10 疑為 2025 年資料，需於 federalreserve.gov 確認)。預期影響: 高。若加息機率仍高，對高負債 AI 基礎建設股為負面。
- 2026-12 中 (日期待確認) — 美國 11 月 CPI 公布。預期影響: 高，決定 12 月 FOMC 路徑。
- 2026-12 (日期未知) — Microsoft 是否決定新增或收緊 neocloud 合約，無公開時程。影響: 高，為 NBIS 最關鍵的敘事變數。
- 2026-12 (未確認) — 公司層級事件: 未找到已公告的 Nebius 投資人日、融資公告或產品發表。
- 非本窗口但需注意: NBIS 下一季財報 yfinance 估計約 2027-02 中旬 (isEarningsDateEstimate=false，但仍為估計值)；ARR $7B 目標時程為 2027-02。

## Net read
本期新聞淨偏空，強度高。Q3 財報同時出現三項負面: 2026 營收指引落在低端、CapEx 上調至 $27B、第三方站點交付延遲 ARR 目標推遲。Microsoft 收緊監督則削弱了 NBIS 最大客戶的未來合約預期，這是本期最大的敘事風險。正面因素有營收同比增長超過 500%、分析師評等平均仍為 Buy (1.77)、Citi 與 Truist 維持 Buy，但目標價已大幅下修。自財報後，股價相對 11-12 收盤仍約回落 30%，而這段期間 (11-13 至 11-28) 未找到可解釋的公司層級新聞，是最大資訊缺口，應於下游補查。Macro 面 10 月 FOMC 偏鷹與 12 月升息定價對高負債 AI 基礎建設股形成額外壓力，且資料為 10 月時點，可能已過時。整體 headline tilt: bearish，magnitude 大。

NEWS REPORT COMPLETE
