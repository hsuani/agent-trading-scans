# Sentiment — 4977.TW (眾達-KY) as of 2026-12-27

資料說明：本次 Yahoo 相關端點 (recommendations、rec_summary、insider) 回傳空值，代理伺服器亦拒絕 Yahoo 與 TWSE 部分網域的連線 (HTTP 403)，因此分析師評級分布與內部人交易均無法由結構化來源取得。Reddit 的 WebFetch 被拒絕，StockTwits 依使用規範 (不以 WebFetch 讀取財經頁面) 未抓取。以下主要依 WebSearch 摘要，部分數據日期落後，信心偏低。

## Analyst consensus

DATA_UNAVAILABLE：buy / hold / sell 分布 (yf rec_summary 回傳空值)。

| 項目 | 內容 | 來源 / 時效 |
|---|---|---|
| 覆蓋家數 | 1 位分析師 | Investing.com 彙整，快照多為 7 月 |
| 評級共識 | 中立 (Hold) | 同上 |
| 12 個月目標價 | 132 TWD | 同上，已偏舊 |
| 近期評級變動 | DATA_UNAVAILABLE (yf recommendations 空值) | — |

近期 Hold 與 TP 132 TWD 相對 12/21 盤中漲停價 139 TWD 已略低，但因資料為 7 月快照，無法判定是否為現行目標價。

## Retail social

- Reddit：WebFetch 被拒絕 (r/stocks 與 r/wallstreetbets 皆失敗)，無法取樣。DATA_UNAVAILABLE。
- StockTwits：未抓取 (依規範不以 WebFetch 讀取財經頁面)。DATA_UNAVAILABLE。
- CMoney 股市社群 (WebSearch 摘要)：討論區同時有擔心跌停壓力與看好短線反彈的留言，整體偏理性、強調風險控管。摘要為搜尋引擎段落，未逐篇核實原文。
- 玩股網 (WebSearch 摘要)：列出 2026 年 11 月至 12 月多筆注意股紀錄 (當沖比率過高、六日累積跌幅過大)，屬於交易所處置／注意機制，非社群情緒，但會放大散戶關注度。一個技術分析機器人於 7 月 29 日判斷為偏空。
- 聲量：DATA_UNAVAILABLE (無可靠提及次數)。定性上，11 月至 12 月因股價大幅波動與注意股紀錄，話題熱度應高於平常，但無量化比較基準。

**Retail tilt：偏謹慎 / 略偏空 (mixed-to-bearish)，信心低。**

Themes：
1. 股價大幅波動與注意股／處置風險 (11 月六日累積跌幅約 30.57%，見玩股網摘要)。
2. 營收高成長 (11 月營收 2.21 億 TWD，年增 118.8%) 與股價表現之間的落差。
3. 2026 年 8 月現金增資 (認股基準日 8/17) 的稀釋疑慮，認購規模與資金用途未取得。
4. AI 高速傳輸題材的長期想像，屬文章觀點，非確定基本面結論。

## Insider activity

DATA_UNAVAILABLE：yf insider 回傳空值，WebSearch 未找到 2026 年董監事增減持申報內容。

- 董監持股比重：histock 統計 6/5 至 7/9 期間均為 9.42%，無變動紀錄；yf insidersPercentHeld 為 9.83%。兩者口徑與日期不同，未能協調。
- Net 6mo：DATA_UNAVAILABLE。
- 8 月現金增資可能改變董監持股比例，但參與認購情形未取得。

## Ownership shifts

- yf major_holders：機構持股比重 1.06%，機構家數 5 (yf 數值，日期不明)。
- 機構持股趨勢 (季度變化)：DATA_UNAVAILABLE。
- 注意：機構比重 1% 上下與一般台股個股口徑差異很大，且 yf 對台股機構持股的覆蓋可能不完整，不宜作為結論依據。

## Net sentiment score

Composite：**中性偏空 (neutral-to-bearish)，信心：低。**

依據：
- 分析師端：僅 1 位、評級中立、TP 132 TWD (舊快照)，無明確看多或看空訊號。
- 散戶端：討論偏謹慎，主要話題為波動與處置風險；技術面機器人偏空 (7 月)。
- 基本面訊號 (營收大幅成長) 為正面，但未被社群充分反映，此為資料中最大的不一致之處。
- 大部分量化來源缺失 (評級分布、內部人交易、Reddit、StockTwits)，綜合分數的可靠度有限。

Divergence flag：**否 (弱)**。分析師為中立，非看多，故散戶偏謹慎並非與分析師方向相反；但散戶偏空傾向與營收成長的基本面訊號存在落差，值得後續追蹤。信心低，不應單獨作為判斷依據。

本報告僅整理情緒資料，不構成交易建議。

SENTIMENT REPORT COMPLETE
