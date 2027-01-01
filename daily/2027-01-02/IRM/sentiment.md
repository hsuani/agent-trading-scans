# Sentiment — IRM as of 2027-01-02

資料說明：yf 內部人與評等資料為當期快照（內部人最後一筆交易日 2026-12-01）。Reddit、StockTwits、X 僅能透過 WebSearch 取得，多數結果無明確日期，時效性低，以下均依此標示。

## Analyst consensus

14 家覆蓋：4 strong buy / 8 buy / 1 hold / 1 sell / 0 strong sell（Buy 類 12 家，占 85.7%）。

趨勢（yf rec_summary，0m / -1m / -2m）：

| 期間 | Strong Buy + Buy | Hold | Sell | 合計 |
|---|---|---|---|---|
| 0m（當期） | 12 | 1 | 1 | 14 |
| -1m | 11 | 0 | 1 | 12 |
| -2m | 11 | 0 | 1 | 12 |

Recent moves：近一期 Buy 類 +1、新增 1 家 Hold，Sell 持平。
- 個別升降評等（機構名稱、日期）：DATA_UNAVAILABLE。yf recommendations 回傳與 rec_summary 相同的彙總格式，未提供逐筆評等變動。
- 目標價變動：DATA_UNAVAILABLE。yf 未提供 target price 欄位。
- 網路搜尋有零散的目標價與評等敘述（例如某券商 Buy 目標價 $147 出自 2026-08 文章；某平台平均目標價約 $125–130 出自日期不明的快照），來源與日期無法交叉確認，本報告不計入評分。

## Retail social

- Reddit：依指示僅用 WebSearch。r/wallstreetbets 能搜到的唯一相關討論串為 2024-08 的空頭 DD（標題意指 IRM 「不值 300 億美元」），距 DATE 超過 16 個月，不代表現況。r/stocks 無近期結果。近期 tilt：DATA_UNAVAILABLE。
- StockTwits：搜尋結果顯示 symbol 頁面標示 "Bullish"，但頁面無時間戳，無法確認是否落在 DATE 前後。訊息量：DATA_UNAVAILABLE。
- X / 聚合站：AltIndex 顯示 X 貼文情緒 86/100（偏多），但其資料截取標註為 "September 20"，無年份，時效不明。TipRanks 投資人情緒標示 "Positive"，同樣無日期。
- 聲量（buzz volume）相對平常水準：無法量化，DATA_UNAVAILABLE。
- Tilt 判定：現有可用來源偏多或中性，但樣本過時或無時間戳，信心低。

Themes（來自可取得的新聞與分析文章，非散戶原文）：
- 資料中心轉型與 ALM（資產生命週期管理）業務成長，是多頭論述主軸。
- 股價經過大幅上漲後估值偏高，部分分析文章持中性看法，並提到若股價續漲可能下調評等。
- 2024 年空頭論點仍被引用：資料中心競爭力、REIT 結構合規、去槓桿速度。
- 代表性標題（≤15 字）：「Iron Mountain isn't worth 30 billion dollars」（2024 年 WSB 討論串）。

## Insider activity

視窗：2026-07-02 至 2027-01-02（6 個月）。未計入 2026-07-01 的交易（落在視窗外一天）。

| 身分 | 買入（$M） | 賣出（$M） | 主要交易 |
|---|---|---|---|
| CEO MEANEY William L | 0 | 21.46 | 2026-07 至 2026-12 每月約 38,474 股，價格約 $104–127；每月伴隨 $37.00 衍生性證券行權（Conversion） |
| Officer KIDD Mark | 0 | 2.49 | 6,000 股為一批，2026-07、08、09、12 月 |
| Officer MCINTOSH Greg W | 0 | 3.75 | 5,000 股為一批；2026-08-06 單筆 11,839 股，$127.13 |
| CFO HYTINEN Barry A、GC ALTAMURA、其他董事 | 0 | 0 | 視窗內無公開市場交易（Director 2026-11-12 贈與，價值為 0） |
| 合計 | 0 | 27.71 | 淨額：-27.71 $M |

- 若計入 2026-07-01 交易（CEO $4.73M、KIDD $0.75M），賣出合計為 $33.19M。
- 最後一筆公開市場買入：Director KELLY CHRISTIE BARTON，2025-11-19，33 股，約 $3.0K（視窗外）。
- Notable：CEO MEANEY William L，2026-12-01，賣出 38,474 股，$104.71–106.56（約 $4.08M）。
- 解讀：CEO 交易頻率高且規律，並與期權行權配套，可能屬計畫性交易，單筆大額資訊量低於一次性賣出。這是依交易型態的推論，無法由資料直接證實。

## Ownership

- 機構持股 88.08%（流通股口徑 88.85%），機構家數 1,591 家。
- 內部人持股 0.87%。
- 機構集中度趨勢：yf major_holders 僅提供當期快照，無歷史序列，趨勢 DATA_UNAVAILABLE。

## Net sentiment score

Composite：中性（信心：低）。

| 來源 | 方向 | 權重說明 |
|---|---|---|
| 分析師 | 偏多（Buy 類 12/14） | 有當期數據，但無逐筆升降評等，無法判斷趨勢方向是否加速 |
| 內部人 | 偏空（6 個月淨賣 $27.71M，無買入） | 規律性賣出與行權配套，降低解讀力 |
| 散戶（Reddit / StockTwits / X） | 無法判定 | 近期樣本不足，多為過時或無時間戳資料 |

Divergence flag：無法判定（散戶端資料不足）。
- 可確認的背離是「分析師 vs 內部人」：分析師評等偏多，內部人 6 個月淨賣出，方向相反。此類背離的資訊量受限於內部人賣出的規律性。
- 「散戶 vs 分析師」背離：DATA_UNAVAILABLE。

資料缺口清單：逐筆評等變動、目標價、Reddit 近期討論、StockTwits 時間序列、X 近期貼文量、機構持股歷史趨勢、散戶聲量。

SENTIMENT REPORT COMPLETE
