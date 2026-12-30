# Sentiment — 3037.TW (欣興) as of 2026-12-31

資料限制：本次只使用 `pipeline/tools/yf` 與 WebSearch，依指示未對受限頁面做 WebFetch。Yahoo 端點有部分連線遭 proxy 403，但 rec_summary / recommendations / major_holders 有回傳資料。Reddit、StockTwits 未取得（依指示未抓取），以 WebSearch 摘要替代。過往 daily/ 報告未使用，缺項一律標示 DATA_UNAVAILABLE。

## Analyst consensus
目前共 18 家券商評等（rec_summary 0m）：5 Strong Buy / 12 Buy / 1 Hold / 0 Sell / 0 Strong Sell，買進方占 94%，無賣出評等。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 當期 (0m) | 5 | 12 | 1 | 0 | 0 |
| -1m | 5 | 12 | 1 | 0 | 0 |
| -2m | 6 | 12 | 1 | 0 | 0 |
| -3m | 6 | 12 | 1 | 0 | 0 |

- 近三個月變化：Strong Buy 由 6 降為 5，其餘不變，家數維持 18。屬於極小幅的評等收斂，非 Sell 方向的下修。
- 升降評等事件明細（upgrade / downgrade 日期與券商）：DATA_UNAVAILABLE。yf recommendations 回傳內容與 rec_summary 相同，只有彙總計數。
- 目標價（WebSearch，來源無明確日期，需保留疑慮）：平均目標價約 TWD 1,219（另一版本 TWD 1,189），高估值 TWD 1,575、低估值 TWD 650。單一投顧提出 TWD 915 目標價，並估 2027 年 EPS 約 35.17 元；另一法人估 40.23 元，但文中提醒需要相當高的營益率才能達成。
- 目標價的時間點不一致，本段只作方向參考。

## Retail social
- Reddit (r/wallstreetbets, r/stocks)：未取得（依指示不抓取）。DATA_UNAVAILABLE。
- StockTwits：未取得。DATA_UNAVAILABLE。
- PTT / Dcard 等中文社群：WebSearch 未找到可辨識的網友留言或討論串，搜尋結果幾乎全為財經媒體與投顧文章。
- X / 新聞鏈接：WebSearch 結果以媒體分析為主，偏多。
- 聲量（mention volume）對比歷史：DATA_UNAVAILABLE（無歷史基準）。
- 網友原文引述：無可用樣本，不附引述。
- 主要主題（來自媒體與投顧文章，非網友原話）：
  1. ABF 載板缺貨與漲價延續到 2027 年。
  2. 11 月營收連 9 個月創高（Winvest 記為 NT$197.51 億，年增約 71%）。
  3. 2027 年資本預算由 594 億增至 891 億，光復二廠預計 2027 Q2 起分期量產。
  4. 股價大幅回落後的風險提醒：技術面過熱（RSI 14 日約 85，來源無日期）、新產能多半要到 2027 下半年才開出。
  5. 公司啟動庫藏股：一則 12/8 董事會核准轉讓員工用的買回，期間 12/9 至 2027/2/1；另一則稱股價回落階段啟動庫藏股護盤。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列，無法區分「無交易」與「資料缺漏」（Yahoo cookie 取得失敗），不應解讀為零交易。
Notable: 無可用的 CEO / CFO / 董監事個別交易紀錄。
Corporate-level 買回：見上方 Retail social 第 5 點，屬公司行為，不計入內部人淨買賣。

## Ownership shifts
- 內部人持股：15.87%
- 機構持股：45.17%（流通股占比 53.69%）
- 機構家數：371
- 趨勢（季度變化）：DATA_UNAVAILABLE，僅單一時點快照。

## Net sentiment score
Composite: **bullish（偏多），信心：低至中**
- 分析師面：強烈偏多（18 家無賣出評等，目標價均高於多數近期股價）。
- 零售面：無法量化。搜尋結果偏多，但 Reddit、StockTwits、PTT 皆缺，樣本只來自媒體與投顧。
- 內部人面：DATA_UNAVAILABLE，不計入分數。
- 價格面：WebSearch 來源指出 10/5 收盤 1,325 元回落至 12/21 的 651 元，修正約 51%。此回落與分析師偏多形成張力，也是後續需注意的部分。
- 信心偏低的原因：缺少零售社群與內部人資料，且多數數字來源時點不一、彼此矛盾（例如 Q3 EPS 6.15 元與 Q3 稅後純益 100.52 億，兩者隱含股數差距大，無法在本報告內驗證，故不用於評分）。

Divergence flag: **無法判定（DATA_UNAVAILABLE）**。分析師明確偏多，但零售傾向缺乏可用樣本，無法確認是否與分析師方向相反。若日後補齊 Reddit / StockTwits 資料，需重新評估此旗標。

SENTIMENT REPORT COMPLETE
