# Sentiment — FCX as of 2026-12-25

資料說明: 本次執行日為 2026-12-24，as-of 日期為 2026-12-25，故 12-25 當日資料不存在，本報告所有資料皆截至 2026-12-24 前可得的來源。2026-12-25 之後的資料一律視為未知。yf 的 Yahoo 端點 (guce / query2 / fc.yahoo.com / query1) 經 proxy 回 403，analyst、insider、holders 數據來自 repo cache (`prices/yf/FCX.json`，`_refreshed_at` 2026-12-24T13:45 UTC)。Reddit 與 StockTwits 經 proxy 封鎖，散戶社群面以 WebSearch 替代，未找到散戶原文。

## Analyst consensus

rec_summary 目前 (0m) 共 23 位分析師 (cache 與即時 CLI 輸出一致):

| 期間 | strongBuy | buy | hold | sell | strongSell | 合計 | 買進類 (SB+B) | 賣出類 (S+SS) |
|---|---|---|---|---|---|---|---|---|
| 0m (目前) | 7 | 11 | 4 | 0 | 1 | 23 | 18 | 1 |
| -1m | 6 | 12 | 4 | 0 | 1 | 23 | 18 | 1 |
| -2m | 6 | 12 | 4 | 1 | 0 | 23 | 18 | 1 |
| -3m | 6 | 12 | 4 | 1 | 0 | 23 | 18 | 1 |

Recent moves: 四個月結構幾乎不變，買進類維持 18 家，持有 4 家，賣出類 1 家。-1m 至 0m 唯一變化是賣出類的評等從 sell 轉為 strongSell (家數不變)，屬於評等強度微調，不是方向轉換。yf 的 recommendations 只提供彙總計數，沒有個別機構的升降評等明細，因此「哪家機構升評 / 降評」為 DATA_UNAVAILABLE。

Target price 變動: DATA_UNAVAILABLE (yf 工具未提供目標價欄位)。

勘誤: 上一版 (2026-12-18) 的 0m 列把 sell 與 strongSell 欄位讀反，本次以原始 rec_summary 為準，應為 sell 0 / strongSell 1。賣出類總數不變，不影響結論。

網路來源 (日期不一，非當日快照，僅供參考，未與 rec_summary 合併):
- 一則 WebSearch 摘要稱 "Moderate Buy"，共 21 位分析師；另一則稱 9 家買進、0 家賣出 (Quiver)。兩者未註明日期。
- StockAnalysis 預測頁 (2026-05) 稱 15 位分析師共識 "Strong Buy"，平均目標價約 $60.73，數據已過時。
- 2026-12-18 版引用之 Investing.com 平均目標價約 $70.93，MarketBeat 約 $57.60，來源間差距大，無法合併。
- Zacks 一則文章的評等為 Hold，forward P/E 約 28.07X，高於產業平均。

## Retail social

- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 JSON 端點被 proxy 封鎖，依規則未重試。WebSearch 亦未找到 FCX 相關 Reddit 討論串。
- StockTwits: DATA_UNAVAILABLE (未查詢)。
- X / 新聞與論壇聊天: WebSearch 結果以專業分析與財經媒體為主，未找到可歸於散戶的原文。提及量 (buzz volume) 無法與常態比較，為 DATA_UNAVAILABLE。
- Themes (由媒體與分析文章歸納，非散戶原文):
  - 多方: 銅供給受限與長期需求面、Grasberg 礦區對獲利的影響與金價曝險、盈餘連續超預期 (WebSearch 摘要稱過去四季皆超過共識)。
  - 空方 / 保留: 估值偏高 (forward P/E 高於產業)、Grasberg 事故後產量與成本指引下修、銅價短線波動與美元走強的壓力。
  - 技術面: 有來源提到動能偏弱、可能先回測再續漲 (單一來源，時間不明)。
- 時效提醒: WebSearch 最新可辨識的價格資料為 2026-11-07 (Trefis 約 $59.42)，未找到 2026-12 的散戶或媒體情緒文章。

## Insider activity

視窗: 2026-06-25 至 2026-12-25 (以 yf insider 紀錄計算，公開市場交易以 Sale / Purchase 為準，Grant 與 Gift 另列)。

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-07-30 | HIGGINS STEPHEN T | Officer | 賣出 @ $63.00 | 7,550 | 0.48 |
| 2026-08-05 | HIGGINS STEPHEN T | Officer | 賣出 @ $69.50 | 14,277 | 0.99 |
| 2026-08-05 | MIKES ELLIE L. | Officer | 賣出 @ $70.00 | 4,773 | 0.33 |
| 2026-08-25 | CURRAULT DOUGLAS NICHOLAS II | General Counsel | 選擇權行使後賣出 @ $78.56 | 80,000 | 6.28 |
| 2026-08-27 | KENNARD LYDIA H | Director | 賣出 @ $79.11 | 3,798 | 0.30 |

Net 6mo: 公開市場買進 $0.00M，賣出合計 $8.39M，淨賣出 $8.39M (5 筆賣出)。
- 驗算: 股數 × 價格 ≈ 金額。例如 Currault 80,000 × $78.56 ≈ $6.28M，與原始 Value 6,284,464 相符；加總 0.48 + 0.99 + 0.33 + 6.28 + 0.30 = 8.38，與原始加總 8,386,947 美元一致 (四捨五入差)。
- Currault 同日另有 80,000 股的 derivative 行使 (行使價 $12.04–$28.14，金額約 $1.20M)，該賣出與行使相關，不宜直接解讀為純粹看空。
- 非市場交易: 董事 / 高階主管的定期股票獎勵 (Stephens、Grant 每季約 $20–34K；2026-06-01 各董事 2,800 股零價授予；2026-02-09 CEO Quirk 179,500 股與 Chairman Adkerson 275,625 股之年度授予) 屬薪酬性質，不計入買賣；Adkerson 2026-11-27 之 2,253 股為贈與 ($0)。
- 職位別: CEO (QUIRK KATHLEEN L.) 在視窗內無公開市場交易；CFO (ROBERTSON MAREE E) 最近一筆賣出為 2026-02-13 ($2.99M，視窗外)；董事長 ADKERSON RICHARD C 視窗內無賣出；賣出者以 Officer / General Counsel / 董事為主。
- 目前 FCX 最新收盤價在本次資料中為 DATA_UNAVAILABLE，無法計算賣出價相對現價的折溢價。

## Ownership shifts

- insidersPercentHeld: 0.72%
- institutionsPercentHeld: 89.1% (float 佔比 89.8%)
- institutionsCount: 2,659
- 前幾大機構 (13F 報告日 2026-09-30): BlackRock 8.51% (較前期 +0.18 pct)、Vanguard 6.55% (+0.09 pct)、Fisher Asset Management 4.75% (+1.78 pct)、State Street 4.59% (-0.97 pct)、Capital Research Global Investors 3.21% (+10.86%)、Franklin Templeton 2.66% (+2.07 pct)、Geode 2.30% (+1.16 pct)、Bank of America 2.23% (-12.08%)。
- 趨勢: 單一時點快照，只能看到單季持股變動，無法判斷多季趨勢 (完整趨勢為 DATA_UNAVAILABLE)。以單季看，前八大中增持者多於減持者，機構集中度維持高位。

## Net sentiment score

Composite: 偏多 (leaning bullish)，信心度低至中。
- 分析師面: 偏多。18 買進類 / 4 持有 / 1 賣出類，四個月結構穩定，未見明顯轉向。
- 內部人面: 偏空。6 個月公開市場淨賣出 $8.39M，全部為賣出、無公開市場買進；但其中 $6.28M 與選擇權行使同日發生，且 CEO、董事長在視窗內無賣出，解讀需保留。
- 機構面: 中性偏多。機構持股 89% 且單季多數前十大機構增持，但時點資料單一。
- 散戶面: DATA_UNAVAILABLE，未納入計分。
- 信心度下調原因: 散戶資料完全缺失、yf 數據來自 repo cache (非即時)、目標價來源分歧、WebSearch 未找到 2026-12 的媒體情緒文章。

Divergence flag: 無法判定 (DATA_UNAVAILABLE)。散戶 tilt 缺失，無法比較散戶與分析師方向是否相反。
- 補充: 分析師面 (偏多) 與內部人面 (淨賣出) 方向不一致。這不是散戶與分析師的背離，但值得後續 Phase 追蹤；內部人賣出多集中在 2026-07 至 08 的 $63–79 區間。

SENTIMENT REPORT COMPLETE
