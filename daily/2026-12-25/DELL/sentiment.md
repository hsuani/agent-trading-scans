# Sentiment — DELL as of 2026-12-25

## Analyst consensus
30 位分析師：20 buy（5 strongBuy + 15 buy）/ 10 hold / 0 sell，買進比例約 67%。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 當期 (0m) | 5 | 15 | 10 | 0 | 0 |
| -1m | 6 | 15 | 9 | 0 | 0 |
| -2m | 5 | 14 | 10 | 0 | 0 |
| -3m | 6 | 14 | 9 | 0 | 0 |

- 近四個月買進與持有數量穩定，賣出評級始終為 0，沒有明顯的評級下修趨勢。
- 近期升降評等（upgrade / downgrade）事件：DATA_UNAVAILABLE。yf `recommendations` 回傳的是評級分布快照，不是逐筆事件紀錄。
- 目標價：WebSearch 搜尋到 Bullstory 於 2026-12-13 的平均目標價約 $477（25 位分析師）。此為第三方彙整、未逐一核實。以近期內部人成交價 $301–339（12/11–12/22）推算，隱含上行空間約 40%，但這是推算值，非即時報價。
- 另一來源 Earnings Whispers（2026-12-11）顯示 19 buy / 9 hold / 0 sell（共 28 家），與 yf 的 30 家略有出入，以 yf 為準。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 無法連線至 reddit.com，未重試。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析，未重試。
- X / 新聞輿情：WebSearch 僅找到媒體與分析文章，未找到可辨識的散戶貼文樣本。
  - Motley Fool（2026-12-01）標題為「股價下跌 46%，為何現在是買點」，內容明顯偏推薦性質，不計入散戶情緒。
  - Yahoo 類文章描述分析師觀點「仍偏分歧」，同時看到 AI 需求成長與產業成本上升的風險。
- 聲量（mention volume）與散戶傾向（bullish / bearish / mixed）：無法判定。
- 主題（僅能從新聞層面歸納）：AI 伺服器需求與營收上修、儲存類股連動、內部人與大股東減持、股價相對高點的估值疑慮。

## Insider activity
追溯窗口為 2026-06-25 至 2026-12-25。yf 回傳的 150 筆交易最早為 2026-07-06，6 月底至 7 月初的交易可能被截斷，請視為下限。

**Net 6mo：公開市場買進 $0；賣出約 $999M（其中 $937M 來自 Silver Lake 相關實體，$62.3M 來自個別內部人）。**

個別內部人（不含 Silver Lake）：

| 內部人 | 職位 | 筆數 | 賣出金額 (USD M) |
|---|---|---|---|
| TRIZZINO PETER | Officer | 1 | 21.1 |
| KENNEDY DAVID ALAN | CFO | 1 | 14.0 |
| SAAVEDRA JENNIFER D. | Officer | 1 | 13.1 |
| ROTHBERG RICHARD JAY | General Counsel | 2 | 5.6 |
| RADAKOVICH LYNN VOJVODICH | Director | 6 | 5.3 |
| TUNNELL JANE | Officer | 1 | 2.9 |
| SHARP RICHARD TROY | Officer | 1 | 0.4 |

- 值得注意：CFO KENNEDY 於 2026-09-17 以約 $585 賣出；Director RADAKOVICH 每月定期行權後賣出，屬常規化模式，可能是 10b5-1 計畫，但資料未標示計畫類別，無法確認。
- Silver Lake 相關實體（以 >10% 大股東身分申報，部分帶有董事職位）：自 2026-07 起分多批次賣出，主要成交價區間約 $420–590。這是大股東減持，不等同於經營層看法。
- 非公開市場交易（已排除於上方金額）：董事行權 (Conversion of Exercise) 與股票授予 (Stock Award) 約數千股至兩萬股不等。

## Ownership shifts
- 內部人持股 7.96%、機構持股 78.3%（流通股中機構占 85.1%），機構家數 3,065 家。
- 僅有單一時點快照，無法判定機構集中度的趨勢。
- 大股東 Silver Lake 6 個月內持續減持，對股權集中度的影響方向為下降，但無股數基期，無法量化變化比例。

## Net sentiment score
- 分析師面：**偏多**（買進比例約 67%，賣出為 0，信心：中）。目標價為第三方彙整，尚未逐一核實，信心降為中。
- 內部人面：**偏空**（6 個月公開市場零買進、賣出金額約 $999M，其中大股東減持占大宗；信心：中，因為可能含 10b5-1 計畫且窗口有截斷風險）。
- 散戶面：**無資料**（Reddit、StockTwits 皆無法取得，X 無可辨識樣本）。
- 綜合：**中性**，信心：低。分析師偏多與內部人偏空方向相反，但散戶面缺席，無法完整判斷市場情緒。

Divergence flag: **yes（分析師與內部人方向相反）**。散戶與分析師的背離則無法判定，因為散戶資料缺失。

資料缺口摘要：Reddit、StockTwits、X 貼文樣本、近期評等升降事件、6 月底至 7 月初的內部人交易、機構持股趨勢。

SENTIMENT REPORT COMPLETE
