# Sentiment — S (SentinelOne) as of 2026-12-04

資料說明：Reddit（r/wallstreetbets、r/stocks）與 StockTwits 在本次環境皆無法存取（Reddit 被 WebFetch 擋下；api.stocktwits.com DNS 解析失敗），零售情緒僅能以搜尋摘要替代，可信度低。yfinance 的 `actions`、`news` 因 Yahoo CONNECT 403 無法取得，升降評等動態無法逐筆確認。內部資料最新交易日為 2026-11-09，之後 3 週以上的內部人交易可能未納入。

## Analyst consensus

目前 34 位分析師：**18 買進**（3 strong buy + 15 buy）/ **15 持有** / **1 賣出**（1 strong sell）。

| 期別 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 目前 (0m) | 3 | 15 | 15 | 0 | 1 | 34 |
| -1m | 3 | 15 | 16 | 0 | 0 | 34 |
| -2m | 3 | 15 | 15 | 0 | 1 | 34 |
| -3m | 3 | 16 | 15 | 0 | 0 | 34 |

- 評等分布近三個月幾乎沒有變化，買進側維持約 53%，持有約 44%，賣出側約 3%。
- 目前看不出明確的升降評等方向，本工具輸出未提供逐筆 upgrade/downgrade 日期。
- 搜尋摘要提到（未經原始來源驗證）：Rosenblatt、Wedbush 於 2026 年 10 月下旬維持買進並把目標價調至 $28 / $27；Bernstein 於 2026 年 9 月 17 日將評等下調，目標價由 $21 上調至 $25；Baird、Needham 於 10 月中旬維持正面評等。這些數字僅作參考，未與券商原文核對。
- 較舊的 Morgan Stanley（Equal Weight，目標價 $18）屬 2025 年底資料，已過時。

## Retail social

- **Reddit**：本次無法存取 r/wallstreetbets 與 r/stocks 搜尋結果，無法列出近期討論串與情緒傾向。搜尋摘要中的 AltIndex 站點稱「昨日投資類 subreddit 提及次數約 0」並給出 72/100「中性」分數，此來源時效與方法不明，不採信為當前數據。
- **StockTwits / X**：StockTwits API 無法連線。搜尋結果中有一篇 StockTwits 文章描述 S 盤前大跌約 18%，標題為「Retail Dip Buyers Are Loading Up」，顯示零售有逢低承接的敘事，但文章日期未能確認，無法對應到本次研究窗口。
- **聲量**：無法取得可量化的提及數，無法與常態比較。定性判斷為不確定。
- **傾向**：無法可靠判定，搜尋結果僅能顯示「散戶逢低買進」的單篇敘事，缺乏系統性樣本。
- **主題（依搜尋摘要歸納）**：CFO 交接與季報疲弱（"soft outlook"）、AI（Purple AI）成長動能與估值之爭、營收成長穩定性與企業銷售週期、內部人持續出售。

## Insider activity

6 個月窗口（2026-06-04 至 2026-12-04，資料止於 2026-11-09）：**買進 $0**，**賣出約 $30.2M**（31 筆 Form-4 賣出列，已排除選擇權行權與股票授予）。

| 人員 | 職稱 | 6 個月賣出（$M） | 占比 |
|---|---|---|---|
| Tomer Weingarten | CEO | 23.0 | 76% |
| Sonalee Parekh | CFO | 2.6 | 9% |
| Keenan Michael Conder | Officer | 1.4 | 5% |
| Robin Tomasello | Officer | 1.2 | 4% |
| Barry L. Padgett | President | 1.1 | 4% |
| Ana G. Pinczuk | Officer and Director | 1.0 | 3% |

- **Notable**：CEO Weingarten 2026-10-05 以約 $25.26 賣出 527,368 股（約 $13.3M），同日另有 500,000 股選擇權行權（行權價 $9.74）。CEO 其餘賣出多為每月固定股數（57,941 股上下），呈現規律性，可能屬 10b5-1 計畫，但本次資料無法確認計畫存在。
- **賣價軌跡**：2026-03 約 $13.4 → 2026-06 約 $14.6–15.7 → 2026-07 約 $17.7–18.8 → 2026-09 約 $19.4–19.9 → 2026-10 約 $25.3 → 2026-11 約 $21.9。賣壓集中於股價反彈後，但期間幾乎每月皆有高層賣出。
- **董事**：6 月 25 日為董事常規股票授予（無現金流），窗口內無董事現金買進。最近一筆董事現金買進為 Mark S. Peek 於 2025-12-16 以 $14.89 買進 40,000 股，已超出窗口。
- 資料中 Padgett 的職稱在不同日期分別顯示為 President 與 CFO，屬來源資料不一致，不影響總額。

## Ownership shifts

- 機構持股約 **88.8%**，內部人持股約 **0.9%**，機構數 679 家（資料期間 2026-09-30，13F）。
- 前幾大機構持股（截至 2026-09-30）：
  - BlackRock：24.7M 股（7.2%），季增 +7.2%，市值約 $634M
  - AQR：21.2M 股（6.2%），季減 -9.1%
  - Vanguard Portfolio Management：18.9M 股（5.5%），季減 -3.0%
  - First Trust Advisors：15.4M 股（4.5%），季增 +40.2%
  - Vanguard Capital Management：15.1M 股（4.4%），季增 +3.7%
  - Legal & General：11.2M 股（3.3%），季增 +15.2%
- 整體趨勢為增減互見，沒有單一機構主導的集中化或大幅撤出跡象。

## Net sentiment score

- **分析師面（偏多，中等信心）**：買進評等過半，近三個月穩定，無明顯降評趨勢。
- **內部人面（偏空，中等信心）**：6 個月零買進、賣出約 $30.2M，CEO 占 76%。SaaS 公司高層以 10b5-1 或股權分散為由賣出並非罕見，因此權重應低於買進訊號。
- **零售面（無法判定，低信心）**：Reddit 與 StockTwits 皆無資料，僅有單篇搜尋摘要顯示「逢低承接」敘事。
- **綜合**：**中性偏空（信心：低至中）**。分析師穩定偏多，內部人持續單邊賣出，零售面缺資料無法平衡。

**背離旗標：是（內部人 vs 分析師）**。分析師評等偏多，但高層交易單邊賣出，兩者方向相反。零售與分析師的背離無法判定，因零售資料缺失。內部人賣出規模大，且在股價 $25 附近集中出脫，值得在後續交易判斷中納入，但不應單獨作為方向依據。

資料來源：pipeline/tools/yf（rec_summary、recommendations、insider、inst_holders、major_holders）；WebSearch 摘要（Benzinga、Quiver Quantitative、StockTwits 新聞、Seeking Alpha 等，僅作輔助，未逐一驗證原文）。

SENTIMENT REPORT COMPLETE
