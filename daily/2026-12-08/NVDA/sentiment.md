# Sentiment — NVDA as of 2026-12-08

資料來源: yf 快取 `prices/yf/NVDA.json` (刷新於 2026-12-08T07:23Z); 最後收盤 2026-12-07 USD 130.87 (`prices/NVDA.csv`)。Reddit、StockTwits 本次無法連線, 見下方。

## Analyst consensus
rec_summary (64 家, 當期快照): 11 Strong Buy / 39 Buy / 12 Hold / 2 Sell / 0 Strong Sell。Buy 合計 50 家 (78%), Hold 19%, Sell 3%。
- 資料口徑: info 欄位 numberOfAnalystOpinions = 58, 與 rec_summary 的 64 家相差 6 家, 未能釐清, 以 rec_summary 為準。
- 近期移動 (對比 -2m 快照 10 SB / 49 B / 2 H / 1 S): 近約一個月 Buy 由 49 降至 39, Hold 由 2 升至 12, Sell 由 1 升至 2。約 10 家由 Buy 移至 Hold。工具不提供券商明細, 無法確認是哪幾家。
- WebSearch 找到的評等動作 (日期可信度不一):
  - 2026-12-01 Ives 維持 Outperform, 目標 USD 250。
  - Morgan Stanley overweight, 目標 USD 250 (日期未明)。
  - StockAnalysis (2026-12-02) 列共識 Buy, 平均目標 USD 239.11, 區間 USD 130–369。
  - 2026 年 11 月中旬 (引 CNBC) Q3 後 5 家下調、2 家上調目標, 中位數 USD 222.50。
- 未找到 2026 年確認的 downgrade 公告。這與工具顯示的 Buy→Hold 移動不一致, 列為待查。
- Truist、Bernstein 的 USD 275 目標為 2025 年 12 月資料, 不採用。
- 工具平均目標 targetMeanPrice USD 236.59 (範圍 130–369), 相對收盤 130.87 約 +81%。這是 sell-side 目標價差, 不是操作建議。
- 股價動向: 12-03 收 150.57 → 12-04 138.81 → 12-07 130.87, 三個交易日約 -13%。

## Retail social
- **Reddit (r/wallstreetbets, r/stocks):** DATA_UNAVAILABLE。WebFetch 無法連線 www.reddit.com, 本次無當期貼文樣本與 tilt。
- **StockTwits:** DATA_UNAVAILABLE。api.stocktwits.com DNS 解析失敗, 需在 session 網路設定允許該網域。
- **X / 新聞 (WebSearch):** 無 2026-12 的散戶情緒量化資料。可得的日期快照如下, 都不是 12-08 當下數據:
  - StockTwits 頁面 (2026-08-26): 散戶情緒單日由 bearish 轉為 "extremely bearish", 討論量 low。
  - AltIndex 綜合分數 76/100 bullish, 2026-01 至 06 區間 74–77 (快照日期未定)。
  - 一篇未註明日期的文章稱 Reddit 情緒 30 日內下降 17 點, 同期公司季度營收 USD 68.1B 年增 73%, 股價幾乎不動。
- **Buzz 量:** 無法與平常量定量比較, 標為 DATA_UNAVAILABLE。
- **主題 (來自歷史標題快照):** 「AI bubble」疑慮與「buy the dip」心態並存; 股價回檔時的 CEO 相關波動; 中國 AI 競爭。以上是舊快照主題, 不代表今日。
- **散戶 tilt:** 當期無法判定。最後可得讀數偏空 (2026-08), 綜合分數偏多, 兩者互相矛盾。

## Insider activity
區間 2026-06-08 至 2026-12-08 (6 個月), 來源 yf insider。
- 公開市場買入: USD 0 (0 筆)
- 公開市場賣出: USD 1.15B (合計 1,150,493,400)

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-09-02 | Mark A. Stevens | Director | Sale | 1,848,501 | 410.8 |
| 2026-09-18 | Mark A. Stevens | Director | Sale | 1,366,000 | 300.1 |
| 2026-09-04 | Mark A. Stevens | Director | Sale | 1,022,239 | 235.6 |
| 2026-06-18 | Mark A. Stevens | Director | Sale | 885,000 | 186.0 |
| 2026-09-21 | Timothy S. Teter | General Counsel | Sale | 30,460 | 6.8 |
| 2026-08-31 | Timothy S. Teter | General Counsel | Sale | 30,000 | 6.5 |
| 2026-11-19 | Timothy S. Teter | General Counsel | Sale | 30,000 | 4.5 |

- Stevens 合計約 USD 1,132.6M, 占賣出總額約 98%。Teter 合計約 USD 17.9M。
- CEO Jen-Hsun Huang: 2026-06-16 Stock Gift 400,000 股, 無金額, 非市場賣出。6 個月內無 CEO 公開市場交易。
- Director Tench Coxe: 三次 Stock Gift, 各 500,000 股 (2026-07-01、08-05、09-02)。
- 其餘為董事與officer 的例行 Stock Award (2026-06-25、08-10、09-09)。
- 工具輸出未標示是否為 10b5-1 計畫, 未確認。
- 金額驗證: 1,848,501 股 × 約 USD 222 ≈ USD 410M, 與工具值吻合。

## Ownership shifts
- 內部人持股 4.04%; 機構持股 71.6% (float 74.6%); 機構家數 7,819。
- 工具僅提供當期快照, 無歷史序列, 機構集中度趨勢 DATA_UNAVAILABLE。快取中另有 inst_holders 欄位, 本次未解析。

## Net sentiment score
- 分析師: **偏多** (信心中高)。78% Buy, 但近一月約 10 家 Buy→Hold 移動需追蹤。
- 內部人: **偏空訊號** (信心中)。USD 1.15B 賣出、0 買入, 但主要為單一 director 大額賣出, 計畫性質未確認。
- 散戶: **無當期資料** (信心低)。
- **綜合: neutral** (信心低至中)。分析師多數 Buy 與內部人大額賣出並存, 股價 3 日回檔約 13%。

**Divergence flag: 是 (分析師偏多 vs 內部人淨賣出)。** 散戶面的背離無法判定, 因 Reddit、StockTwits 當期資料缺失。

SENTIMENT REPORT COMPLETE
