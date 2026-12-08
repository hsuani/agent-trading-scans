# Sentiment — FN (Fabrinet) as of 2026-12-09

資料來源限制：Reddit 與 StockTwits 無法取得，新聞搜尋結果多為未註明日期的快照，已逐項標註。

## Analyst consensus
9 家券商：7 buy（3 strongBuy + 4 buy）/ 2 hold / 0 sell。yf rec_summary 三個期間（0m、-1m、-2m）分布完全相同，近三個月無評等變動紀錄。

近期（2026 年）券商動作（來源為 WebSearch 彙整，非 yf 工具）：
- Barclays 8/18 目標價 $702 → $739，維持 overweight（1 月由 equal-weight 升級）。
- JPMorgan 目標價 $680 → $695，維持 neutral。
- Rosenblatt 維持 buy，目標 $750（5 月由 $715 上調）。
- Needham 7 月目標 $800 → $650，8 月重申 buy。
- Fox Advisors 8/19 由 equal weight 升至 overweight。
- Wall Street Zen 7 月由 buy 降至 hold。
- Weiss Ratings 8/12 降至 hold、8/26 回升至 buy。

目標價分布：各快照不一致（Benzinga 9/25 區間 $650–750，平均約 $706；Investing.com 平均約 $749）。這些目標價多為 9 月前後快照，與目前股價差距很大，應視為過時資料。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 回報無法連線 reddit.com。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 解析失敗（ENOTFOUND），需在 session 網路設定中允許該網域後才能重試。
- X / 新聞搜尋（WebSearch，皆未註明日期）：
  - Benzinga sentiment 頁面標示做空比率 6.1%，趨勢標為 bullish。
  - 另一頁面指出期權交易近期負面情緒多於正面。
  - 多頭論述集中於 AI 與資料中心需求；估值爭議為 forward P/E 約 36.7x。
- 聲量（buzz volume）：DATA_UNAVAILABLE，無法與平常基準比較。
- 散戶傾向：無法可靠判定。
- 主要主題（依新聞與股價走勢歸納，非散戶原文）：
  - 多方：AI 光學與資料中心需求、三季財報後的目標價上修。
  - 空方：毛利率壓力與零組件短缺（Q4 財報後）、AI 類股整體走弱、長期利率上升、資料中心建設反彈。
  - 股價回檔相關敘事：8 月財報後單日重挫約 15%，10 月出現連續 9 個交易日下跌，累計跌幅約 29%。

## Insider activity
統計區間：2026-06-09 至 2026-12-08（6 個月）。
- 公開市場買入：0 筆，淨買入 $0。
- 公開市場賣出：1 筆，約 $0.96M。
  - ARCHER EDWARD T（Officer）2026-09-03 賣出 2,500 股，成交價 $385.58–386.34，合計約 $0.96M。
- 其他為無現金對價的股票獎勵（Stock Award）：2026-08-11 與 08-20 由 CEO GRADY SEAMUS、CFO SVERHA CSABA、President GILL HARPAL S.、ARCHER 等人取得，屬例行薪酬授予，不列入淨買賣。
- 區間外參考：2026-05-22 Director BAHRAMI HOMA 賣出 2,500 股，約 $1.78M（$711.91/股），不在 6 個月區間內。
- 淨 6 個月：$0 買入、約 $0.96M 賣出。內部人沒有公開市場買入。

## Ownership shifts
- 內部人持股：0.26%。
- 機構持股：Yahoo 數字合計 103.8%，超過 100%，應視為重複計算，不可直接採用。機構數 979 家。
- 機構持股趨勢：DATA_UNAVAILABLE（僅有單一快照，無法判斷增減）。

## 股價背景（僅供判讀情緒，非交易建議）
- 最新快取收盤價：$314.34（2026-12-08，來自 prices/FN.csv 的前一完整交易日資料）。
- 52 週高點：$748.89（2026-05-14，依 Weiss Ratings 報導）。
- 自高點回落約 58%。
- 12/07 出現 140 萬股大量成交，之後收盤續跌；未查到此波動的明確原因。

## Net sentiment score
- 分析師：偏多（7/9 buy，0 sell，評等近三個月未變動）。
- 內部人：中性偏空（6 個月僅一筆約 $0.96M 公開市場賣出，無買入）。
- 散戶：無法判定（Reddit、StockTwits 皆 DATA_UNAVAILABLE，僅有未註明日期的期權與做空指標）。
- 綜合：中性，信心低。分析師評等偏多，但股價已大幅回落，且內部人沒有買入，資料缺口大。
- 背離旗標：無法判定。散戶情緒無資料，無法確認散戶傾向是否與分析師相反。分析師偏多與內部人無買入、股價大跌之間存在方向性背離，值得留意。

SENTIMENT REPORT COMPLETE
