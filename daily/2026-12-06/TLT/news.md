# News — TLT as of 2026-12-06

> 資料狀態: `pipeline/tools/yf TLT news` 回傳 proxy 403 (curl CONNECT tunnel 403), 屬政策封鎖, 未重試, 故 yf 原生新聞缺漏。本報告以 WebSearch 補充, 多數為搜尋摘要, 未逐篇核對原文, 可信度低於原生新聞。部分搜尋結果混雜 2022–2025 舊聞, 已剔除。`yf TLT info` 來自快取 (cached_at 2026-12-06T02:51 UTC), 價格 80.51 極可能為 12/05 收盤。
> TLT 為長天期美國公債 ETF, 無公司層面新聞, 報告以利率、通膨、Fed、拍賣為主軸。Impact 欄位指對 TLT 價格的影響 (殖利率上升 = TLT 下跌)。

## 基金快照 (USD)

| 項目 | 數值 | 備註 |
|---|---|---|
| 基金 AUM | 49.06 USD B | totalAssets / netAssets |
| NAV | 80.46 USD | navPrice |
| 市價 | 80.51 USD | 快取, 時點待確認 |
| 52 週區間 | 76.43 – 90.86 USD | 市價距低點約 +5.3%, 距高點約 -11.4% |
| 50 日均 / 200 日均 | 80.06 / 83.77 USD | 市價高於 50 日線, 低於 200 日線 |
| 近 10 日均量 | 約 4,177 萬股 | |
| 費用率 | 0.15% | |

資料品質注意: `sharesOutstanding` 欄位為 109.7M 股, 與 AUM / NAV 推算不符 (49.06 USD B ÷ 80.46 ≈ 610M 股)。本報告採信 AUM 推算值, 不採信該欄位。

## Top 基金 / 驅動因子 headlines (last 14d)

- 2026-11-10 — 10 月 CPI 高於預期: 總體 CPI 月增 0.4% (前值 0.6%), 核心 CPI 0.3% (預期 0.2%); 2 年期殖利率升約 14bp 至 4.70%, 10 年期約 4.94%, 30 年期升破 5.29% (stockanalysis.com「US consumer prices rise 0.4% in October」; beinsure.com 同日報導). Impact: bearish。通膨黏性直接推升長端殖利率, 也強化升息預期。
- 2026-11 (約 11/12–11/17) — 30 年期殖利率站上 5%: FRED DGS30 2026-11-12 為 5.43%, MarketXLS 11/17 報 5.46% (fred.stlouisfed.org; marketxls.com)。Impact: bearish。長端殖利率處於多年高檔, 價格承壓。
- 2026-11-12 (依 URL 推定) — 30 年期公債拍賣需求轉弱: 規模 250 億 USD, 中標殖利率 5.441%, 略高於 when-issued 5.437%, bid-to-cover 由 2.54 降至 2.36 (roic.ai「us-30-year-treasury-auction-tails-as-demand-weakens」)。Impact: bearish。供給壓力與需求疲弱同時出現, 是期間溢酬上升的典型訊號。
- 2026-11-30 — StockMarketWatch 月報: 30 年期月底 5.31%, 10 年期 4.93%; 報告指出期間溢酬 (term premium) 本月擴張, 主因為發債量大與赤字擔憂 (stockmarketwatch.com/bonds/reports/december-2026)。另一來源引用紐約聯準會估計的 10 年期期間溢酬約 80bp, 日期不明。Impact: bearish。
- 2026-12-01 — 10 年期約 4.98%, 10s2s 利差 +19bp (同上 StockMarketWatch 資料)。Impact: bearish, 但幅度有限。
- 2026-11-30 (依 URL 推定) — Morningstar/MarketWatch「Bond traders are betting on more Fed rate hikes beyond December」: 市場除 12 月外, 也開始定價之後的升息; 11 月就業數據偏強被視為支撐因素 (morningstar.com)。Impact: bearish。
- 2026-12 初 — BBVA Research 表示 Fed 預期下週恢復升息, 殖利率近期回升但仍低於 9 月高點; 研究認為上漲主要來自實質利率, 而非通膨補償 (bbvaresearch.com「US yields stay elevated」)。Impact: bearish。
- 2026-10 (Fed 會後) — Fed 主席 Kevin Warsh 表示不想「throw sand in the gears of the economy」或造成失業 (搜尋摘要, 原文未核對)。Impact: neutral to mixed。語氣偏謹慎, 可能抑制激進升息預期, 但與市場定價方向不一致。

## Sector macro

- 2026-09 — Fed 首次升息 (2023 年後首次), 聯邦基金目標區間約 3.75–4.00% (StockMarketWatch 資料, 截至 11/30 維持)。10 年期殖利率同月觸及 5.04%, 為 2007 年 7 月以來新高。Impact on 長天期公債: 利率已由降息轉向升息, 長端定價重心上移。bearish。
- 2026-10 — Fed 會議維持利率不變, 但有兩位委員主張升息 (Schwab 10/28 文章)。Impact: 鷹派傾向增加, 與 2025 年底降息循環已反轉。bearish。
- 2026-11 至 12 — 市場隱含 12/8–9 FOMC 升息機率極高: 一則 Finimize 摘要引用 fed funds futures 隱含約 95% 機率升 25bp, 另一則引用 81%, 兩者日期不明且不一致, 僅可作方向性參考。Impact on 長天期公債: 升息幅度大部分已定價, 關鍵在點陣圖與 2027 路徑。mixed, 存在 sell-the-news 風險。
- 財政與供給面 — 發債量大、赤字擔憂與 30 年期拍賣偏弱 (見上), 形成長端期間溢酬上行壓力。Impact: bearish。
- 能源價格 — 一則 Finimize 摘要指出油價走弱曾把長端殖利率往下拉, 但短端未動。日期不明, 僅列為可能的反向因子。Impact: 偏 mixed。
- 資料矛盾 — 不同來源對 2026 年 Fed 路徑描述不一 (9 月升息 vs 10 月 Schwab 文章稱「維持」並有升息異議票; 部分舊聞描述為降息)。本報告以 StockMarketWatch 與 BBVA 較近期的描述為準, 仍需以 Fed 官方聲明核對。

## Peer signals

- IEF / TLH / EDV / ZROZ / TBT — 未取得可驗證的同日價格或新聞, 本次不列示具體數字, 避免編造。建議下次補抓同業 ETF 同期報酬, 作為長短端曲線與期間溢酬的交叉驗證。

## Forward calendar (next 14d, 2026-12-06 至 2026-12-20)

- 2026-12-09 (週三) — FOMC 利率決議、點陣圖 (SEP) 與主席記者會 (日期依搜尋摘要 12/8–9 會議推定, 決議日為 12/9)。Expected impact: 若升息幅度符合市場定價, 影響有限; 點陣圖若暗示 2027 年續升或維持高利率, 對 TLT 偏空; 若暗示暫停, 可能出現救市型反彈。Impact 偏關鍵事件, 方向待定。
- 2026-12-09 至 12/11 (推估) — 10 年期與 30 年期公債再開標 (quarterly refunding 週)。Expected impact: 若 30 年期殖利率再次出現尾盤或 bid-to-cover 下滑, 將延續供給壓力敘事, 偏空。日期需對照 Treasury 公告核實。
- 2026-12-10 (週四) — 11 月 CPI 發布 (搜尋摘要指定此日, 待確認)。Expected impact: 為本期最重要的通膨數據, 核心 CPI 高於 0.3% 偏空, 低於預期則可能帶動長端反彈。
- 2026-12-11 (推估) — 11 月 PPI。Expected impact: 上游通膨超預期會強化升息定價, 偏空; 影響次於 CPI。
- 2026-12-16 至 12/17 (推估) — 20 年期公債再開標。Expected impact: 與 30 年期拍賣相同邏輯, 需求弱則偏空。日期需核實。

## Net read

整體新聞傾向偏空 (bearish skew), 幅度中等。核心邏輯為: 10 月 CPI 核心通膨高於預期, 市場在 12 月 FOMC 前已大幅定價升息, 30 年期殖利率維持在 5.3–5.5% 高檔, 且 11 月 30 年期拍賣需求轉弱, 期間溢酬與發債供給形成額外壓力。TLT 價格 80.51 USD 仍低於 200 日均線 83.77 USD, 顯示長端趨勢偏弱。反向因子包括: 殖利率已高, 可能吸引配置型買盤; 升息大部分已被定價, FOMC 若出現 sell-the-news 或點陣圖偏溫和, 可能產生短期反彈; Fed 主席的語氣偏謹慎。由於 yf 新聞缺漏、搜尋來源日期混雜且數字互相矛盾, 本傾向的可信度為中等, 關鍵數字 (FOMC 定價機率、12/10 CPI 日期、拍賣日期) 需於決議前二次核實。

NEWS REPORT COMPLETE
