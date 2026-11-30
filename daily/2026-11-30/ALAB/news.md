# News — ALAB as of 2026-11-30

資料說明: `pipeline/tools/yf ALAB news` 因 proxy 對 Yahoo 端點回 403 失敗, 本次無 provider 新聞列表, 新聞全部來自 WebSearch 交叉比對。`info` 端點有回傳 (快取, 時間戳 2026-11-30 03:00 UTC)。聚合站 (Zacks, Quartr, Futurum, TIKR 等) 的數字有出入者, 以 SEC 8-K 為準並標註。Date discipline: 未納入 2026-11-30 之後的資料。

## 價格與估值快照 (快取報價, 非即時; 單位 USD)
- 最近報價 206.84, 較前收 190.34 上漲 8.7%, 日內區間 186.25–209.00; 盤後 205.00。
- 市值約 36.15B USD, EV 約 34.82B USD。52 週區間 97.89–499.48 USD, 歷史高點 499.48 USD (目前約為高點的 41%)。50 日均 279.97、200 日均 259.46, 股價仍在兩條均線之下。
- Forward P/E 28.6x, trailing P/E 81.8x, EV/Sales (TTM) 22.4x, beta 3.86。
- 分析師 21 家, 平均建議 1.8 (Buy); 目標價中位 325、平均 338.87、區間 225–465 USD。
- 空頭佔流通股 6.7%, 空單 8.9M 股, 較上月 8.0M 股增加。
- 注意: 快取報價時間戳與實際交易日無法完全對齊, 本次 +8.7% 的單日催化劑未能確認, 不把它寫成已知事件。

## 公司基本面重點 (單位: USD M, 除非另註)

| 項目 | 數字 | 來源 |
|---|---|---|
| Q3 FY26 營收 (2026/09 季) | 584.9M (YoY +154%, QoQ +49%) | 公司 8-K / Zacks |
| Q3 FY26 非 GAAP EPS | 1.32 (共識 1.19) | Earnings Whispers |
| Q3 非 GAAP 毛利率 | 72.4% | Zacks |
| Q3 非 GAAP 營業利益 | 261.6M (營益率 44.7%) | Zacks |
| Q4 FY26 營收指引 | 730–750M (中點 740M) | SEC 8-K (q326 exhibit 99.1) |
| Q4 非 GAAP EPS 指引 | 1.62–1.66 (約 187M 稀釋股) | Quartr |
| Q4 營收共識 | 約 656–659M | Futurum / FourWeekMBA |

交叉驗算: Q3 EPS 1.32 × 約 187M 股 ≈ 247M 淨利, 與營業利益 261.6M 扣稅後的量級一致。Q4 指引中點 740M 較共識 ~658M 高約 12%。TTM 營收 1.556B 與 Q3 584.9M + Q4 指引中點 740M 的走勢相符, 量級無誤。

## Top company-specific headlines (last 14d, 並含近 30 日背景)
- 2026-11-16 — Astera Labs 與 Hyve Solutions 擴大合作, 將 Orion Compute Board、Fabric Tray、Link Board 納入 Hyve Apex 機架平台, 面向 neocloud 與企業, Apex/Orion 系統預計 2027 Q1 可出貨 (HPCwire, GlobeNewswire 2026-11-16)。Impact: bullish。Astera 不自售機架, 收入需等 ODM/OEM 與 Hyve 出貨才認列, 效益屬中期。文中 8-GPU 測試 "單 Scorpio X 交換器 token/s 較雙交換器多 89%" 為公司自述, 未驗證。
- 2026-11-03 — Q3 FY26 財報大幅超標, Q4 營收指引高於共識 (SEC 8-K, Earnings Whispers, Zacks)。Impact: bullish。有報導指公告後股價盤中回落, 顯示市場對高估值的敏感度。
- 2026-11-03 — Scorpio 產品族成為公司最大產品線, 年化營收超過 1B USD (Zacks, 公司 Q3 敘述)。Impact: bullish。驗證 fabric switch 業務已從早期走向規模化, 但 Scorpio X 的客戶集中度與毛利結構未在來源中揭露。
- 2026-11 (Q3 財報後) — Aries 7 (PCIe 7 retimer, 延伸至 optical driver/TIA 路線) 正式推出, 樣品預計 2026 Q4 出貨 (Zacks, SEC-API 分析)。Impact: bullish 長期, 但 optical scale-up 量產時點約在 2028 (依 Q4 2025 電話會摘要), 收入貢獻偏遠。
- 2026-11 (中旬) — ALAB 一週內約 +16%, 同期 AI 硬體股反彈 (TIKR, 2026-11-14 更新)。Impact: neutral。屬情緒與板塊輪動, 非新基本面資訊。
- 2026-09-04 — 董事出售 183,000 股, 屬 10b5-1 預定計畫 (InsiderTrades)。Impact: neutral 至輕微 bearish。2026 年 2–4 月 CEO 亦有多筆出售, 一則來源統計 3 個月內內部人售出約 576,936 股 (約 87.4M USD), 日期與完整性未完全核對。
- 已排除 / 無法確認: 「Citigroup 11 月將目標價由 250 降至 200」— 查證結果為 2026-04 的動作 (另有 2026-04 Citi 重新覆蓋、Buy/200 的敘述), 11 月無法確認, 不採用。

## Sector macro (AI datacenter 連接 / PCIe-CXL retimer / 光學)
- 2026-11-17 — NVIDIA FQ3 FY27 財報: 營收 115.8B USD (YoY +103%), Data Center 107.6B USD (YoY +110%); FQ4 Data Center 指引 130.0B USD ±3%, 未計中國 DC compute。Vera Rubin NVL72 開始出貨, Rubin 首季出貨約 20B USD (TechRepublic, TechPowerUp, company release via StreetInsider)。Impact on 連接板塊: bullish。Rubin 放量直接拉動 PCIe/NVLink 連接器件與 retimer 需求, 但 NVIDIA FQ4 毛利率指引 71–72%, 低於 Q3, 顯示供應鏈議價壓力升高 (neutral 偏負)。
- 2026-11-12 — NVIDIA 執行長 Jensen Huang 辭任, CFO Colette Kress 代理執行長 (TechRepublic, Credence)。Impact on 板塊: neutral, 尚未見對 Rubin 指引的直接影響, 但屬治理不確定性。
- 2026-11-04 — Coherent FQ1 FY27 營收 2.37B USD (YoY +50%), 管理層將成長歸因於 AI 資料中心由 copper 轉向 optical (Zacks, Webull 轉述)。Impact on 光學/連接: bullish。BofA 將 COHR 目標價由 400 降至 240, 顯示估值分歧。
- 2026-11 (日期未確認) — Marvell 以全股票方式收購 Lumentum, 交割預計 2028 上半年; 單一來源, 交易條款與公告日期未核對。Impact on 光學: 整併加速, 競爭格局變化; 需於 SEC 或公司公告確認後再採用。
- CPO 市場規模預測分歧大: TechInsights 認為 CPO 2030 年可達約 29.9B USD 市場份額; IDTechEx 預估 2035 年 CPO 市場超過 1.2B USD; Yole 認為大規模部署在 2028–2030。Impact on ALAB: 光學相關營收時點偏遠, 短期仍以 PCIe/CXL/Ethernet 電纜模組為主。
- 總經 / 利率: 本次未能從可靠來源取得 2026 年 12 月 FOMC 日期或當前聯邦基金利率區間 (搜尋結果多為 2025 年 12 月資料, 與 2026 年的敘述互相矛盾)。Impact: ALAB beta 3.86, 對利率與風險偏好高度敏感, 需人工核對 FOMC 日期與點陣圖。
- 關稅 / Section 232 半導體關稅: 2026 年無可靠更新可採用。Impact: 未知, 需另行查證。

## Peer signals
- NVDA — FQ3 FY27 Data Center 營收 107.6B USD、FQ4 指引 130B USD, 為 ALAB 最直接的需求領先指標; Rubin 放量對 ALAB 的 Aries/Taurus/Scorpio 均為正面。
- AVGO — FQ4 FY26 財報 2026-12-09 盤後公布 (公司公告)。FQ4 營收指引 34.8B USD (YoY +93%), AI 半導體 21.7B USD; 管理層 FY26 AI 營收目標約 58B USD, FY27 約 115B USD。AVGO 同時是 PCIe/Ethernet switch 與客製 XPU 連接的競爭者, 其 AI 指引是 ALAB 最重要的同業參照。
- COHR — FQ1 FY27 營收 +50%, 光學需求強; 目標價分歧 (BofA 240)。
- LITE / MRVL — MRVL 與 LITE 的整併消息待確認 (見上)。
- CRDO — 主動式電纜 (AEC) 被視為近期成長引擎, 並收購 CoMira Solutions (日期未確認)。與 ALAB Taurus 800G 電纜模組在 AEC/Ethernet 市場正面競爭。

## Forward calendar (next 14d, 2026-12-01 至 2026-12-14)
- 2026-12-08 — Astera Labs 出席 Raymond James 會議 (聚合來源)。預期: 管理層可能重申 Q4 指引, 影響中低。
- 2026-12-09 — Astera Labs 出席 Barclays 會議 (舊金山) (聚合來源)。同上。
- 2026-12-09 — Broadcom FQ4 FY26 財報, 盤後 (公司公告)。預期影響: 高, 為 AI 網通板塊的關鍵參照; AVGO 指引若強, 有利於 ALAB 的 AI 連接需求敘事, 但也會強化與 AVGO 的競爭比較。
- 2026-12 中旬 (日期未確認) — FOMC 12 月會議。預期影響: 中至高, 對高 beta 成長股敏感。
- 窗口外參考: Apex/Orion 系統 2027 Q1 出貨; ALAB Q4 FY26 財報 (yfinance 估計約 2027 年 2 月, 未確認)。

## Net read
新聞面整體偏多, 強度中等。Q3 FY26 大幅超標, Q4 營收指引中點較共識高約 12%, Scorpio 年化營收突破 1B USD, Hyve/Orion 機架合作與 Aries 7 光學路線, 以及 NVIDIA Data Center 指引高達 130B USD, 都支撐 AI 連接需求敘事。扣分項包括: 估值偏高 (trailing P/E 約 82x, forward P/E 約 28.6x), 分析師目標價區間極寬 (225–465 USD), 內部人持續出售 (多為 10b5-1 計畫但數量大), beta 3.86 的波動風險, optical scale-up 量產時點約 2028 使長期光學收入遞延, 以及 AVGO、CRDO、MRVL 在 PCIe/Ethernet/AEC 的競爭。資料面也有需注意的不一致: 一則 Seeking Alpha 標題提及 Q4 營收 "up to 253M", 與公司 8-K 的 730–750M 明顯衝突, 本報告以 8-K 為準; Q4 共識在 656–659M 之間。FOMC 日期與 Section 232 關稅亦未能查證, 不列入多空權重。

Net headline tilt: 偏多 (中等強度)。

## Sources
- [Astera Labs Q3 2026 8-K (SEC)](https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm)
- [Astera Labs Q3 2026 earnings summary (Zacks)](https://zacks.com/stock/news/3023390/astera-labs-q3-earnings-beat-estimate-on-scorpio-x-series-strength)
- [Astera Labs Q3 FY2026 analysis (Futurum)](https://futurumgroup.com/?p=97599)
- [Astera Labs Q3 2026 earnings summary (Quartr)](https://quartr.com/events/astera-labs-inc-alab-q3-2026_FLWeU6eH)
- [Q3 2026 earnings analysis (SEC-API)](https://sec-api.io/insights/astera-labs-alab-q3-2026-earnings-revenue-584-9m-154-gross-margin-72-3-q4-guide-730m-to-750m-sec-filing-analysis)
- [Earnings Whispers ALAB](https://www.earningswhispers.com/epsdetails/ALAB/202609)
- [Hyve Solutions and Astera Labs collaboration (HPCwire)](https://www.hpcwire.com/off-the-wire/astera-labs-and-hyve-solutions-partner-to-bring-ai-inference-capacity-to-customers-faster/)
- [Hyve / Astera release (GlobeNewswire, 2026-11-16)](https://www.globenewswire.com/news-release/2026/11/16/3403604/0/en/index.html)
- [Astera Labs +16% in a week (TIKR)](https://www.tikr.com/blog/astera-labs-soars-16-in-a-week-as-chips-rebound-scorpio-x-eyes-a-1-billion-run-rate)
- [Aries 7 / PCIe 7 optical analysis (Futurum)](https://futurumgroup.com/insights/astera-labs-bets-on-pcie-7-as-ais-next-signal-bottleneck/)
- [NVIDIA FQ3 FY27 results (TechPowerUp)](https://www.techpowerup.com/354965/nvidia-reports-q3-2026-earnings-of-usd-115-8-billion)
- [NVIDIA FQ3 FY27 results (TechRepublic)](https://www.techrepublic.com/article/news-nvidia-revenue-doubles-ai-demand/)
- [NVIDIA FQ3 FY27 results (StreetInsider release)](https://www.streetinsider.com/dr/news.php?gfv=1&id=27363954)
- [Coherent / optical rally (Webull)](https://www.webull.com/news/15894635068048384)
- [Credo / Marvell / optical peer coverage (Nasdaq)](https://www.nasdaq.com/articles/crdo-vs-mrvl-which-data-center-connectivity-stock-smarter-pick)
- [Broadcom FQ4 FY26 date (Finviz release)](https://finviz.com/news/418980/broadcom-inc-to-announce-fourth-quarter-and-fiscal-year-2026-financial-results-on-wednesday-december-9-2026)
- [Broadcom AI outlook (Trefis)](https://www.trefis.com/articles/625174/the-dates-that-matter-most-for-broadcom-shareholders/2026-11-16)
- [CPO market mapping (TechInsights)](https://www.techinsights.com/blog/co-packaged-optics-cpo-market-supply-chain-ecosystem)

NEWS REPORT COMPLETE
