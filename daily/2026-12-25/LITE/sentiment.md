# Sentiment — LITE as of 2026-12-25

資料來源說明：本次僅使用 WebSearch 與 pipeline/tools/yf。Reddit 搜尋因網域存取被拒（API 400，domain not accessible）而軟失敗，未重試；StockTwits 直接 WebFetch 依任務範圍未執行，僅以 WebSearch 摘要代替。X 無獨立資料。

## Analyst consensus

rec_summary（yf）當前：**3 Strong Buy / 17 Buy / 5 Hold / 0 Sell / 0 Strong Sell**（共 25 家）。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 當期 (0m) | 3 | 17 | 5 | 0 | 25 |
| -1m | 3 | 17 | 6 | 0 | 26 |
| -2m | 5 | 18 | 5 | 0 | 28 |
| -3m | 5 | 18 | 4 | 0 | 27 |

- 三個月趨勢：買入類（Strong Buy + Buy）由 23 降至 20，Hold 由 4 升至 5，合計覆蓋家數由 27 降至 25。評級未出現 Sell，但偏多家數有小幅降溫。
- Recent moves：yf 的 recommendations 僅回傳彙總計數，沒有逐家券商的升降評等明細，個別升降級 DATA_UNAVAILABLE。
- 目標價變動：yf 未提供，DATA_UNAVAILABLE。WebSearch 摘要僅有未標日期的零散片段（Rosenblatt 維持 Buy；JPMorgan Overweight 目標價 $350；Morgan Stanley Equal Weight 目標價 $304，其摘要中的 Stocktwits 文章標示為 2025 年 12 月，屬舊資料，不納入現況）。
- 來源不一致：Barchart 摘要稱 22 家分析師（15 Strong Buy / 2 Moderate Buy / 5 Hold），與 yf 的 25 家計數不同，兩者口徑未能對齊，以 yf 為準。

## Retail social

- Reddit：WebSearch 限定 reddit.com 被拒（軟失敗），無法取得 r/wallstreetbets 或 r/stocks 的討論樣本與情緒傾向，本節 DATA_UNAVAILABLE。
- StockTwits / X（僅 WebSearch 摘要，多數文章未標日期）：
  - 多篇 StockTwits 文章呈現「retail bullish」的快照，常見於股價大漲或財報後的文章，例如「Retail Is Bullish」「Retail Only Gets More Bullish」之類標題。
  - 另有快照顯示散戶情緒 bearish，訊息量偏低，時間點不明。
  - 摘要者的結論是情緒在多空間擺盪，無法得出當下單一讀數，最近一筆找到的快照為 bearish，但日期不明。
  - AltIndex 聚合分數 85/100（偏多）；其 Reddit 單獨讀數 70/100 中性，且 Reddit 提及量近乎為零（未標日期）。
- 聲量（buzz volume）：無可靠的提及次數，僅能定性判斷為中等，以 StockTwits 文章數量而言仍有持續曝光，但無法與常態比較，標示為低信心。
- 代表性散戶觀點（引用 ≤15 字）：「sell-the-news」式的財報後回檔解讀，以及「room to run」的分析師支持論。
- 主要主題（Themes）：
  1. AI 光通訊／資料中心需求是主要多方論點（與 Morgan Stanley、Barclays 偏多的 AI optics 敘事相關）。
  2. 估值偏高是主要空方論點（Zacks 摘要給出 Value Score F、評為高估；Morgan Stanley 警告估值可能抑制 2026 年 AI 成長）。
  3. 財報後的 sell-the-news 與回檔買點之爭。
  4. 未經證實的併購傳聞：某一篇 WebSearch 摘要提到 Marvell 於 2026 年 11 月宣布以全股票交易收購 Lumentum（隱含企業價值 $115B）。此訊息僅出現在單一來源，無法交叉確認，本報告不採信，須獨立查證後才能納入判斷。

## Insider activity

以 2026-06-25 至 2026-12-25 為 6 個月窗口，單位 USD M（yf 原始值為 USD，已換算）。

| 類別 | 筆數 | 金額 (USD M) |
|---|---|---|
| 公開市場買入 (open-market buy) | 0 | 0.0 |
| 公開市場賣出 (sale) | 22 | 約 66.8 |
| 股票獎勵／授予 (grant，非現金買入，不計入淨額) | 多筆 | 0 (成本價 0) |

**Net 6mo：$0 buys / 約 $66.8M sells（淨賣出約 $66.8M）。**

手算檢核：Retort 38,663 股 × 約 $851（成交區間 842.22–860.05 中值）≈ $32.9M，與 yf 記載 $32.96M 相符。

Notable：
- Vincent D. Retort（Officer）2026-08-25 賣出 38,663 股，約 $32.96M，為窗口內最大單筆；同月 08-18 至 08-20 另有多筆約 $1.2M–$2.9M 的賣出。
- Jae Kim（General Counsel）2026-08-25 賣出 12,000 股，約 $10.23M。
- Wupen Yuen（Officer / President，yf 歷史記錄中曾列 President）自 2026-08 至 2026-11 多次賣出，單筆約 $0.5M–$1.7M，為賣出筆數最多的內部人。
- Michael E. Hurlston（CEO）2026-08-27 賣出 548 股（約 $0.53M），2026-11-17 賣出 548 股（約 $0.31M）；另 2026-12-21 有 187,253 股的股票獎勵（授予，非買入）。
- 董事多為授予，零星賣出：Isaac Harris（2026-06-02 賣出約 $1.42M）、Ian Small（2026-05 出現，窗口外）、Brian Lillie（窗口外）。Paul Lundstrom（2026-11-18 賣出約 $0.58M）。
- 注意：Retort、Kim、Hurlston 在 2026-08-17 至 08-25 前後同時有大量股票獎勵（授予）與賣出，可能與歸屬後的賣出覆蓋稅款或既定計畫有關，yf 未標示 10b5-1 計畫，無法確認，本報告不作推論。
- 股價背景（取自成交價）：2026-08 至 09 約 $820–$990；2026-11 約 $447–$579，顯示窗口內股價區間大幅下移。

## Ownership shifts

- 機構持股比例：95.08%（institutionsFloatPercentHeld 95.41%），機構家數 2,013。
- 內部人持股：0.35%。
- 趨勢：yf 僅提供單一快照，無歷史期間比較，機構持股集中度的變化趨勢 DATA_UNAVAILABLE。

## Net sentiment score

- Composite：**中性（neutral），信心：低-中**。
  - 分析師：偏多（20/25 為買入類，0 Sell），信心中-高；但三個月內偏多家數略降。
  - 內部人：明顯偏空（6 個月淨賣出約 $66.8M，0 筆公開市場買入），信心中。
  - 散戶：多空分歧，快照多數未標日期，信心低。
- Divergence flag：**是（低信心）**。分析師偏多，而內部人大量賣出，且最近找到的 StockTwits 快照為 bearish，散戶與分析師的傾向相反。散戶 bearish 的證據時效不足，因此信心低。
- 資料缺口：Reddit（網域被拒）、yf 的逐家評等與目標價變動、機構持股趨勢、可靠的提及量基準。
- 本報告僅描述情緒，不構成交易建議。

SENTIMENT REPORT COMPLETE
