# Sentiment — ZS as of 2026-12-25

資料時點說明：yf 即時來源 (Yahoo) 因代理網路限制失敗，分析師 / 內部人 / 持股資料改用 repo 快取 `prices/yf/ZS.json` 與 yf CLI 回傳值交叉比對。Reddit 與 StockTwits 無法連線，列為 DATA_UNAVAILABLE。2026-12-25 之後的資料一律視為未知。

## Analyst consensus

分析師評等分布（yf rec_summary，最新月 `0m`）：19 buy（含 3 strongBuy）/ 24 hold / 0 sell，共 43 家。
快取 `info` 欄位：39 位分析師、recommendationKey = buy、目標均價 260.50 USD（高 340.00 / 低 170.00）。

趨勢（rec_summary 期間）：

| 期間 | strongBuy+buy | hold | sell |
|---|---|---|---|
| 0m（最新） | 19 | 24 | 0 |
| -1m | 21 | 22 | 0 |
| -2m | 36 | 11 | 0 |
| -3m | 36 | 10 | 0 |

近兩個月買方評等由 36 降至 19，hold 由 11 升至 24，屬明顯降評趨勢，但沒有任何 sell。

近期評等變動（WebSearch 新聞標題，個別日期未經一手確認）：
- Robert W. Baird：outperform 降為 hold，目標價 285 USD，當日股價下跌。
- Bernstein：降評，理由為 "challenged" 敘事。
- Mizuho：升評（日期不明）。
- Zacks：降為 Strong Sell（日期不明）。
- Freedom Capital：重申 Buy（日期不明）。

來源之間的共識數字互相矛盾：MarketBeat 報 "Moderate Buy"、目標均價 244.13 USD；另一來源報 "Strong Buy"、45 家、均價 191.71 USD，低於現價，無法調和。以 yf 數字為準，外部標題僅作參考。

財報：最近一次 2026-11-23 公布 EPS 1.23，高於預估 1.16（+5.9%）。下次財報預定 2027-02-25（預估 EPS 1.20）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。代理封鎖 www.reddit.com，無法取得聲量、貼文傾向與樣本。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 解析失敗（ENOTFOUND），需在 session 網路設定中允許該網域。
- X / 新聞與社群文章（WebSearch，僅作定性參考）：
  - 偏多：AAII 報告動能分數 "Very Strong"（92），2026-12-18 股價約 284.45 USD，當月漲約 9%，近一月無降評、有 2 次升評（引用文章自述，未驗證）。Simply Wall St 社群敘事多為 "zero trust and AI security will unlock future markets" 之類的長期看多論點。
  - 偏空：估值疑慮（MarketBeat 指約 75% 三個月漲幅推高估值）、Barchart 以 "AI apocalypse" 框架討論股價大跌與 weak guidance 的事件；Finimize 描述市場情緒分歧、對產業新聞反應快。
  - 聲量：DATA_UNAVAILABLE（無法計算提及次數與相對基準）。
- 主要主題（定性）：估值是否過高、AI 安全與 zero trust 的長期成長論點、近期降評與 guidance 疑慮、是否為超跌反彈。
- 注意：WebSearch 結果中的股價與跌幅數字互相衝突（例如 Weiss 報 126.98 USD、Yahoo 報 52 週跌 49.76%，與 284 USD 的近期價格不一致），本節不採用這些價位數字。

## Insider activity

Net 6mo（2026-06-25 至 2026-12-25，open-market 交易）：$0 buys，約 $12.94M sells（17 筆）。
無公開市場買進紀錄。另有 2 筆選擇權行使後賣出的 conversion（約 $5.35M 與 $0.21M 的行使價值），未計入賣出金額。

主要賣方（6mo 期間）：
- Adam Geller（Officer）：2026-09-17 賣出約 $1.96M；2026-10-12 賣出約 $5.65M（併同行使約 $5.14M）；2026-11-02 賣出約 $0.25M。為期間內金額最大的賣方。
- Robert S. Schlossman（Officer）：2026-09-21 賣出約 $1.08M；2026-09-16 賣出約 $0.45M。
- Jagtar Singh Chaudhry（CEO）：2026-09-16 賣出 2,852 股，約 $0.55M。
- Kevin E. Rubin（CFO）：7 筆賣出（2026-06-25、07-27、08-25、09-16、09-25、10-26、11-25），合計約 $2.03M，單筆在 $0.07M–$1.15M 之間，節奏規律，可能為預定交易計畫（未經證實）。
- Michael J. Rich（Officer）：2026-09-16 賣出約 $0.79M。
- James Alexander Beer（Director）：2026-09-17 賣出約 $0.03M。

期間外參考：2025-12 至 2026-03 也有多名高層賣出；2025-06 至 2025-10 賣出規模更大，且 2025-06-09 與 2025-03-17 有 10% 以上持股人 Ajay Mangal 大額賣出。

資料限制：yf 內部人清單可能未涵蓋全部 Form 4，以上金額為 yf 回傳值加總，未與 SEC EDGAR 交叉核對。

## Ownership shifts

- 內部人持股 34.5%（yf major_holders，insidersPercentHeld）。
- 機構持股佔總股數 54.5%，佔流通股 83.2%（institutionsFloatPercentHeld）；機構數 1,289。
- 季度機構持股趨勢：DATA_UNAVAILABLE（僅有單期快照，無法判斷集中度變化方向）。

## Net sentiment score

Composite：**偏空（bearish）至中性偏空，信心：低至中**

依據：
- 分析師：中性偏保守。買方評等近兩個月大幅減少，hold 增加，但仍無 sell，多數評等仍為 buy 或 hold。
- 內部人：偏空。6 個月無公開市場買進，約 $12.9M 賣出，主要為高層（CEO、CFO、多位 Officer）的規律或集中賣出。
- 零售：DATA_UNAVAILABLE（Reddit、StockTwits 皆無法取得）。外部文章呈分歧，動能與長期 AI 安全論點偏多，估值與降評疑慮偏空。
- 信心受限於：零售主要樣本缺失、分析師共識數字來源衝突、內部人資料可能不完整。

Divergence flag：**不確定（DATA_UNAVAILABLE）**
- 零售與分析師是否反向，無法判定，因為缺少零售一手樣本。
- 內部人與分析師之間有輕度分歧：內部人持續賣出，但分析師仍有 19 位買方評等，且股價在近期（12 月）相對 11 月的成交區間 215–230 USD 有所回升。解讀需要更多資料，本報告不作交易建議。

SENTIMENT REPORT COMPLETE
