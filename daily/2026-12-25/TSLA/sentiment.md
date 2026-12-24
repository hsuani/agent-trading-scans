# Sentiment — TSLA as of 2026-12-25

資料時點：報告日 2026-12-25；yf 快取更新於 2026-12-24 13:47 UTC；新聞與社群搜尋結果最新至 2026-12-21。2026-12-25 之後的資料一律視為未來、不採用。

## Analyst consensus

分析師家數（單位：家）。平均評分以 Strong Buy=5、Buy=4、Hold=3、Sell=2、Strong Sell=1 計算。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | 買方占比 | 平均評分 |
|---|---|---|---|---|---|---|---|---|
| 0m（現） | 6 | 15 | 23 | 1 | 2 | 47 | 44.7% | 3.47 |
| -1m | 6 | 16 | 22 | 1 | 0 | 45 | 48.9% | 3.60 |
| -2m | 5 | 15 | 22 | 2 | 0 | 44 | 45.5% | 3.52 |
| -3m | 4 | 15 | 21 | 2 | 2 | 44 | 43.2% | 3.39 |

目前為 47 家：21 家買方（Strong Buy + Buy）、23 家持有、3 家賣方（Sell + Strong Sell）。與上月相比，平均評分由 3.60 降至 3.47，賣方家數由 1 升至 3。

近期評等與目標價變動（僅列 2026-12 的來源；2025-12 的舊聞已排除）：
- Stifel（12/14）：目標價由 $491 下修至 $426，維持 Buy。多家媒體一致。
- Baird（12/7）：由 Outperform 降至 Neutral，目標價由 $475 降至 $375。僅單一來源，且將降評歸因於 Tesla 與 SpaceX 合併談判終止。
- JPMorgan：目標價由 $430 降至 $380，維持 Neutral。僅單一來源；同一來源又稱共識仍為 Moderate Buy，與降評方向不一致，需留意。
- 2026-12 未找到已證實的評等上調。
- 評等變動歷史（upgrade/downgrade 清單）：DATA_UNAVAILABLE。`yf recommendations` 只回傳四個期間的計數，不含個別評等事件。
- 整體目標價共識：DATA_UNAVAILABLE（feed 無目標價欄位）。

## Retail social

- Reddit：r/wallstreetbets 與 r/stocks 的直接 JSON 端點被網路封鎖，DATA_UNAVAILABLE，無法列出具體討論串或引用貼文。間接線索如下：
  - Benzinga 週報（12/14–18）列出 TSLA 為 r/WallStreetBets 熱門討論標的之一。
  - 一篇無日期文章稱 Reddit 社群情緒分數為 28/100，過去 30 天偏空。日期不明，可信度低。
- StockTwits：依指示未直接呼叫 API，改以新聞轉述判讀。
  - 約 12/13 由 extremely bullish 轉為 neutral。
  - 12/14 情緒維持偏空，聲量由 high 降至 normal。
  - 12/20 報導指偏空已持續一週，聲量低。
  - 12/23 無資料，DATA_UNAVAILABLE。
- X：未取得直接貼文，DATA_UNAVAILABLE。
- AltIndex 快照：每日約 2,852 則提及、情緒分數 67/100（中性）。頁面無日期，僅供參考，不計入綜合判斷。
- 聲量（定性）：12 月初至中旬較高，12/20 前後降至低檔。無量化的歷史基準，典型基準值 DATA_UNAVAILABLE。
- 零售傾向：偏空至中性。12/18 Musk 在 X 發文後，股價一週上漲約 14%（至約 $398），輿論一度轉為追價，情緒受單一事件影響大。
- 主要主題：
  1. 看多：Musk 12/18 貼文稱二手 Tesla 價格「快速上漲」，帶動反彈。
  2. 看空：Tesla 與 SpaceX 合併談判終止，並被引用為 Baird 降評理由。
  3. 看空：Optimus 時程延後、估值偏高。247wallst（12/11）認為應於 $350 以上賣出，並指本益比約 388 倍。
  4. 混合：Piper Sandler 下修 Q4 交付預估（中國疲弱）；歐洲 11 月註冊量年增 141%。
  5. 看空：軟體召回約 69.5 萬輛美國車。
  6. 看空：Fed 降息速度慢於預期。
- 引述（≤15 字）：247wallst 標題「Sell Tesla Above $350」（12/11）。

## Insider activity

視窗：2026-06-25 至 2026-12-25。yf 內部人交易資料最新至 2026-12-14。

Net 6mo（公開市場）：買入 $0；賣出約 $14.0M（已揭露金額合計）。另有期權行權（Conversion of Exercise）約 $13.4M 的履約金額，非公開市場買入，不計入淨情緒。

| 日期 | 內部人 | 職稱 | 交易類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-09-08 | Vaibhav Taneja | CFO | 賣出 @ $360.13 | 2,605 | 0.94 |
| 2026-12-07 | Vaibhav Taneja | CFO | 賣出 @ $364.72 | 2,897 | 1.06 |
| 2026-12-14 | Xiaotong Zhu | Officer | 賣出 @ $363.70–366.15 | 32,970 | 12.02 |
| 2026-12-14 | Xiaotong Zhu | Officer | 期權行權 @ $143.61（履約金額） | 50,000 | 7.18 |
| 2026-12-11 | Robyn M. Denholm | Director | 期權行權 @ $125.81（履約金額） | 49,387 | 6.21 |
| 2026-09-04、2026-12-04 | Vaibhav Taneja | CFO | 金額未揭露 | 6,539 / 6,538 | DATA_UNAVAILABLE |

重點：
- CFO Taneja 近 6 個月有兩筆已揭露金額的賣出，另有兩筆金額未揭露。
- Officer Xiaotong Zhu 單筆賣出金額最大（約 $12.0M），同日伴隨期權行權。
- CEO Elon Musk 於 6 個月視窗內無交易紀錄。
- 期權行權與賣出可能屬於既定的獎酬或持股計畫，不能單憑此判定看空。

持股結構（單一快照，無歷史趨勢）：
- 內部人持股比例：17.8%
- 機構持股比例：44.9%（占流通股 54.6%），機構家數 5,315
- 機構持股趨勢：DATA_UNAVAILABLE（僅有單一時點資料）

## Net sentiment score

綜合判斷：中性偏空（Neutral-to-bearish），信心低至中。

判斷依據：
- 分析師：買方仍占多數（21/47），但 3 個月平均評分由 3.60 降至 3.47，12 月有多家下修目標價，賣方家數回升至 3。
- 內部人：6 個月無公開市場買入，賣出約 $14.0M，屬偏空訊號。
- 零售：StockTwits 由 12 月中至下旬由偏多轉為偏空至中性，聲量降溫。12/18 的 Musk 貼文曾引發反彈，顯示情緒易受單一事件左右。Reddit 與 X 資料不足，信心因此受限。
- 最新期間（12/20–12/21）的新聞與社群訊號偏中性至偏空，未見明確的轉多訊號。

Divergence flag：是（部分）。零售偏空至中性，與以持有為主、買方仍占多數的分析師傾向方向不同。內部人賣出與零售偏空方向一致。因 Reddit 缺失、零售資料稀少，此判斷信心低。

## 資料缺口與來源限制
- DATA_UNAVAILABLE：Reddit 直接貼文（網路封鎖）、X 直接貼文、StockTwits 直接 API（未呼叫）、個別評等變動歷史、整體目標價共識、機構持股趨勢、Buzz 量化基準、12/23 社群資料、2026-09-04 與 2026-12-04 的 Taneja 交易金額。
- yf 即時來源遭 proxy 封鎖（guce / fc / query2.finance.yahoo.com 回 403），改用 repo 快取 prices/yf/TSLA.json（refreshed 2026-12-24）。
- 股價在不同來源間有出入（12 月初約 $425、12/14 約 $363、12/21 約 $398），但與內部人成交價（$360–366）及新聞敘事大致吻合，判斷時以時間序列解讀。
- 金額單位為 USD，以 M 表示；未與 億 混用。

## 參考來源（WebSearch）
- https://stocktwits.com/news-articles/markets/equity/tsla-stocktwits-message-volume-spikes-stock-down-premarket/cJar2zoRSm
- https://stocktwits.com/news-articles/markets/equity/tsla-stock-rises-after-q4-miss-retail-confidence-rises/chbMzRFRqH （日期不明，僅作背景）
- https://www.benzinga.com/node/64325795 （Benzinga 週報，日期以內文為準）
- https://247wallst.com/investing/2026/12/11/sell-tesla-above-350-why-musks-delayed-optimus-timeline-leaves-a-20b-spending-gap/
- https://247wallst.com/investing/2026/12/21/tesla-is-a-granny-shot-says-tom-lee-tsla-is-up-14-in-a-week-as-elon-musk-says-used-tesla-prices-are-rising-fast/
- https://www.tikr.com/blog/stifel-cut-its-tesla-target-to-426-from-491-it-still-sees-17-upside
- https://cryptobriefing.com/baird-downgrades-tesla-neutral-375-target/ （單一來源）
- https://cryptobriefing.com/jpmorgan-cuts-tesla-price-target-380/ （單一來源）

SENTIMENT REPORT COMPLETE
