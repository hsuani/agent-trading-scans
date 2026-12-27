# Sentiment — NVDA as of 2026-12-28

## Analyst consensus
65 家覆蓋：51 buy（含 11 strong buy）/ 12 hold / 2 sell / 0 strong sell（yf rec_summary，期間 0m）。買進佔比約 78%。
近期變化（月度計數）：
- 0m：51 buy / 12 hold / 2 sell
- -1m：50 buy / 12 hold / 2 sell
- -2m：59 buy / 2 hold / 1 sell
- -3m：59 buy / 2 hold / 1 sell

-2m 至 -1m 之間 hold 由 2 增至 12，buy 減少約 9 家，為本期最明顯的評級下修訊號。工具只回傳計數，無法辨識是哪幾家券商調整。
目標價變動：DATA_UNAVAILABLE（工具未提供 target price 歷史）。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（WebFetch 無法連線 www.reddit.com，本次無法取樣貼文與聲量）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com DNS 解析失敗，需於 session 網路設定中放行）。
- X / 新聞輿論（WebSearch，2026 年相關來源）：
  - 有報導引述 AI 產業情緒降至 HSBC 開始追蹤以來最悲觀水準，並指 NVDA 預估前瞻本益比約 9.8x。
  - 另有報導指股價自 10 月初起約下跌 44%，華爾街買進比例由約 90% 降至 77%，並提及董事會調查、出口管制與國會審查等風險。
  - 注意：這些來源為二手摘要，原文日期與數字無法於本次驗證（tikr.com 與部分來源無法連線）；搜尋結果中多筆 2025 年舊文已排除。
- 聲量（mention count）：DATA_UNAVAILABLE，無法與平常水準比較。

- Themes（僅依新聞來源）：AI 資本支出放緩風險、估值偏低但情緒惡化的背離、出口管制與監管／治理議題。
- 內部交易與股價走勢相關輿論：未取得社群原文，無法引用代表性貼文。

## Insider activity
Net 6mo（2026-06-28 至 2026-12-28）：$0 buys（公開市場買進）/ 約 $968M sells（約 USD 968M）。

主要賣出（USD M，依 yf insider 回傳值計算）：

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-09-02 | STEVENS MARK A | Director（間接持有）| Sale @ 220–226 | 1,848,501 | 410.8 |
| 2026-09-04 | STEVENS MARK A | Director（間接持有）| Sale @ 228–234 | 1,022,239 | 235.6 |
| 2026-09-18 | STEVENS MARK A | Director（間接持有）| Sale @ 220 | 1,366,000 | 300.1 |
| 2026-09-21 | TETER TIMOTHY S | General Counsel（間接）| Sale @ 223 | 30,460 | 6.8 |
| 2026-08-31 | TETER TIMOTHY S | General Counsel（間接）| Sale @ 217–219 | 30,000 | 6.5 |
| 2026-11-19 | TETER TIMOTHY S | General Counsel（間接）| Sale @ 146–157 | 30,000 | 4.5 |
| 2026-12-07 | DABIRI JOHN O | Director（直接）| Sale @ 130 | 439 | 0.06 |
| 2026-12-14 | TETER TIMOTHY S | General Counsel（間接）| Sale @ 127–129 | 30,463 | 3.9 |

- 非市場交易：多筆 Stock Award（Grant，價值 $0）與 Stock Gift（COXE TENCH C，Director，$0）；Grant 為薪酬性質，不計入買進。
- CFO KRESS COLETTE M. 於 2026-12-08 取得 209,946 股 Grant（$0），非公開市場買進。
- 無 CEO 或 CFO 公開市場買進／賣出紀錄（CEO 未出現在本期資料中）。
- 解讀：賣出金額高度集中於 2026 年 9 月高價區（約 $220–234），且多為 Director 間接持有的大額出售；12 月小額賣出價位約 $127–130。

## Ownership shifts
- 機構持股：71.9%（institutionsPercentHeld 0.719），機構數 7,842 家。
- 內部人持股：4.05%。
- 持股趨勢（季度變化）：DATA_UNAVAILABLE（工具僅提供單一時點快照）。

## Net sentiment score
Composite: **偏空（bearish）**，信心中等（medium-low）。
- 分析師：偏多（78% buy），但 hold 評級於近一個月明顯增加，屬偏多但有轉弱跡象。
- 內部人：偏空，6 個月內約 $968M 賣出、零公開市場買進，賣出集中於高價區。
- 新聞輿論：偏空至中性（情緒指標低點、股價跌幅約 44%、治理與出口管制議題）。
- 散戶社群：DATA_UNAVAILABLE，無法判斷。
- 信心受限因素：散戶來源全數缺失；新聞來源為未能驗證的二手摘要；無目標價歷史。

Divergence flag: **是（yes，有限度）**。分析師多數偏多，而內部人與新聞情緒偏空，兩者方向相反。因散戶資料缺失，無法確認散戶是否與分析師方向相反，此旗標僅依分析師與內部人／新聞比較得出。

SENTIMENT REPORT COMPLETE
