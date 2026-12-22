# Sentiment — ANET as of 2026-12-23

## Analyst consensus
30 位分析師：9 strong buy / 21 buy / 0 hold / 0 sell / 0 strong sell（100% 買進面）。
近三個月變化（yf `recommendations`，-3m 為 7 SB / 24 B / 1 H，共 32 位）：總家數減 2，hold 由 1 降為 0，strong buy 由 7 增至 9。評級實際上是往更高信心的買進移動，沒有出現降評。
Recent moves：yf 工具只回傳各期家數彙總，未提供帶日期的 upgrade / downgrade 事件與目標價變動，無法逐筆列出。WebSearch 的外部來源（日期混雜，未能完全確認為 2026-12 內容）提到 Tikr 於 12/8 記載股價約 $193.62，並指出管理層在 12 月兩次有機會下修 2027 展望但未下修；另有引用 Quiver 的六個月目標價中位數約 $175，屬於較舊且來源不明的數字，不採為正式目標價。

| 項目 | 數值 | 備註 |
|---|---|---|
| 買進面（SB + B）占比 | 100%（30 位） | yf rec_summary，本日快照 |
| 三個月評級趨勢 | 總家數 32 → 30，hold 1 → 0 | 評級往 strong buy 集中 |
| 目標價變動 | 資料缺口 | yf 無此欄位，未能判定 |

## Retail social
- Reddit：WebSearch 未能直接取得 r/wallstreetbets 或 r/stocks 的 ANET 近期討論串（搜尋結果以 Motley Fool 留言區與第三方情緒頁為主），因此無法列出代表性討論串。AltIndex 的 Reddit 情緒分數為 88 / 100（偏多），但提及量低（頁面有一處寫約每月 3 則、另一處寫約每日 1 則，兩者互相矛盾）。整體 Reddit 量能判定為「低於平常」，偏多傾向來自第三方 NLP 估計，信心低。
- StockTwits / X：StockTwits 個股頁快照顯示情緒 30（bearish），但該頁面標示股價 $175.05 與 8/4 財報日，判斷為 2026 年 8 月前後的舊快照，不採為 12 月現況。AltIndex 綜合情緒 91 / 100（偏多），其月度序列為 4 至 8 月間 83 至 89，是目前可取得的最新有日期序列。TipRanks 部落客 32 則意見中 93.75% 偏多（日期不明）。X 未能取得有效樣本。
- Themes：(1) AI 網路與資料中心需求是主要多方論點；(2) 2027 展望與估值偏高是主要空方疑慮；(3) 財報後回檔常被視為加碼機會，StockTwits 相關報導標題以「散戶加碼」語氣為主（此類標題多屬 2025 年事件）；(4) 毛利率與 AI 支出強度為次要風險話題。
- 代表性引語（標題級，未逐字轉貼）："Retail's Doubling Down"（StockTwits 報導標題，Arista 於 Stargate 題材下跌時）。

## Insider activity
Net 6mo（2026-06-23 至 2026-12-23，yf `insider`）：公開市場買進 $0.00B；公開市場賣出 $1.59B（約 1,594M USD）。淨額為 -$1.59B，無任何公開市場買進。

| 內部人 | 職位 | 6mo 公開市場賣出 USD M | 筆數 | 備註 |
|---|---|---|---|---|
| Jayshree Ullal | CEO | 843.7 | 11 | 12/3 單筆約 $265.6M，為最大單筆；另 11/17 與 12/10 有贈與（非公開市場） |
| Andreas Bechtolsheim | >10% 持股人 | 702.6 | 13 | 非 officer，屬大股東；約每 2 至 4 週一次 |
| Kenneth Duda | President | 39.5 | 6 | 部分賣出伴隨 $14.15 選擇權行使 |
| Mark Templeton | Director | 2.8 | 3 | |
| Charles Giancarlo | Director | 2.3 | 2 | |
| Daniel Scheinman | Director | 1.6 | 1 | |
| Chantelle Breithaupt | CFO | 0.8 | 4 | 12/17 一筆與 10/6 股數金額完全相同（1,224 股 / $263,160），疑為資料重複，影響 < $0.3M |
| Lewis Chew | Director | 0.5 | 1 | |
| Todd Nightingale | President | 0.4 | 2 | 12/11 與 12/14 |
| Kelly Battles | Director | 0.1 | 1 | |

注意：yf 工具未標示交易是否屬 10b5-1 計畫，無法判斷賣出是否為預先排程。CEO 與 >10% 持股人合計占賣出金額約 97%，屬集中型減持。大量 null 金額的 officer / director 列（如 11/20 與 8/20 批次）應為獎勵歸屬或稅務扣繳，未確認，未計入淨額。

## Ownership shifts
- yf `major_holders`（快照）：內部人持股 17.2%；機構持股 73.2%（占流通股 88.4%）；機構家數 3,329。
- 機構持股的時間序列與 13F 季度變化未由工具提供，無法判定集中度是上升或下降。此項目以資料缺口標示，不作方向性結論。

## Net sentiment score
Composite：**中性偏多（信心：中）**
- 分析師面：偏多，信心高（100% 買進、評級趨勢上移）。
- 內部人面：偏空訊號（6 個月 $1.59B 公開市場賣出、零買進，集中於 CEO 與 >10% 持股人），信心中；大型成長股內部人賣出常見於持股多元化，不宜單獨解讀為看空。
- 散戶面：偏多但信心低（AltIndex 88 / 91 偏多，但 StockTwits 快照偏空且日期不明，Reddit 量能低，樣本薄）。

Divergence flag：**否**（散戶傾向與分析師傾向同向偏多）。
附帶旗標：**是**（內部人淨賣出與分析師買進面相反，為此報告最值得留意的分歧）。

資料缺口與可信度：
1. yf 直連於本次環境遭代理 403（fc.yahoo.com、query1 / query2.finance.yahoo.com、guce.yahoo.com），工具輸出未標示來源；若為快取，更新時間未知。
2. 無目標價歷史與帶日期的評級事件。
3. 無機構持股時間序列。
4. Reddit 無法直接取得 wallstreetbets / stocks 討論串，StockTwits 快照日期不明。

SENTIMENT REPORT COMPLETE
