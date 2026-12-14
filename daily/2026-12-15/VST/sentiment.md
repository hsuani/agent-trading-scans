# Sentiment — VST (Vistra Corp) as of 2026-12-15

資料時效說明: 本機 yf 即時來源多數遭 proxy 封鎖 (Yahoo 403)，分析師、內部人、機構持股資料取自 repo 快取 `prices/yf/VST.json` (refreshed 2026-12-14 09:47 UTC)。快取內最新股價為 USD 125.45，為 2026-12-14 快取值，非 2026-12-15 盤中或收盤價。Reddit / StockTwits 直接端點不可用，社群面僅能以 WebSearch 摘要替代。

## Analyst consensus

分析師分布 (rec_summary 0m, 合計 25 家): Strong Buy 4 / Buy 19 / Hold 1 / Sell 0 / Strong Sell 1，即 23 buy / 1 hold / 1 sell。
注意: 快取 `info.numberOfAnalystOpinions` 為 23，與 rec_summary 合計 25 不一致，此處以 rec_summary 為準並標註差異。

近 4 個月趨勢 (buy / hold / sell 合計):
- 約 -3m: 19 / 0 / 1
- 約 -2m: 22 / 0 / 1
- 約 -1m: 23 / 2 / 0
- 約 0m: 23 / 1 / 1

評論: 買進評等由 19 增至 23，持有由 0 增至 2 後回落至 1；Strong Sell 在 -1m 歸零、0m 重現，屬單一家的進出，可能為資料源更新差異，不宜解讀為趨勢。

目標價 (快取 info): 平均 USD 197.49 / 中位數 191 / 最高 270 / 最低 106。以現價 125.45 計，平均目標價隱含約 +57% 上行空間。
WebSearch 來源 (TIKR, 2026-12-09 前後): Jefferies 於 12-08 將目標價上調至 USD 166 並維持 Buy；平均目標價自 3 月高點 USD 234 降至約 197。此與快取平均值吻合。
Recent upgrades / downgrades 逐家明細: DATA_UNAVAILABLE (yf 工具僅提供彙總計數，未提供個別券商評等變動；WebSearch 未找到 12 月內逐家評等異動的可靠來源)。
信用面事件 (WebSearch, Simply Wall St): S&P 於 12-12 將 VST 調升至投資等級 BBB-，展望穩定，伴隨 Comanche Peak 核電廠新購電協議。

業績面 (快取 earnings_dates): 最近一季 (2026-11-09 公布) 調整後 EPS 3.23 vs 預估 2.28，超出 41%；前一季 (2026-08-10) 0.76 vs 1.63，低於預估 53%。下次財報 2027-02-25，預估 EPS 2.25。季度間波動大，分析師共識對單季落差的敏感度需留意。

## Retail social

- Reddit: 直接 JSON 端點 (r/wallstreetbets, r/stocks) 為 DATA_UNAVAILABLE (非 WebFetch 允許範圍，且財經社群站點遭封鎖)。WebSearch 聚合摘要 (Autobound) 顯示近 7 天 Reddit 提及約 8 次、較前 7 天 +100%，標示為中性，並指出一則 r/wallstreetbets 討論。以絕對數量看，討論量偏低，無法與歷史常態比較，故僅能定性為「低且略升」。
- Reddit 樣本 (間接，非原文): 多為 AI 資料中心電力需求與核電 / 天然氣組合的正面論述；負面集中在估值偏高與 PJM 價格上限的政策風險；內部人賣出被網友討論。
- StockTwits / X: StockTwits 直接端點 DATA_UNAVAILABLE。X 無可靠直接來源，WebSearch 未回傳有效貼文，DATA_UNAVAILABLE。
- Themes (綜合 WebSearch 摘要，非逐篇閱讀):
  1. AI 資料中心用電需求 (正面，主軸)
  2. 核電購電協議與 Cogentrix 收購 (正面)
  3. 估值偏高與股價自高點回落 (負面，WebSearch 摘要稱股價自高點 USD 219 附近回落，與快取 52 週高點 182.56 不一致，來源價位有衝突)
  4. PJM 市場價格上限等監管風險 (負面)
  5. CEO / CFO 賣股 (負面，但需與 CEO 買進並列判讀)
- Retail tilt: 混合偏多 (mixed, 偏多主題為 AI 電力)，但討論量低，可信度有限。

## Insider activity

Net 6mo (2026-06-15 至 2026-12-15, USD):
- 賣出: 8 筆，合計約 USD 24.32M
- 買進: 2 筆，合計約 USD 1.17M
- 淨額: 約 USD -23.15M (淨賣出)

Notable:
- CEO James A. Burke: 2026-08-24 買進 2,000 股 @ 約 135.00 (USD 0.27M)；2026-09-01 買進 6,665 股 @ 約 135.25–135.99 (USD 0.90M)。為窗口內唯一的高階主管買進，成交價高於現價 125.45，目前帳面虧損約 7%。過去 6 個月 CEO 無賣出紀錄 (2025-12 有大量期權行使與賣出，已在窗口外)。
- CFO Kristopher E. Moldovan: 2026-09-08 賣出 20,000 股 @ 151.03 (USD 3.02M)；2026-10-07 賣出 20,000 股 @ 165.00 (USD 3.30M)。
- Officer Scott A. Hudson: 2026-09-08 賣出 44,444 股 @ 150.97–152.56 (USD 6.75M)；2026-10-06 賣出 22,222 股 @ 160.14 (USD 3.56M)。窗口內金額最大的賣方。
- Directors: Scott B. Helm 2026-06-16 賣出 25,000 股 @ 160.00 (USD 4.00M)；John R. Sult 2026-06-18 賣出 6,500 股 @ 170.00 (USD 1.11M)；Arcilia C. Acosta 2026-06-18 賣出 15,000 股 @ 165.04–170.00 (USD 2.51M)；Paul M. Barbas 2026-06-15 賣出 488 股 (USD 0.07M)。
- 窗口內另有 2026-05-15 董事年度股票授予 (價格 0，屬薪酬性質)，不計入買賣淨額。
- 判讀: 賣出多集中在 USD 147–170 區間，當時股價高於現價 125.45；CEO 買進則在 135 附近，顯示高階主管在不同價位有不同行為。整體淨賣出，但時點均高於現價，對「現價偏高」的判讀力道有限。

## Ownership shifts

- 機構持股: 88.30% (1,902 家機構)；內部人持股 0.77%。
- 前十大機構 (2026-09-30 申報，除註明外): BlackRock 8.47% (-1.05%)；Vanguard Capital Management 6.29% (-0.25%)；State Street 5.10% (+2.82%)；Vanguard Portfolio Management 4.99% (0.00%)；FMR 3.53% (-15.4%)；Morgan Stanley 2.79% (+6.6%)；Geode 2.67% (+0.43%)；Norges Bank 1.71% (2026-06-30 申報，+25.6%)；UBS 1.62% (+1.57%)；Bank of America 1.14% (+31.6%)。
- 前十大合計約 38.3%。趨勢: 指數型機構小幅增減，FMR 減持幅度最大 (-15.4%)，Norges 與 BofA 增持。整體集中度穩定，無明顯機構撤離訊號。

## Net sentiment score

Composite: **偏多 (bullish lean)**，信心 **中低**。
- 分析師面 (權重最高): 23 buy / 1 hold / 1 sell，平均目標價隱含 +57%，偏多。
- 內部人面: 6 個月淨賣出約 USD 23.15M，偏空，但賣出時點價位較高，且 CEO 在 135 附近買進，扣減後偏空力道中等。
- 散戶面: 討論量低，主題混合偏多 (AI 電力)，資料不完整，權重低。
- 機構面: 持股穩定，無明顯撤離。

Divergence flag: **部分分歧 (yes, 限於內部人與分析師)**。分析師高度偏多，內部人 6 個月淨賣出，方向相反；散戶主題與分析師偏多方向大致一致，但數據薄弱。內部人賣出時點價位高於現價，此分歧的資訊量有限。

信心降低原因: 快取資料時效為 2026-12-14；Reddit / StockTwits 未取得直接資料；分析師計數存在 23 vs 25 差異；WebSearch 股價與高點數字來源彼此衝突。

## Metrics

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 股價 (快取) | 125.45 | USD，快取 2026-12-14 09:47 UTC |
| 前收盤 | 131.62 | USD，日跌約 -4.7% |
| 52 週高 / 低 | 182.56 / 110.89 | USD |
| 市值 | 42.58 | USD B |
| 流通股數 | 339.39 | M 股 |
| 分析師買進 (strong buy + buy) | 23 | 家 (rec_summary 0m) |
| 分析師持有 | 1 | 家 |
| 分析師賣出 (strong sell + sell) | 1 | 家 |
| 分析師平均目標價 | 197.49 | USD |
| 分析師中位數目標價 | 191.00 | USD |
| 目標價最高 / 最低 | 270.00 / 106.00 | USD |
| 平均目標價隱含上行 | +57.4% | 相對現價 125.45 |
| 近兩季 EPS 超預期 (2026-11 / 2026-08) | +41.4% / -53.4% | 季度 |
| 6 個月內部人賣出 | 24.32 | USD M (8 筆) |
| 6 個月內部人買進 | 1.17 | USD M (2 筆，皆 CEO) |
| 6 個月內部人淨額 | -23.15 | USD M |
| 機構持股比率 | 88.30 | % |
| 內部人持股比率 | 0.77 | % |
| 前十大機構合計 | 約 38.3 | % (2026-09-30 為主) |
| Reddit 近 7 天提及 | 約 8 | 次 (聚合來源，+100% vs 前 7 天) |
| StockTwits / X | DATA_UNAVAILABLE | — |
| 綜合情緒 | 偏多 | 信心中低 |
| 分歧旗標 | 部分分歧 | 內部人 vs 分析師 |

SENTIMENT REPORT COMPLETE
