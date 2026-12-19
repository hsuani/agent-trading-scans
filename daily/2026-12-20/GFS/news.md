# News — GFS as of 2026-12-20

資料狀態說明: yfinance news 端點 (query2.finance.yahoo.com 等) 於本次 session 遭 proxy 以 HTTP 403 拒絕, `pipeline/tools/yf GFS news --limit 30` 無法取得新聞清單。本報告的公司與總經資訊改以 WebSearch 補足, 公司層級的新聞深度低於正常流程, 部分來源為聚合站或二手報導, 已逐條標註。`info` 指令成功 (cache, cached_at 2026-12-19 11:54 UTC)。截止日 2026-12-20, 晚於此日期之資料一律視為未知。

基準數據 (來源: yfinance info, cache): 收盤價約 USD 40.12 (前收 40.34, 日跌 -0.5%); 市值約 USD 22.36B; EV 約 USD 21.88B; 52 週區間 USD 34.05–92.55; 現金 USD 2.26B, 總債務 USD 1.72B; TTM 營收 USD 7.15B; TTM EPS 0.35 (Forward EPS 2.59); 分析師平均目標價 USD 62.95 (22 位, 推薦均值 2.04 = Buy)。金額單位為 USD B/M, 無 TWD/KRW 換算。

## Top company-specific headlines (last 14d)

- 2026-12-09 — GlobalFoundries 與美國商務部 CHIPS R&D Office 完成 USD 300M R&D 協議, 用於設立美國 Photonics Technology Center, 以里程碑撥款, 期限 5 年 (GlobalFoundries 新聞稿, 經 Finviz 轉載). Impact: bullish (輕度). 屬非稀釋性政策資金並強化 US-based 矽光子定位, 但撥款分期且金額相對市值 (USD 22.4B) 很小, 對 EPS 影響有限。
- 2026-12-03 — 新增兩個 55nm BCD 平台: 第二代 BCD (mixed-signal / power management) 與 BCD-HV (汽車、工控、基礎建設), 公司明言瞄準 AI 資料中心電源傳輸 (GlobalFoundries 新聞稿, Finviz 轉載). Impact: bullish (輕度)。這是 AI 電源題材的產品面佐證, 但發布日距截止日 17 天, 略超出 14d 窗口, 列於此作背景。
- 2026-12-15 (二手來源, 未能直接驗證) — TIKR 文章指 GFS 較 5 月高點 (USD 92.55) 已回落約 61%, 並將下跌部分歸因於最大股東 Mubadala 出售約 2,200 萬股 (文章日期 12-15 更新)。Impact: bearish。出售時點、價格與持股比例無法確認 (該頁無法開啟, 見下方資料缺口), 此項應視為待核實的股權供給壓力, 不宜當作確定事實。
- 2026-11-05 (背景, 超出 14d) — Q3 2026 財報: 營收 USD 1.899B, GAAP 毛利率 30.1%, Non-IFRS 毛利率 31.4% (TechPowerUp). 財報優於預期但股價大跌約 8%, 市場對 2027 年約 USD 4B 資本支出計畫感到疑慮 (Benzinga 摘要). Impact: bearish (市場反應面)。
- 2026-11 (背景, 超出 14d) — 分析師連續下修目標價: Evercore ISI 由 USD 85 降至 54, Susquehanna 由 USD 125 降至 110 (Benzinga 摘要)。目前各來源目標價區間 USD 38–140, 均值約 USD 55–64, 來源與日期不一致。Impact: bearish (已部分反映於股價)。
- 2026-12-22 (公司行動, 近窗口末端) — 季度現金股息 USD 0.12, 除息日 2026-12-22, 2027-01-14 發放 (yfinance corporateActions; 董事會 2026-10-27 決議)。Impact: neutral; 除息等同股價機械性下調約 0.3%。

搜尋未發現 2026-12-06 至 12-20 之間的 M&A、CEO/CFO 異動、新產品公告 (除上述 BCD 與光子學)、或訴訟結論。March 2026 GF 對 Tower Semiconductor 提出 11 項美國專利侵權訴訟, 屬長期背景, 本窗口內無更新 (TrendForce 2026-03-27)。

## Sector macro

- 2026-12-09 — FOMC 升息 25bp, 聯邦基金利率目標區間升至 4.00%–4.25%, 投票 12-0 (Chair Kevin Warsh); 點陣圖中位數預測 2027 年底達 4.6%, 市場定價 2027 年再升息兩次 (federalreserve.gov 新聞稿, 二手報導一致)。Impact on 半導體代工: 偏空。折現率上升壓抑高 beta 科技股 (GFS beta 1.86); 債務成本上升 (總債務 USD 1.72B); 對 2027 年 USD 4B 資本支出的融資與報酬要求也更嚴。注意: 原文未開啟, 具體措辭請以 federalreserve.gov 為準。
- 2026-01 (持續生效) — 美國 Section 232 半導體關稅: 首波對特定先進 AI 晶片課 25%, 後續更廣泛關稅待談判, 並設有 2026-07-01 的檢視節點 (Gibson Dunn / EY 摘要)。Impact on 半導體代工: 中性偏多。若關稅擴大至進口晶片, 可提升在地製造 (GF 在紐約 Malta、德國 Dresden 的產能) 的相對價值; 但也可能推升原料與設備成本。本窗口內未找到新的 232 最新進度, 狀態標示為未確認。
- 2026-01 (持續生效) — BIS 出口規則: 對中國的部分晶片出口由 presumption of denial 改為逐案審查; 規則要求全球代工產能不得分流去生產出口至中國的晶片 (Gibson Dunn / WSGR 摘要)。Impact: 中性。對 GF 的影響取決於客戶結構, 但對美國境內產能與在地供應鏈有利。
- 2026-12-10 — TrendForce 2026 Q3 全球前十大代工營收 US$60.94B, QoQ +13.9% 創新高; TSMC 營收 >US$46.7B (+16.2%), 市占 74%, Q4 指引 US$52.3–54.3B; 報告指 mature node 漲價效應於 Oct–Dec 續強, 8 吋晶圓產能結構性短缺持續 (TrendForce / TechPowerUp)。Impact on 成熟製程代工: 偏多。GF 主力屬 mature / specialty node, 定價與稼動率改善直接相關。
- 2026-11 (SEMI 政策簡報) — 美中貿易休戰與中國稀土暫停措施均只到 2027-01-10, 預期在 12 月 G20 前後可能再延一段時間而非失效 (SEMI Global Policy Brief Nov 2026, 二手摘要)。Impact: 中性偏不確定。若破裂會波及中國營收與供應鏈, 但 GF 對中國曝險屬有限 (未於本次查證具體比例)。
- 未確認傳聞 — Crypto Briefing 報導稱 TSMC 與 Samsung Foundry 於 2026-11-19 controls 生效後停止向中國設計客戶出貨 16/14nm 及以下製程。此消息未能由其他來源交叉驗證, 本報告不納入多空判斷。

## Peer signals

- TSM (TSMC) — Q3 2026 營收 +16.2% QoQ 至 >US$46.7B, 市占 74%, Q4 指引 US$52.3–54.3B。對 GF 為「需求強勁、成熟製程有外溢」的正面訊號, 但 TSMC 在先進製程的擴張也會搶佔高階客戶。
- UMC (2303.TW / UMC) — Q3 2026 營收 +6.7% QoQ 至 US$2.32B, 稼動率回升, 市占 3.7%。12nm FinFET 與 Intel 合作, 目標 2027 年於亞利桑那量產 (Intel Fab, Chandler)。對 GF 的中期威脅是美國本土的中階 FinFET 產能競爭, 短期則是成熟製程價格同步上升的正面訊號。
- SMIC (0981.HK) — 聯席 CEO 表示 AI 需求已將電源管理等成熟製程產能推入短缺; 分析師預期中國代工承接 TSMC 減少的 12 吋成熟製程產能 (SCMP / Tom's Hardware 報導)。對 GF 為中性偏多 (價格支撐) 但中國市場的份額競爭仍在。
- Tower Semiconductor (TSEM) — 2026-03 因以色列相關出貨干擾, 部分訂單轉移至台灣 Vanguard / PSMC, 推升成熟製程價格; 同月 GF 對 TSEM 提出 11 項專利侵權訴訟。本窗口內未找到 TSEM 股價或新公告。屬競爭與法律背景, 無 12 月新訊號。

## Forward calendar (next 14d)

- 2026-12-22 — GFS 除息 (USD 0.12/股), 機械性股價下調約 0.3%, 預期影響極小。
- 2026-12 (日期未確認) — G20 會議, 美中貿易休戰延長的談判窗口, 預期影響: 中性偏多 (若延長則降低供應鏈不確定性)。
- 2026-12-31 — 2026 會計年度結束 (yfinance lastFiscalYearEnd 之次年度末), 無即時影響。
- 2027-01-10 (窗口外, 但屬決策依據) — 美中貿易休戰與中國稀土暫停措施到期 (SEMI 摘要)。
- 2027-01-14 (窗口外) — 股息發放。
- 2027 年 2 月左右 (窗口外, 日期為 yfinance 估計, isEarningsDateEstimate = true) — Q4 2026 財報與 2027 指引, 為下一個重要催化。
- 下次 FOMC 日期 (2027 年初) 與 Section 232 後續進度未於本次查證, 不列為確定事件。

## Net read

本次新聞淨面傾向為**偏空、幅度中等 (mixed leaning bearish)**。公司層級的正面訊號 (USD 300M 有里程碑的 CHIPS 光子學撥款、AI 電源題材的 55nm BCD 新平台) 屬輕度、且多屬長期, 無法抵銷負面因素: 股價自 5 月高點回落約 61% (二手來源)、Q3 後因 2027 年約 USD 4B 資本支出疑慮而大跌、分析師連續下修目標價, 以及未經驗證的最大股東 Mubadala 減持傳聞。總經面為分裂格局: 12 月 FOMC 升息與 2027 年續升預期對高 beta 的 GFS 偏空, 但成熟製程價格上升 (TrendForce Q3 數據) 與美國本土產能的政策利多 (232 關稅、BIS 規則) 屬於偏多的基本面支撐。整體而言, 目前消息面的負面權重高於正面, 但多數負面因素已部分反映於股價 (接近 52 週低點 USD 34.05 上方約 18%)。資料缺口 (yfinance 新聞不可用、TIKR 無法開啟、Mubadala 出售未能證實) 使此判斷的信心度降低。本報告不提供交易建議。

## 資料缺口與可信度註記

- yfinance 新聞端點 (`pipeline/tools/yf GFS news --limit 30`) 因 Yahoo 主機被 proxy 拒絕 (403) 而失敗, 公司層級新聞僅能依 WebSearch 結果。
- 價格資料來自 yfinance info cache, 實際時點約為 2026-12-18 收盤; WebSearch 的其他價格數字 (USD 36.91、38.67、34.42 等) 日期不一、互相矛盾, 未採用。
- Mubadala 出售 22M 股一事僅見於 TIKR 摘要, 原文無法開啟, 未驗證。
- 分析師目標價因來源與日期不一致, 僅作區間參考。
- PE 因 TTM EPS (0.35) 偏低, trailingPE 114.6 失真, 判讀以 forward PE 15.5 為準。

## 資料來源

- [Finviz — GFS USD 300M CHIPS photonics award (2026-12-09)](https://finviz.com/news/431720/globalfoundries-and-us-department-of-commerce-finalize-300-million-rd-award-to-advance-american-silicon-photonics-leadership)
- [Finviz — GFS 55nm BCD platforms (2026-12-03)](https://finviz.com/news/429718/globalfoundries-expands-industry-leading-bcd-portfolio-with-new-high-density-high-efficiency-platforms-for-intelligent-power-and-mixed-signal-systems)
- [TechPowerUp — GFS Q3 2026 results (2026-11-05)](https://www.techpowerup.com/354513/globalfoundries-reports-third-quarter-2026-financial-results)
- [Federal Reserve — December 9, 2026 monetary policy release](https://federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- [Greenleaf Trust — FOMC update, two hikes signaled for 2027](https://greenleaftrust.com/news/fomc-update-unanimous-raise-two-hikes-signaled-for-2027/)
- [TrendForce — Q3 2026 top-ten foundry revenue (2026-12-10)](https://www.trendforce.com/presscenter/news/20261210-13349.html)
- [TechPowerUp — Global top ten foundry revenue 3Q26](https://www.techpowerup.com/355673/global-top-ten-foundry-revenue-rises-13-9-qoq-in-3q26)
- [Gibson Dunn — Section 232 semiconductor tariffs and BIS export licensing](https://www.gibsondunn.com/trump-administration-new-tariffs-on-and-export-licensing-requirements-for-advanced-semiconductors-create-challenging-new-cross-currents-new-opportunities-for-us-manufacturers/)
- [SEMI — Global Policy Brief Nov 2026](https://www.semi.org/en/semi-global-policy-brief-nov-2026)
- [Benzinga — GFS quote and analyst data (price targets, Nov 2026 cuts)](https://www.benzinga.com/stock/GFS)
- [Simply Wall St — GFS analyst target updates](https://simplywall.st/community/narratives/us/semiconductors/nasdaq-gfs/globalfoundries/lgcb89wt-secular-trends-will-transform-chip-demand-in-automotive-and-iot/updates/6-analysts-have-trimmed-their-price-target-on-globalfoundries)
- [TIKR — GFS down 61% from May high (未能開啟, 僅依搜尋摘要)](https://www.tikr.com/blog/globalfoundries-is-down-60-from-its-may-high-will-34-hold)
- [Crypto Briefing — TSMC/Samsung halt to China 16/14nm (未驗證, 未採用)](https://cryptobriefing.com/us-export-controls-chip-orders-china-foundries/)

NEWS REPORT COMPLETE
