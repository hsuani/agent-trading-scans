# News — SNDK as of 2026-12-30

資料來源與限制：
- `pipeline/tools/yf SNDK news` 失敗（Yahoo 端點被 proxy 擋下），本報告新聞全部來自 WebSearch，新聞深度有限。
- 可找到的最新日期新聞約為 2026-12-18 至 2026-12-22，2026-12-23 至 12-29 之間未找到 SNDK 專屬報導。
- `yf SNDK info` 為 cache（cached_at 2026-12-29 14:59 UTC），價格與基本面以此為準。搜尋結果之間的股價數字互相矛盾，本報告不採用搜尋到的價位。
- Impact 判讀為作者依新聞內容的定性判斷，非交易建議。

## 公司概況快照（yf info cache，USD）

| 指標 | 數值 | 備註 |
|---|---|---|
| 收盤價（cache） | 86.30 USD | 日變動 -1.60%，日區間 85.62–88.77 |
| 市值 | 98.2B USD | 1.138B 股 × 86.3 USD ≈ 98.2B USD，核對一致 |
| 企業價值 EV | 94.8B USD | |
| TTM 營收 | 29.0B USD | revenueGrowth +3.8% |
| TTM 淨利 | 19.4B USD | EPS 14.95 × 1.138B 股 ≈ 17.0B，與淨利約差 12%，視為股數口徑差異 |
| 52 週區間 | 29.41–294.30 USD | 現價距 52 週高點約 -71% |
| 50 日均線 / 200 日均線 | 111.6 / 162.3 USD | 現價均低於兩者 |
| 分析師共識 | Strong Buy，recommendationMean 1.48，24 位 | 目標價 mean 220.4、median 228.1、low 85.0、high 375.0 USD |
| 空單佔流通股 | 5.08% | 無明顯軋空結構 |

注意：cache 內 `lastSplitFactor` 為 8:1、日期約 2026-11，本次新聞搜尋未能確認此拆股事件，列為待核實項目。目標價 low 85 幾乎等於現價，顯示部分分析師目標價可能已落後或為舊數據。

## Top company-specific headlines (last 14d)
- 2026-12-18 — 美光（MU）財報創紀錄但股價重挫，市場擔心記憶體定價可持續性，且美光示警 flash / NAND 需求轉弱更甚於其他業務（Motley Fool、ProactiveInvestors）。Impact: bearish。SNDK 當日隨同重挫，來源對跌幅記載為 7.6% 至 9.9%，本報告以區間表示。
- 2026-12-11（CEO 發言為 12-10 Barclays 大會）— 執行長 David Goeckeler 表示過去 2–3 個月消費端需求弱於預期，預期 2027 年消費 NAND 位元需求持平或小幅下滑；但形容資料中心成長「incredible」，預期 2027 再一個強年，並可依市場訊號調整晶圓廠產出（TrendForce、Stocktwits、TIKR）。Impact: mixed，偏空。消費端下修直接打擊 SNDK 的非資料中心業務，資料中心敘事仍為主要支撐。
- 2026-12-07 — Bernstein 下調美光評級，認為記憶體價格可能在 6–12 個月內見頂，2027 年為高點、2028 年回歸正常化；SNDK 當日收跌約 11%（Motley Fool、Seeking Alpha 彙整）。Impact: bearish。影響的是「記憶體週期見頂」的估值敘事，而非 SNDK 基本面事件。
- 日期不明 — Wells Fargo 將目標價由 163 下調至 100 USD，維持 Equal Weight；Morgan Stanley 由 Overweight 降為 Equal-weight，目標價由 80 降至 75 USD（ibtimes、Benzinga 彙整，未能確認公告日）。Impact: bearish。
- 2026-12-11 週 — 週跌幅約 16.5%，屬價格行為回顧，不列為獨立事件（financefeeds）。Impact: neutral（噪音）。
- 未發現 SNDK 的 M&A、併購、產品發布、高階主管異動、監管或訴訟事件。

## Sector macro
- 2026-12-07 — TrendForce：NAND 現貨價急跌，512Gb TLC 平均現貨價由 11-30 的 12.659 USD 降至 12-07 的 10.069 USD，一週約 -20%（TrendForce、WCCFtech）。Impact on NAND: bearish，現貨價領先合約價，為 SNDK 最直接的價格壓力來源。
- 2026-12-02 — TrendForce 3Q26 NAND 前五大廠營收合計季增 25.2%；Samsung 約 28B USD（+21.4% QoQ），SK hynix（含 Solidigm）約 17.7B USD（+24.1%），Kioxia 季增約 40%。Impact: bullish（基本面），但屬於 Q3 已發生的數字。
- TrendForce 合約價預測：2026 Q4 NAND 合約價季增 8–13%，2027 Q1 預測為季減 0–5%（平盤至小跌）；PC DRAM 合約價 Q4 季增 13–18%。Impact: mixed，合約價轉折點正在接近，2027 Q1 轉弱預期為偏空。
- 現貨價與合約價走勢分歧：DRAM 現貨亦開始修正（DDR4 持續下跌，DDR5 出現小幅修正），但 DRAM 合約價仍在上升。Impact: 偏空邊際訊號，若現貨價向合約價傳導，將壓縮 2027 年 NAND 獲利預期。
- 供需方面，Kioxia 表示 2027 年 NAND 供給短缺將持續、ASP 趨勢向上；Micron 表示 2027–2028 年供給將緊於 2026 年，部分長約可超過過去高點毛利。Impact: bullish，但與現貨價走弱形成對立，市場在兩種敘事之間搖擺。
- 政策與地緣背景：2026-01 美國 Section 232 對特定先進運算晶片課徵 25% 關稅（自 2026-01-15 生效，範圍狹窄，且提案明示未來可能擴大）。Micron CEO 近期提到出口管制與資料中心相關規則為 NAND 近期逆風。Impact: bearish（尾部風險），本次搜尋未找到 12 月內新的 Section 232 行動。

## Peer signals
- MU — 2026-12-17 財報為創紀錄季，但指引僅略高於市場預期，12-18 股價約跌 10%（來源：Motley Fool、ProactiveInvestors）。另於 12-01 表示部分長約可超過過去高點毛利，並稱 2027–2028 供給較 2026 緊。近期 NAND 需求受衝擊大於 DRAM，對 SNDK 為混合訊號，偏空。
- Kioxia（日本 NAND 同業）— 3Q26 季增約 40%，重回全球 NAND 第三（TrendForce）。有日文報導指出，即使獲利強勁，股價仍大跌（日期與幅度未能確認）。Impact: 基本面偏多，股價反應偏空。
- Samsung / SK hynix — 3Q26 NAND 營收創新高（Samsung 約 28B USD，SK hynix 約 17.7B USD）。SK hynix 股價於 12 月有反彈的報導（日期不明）。Impact: 產業基本面偏多。
- WDC / STX 未搜尋，無資料。

## Forward calendar (next 14d)
- 2026-12-30 至 2027-01-13 期間，未找到 SNDK 已確認的財報、投資人日或法說會。cache 顯示下一次財報時間估計在 2027-02 前後（isEarningsDateEstimate = true，待核實），不在本視窗內。
- 每月初 — TrendForce / DRAMeXchange 公布 12 月合約價與 1 月走勢，為 NAND 合約價轉折的關鍵確認點。預期影響: 高。
- 約 2027-01-02 至 01-08 — Samsung 等 NAND 同業可能發布 Q4 初步營運數字（預期，未驗證）。預期影響: 中，可能觸發產業情緒波動。
- 約 2027-01-06 至 01-09 — CES（預期，未驗證）。預期影響: 低至中，消費端 PC / 手機 NAND 需求的話題能見度高。
- 約 2027-01-08 — 美國非農就業數據（預期，未驗證）。預期影響: 低，主要影響大盤風險偏好。
- 約 2027-01-13 — 美國 CPI（預期，未驗證）。預期影響: 低，系統性風險。
- FOMC 下次會議預計在 2027-01 下旬，超出 14d 視窗，列出僅供參考。本次搜尋只找到 2026-01 會議，未找到 2027 排程。

## Net read
近 14 天 SNDK 的新聞以偏空為主，強度中到高。主要負面來源有三項：消費端 NAND 需求被 CEO 公開下修（12-10）、NAND 現貨價在一週內重挫約 20%（12-07），以及美光財報後的記憶體股重挫與分析師降級（12-07、12-18）。這些事件使市場對「記憶體週期見頂」的疑慮升高，股價距 52 週高點 294.30 USD 已回落約 71%，現價位於 50 日與 200 日均線之下。支撐面來自資料中心需求的強勁敘事（CEO 稱 incredible）、同業 3Q26 創紀錄的 NAND 營收、Kioxia 與 Micron 對 2027 年供給偏緊的看法，以及分析師共識 Strong Buy（1.48，24 家）。但共識目標價中位數 228 USD 與現價 86 USD 落差極大，需留意目標價可能已落後於市場。整體淨新聞傾向 bearish（中至高強度），資料中心敘事與供需緊張訊號的抵銷力道有限。本報告不包含交易建議。

NEWS REPORT COMPLETE
