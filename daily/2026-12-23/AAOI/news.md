# News — AAOI as of 2026-12-23

> 資料限制 (必讀)
> - `pipeline/tools/yf AAOI news` 於本次執行被 proxy 以 HTTP 403 拒絕 (query2.finance.yahoo.com), 無法取得 yfinance 新聞列表。本報告改以 WebSearch 為主要來源。
> - 多數搜尋結果日期不明或彼此矛盾, 下列每則均標註日期可信度: 「已確認」指來源明確標日期; 「待確認」指僅來自搜尋摘要, 未取得原文。
> - 價格與估值以 `pipeline/tools/yf AAOI info` 快照為準 (cached 2026-12-22 13:53 UTC)。未納入 2026-12-23 盤中資料。

## 股價與基本面快照 (yf info, USD)

| 項目 | 數值 | 備註 |
|---|---|---|
| 最近價 (regularMarketPrice) | 34.40 USD | 前收 35.40, 日變動約 -2.8% |
| 日內區間 | 33.81 – 35.38 USD | |
| 52 週區間 | 30.06 – 233.67 USD | 現價接近 52 週低點 |
| 50D / 200D 均線 | 53.71 / 112.36 USD | 現價低於兩條均線 |
| Market cap | 3.12B USD | 流通股約 90.77M 股 |
| Enterprise value | 2.87B USD | |
| TTM 營收 | 0.747B USD | yf 欄位 revenueGrowth 127.5% |
| 毛利率 / 營業利益率 | 28.8% / -6.8% | |
| TTM 淨利 / EPS | -0.033B USD / -0.37 USD | 換算檢核: -0.37 × 90.77M ≈ -0.034B, 與淨利吻合 |
| Forward EPS / Forward P/E | 3.50 USD / 9.8x | 依分析師預估, 不確定性高 |
| 現金 / 總負債 | 0.605B / 0.350B USD | |
| 做空 | 約 20.2M 股, 約 23% 流通股 | short ratio 1.33 天 |
| Beta | 4.11 | 對大盤與板塊敏感度極高 |
| 分析師目標價 (6 位) | 均值 97 / 中位 107.5 / 低 37 / 高 165 USD | 目標價普遍高於現價, 可能未及時調整 |

資料異常備註:
- yf 欄位 freeCashflow (-1.31B USD) 與 operatingCashflow (-0.106B USD) 差距異常, 不採信, 需以 10-Q 核對。
- fulldayPrice 31.94 USD (-7.15%) 與 regularMarketPrice 34.40 USD 不一致, 疑為盤前或盤後快照, 本報告以 34.40 為準。
- 其他來源報價與本快照不一致: Trefis 報 12/3 約 $42.7 (市值約 3.9B); Simply Wall St 報 $59.27 (市值約 5.8B, 無日期); 8/24 報導收於 $107.63。市值數字在不同來源間相差近一倍, 使用前請以即時報價核對。

## Top company-specific headlines (last 14d)

- 2026-12-15 (待確認, 僅摘要) — Piper Sandler 首次給予 Overweight 評等, 目標價 $45 (Webull / 24/7 Wall St 摘要)。Impact: bullish。外資首評買進, 但 $45 目標價仍高於現價約 31%, 屬有限的支撐性訊號。
- 2026-12-09 (已確認, 公司公告) — 公司將參加 Raymond James TMT & Consumer Conference, CFO Stefan Murry 出席簡報 (WebSearch 摘要)。Impact: neutral。例行投資人溝通, 未見具體數字揭露。
- 2026-12-10 前後 (日期待確認, StockStory 摘要) — AAOI 與多檔 AI 相關股同步下跌, 原文未指出公司專屬原因。Impact: bearish。屬板塊情緒拖累, 非公司基本面事件。
- 2026-12 上旬至中旬 (日期不明, TIKR / 24/7 Wall St 摘要) — 一則報導指股價來到約 $30.43, 單日約 -8%, 近一個月跌幅約 39%。Impact: bearish。股價動能極弱, 接近 52 週低點 $30.06。
- 2026-11 (待確認, WebSearch 摘要) — 公司公告與 Tier-1 hyperscale 資料中心客戶簽署多年期協議, 涵蓋 800G 收發器與雷射二極體, 期間約 2026-12 至 2030-12。Impact: bullish (若屬實)。這是本期最具基本面意義的正面訊號, 但在股價持續下跌下, 市場似乎未給予明顯溢價。需取得原始新聞稿確認金額與客戶名稱。
- 2026-11-17 收盤後 (待確認, 摘要) — 揭露最多 $550M 股票銷售安排 (Raymond James、Needham), 分析師提出稀釋疑慮 (WebSearch 摘要)。Impact: bearish。
- 2026-11-04 至 11-05 (已確認日期範圍, yf earningsTimestamp 約 2026-11-04) — Q3 2026 財報: 一則摘要稱 EPS 優於預期、營收低於預期, 公司強調 AI 資料中心需求。Impact: mixed。具體營收與指引數字未取得, 無法精確判斷。
- 2026-10-14 (已確認, 247wallst) — AI 資金疑慮引發光學股賣壓, AAOI 單日約 -9%, 無公司專屬新聞。Impact: bearish (板塊)。
- 2026-10-05 (已確認, 公司新聞稿摘要) — 公司宣布完成先前揭露之 $600M at-the-market (ATM) 股權發行計畫。Impact: mixed-to-bearish。稀釋已實際發生, 但公司表示有助強化資產負債表。實際售出股數與淨收入未取得。
- 2026-08-21 (已確認, 8-K 日期, 背景超出 14 天) — 簽署 $600M ATM 股權分配協議 (Raymond James、Needham, 手續費上限 2%)。8/24 股價下跌約 12–14% (fool.com、247wallst 8/24 報導)。Impact: bearish。2026 年內已多次發行 ATM, 各來源對金額說法不一, 合計稀釋規模需以 SEC 文件核對。

## Sector macro

- 2026-12-09 (已確認, federalreserve.gov) — FOMC 升息 25 bp 至 4.00–4.25% (投票 12-0), 聯準會主席 Kevin Warsh 主持記者會。聯準會稱經濟活動擴張強勁、通膨仍高。市場據報計價 2027 年再升息兩次。Impact on 光學/AI 基礎建設: bearish。AAOI beta 4.1、依賴股權融資與債務 (總負債 0.35B USD), 利率上行提高融資成本並壓低高估值成長股的倍數。
- 2026-08-05 起報導, 最新 2026-11-23 (ITIF 分析, 待確認原始規則) — 美國政府研議禁止新 Chinese optical transceiver 型號進口, 由 FCC 執行, 原定 2026 年底前落地。中國大陸廠商約佔全球光模組出貨量三分之二, 數據中心端 800G/1.6T 轉換可能因此延遲數季 (Counterpoint 估計)。Impact on AAOI: 雙向。若限制落地, 非中國產能與美國本土供應商有替代空間; 但 AAOI 業務區域涵蓋中國與台灣, 若自中國供應鏈進貨或在中國生產, 也可能受影響。規則是否定案、生效日與範圍未確認。
- 2026 年上半年 (日期不明, Yole / Light Counting 摘要) — 800G 光模組進入放量高峰, 1.6T 自樣品轉為營收。Innolight 2025 年營收年增約 61%。Impact on AAOI: 板塊需求中性偏多, 但 1.6T 份額集中於頭部中國廠商 (Yole 估計 Innolight 1.6T 份額約 50–60%), AAOI 面臨份額壓力。
- 2026 (日期不明, BofA Tal Liani 摘要) — 光傳輸市場 2026 與 2027 年預估各成長約 10%, 市場稱 AI 驅動的 "supercycle"。Impact: 中性偏多, 成長幅度低於 2025 年的爆發式擴張。

## Peer signals

- LITE (Lumentum) — 與 NVIDIA 簽署多年期策略承諾 (日期不明); 光路交換機 backlog 超過 $400M; FQ1 2027 營收指引中點年增超過 130% (以上皆來自日期不明的摘要); 另有待完成的 Marvell 收購案。同業營收動能強, 但摘要指出同期 AAOI 月跌約 27%, 顯示 AAOI 相對弱勢。
- COHR (Coherent) — 同樣與 NVIDIA 簽署多年期承諾 (日期不明); 2026 年 6 月獲美國 CHIPS 意向書, 最高 $50M 補助, 用於本土產能。同業在美國本土擴產, 與 AAOI 的德州佈局有重疊, 競爭與政策受益並存。
- Innolight (中國, 同業主要對手) — 1.6T 份額估計 50–60%, 2025 年營收年增約 61%。直接搶佔 AAOI 在 800G / 1.6T 的訂單空間。若美國限制中國光模組進口, 短期對 Innolight 不利, 理論上有利 AAOI, 但取決於 FCC 最終規則。
- 光學板塊日內漲跌 (日期不明, Yahoo 摘要) — 一則報導描述 COHR 單日 +16%、LITE +13%、AAOI +8% 的同步上漲, 顯示板塊資金輪動幅度大, AAOI 的 beta 反應最為劇烈。

## Forward calendar (next 14d, 2026-12-23 至 2027-01-06)

- 2026-12-24 (週四) — 美股預期提前收盤 (以交易所公告為準)。Expected impact: 流動性偏低, 放大小幅消息的價格反應, 中性。
- 2026-12-25 (週五) — 美股休市 (聖誕節)。
- 2026-12-30 (週三, 預估) — FOMC 12 月會議紀要 (依慣例會後約三週公布, 待官方公告確認)。Expected impact: 若措辭偏鷹派, 進一步壓制高 beta 成長股, bearish 偏中性。
- 2026-12-31 — 年度與季末。年末調整、稅損賣出 (tax-loss selling) 可能壓抑年內大跌的標的。Expected impact: bearish 偏中性。
- 2027-01-01 (週五) — 美股休市。
- 不確定時點 — FCC 對中國光收發器進口限制的定案或公告 (原定 2026 年底前)。Expected impact: 高影響, 方向取決於規則範圍。
- 不確定時點 — 公司可能再次公告 ATM 或其他股權發行 (8-K)。Expected impact: bearish, 歷史上每次公告後股價均有顯著下跌。
- 窗口外 (僅供參考) — 下次財報預估約 2027-02-26 (yf earningsTimestamp 為估計值); 下次 FOMC 預估 2027 年 1 月下旬。

## 催化劑總表

| 日期 | 事件 | 類型 | 方向 | 可信度 | 窗口位置 |
|---|---|---|---|---|---|
| 2026-12-15 (待確認) | Piper Sandler 首評 Overweight, PT $45 | 分析師評等 | 偏多 | 中 | 窗口前 |
| 2026-12-09 (已確認) | FOMC 升息 25 bp 至 4.00–4.25% | 總經 | 偏空 | 高 | 窗口前 |
| 2026-12-10 前後 (待確認) | AI 光學股同步下跌, 無公司專屬原因 | 板塊情緒 | 偏空 | 中 | 窗口前 |
| 2026-11 (待確認) | Tier-1 hyperscale 多年期 800G 供應協議 | 客戶合約 | 偏多 | 中低 | 窗口前 |
| 2026-11-17 (待確認) | 最多 $550M 股票銷售安排 | 稀釋 | 偏空 | 中低 | 窗口前 |
| 2026-11-04 至 11-05 | Q3 2026 財報 (EPS 優於、營收低於預期, 摘要) | 財報 | 混合 | 中低 | 窗口前 |
| 2026-10-14 (已確認) | AI 資金疑慮引發光學股賣壓 | 板塊情緒 | 偏空 | 高 | 窗口前 |
| 2026-10-05 (已確認) | 完成 $600M ATM | 稀釋 | 混合偏空 | 中 | 窗口前 |
| 2026-08-21 (已確認) | 簽署 $600M ATM, 8/24 股價 -12% 至 -14% | 稀釋 | 偏空 | 高 | 背景 |
| 2026-08-05 起 (最新 11-23) | 美國擬限制中國光收發器進口 (FCC) | 監管 | 雙向 | 中 | 未定, 窗口內可能落地 |
| 2026-12-24 | 提前收盤, 低流動性 | 市場結構 | 中性 | 高 | 窗口內 |
| 2026-12-30 (預估) | FOMC 會議紀要 | 總經 | 偏中性偏空 | 中 | 窗口內 |
| 2026-12-31 | 年末調整與稅損賣出 | 資金面 | 偏中性偏空 | 中 | 窗口內 |
| 不定期 | 新 ATM 或其他股權發行 | 稀釋 | 偏空 | 中 | 窗口內可能 |
| 2027-02-26 (預估) | 下次財報 | 財報 | 不明 | 低 | 窗口外 |

## Net read

本期新聞整體偏空, 強度中高。公司層面最大的負面因素是 2026 年內多次 ATM 股權發行 (8/21 $600M 起, 後有 11/17 摘要所述的 $550M 安排), 稀釋持續累積, 市場對此反應明確: 8 月股價單日跌 12–14%, 目前股價 34.40 USD 遠低於 50D 與 200D 均線, 且接近 52 週低點 30.06 USD。宏觀面 12 月 9 日 FOMC 轉向升息, 對 beta 4.1 的高估值成長股是直接逆風; 板塊層面 AI 資金疑慮與中國光模組進口限制的不確定性, 進一步增加了方向判斷的難度。正面訊號包括 Tier-1 hyperscaler 多年期 800G 供應協議 (待原文確認)、Piper Sandler 首評 Overweight 與 $45 目標價, 以及同業 LITE、COHR 仍有強勁的 AI 光學需求與 NVIDIA 多年期承諾, 說明產業需求未見崩壞。然而這些正面訊號在股價持續下跌期間未能扭轉趨勢, 顯示市場更關注稀釋與估值風險。需要注意的是, 本報告的多數數字來自摘要而非原文, 且價格與市值來源衝突, 結論應搭配即時報價與 SEC 文件 (8-K、10-Q) 核對。本報告不含交易建議。

**淨情緒: 偏空 (bearish), 強度中高。**

## 主要來源

- yfinance info 快照 (cached 2026-12-22 13:53 UTC)
- Federal Reserve, FOMC statement 2026-12-09: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
- Advisor Perspectives, Fed rate decision 2026-12-09: https://www.advisorperspectives.com/dshort/updates/2026/12/09/feds-interest-rate-decision-december-9-2026?topic=inflation
- 247wallst, 2026-08-24 與 2026-10-14 AAOI 報導: https://247wallst.com/investing/2026/08/24/applied-optoelectronics-sinks-12-on-600m-equity-offering-lumentum-and-coherent-drop-5/ , https://247wallst.com/investing/2026/10/14/applied-optoelectronics-dives-9-as-ai-funding-fears-hit-optical-stocks-coherent-slides-7-lumentum-drops-7/
- Motley Fool, AAOI 2026-08-24: https://fool.com/investing/2026/08/24/why-applied-optoelectronics-stock-dived-by-almost
- Boardroom Alpha, AAOI 8-K 2026-08-21: https://www.boardroomalpha.com/sec/aaoi-8-k-2026-08-21-0001104659-26-099688
- Webull / 24/7 Wall St, Piper Sandler 首評摘要 (待確認): https://www.webull.com/news/16098419093423104
- StockStory, AAOI 同步下跌 (日期待確認): https://stockstory.org/us/stocks/nasdaq/aaoi/news/why-up-down/applied-optoelectronics-credo-technology-group-holding-sandisk-astera-labs-and-teradyne-shares-plummet-what-you-need-to-know
- Bloomberg Law / Free Malaysia Today, 中國 AI 元件禁令 2026-08-05: https://freemalaysiatoday.com/category/business/2026/08/05/us-ban-on-chinese-ai-components-unlikely-to-dent-export-engine
- ITIF, optical transceiver trade restrictions 2026-11-23: https://itif.org/publications/2026/11/23/optical-transceiver-trade-restrictions-won-t-solve-america-s-china-dependency/
- Yole Photonics Market Monitor: https://www.yolegroup.com/product/quarterly-monitor/photonics-market-monitor/
- Light Counting (via comsoc techblog): https://techblog.comsoc.org/?p=1077363
- Zacks, AAOI 800G 與 1.6T 規劃: https://www.zacks.com/stock/news/2881132/aaoi-bets-on-800g-ramp-16t-optics-texas-scale-to-power-ai-growth

NEWS REPORT COMPLETE
