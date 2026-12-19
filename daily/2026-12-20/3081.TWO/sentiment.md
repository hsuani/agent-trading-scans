# Sentiment — 3081.TWO (聯亞) as of 2026-12-20

> 資料缺口: Reddit 與 StockTwits 無法連線 (見下方), Yahoo 內部人交易資料取得失敗, 內部人淨買賣無法確認。analyst 資料來源 (yf rec_summary) 的評級分布在 4 個月期間完全相同, 疑為快照, 非真實異動紀錄。

## Analyst consensus
單位: 家數 (rec_summary, period 0m)

| 評級 | 家數 |
|---|---|
| strongBuy | 1 |
| buy | 7 |
| hold | 1 |
| sell | 1 |
| strongSell | 0 |

合計 10 家, 買入類 (strongBuy + buy) 8 家, 占 80%。

Recent moves: yf recommendations 回傳的 0m 至 -3m 分布完全一致, 無法從中判讀近期升降評等。WebSearch 找到的外資觀點 (2025/10 資料): 一家外資維持「中立」, 目標價由 306 元上調至 392 元。另一篇 (2026/9 前後) 提到一家美系外資看好矽光子與磷化銦需求, 一家日系外資認為股價大漲後評價偏高、態度保守。Investing.com 快照 (7 月) 平均目標價約 2376 元, 快照日期偏舊, 僅供參考。

## Retail social
- Reddit: 無法取得 (r/wallstreetbets 與 r/stocks 的 JSON 搜尋被擋, 回傳 "unable to fetch")。soft-fail。
- StockTwits / X: StockTwits API 無法解析網域 (ENOTFOUND), soft-fail, 需在 session 網路設定中允許 api.stocktwits.com。X 無直接資料。
- PTT / Mobile01: 站內討論串未被搜尋引擎收錄, 找不到直接的論壇發言。能找到的唯一散戶向訊號是 PTT Stock 板的標題 "[情報] 3081 聯亞7月營收" (轉貼營收數據, 語氣偏多)。
- 替代來源: 新聞與籌碼站 (cnyes、udn、wantrich、histock、nStock) 的報導, 以營收與題材為主, 不是散戶情緒的直接樣本。
- Themes:
  - 營收爆發: 7 月營收 5.01億 TWD (501,210 仟元), 年增 176.54%, 今年累計年增 120.95%; 6 月營收 4.21億 TWD 為歷史單月新高。驗算: 501,210 仟元 × 1,000 = 5.01億 TWD, 與年增率量級一致。
  - 題材: 數據中心、矽光子 (silicon photonics)、磷化銦 (InP)、潛在 CPO 布局。
  - 估值過高: 2026/9 公告當日本益比 241.39、股價淨值比 54.99, 是常見的風險論點。
  - 交易管制: 2026/11/23 公告 11/24–11/30 以人工管制撮合 (單筆 10 張或當日累計 30 張須預收款券), 通常代表短期過熱。2026/8/27 亦曾列為注意股。
  - 波動: 股價曾單日跌 9.76% (約 1525 元), 今年以來漲幅約 155% 但自高點已回落約 51% (histock 快照, 日期不明)。

Retail buzz volume: 無法量化。依可得來源判斷屬中等偏高, 集中在營收與題材, 而非大量散戶論壇討論。

Retail tilt: 偏多 (以營收與題材為主), 但伴隨對估值與交易管制的警示, 整體為 混合偏多 (mixed-to-bullish), 樣本量小, 信心低。

## Insider activity
Net 6mo: 無法確認 (yf insider 回傳空陣列, 但 Yahoo 連線同時失敗, 無法區分「無交易」與「資料缺失」)。

替代參考 (第三方籌碼站, 非官方申報): 董監持股比重 2026/5 約 8.56%, 2026/7/3 約 8.45%, 小幅下降約 0.1 個百分點。yf major_holders 顯示內部人持股 13.94%。董事長張景溢透過華盛國際投資股份有限公司持股 (登記資料, 更新時間不明)。

Notable: 無可確認之具體交易紀錄。建議以公開資訊觀測站 (MOPS) 董監事持股申報資料核對。

## Ownership shifts
- insidersPercentHeld: 13.94%
- institutionsPercentHeld: 31.12%
- institutionsFloatPercentHeld: 36.16%
- institutionsCount: 88 家
- 趨勢: yf 僅提供單一時點快照, 無法判斷法人增減趨勢。

## Net sentiment score
Composite: **偏多 (bullish-leaning), 信心: 中低**

理由:
- 分析師面 (80% 買入類) 偏多, 但評級分布不隨時間變動, 近期動向無法驗證, 信心受限。
- 散戶面以營收爆發與題材為主, 偏多, 但論壇樣本缺失, 且同時出現過熱警示 (交易管制、注意股)、極端估值 (本益比約 241) 與大幅波動, 偏多論點不穩。
- 內部人面無法判讀, 不納入評分。

Divergence flag: **否 (無明顯背離)**。分析師與散戶 (以可得樣本) 同向偏多, 但兩者皆伴隨估值與過熱風險的警示。若後續取得 Reddit/StockTwits 或 PTT 完整資料, 此判斷可能改變。

Data gaps summary:
- Reddit: 無法連線 (soft-fail)
- StockTwits: 網域無法解析 (soft-fail)
- Yahoo 內部人交易: 連線失敗, 無資料
- 股價與市值: 來源時點不一, 本報告未採用

SENTIMENT REPORT COMPLETE
