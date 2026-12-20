# News — ANT as of 2026-12-21

**標的辨識**: `pipeline/tools/yf ANT info` 回傳 `symbol=ANT`、`shortName=Anthropic, PBC`、`exchange=NMS` (Nasdaq)、`sector=Technology`、`industry=Software - Application`。本報告標的為 **Anthropic, PBC (Nasdaq: ANT)**，不是 Ant International，也不是 Antero Resources (AR)。

**資料限制**: yfinance news 端點被 proxy 擋下 (403)，本次新聞全部改用 WebSearch 取得，多數來自新聞聚合站與分析機構文章，未逐一核對原始公告或 SEC 文件。價格與市值數字在不同來源間有明顯落差，已標註。

## Top company-specific headlines (last 14d)

單位: 股價 USD；市值 USD B；營收 USD B。

- 2026-12-08 — Anthropic 使用政策新增禁止以 Claude 開發針對廣泛使用密碼學的新攻擊，並於 Opus 5.5 / Fable 5.2 / Mythos 5.2 上線過濾器 (Anthropic newsroom 與 rttnews 彙整)。Impact: neutral。偏向治理與安全定位，短期財務影響有限。
- 2026-12-09 — 推出 Claude Messages API 與 Claude Managed Agents 的 async tools，讓代理在慢速工具呼叫時持續運作 (Anthropic newsroom 彙整)。Impact: bullish。強化企業代理產品力，屬產品面正向訊號。
- 2026-12-14 — 推出 Claude Partner Network 轉售計畫，首發日本與韓國，共 9 家夥伴含 Samsung SDS、LG CNS、NEC、Nomura Research Institute (聚合站報導)。Impact: bullish。通路擴張，利於海外企業營收。
- 2026-12-15 — 與 Macquarie Technology 簽訂 Sydney IC3 SuperWest 15 年租約，獨家承租 55MW 資料中心 (opentools.ai 彙整)。Impact: neutral to bullish。算力容量擴張，但屬長期資本承諾。
- 2026-12-15 — IPO 鎖定期首次解鎖，約 3.03 億股 (Class A 約 1.74 億、Class N 約 1.29 億) (tikr、finimize 引用招股書條款)。Impact: bearish。供給增加壓力，但解鎖不等於賣出，實際影響需看持有人行為與成交量。
- 2026-12-16 — 美國四州聯手控告 OpenAI、Anthropic、Google、Meta、SpaceX 及四家中國 AI 公司，要求聯邦法院暫停訓練與發布新高風險 AI，直到獨立監督機構確認安全 (聚合站報導)。Impact: bearish。監管與訴訟風險上升，但屬州層級訴訟，實際禁令可能性待觀察。
- 2026-12-15 — Anthropic、OpenAI、Meta 聯合封鎖 Skala 相關帳號，該組織利用 Claude、Codex 與社群廣告在約 20 國以假獎金誘騙求職者 (聚合站報導)。Impact: neutral。濫用防制案例，聲譽面影響小。
- 2026-12-14 (ATH) — 股價創 IPO 後新高 $131.18 (cryptobriefing 報導，日期來源不一)。Impact: neutral，屬價格動能資訊，已在上方股價區段反映。

**IPO 與上市基本資訊 (公司層級)**
- IPO 定價與首日交易日期來源不一: 一類說法為 $83/股、2026-11-18 定價、11-19 開始交易；另一類為 $70–78 價區間、11-19 交易。以 Nasdaq 上市事實為準，定價細節未核對原始 S-1。
- 最近價格: 多方報導 12-14 高點 $131.18、12-16 約 $131.40，另一頁面標示 $137.50 但無日期，12-19/12-20 收盤價未取得。
- yfinance info 市值 2,072.8B USD (約 $2.07T)，但以 `sharesOutstanding` 7.73B 股 × 約 $131 反推僅約 $1.0T，兩者相差約 2 倍，可能是 Class A/N 股數口徑不同，本報告不採用 yf 市值，僅作記錄。
- 其他來源給 12-18 市值約 $1.84–1.96T，與上述亦不完全一致。
- yfinance info 的 `totalRevenue` 為 35.28B USD (trailing 口徑)。前期報導提到 2026 年 Q2 營收約 $10.9B，並可能為首個營業獲利季，數據與 35.28B 年化口徑大致相容，但未取得官方 10-Q。

## Sector macro

- 2026-11 (聚合站與律所分析，生效日 11-16 或 11-19 不一) — BIS 發布 interim final rule，將 AI 晶片規範延伸至租用與資料中心層級，對服務 D:5 / 中國總部客戶、TPP 超過 12,000,000 的資料中心需取得許可，並正式廢止 Biden 時期 AI Diffusion Rule。既有營運者約 90 天合規期，實務截止日約 2027-02-17。Impact on 技術/AI 基礎建設: 雲端與算力租賃成本與客戶結構可能受影響，對 ANT 的算力供應與海外客戶銷售構成合規成本。細節須以 Federal Register 原文核對。
- 2026-12 (國會) — 眾議院外委會指出 2025-12 至 2026-05 美國核准 879,000 顆 Nvidia 與 AMD 晶片出口至中國企業；議員要求更嚴格的晶片追蹤。Impact on AI 供應鏈: 偏向收緊出口管制方向，對硬體供應商為負面，對 AI 軟體公司為間接不確定。
- 2026-12-16 州級 AI 訴訟 (見上方公司區段) — 監管風險擴散至模型訓練與發布，屬 AI 產業共同風險。

## Peer signals

- NVDA — 在 IPO 前私募認購 $10B ANT 股份，依 12-04 收盤 $126.00 估算約 $15.2B (第三方計算，非公司揭露)。與 ANT 股價連動，ANT 上行會帶動 NVDA 持有價值增加。另受上述 BIS 規則影響。
- AMZN — 持有約 14.7% (招股書)，約 19.2 億股 Class N，12-18 估值約 $277B (fourweekmba，單日快照)，11-24 低點約 $159B。另有 2026 年追加投資最多 $25B 並綁定 10 年雲端承諾 (thenextweb 報導)。ANT 股價為 AMZN 財務報表重要變數。
- GOOGL — 持有約 13.7%，Amazon 與 Google 合計近 30%。12-末市值未取得確切數字。
- OpenAI — 私人公司，無 ticker。12-16 與 ANT 同列州級訴訟被告。
- 其他: 12-21 同日 CoreWeave 被移出 Nasdaq-100 (tikr 報導)，指數資金流向互相牽動。

## Forward calendar (next 14d)

- 2026-12-21 (當日) — ANT 於開盤前納入 Nasdaq-100 (Fast Entry 條款，Nasdaq 12-03 公告)。被動基金需買入，JPMorgan 估計指數相關需求約 $12.7B–19B (不同分析師數字不一)。Expected impact: 短期偏多，但事件多已被定價，之後可能回吐。部分來源寫 12-18，但 Nasdaq 公告以 12-21 為準。
- 2026-12 下旬至 2027-01 — 年底前後交易量偏薄，波動放大風險。FOMC、CPI 等總經排程本次未查證，不列具體日期。
- 2027-02-17 (附近) — BIS 規則既有營運者合規期限，屬較遠期事件。
- 2027 初 (未確認) — Anthropic 首份財報 (預期涵蓋 FY2026 Q4 與全年)，日期未公告；CoinCodex 估計 2027-03-03 僅為推估，不採用。10-K 法定期限約 2027-03-31。
- 大型鎖定期解除 — JPMorgan 分析師認為最大規模解禁會在 FY2026 財報公布後發生，時間待確認。

## Net read

淨新聞傾向為 **mixed，偏多頭基本面、偏空供給與監管面，整體幅度中等**。正向來自產品與通路 (async tools、Partner Network 日本韓國首發、Sydney 算力租約) 與 12-21 Nasdaq-100 納入帶來的被動買盤。負向來自 12-15 首次鎖定期解除約 3.03 億股的供給壓力、12-16 四州訴訟要求暫停新高風險 AI 訓練，以及 BIS 資料中心層級出口規則的合規成本。市場資訊的主要矛盾在於: 指數買盤 (約 $12.7B–19B) 與鎖定期供給 (約 3.03 億股，以 12-18 價格約 $130 計約 $39B 名目價值) 規模相近，短期方向取決於解禁後的實際出貨速度。估值口徑 (yf 市值 $2.07T 與股數反推約 $1.0T) 與 IPO 價格資訊存在不一致，需在下游報告核對。本報告不含交易建議。

## 來源 (WebSearch)

- Anthropic newsroom 彙整: https://www.anthropic.com/news?hl=en-IN
- rttnews 網安防護: https://www.rttnews.com/3721709/anthropic-expands-cybersecurity-safeguards-over-hacking-fears.aspx?type=ts
- opentools.ai 產品與租約彙整: https://opentools.ai/news/anthropic-sydney-data-center-macquarie-ic3-superwest-15-year-lease-55mw-explained
- Nasdaq-100 納入與鎖定期: https://www.tikr.com/blog/anthropic-is-headed-for-the-nasdaq-100-as-coreweave-gets-cut-can-index-buying-offset-its-lock-up-expiries
- Nasdaq-100 12-21 公告: https://fourweekmba.com/ai-anthropic-to-join-the-nasdaq-100-on-21-dec-nasdaq-says/
- 鎖定期條款與需求估計: https://finimize.com/content/anthropics-lockup-expiry-puts-its-hot-ipo-to-the-test
- 股價動態: https://cryptobriefing.com/anthropic-shares-new-post-ipo-record-high/
- 財報時程: https://coincodex.com/stock/ANT/earnings/ (僅供參考，未採用其 EPS 預估)
- 州級訴訟 (聚合): 見 WebSearch "Anthropic news December 2026" 彙整
- BIS 出口規則: https://www.kslaw.com/insights/articles/bis-issues-interim-final-rule-addressing-remote-access-to-american-super-intelligence-technology
- 股權結構 (Amazon/Google): https://techcrunch.com/2026/11/17/amazon-and-google-will-together-own-nearly-30-of-anthropic-after-its-ipo/
- NVDA 持股估算: https://fourweekmba.com/ai-google-and-nvidias-10b-anthropic-stakes-now-worth-15-2b/

NEWS REPORT COMPLETE
