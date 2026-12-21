# Sentiment — 3081.TWO (聯亞) as of 2026-12-21

> 資料缺口摘要: Reddit (r/wallstreetbets, r/stocks) 無法連線, StockTwits 網域無法解析 (需在 session 網路設定中允許 api.stocktwits.com), Yahoo 即時呼叫失敗改用 repo cache (refreshed 2026-12-21 14:53 UTC)。cache 內 insider 為空陣列, inst_holders 為空, 故內部人交易與法人增減趨勢均為 DATA_UNAVAILABLE。rec_summary 四個期間 (0m 至 -3m) 分布完全相同, 疑為快照而非真實評等異動紀錄。

## Analyst consensus
單位: 家數 (yf rec_summary, period 0m; cache 同步)

| 評級 | 家數 | 占比 |
|---|---|---|
| strongBuy | 1 | 10% |
| buy | 7 | 70% |
| hold | 1 | 10% |
| sell | 1 | 10% |
| strongSell | 0 | 0% |

合計 10 家, 買入類 (strongBuy + buy) 8 家, 占 80%; 持有 10%; 賣出類 10%。

目標價 (yf info, TWD): 平均 2,645 元, 最高 4,800 元, 最低 982 元。以現價 1,580 元計, 平均目標價隱含上行約 67%, 但區間極寬 (最高/最低約 4.9 倍), 離散度大, 平均值參考價值有限。

Recent moves: DATA_UNAVAILABLE。yf recommendations 四期完全一致, 無法判讀近期升降評等。WebSearch 找到的個別券商觀點互相矛盾, 且與 yf 目標價量級不符:
- 2026/3/26: 一家美系外資目標價由 1,081 上調至 1,505 元, 評等由 Buy 調為 Neutral (來源: wantrich / ctee 報導)。
- 2026/8/13: 一家日系外資目標價由 586 上調至 900 元, 維持 Sell, 理由為估值已偏高 (來源: wantrich 報導)。586 與 900 元可能是除權息調整前後的數字, 未經確認。
- Investing.com 聚合快照 (日期不明, 疑為 7 月): 6 買 / 1 持有 / 1 賣, 平均目標價約 2,376 至 2,463 元, 與 yf 10 家口徑不同, 僅供參考。

結論: 券商評等的方向性 (多數買入) 可確認, 但「近期調升/調降」的時序無法以可靠來源確認。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 JSON 搜尋被擋 (fetch 失敗)。soft-fail。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析網域, soft-fail。
- X: 未取得直接貼文樣本。
- PTT / Mobile01: 搜尋未找到站內散戶發言。無法量化討論量, 不以推測補齊。
- 替代來源 (新聞與基本面報導, 非散戶情緒直接樣本):
  - 11 月合併營收約 6.36 億 TWD, 月增 11.55%, 年增 202.44%, 首度突破 6 億元 (來源: 財經媒體報導, 日期為 2026/12 初)。
  - 11/20 股價跌停, 收 1,365 元, 跌幅 9.90%, 與營收大增形成「利多不漲」的對比, 被媒體用來提出「要靠多少獲利撐住」的估值問題。
  - 聯亞曾被櫃買中心列為注意股, 原因包括本益比與股價淨值比偏高、週轉率高, 以及單一投資人當日買進金額占比高 (來源: 旺得富報導, 日期不明)。
- Buzz volume: 無法量化 (無可用提及次數)。依新聞能見度判斷屬中高, 但多為媒體報導而非散戶自發討論, 信心低。

Themes:
- 營收與 AI 資料中心需求: 高速光通訊、矽光子 (silicon photonics)、1.6T 量產與 3.2T 送驗 (媒體報導)。
- 估值與過熱警示: 高本益比、注意股與交易管制, 是最常見的反方論點。
- 大戶集中 (低信心): 一篇未註明日期的報導指出, 400 張以上大戶持股比例由 2025/11 的 40% 升至 48.51%, 散戶由 28.32% 降至 21%。此為籌碼分級統計, 不必然等同法人買進, 且文章觀點偏個人解讀。

Retail tilt: 混合偏多 (mixed-to-bullish)。多頭論點集中於營收與題材; 空頭或警示論點集中於估值、注意股與股價在利多後下跌的走勢。樣本量不足, 信心低。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列, 但同時 Yahoo 即時連線失敗且 cache 內亦為空, 無法區分「無交易」與「資料缺失」。不將空陣列解讀為無交易。

Notable: 無可確認之具體交易紀錄。WebSearch 未找到 2026 年董監事持股轉讓申報的個別公告。

- 參考 (第三方, 非官方, 日期不一): 董監持股比重約 8.4% 至 8.6%, 近期呈小幅下降趨勢 (前一日報告引用, 本次未獨立驗證)。
- yf major_holders 顯示內部人持股 13.94%, 口徑與上述不同 (可能包含大股東或質押口徑差異)。
- 建議以公開資訊觀測站 (MOPS) 「董事、監察人持股異動」與「內部人持股轉讓事前申報」核對。

## Ownership shifts
- insidersPercentHeld: 13.94% (yf major_holders)
- institutionsPercentHeld: 31.12%
- institutionsFloatPercentHeld: 36.16%
- institutionsCount: 88 家
- 趨勢: DATA_UNAVAILABLE。yf 僅提供單一時點快照, inst_holders 為空, 無法判斷法人增減。

## Net sentiment score
Composite: **偏多 (bullish-leaning), 信心: 低-中**

理由:
- 分析師面: 80% 買入類, 平均目標價隱含上行空間, 偏多。但區間極寬, 近期評等時序無法驗證, 且有 1 家 Sell 與 1 家 Hold。
- 散戶/媒體面: 營收爆發支撐偏多敘事, 但估值警示、注意股與利多後的跌停走勢使論點不穩, 整體混合偏多。散戶樣本缺失 (Reddit、StockTwits、PTT 皆無法取得)。
- 內部人面: DATA_UNAVAILABLE, 不納入評分。
- 籌碼面: 單點快照顯示法人持股 31% 左右, 無趨勢資料, 僅作背景參考。

Divergence flag: **否 (無明顯背離)**。以可得樣本, 分析師與媒體/散戶敘事同向偏多, 但兩者都伴隨估值過高與過熱風險的警示。若取得 Reddit、StockTwits 或 PTT 完整資料, 或 MOPS 內部人申報, 此判斷可能改變。

Data gaps summary:
- Reddit: 無法連線 (soft-fail)
- StockTwits: 網域無法解析 (soft-fail, 需 allowlist)
- Yahoo 即時資料: 連線失敗, 使用 repo cache (2026-12-21 14:53 UTC)
- 內部人交易: cache 與即時皆為空, DATA_UNAVAILABLE
- 法人增減趨勢: inst_holders 為空, DATA_UNAVAILABLE
- 券商評等時序: 四期相同, 個別券商報告互相矛盾, 未能確認

Sources (WebSearch, 僅作補充, 未逐一開啟全文):
- wantrich.chinatimes.com (2026/3/26, 2026/8/13 券商觀點報導)
- ctee.com.tw (2026/3/26 券商觀點)
- hk.investing.com/equities/landmark-optoelectronics-consensus-estimates (聚合快照, 日期不明)
- pocket.tw 口袋學堂 (11/20 跌停報導)
- moneyweekly.com.tw (大戶持股比例報導, 日期不明)
- uanalyze.com.tw 與 cnyes (法說與營收報導)

SENTIMENT REPORT COMPLETE
