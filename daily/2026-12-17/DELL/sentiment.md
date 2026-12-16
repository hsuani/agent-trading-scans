# Sentiment — DELL as of 2026-12-17

## 資料來源狀態
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。依指示未直接抓取，未取得原始貼文，無法量化提及量。
- StockTwits API：DATA_UNAVAILABLE。依指示略過；僅見 StockTwits 新聞轉載文，非原始訊息流。
- yf 工具：`ratings`、`holders` 不是有效子命令，改用 `rec_summary`、`recommendations`、`insider`、`major_holders`、`inst_holders`。`recommendations` 回傳內容與 `rec_summary` 完全相同，視為同一份快照。
- 部分 Yahoo 相關主機遭代理 403 拒絕，但 `rec_summary`、`insider`、`major_holders`、`inst_holders` 皆有回傳。

## Analyst consensus
rec_summary 快照（29 家）：6 Strong Buy / 14 Buy / 9 Hold / 0 Sell / 0 Strong Sell。

**BUY % = 69%（20/29，含 Strong Buy）。嚴格 Buy 為 48%（14/29）。Sell 為 0%。**

近四個月結構穩定：0m 與 -1m 同為 6/14/9；-2m 為 5/14/10；-3m 為 6/14/9。評等結構未見明顯轉向。

平均目標價：24/7 Wall St（12/10）報導平均 $476.16，當時股價 $355.17，隱含上行約 34%。此為二手媒體數據，未能由 yf 工具直接驗證。

近期個別動作（依日期排列）：
- Piper Sandler（James Fish）：目標價 $555，11/25（Quiver Quant 轉載）。
- Morgan Stanley（Erik Woodring）：目標價 $435，12/07（Quiver Quant）。
- Morgan Stanley：6/01 升至 Equal-weight（Streetinsider 評等歷史）。
- Susquehanna：5/29 由 Neutral 升至 Positive。
- Wells Fargo：5/22 目標價由 $180 升至 $270，維持 Overweight。
- UBS：降評，理由為市場預期已超過公司自身長期成長目標。日期未明，DATA_UNAVAILABLE（確切日期）。
- Goldman Sachs：目標價 $185，維持 Buy。文中未註明年份，無法確認為 2026 年動作。

各來源目標價差異大（區間約 $111 至 $502），且日期不一，不可直接比較。
股價資料亦有衝突：24/7 Wall St 為 $355.17（約 12/10），GuruFocus 約 $334，而最新一筆可驗證成交為 12/11 內部人賣出價 $301.35。

## Retail social
- Reddit：DATA_UNAVAILABLE。
- StockTwits / X：DATA_UNAVAILABLE（原始貼文）。以下為財經媒體與轉載內容，非散戶原文：
  - Motley Fool（12/01）：標題為「Dell Stock Is Down 46%」並主張「Buy Before 2027」。屬逢低推薦型內容，偏多。
  - 247wallst（12/10）：「3 Reasons This AI Giant Could Surprise Wall Street in 2027」，偏多。
  - GuruFocus（12/09）：股價當日上漲 3.5%，同業儲存股走強。
  - Susquehanna 分析師對 Dell AI 預測的評語為「isn't exciting」，屬保留觀點。
  - StockTwits 新聞轉載：「Breaks 100-DMA for first time in over two months」與「price target cuts after very strong quarter on AI buildout worries」，兩篇日期均未明。
- 提及量：DATA_UNAVAILABLE，無法與常態比較。
- 整體語氣：媒體層面偏多，論調為股價大跌後的逢低買進；但同時存在對 AI 建置需求的擔憂與目標價下修。散戶實際語氣無法判定。

主要主題（由媒體內容歸納）：
1. AI 伺服器需求與營收指引。
2. AI buildout 擔憂與分析師保留觀點。
3. 股價自高點大幅回落後的估值討論。
4. 與儲存同業的股價聯動。

## Insider activity
窗口：2026-06-17 至 2026-12-17，共 150 筆 insider 列，其中 Silver Lake 相關實體佔多數列。

淨額：買入 0 筆、$0；賣出合計約 $999M（USD）。
- Silver Lake Partners IV / V、SL SPV-2、Silver Lake Technology Investors IV / V 等實體（>10% 股東，部分列註記為 Director）約 $938M。
- 非 Silver Lake 的 officer / director 賣出約 $62M。
- 以上為各列 Value 加總，同一筆交易常因多個實體各自申報而重複列出，實際交易筆數低於回傳列數。

Notable（依日期）：
- Silver Lake 實體：7/06 至 10/09 多批次賣出，成交價區間約 $405 至 $590。最近一批 10/09 於 $572.87–589.28。
- Saavedra Jennifer（Officer）：9/04 賣出約 $13.1M，價 $520。
- Tunnell Jane（Officer）：9/04 賣出約 $2.8M，價 $523.52。
- Trizzino Peter（Officer）：9/11 賣出約 $21.1M，價 $560.16。
- Rothberg Richard Jay（General Counsel）：9/11 賣出約 $3.3M；9/17 賣出約 $2.3M。
- Kennedy David Alan（CFO）：9/17 賣出約 $14.0M，價 $584.98–586.03。
- Radakovich Lynn（Director）：多次行權後賣出，合計約 $4.6M；最近一筆 11/23 價 $379。
- Sharp Richard Troy（Officer）：12/11 賣出 1,177 股，價 $301.35，約 $0.35M。為本次可見最近一筆，也是可驗證的最低成交價。
- 本次 6 個月回傳中未見 CEO 交易紀錄，亦未見任何公開市場買入。
- 數字驗算：Silver Lake 單筆 1,409 股、價約 $410，約 $0.58M，與回傳一致。

解讀（推論，需保留）：Silver Lake 為大股東，賣出規模大且分批進行，較可能屬持股調整或資產配置，訊號強度低於一般高管自發性賣出。非 Silver Lake 的高管與董事賣出亦為零買入，方向仍偏空。Quiver Quant 報導之「1776 sales」數字與本次 yf 資料不一致，未採用。

## Ownership shifts
- 機構持股 78.3%（占流通股 85.1%），機構數 3,060；內部人持股 8.0%。
- 最新 13F 報告期為 2026-09-30，Q4 尚未公布。

前十大機構（持股比例 / 持股變化率，變化率為推定之持股數變化）：
- BlackRock：8.56%（+8.5%），市值約 $8.32B。
- Vanguard Capital Management：6.37%（+2.4%）。
- State Street：4.57%（+1.4%）。
- JPMorgan：3.06%（-10.5%）。
- Bank of America：2.88%（-19.0%）。
- Vanguard Portfolio Management：2.71%（+7.9%）。
- FMR：2.64%（+42.9%）。
- Geode Capital：2.57%（+2.8%）。
- Morgan Stanley：2.22%（-4.2%）。

解讀：指數型基金與 FMR 增持，銀行類機構減持。整體為分化、偏加碼，未見大規模撤出。Silver Lake 不在此列表中，其持股變化僅見於 insider 資料。

## Net sentiment score
Composite：**中性偏多（信心中等偏低）**。

| 面向 | 傾向 | 信心 |
|---|---|---|
| 分析師 | 偏多（BUY 69%，Sell 0%） | 高 |
| 內部人 | 偏空（淨賣出約 $999M，零買入；多數來自 >10% 股東） | 中，需扣除結構性因素 |
| 機構 | 中性偏多（前十大多數增持或持平） | 中 |
| 散戶／媒體 | 偏多（逢低論調），但無直接散戶數據 | 低 |

Divergence flag：**是（有條件）**。分析師與媒體傾向偏多，與內部人大額賣出方向相反。由於散戶原始語氣無法測量，無法確認散戶是否與分析師方向相反。

本報告僅描述情緒與資料，不構成交易建議。

## Sources
- yf（本地工具）：`rec_summary`、`recommendations`、`insider`、`major_holders`、`inst_holders`。
- [Motley Fool 12/01](https://fool.com/investing/2026/12/01/dell-stock-down-46-why-it-s-a-buy-before-2027)
- [247wallst 12/10](https://247wallst.com/investing/2026/12/10/3-reasons-this-ai-giant-could-surprise-wall-street-in-2027/)
- [Quiver Quant（Morgan Stanley $435）](https://www.quiverquant.com/news/New+Analyst+Forecast%3A+%24DELL+Given+%24435+Price+Target)
- [Quiver Quant（Piper Sandler $555）](https://www.quiverquant.com/news/New+Analyst+Forecast%3A+%24DELL+Given+%24555+Price+Target)
- [Streetinsider 評等歷史](https://www.streetinsider.com/rating_history.php?q=DELL)
- [Stocktwits 新聞（100-DMA）](https://stocktwits.com/news-articles/markets/equity/dell-stock-surges-moving-average-quarterly-results/cZTcVoVRIT1)
- [Stocktwits 新聞（PT cuts）](https://stocktwits.com/news-articles/markets/equity/dell-stock-gets-slew-of-price-target-cuts-after-very-strong-quarter-on-ai-buildout-worries/cNbHiwbR9mg)

## 總表

| 面向 | 判讀 | 來源 |
|---|---|---|
| 分析師 BUY % | 69%（20/29 含 Strong Buy）；嚴格 Buy 48%；Sell 0% | yf rec_summary |
| 評等趨勢 | 近四個月結構穩定（6/14/9 至 5/14/10） | yf rec_summary |
| 平均目標價 | $476.16（隱含上行約 34%，基準價 $355.17，約 12/10） | 24/7 Wall St（WebSearch） |
| 近期評等動作 | Piper Sandler $555（11/25）、Morgan Stanley $435（12/07） | Quiver Quant（WebSearch） |
| 散戶 Reddit | DATA_UNAVAILABLE | 依指示略過 |
| 散戶 StockTwits | DATA_UNAVAILABLE（僅見轉載新聞） | 依指示略過；WebSearch |
| 散戶／媒體語氣 | 偏多（逢低論調），但有 AI 需求與 PT cut 擔憂 | Motley Fool、247wallst、GuruFocus（WebSearch） |
| 提及量 | DATA_UNAVAILABLE | 無來源 |
| 內部人淨額（6 個月） | 買入 $0；賣出約 $999M（Silver Lake 約 $938M，其他約 $62M） | yf insider |
| CEO／CFO 交易 | 未見 CEO 交易；CFO Kennedy 9/17 賣出約 $14.0M | yf insider |
| 機構持股比例 | 78.3%（占流通股 85.1%），3,060 家 | yf major_holders、inst_holders |
| 機構變化（2026-09-30） | 指數與 FMR 增持，銀行類減持，整體分化偏加碼 | yf inst_holders |
| 綜合情緒 | 中性偏多，信心中等偏低 | 本報告綜合判斷 |
| 背離旗標 | 是（有條件）：分析師與媒體偏多，內部人賣出偏空 | 本報告綜合判斷 |

SENTIMENT REPORT COMPLETE
