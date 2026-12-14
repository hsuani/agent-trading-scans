# Sentiment — SO (The Southern Company) as of 2026-12-15

資料時點說明: 價格與 info 取自 repo cache `prices/yf/SO.json` (refreshed 2026-12-14 09:47 UTC, 最新報價 USD 92.47)。yf live feed 因 Yahoo 端點被代理阻擋 (403) 而改用 cache, 屬預期情況。Reddit 直接 JSON 與 StockTwits API 本次未取得, 以 WebSearch 替代。

## Analyst consensus

23 家覆蓋 (rec_summary): **8 buy** (strongBuy 1 + buy 7) / **12 hold** / **3 sell** (sell 2 + strongSell 1)。yfinance info 的 numberOfAnalystOpinions 為 20, 與 rec_summary 的 23 有差異, 以 rec_summary 分布為準。
- recommendationMean 2.57 (1 = strong buy, 5 = strong sell), recommendationKey = hold。
- 目標價 (cache info): 平均 USD 98.45 / 最高 USD 115.00 / 最低 USD 80.00。相對 USD 92.47 的隱含上行約 +6.5%。
- 近四個月分布變化 (-3m → 現在): buy 側由 7 增至 8, hold 由 14 降至 12, sell 側由 2 增至 3。變化幅度小, 主要是 hold 轉向 buy 與 sell 各一家。
- Recent moves: yf 的 recommendations 只回傳彙總分布, 沒有逐筆升降評等紀錄, 因此無法從 yf 驗證個別升降級。WebSearch 找到的 2026 年事件 (未與 yf 交叉驗證): Evercore ISI 於 2026-03-05 由 In-Line 升至 Outperform; KeyBanc 於 2026-03-04 由 Underweight 升至 Sector Weight; Morgan Stanley 於 2026-08-21 維持 Underweight, 目標價 USD 89; Mizuho 於 2026-07-31 Buy, 目標價 USD 106。2025 年 12 月 UBS / JPMorgan / Morgan Stanley 曾下修目標價, 時間較舊, 參考性較低。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: DATA_UNAVAILABLE。WebSearch 未回傳任何 SO 相關的 WSB 或 r/stocks 討論串, 結果以財經資料頁為主。本次無法對 Reddit 做樣本抽查, 不推論 Reddit 語氣。
- **StockTwits**: AltIndex 顯示 StockTwits 情緒 0/100 (偏空), 平均約 11 則提及/日, 較三個月前成長約 1000%。該頁面未標示日期, 信心低。StockTwits API 本次未直接存取。
- **X / 其他**: TipRanks 部落客情緒 80% bullish (15 則觀點, 時間未明)。Benzinga 指出選擇權近期 put 多於 call, 語氣偏空。
- **Buzz 量級 (定性)**: 提及量自低基數快速放大 (11/日 vs 三個月前約 1/日), 但絕對水準仍屬中低, 非熱門標的。
- **Themes (依搜尋結果歸納)**:
  - 資料中心與電力需求成長的題材 (Seeking Alpha 標題 "Data-Center Tailwinds" 一類論述)。
  - 估值與股息: P/E 約 20-24x, 殖利率約 3.1%, 有人視近期回檔為機會。
  - 選擇權偏空與分析師目標價分歧 (Morgan Stanley USD 89 對上 Mizuho USD 106)。
- 直接引述 (≤15 字, 來源為 WebSearch 摘要而非原始貼文): 無可靠原文, 不引述。

## Insider activity

6 個月窗口 (2026-06-15 至 2026-12-15): **買入 $0 (無公開市場買入)**; 賣出 11 筆, 合計約 **USD 2.19M** (23,571 股)。以 USD M 表示: 買入 0.00M / 賣出 2.19M / 淨額 -2.19M。
- 0 筆 CEO 或 CFO 公開市場賣出。CEO Christopher Womack 窗口內無交易 (2026-05-22 有一筆 7,662 股、無價格, 窗口外)。CFO David Poroch 窗口內無交易。
- Notable:
  - ANDERSON BRYAN D (Officer), 2026-12-09, 賣出 10,639 股 @ USD 95.16, 約 USD 1.01M, 為窗口內最大單筆。
  - SENA PETER P III (Officer), 2026-09-03, 賣出 4,266 股, 約 USD 0.38M。
  - SPAINHOUR STERLING A. JR. (Officer), 2026-08-06 與 2026-11-06, 各賣出 3,333 股, 各約 USD 0.31M。
  - KIM MATTHEW M. (Officer), 2026-07 至 2026-12 共 7 筆, 每筆 100 股 (另 2026-09-03 一筆 1,400 股), 金額合計約 USD 0.18M, 呈規律性小額賣出, 與定期計畫性交易的型態相符 (須以 Form 4 確認)。
- 窗口內另有一筆 SENA 2026-06-26 712 股、無價格與文字, 類型不明, 未計入賣出金額。
- 歷史觀察: 2026-02 有大量 Stock Award (年度股權獎勵) 與少量 gift, 屬報酬結構而非市場交易。

## Ownership shifts

- 機構持股約 73.6% (institutionsPercentHeld 0.736), 機構家數 2,794; 內部人持股約 0.10% (0.00095)。
- 前十大機構 (2026-09-30 13F 快照) 合計持有約 40.4% 流通股。10 家中 7 家增持、3 家減持。
- 增持最多: BlackRock (+4.7%)、State Street (+5.6%)、Geode (+3.8%)、Franklin Templeton (+3.7%)。
- 減持最多: T. Rowe Price (-17.3%)、Capital World Investors (-1.9%)、FMR (-1.3%)。
- 只有單一季快照, 無法判斷多季趨勢。

## Net sentiment score

- **Analyst 面**: 中性偏多 (buy 側 8 家 vs sell 側 3 家, 平均目標價隱含約 +6.5%, 但 mean rating 2.57 接近 hold)。信心: 中。
- **Insider 面**: 偏空 (6 個月 USD 2.19M 淨賣, 0 買入, 但大多為小額規律性賣出, 單筆 USD 0.3M 以上的賣出共 4 筆 (ANDERSON、SENA、SPAINHOUR 兩筆), 其餘為小額規律性賣出)。信心: 中。
- **Retail 面**: 偏空 (StockTwits 0/100 偏空、選擇權偏 put), 但樣本來源少、日期不明, 且 TipRanks 部落客 80% bullish 相反。信心: 低。
- **Ownership 面**: 中性 (機構持股穩定, 前十大多數增持, T. Rowe 大減持為唯一明顯負向訊號)。
- **Composite**: **中性 (neutral)**, 信心中低。

**Divergence flag: 是 (低信心)**。分析師 tilt 偏多、零售 (StockTwits 與選擇權) tilt 偏空, 方向相反。但零售端資料只有一筆未標日期的讀數, 且部落客情緒偏多, 因此差異可能是資料雜訊, 不宜當作強訊號。若後續取得 Reddit 與 StockTwits 直接樣本, 應優先重新檢驗此背離。

## 資料缺口

- Reddit 直接搜尋: DATA_UNAVAILABLE。
- StockTwits 原始串流: 未直接取得, 僅有 AltIndex 彙總。
- yf recommendations 逐筆升降評等: 未回傳, 只有分布。
- 內部人買賣的 Form 4 原文與計畫性交易標記: 未取得。
- 機構持股多季趨勢: 僅單季快照。
- 價格為 2026-12-14 cache 收盤, 非 2026-12-15 即時價。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 股價 (cache) | 92.47 | USD, 2026-12-14 |
| 市值 | 107.66 | USD B |
| 流通股數 | 1,164.26 | M 股 |
| 分析師覆蓋 (rec_summary) | 23 | 家 |
| Buy 側 (strongBuy + buy) | 8 | 家 |
| Hold | 12 | 家 |
| Sell 側 (sell + strongSell) | 3 | 家 |
| recommendationMean | 2.57 | 1 = strong buy, 5 = strong sell |
| 目標價平均 | 98.45 | USD |
| 目標價最高 / 最低 | 115.00 / 80.00 | USD |
| 隱含上行 (平均目標價) | +6.5 | % |
| 6 個月內部人買入 | 0.00 | USD M |
| 6 個月內部人賣出 | 2.19 | USD M, 11 筆, 23,571 股 |
| 6 個月內部人淨額 | -2.19 | USD M |
| CEO / CFO 公開市場賣出 (6 個月) | 0 | 筆 |
| 機構持股比例 | 73.6 | % |
| 內部人持股比例 | 0.10 | % |
| 前十大機構合計持股 | 40.4 | % (2026-09-30) |
| 前十大機構增 / 減持 | 7 / 3 | 家 |
| StockTwits 情緒 | 0 / 100 | 偏空, 日期不明 |
| StockTwits 提及量 | 約 11 | 則/日, 日期不明 |
| 部落客情緒 | 80 | % bullish (15 則) |
| Reddit 樣本 | DATA_UNAVAILABLE | - |
| 綜合情緒 | 中性 | 信心中低 |
| 背離旗標 | 是 | 低信心 |

SENTIMENT REPORT COMPLETE
