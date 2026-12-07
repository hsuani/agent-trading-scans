# Sentiment — IONQ as of 2026-12-08

Reddit 與 StockTwits 無法取得，本報告的零售情緒部分為缺漏。

## Analyst consensus
12 buy（含 1 strong buy）/ 2 hold / 0 sell，共 14 位分析師（yf rec_summary，0m 期）。近 3 個月（-1m 至 -3m）分布完全相同，工具顯示期間內無評等上調或下調。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（目前） | 1 | 11 | 2 | 0 | 0 |
| -1m | 1 | 11 | 2 | 0 | 0 |
| -2m | 1 | 11 | 2 | 0 | 0 |
| -3m | 1 | 11 | 2 | 0 | 0 |

- 近期動向: yf 工具只給計數，無個別評等變化明細，因此無法確認升降評日期。網路搜尋的標題提到 Jefferies 首次給予 Buy、Mizuho 首次給予 Outperform，以及 2026-03-14 MarketBeat 的 Wall Street Zen 升至 Hold，但日期與內容未經工具驗證。
- 目標價: 搜尋摘要稱 12 月初中位數目標價約 USD 50，範圍 USD 40–70。來源混有 2025 年舊資料，僅供參考，未驗證。
- 股價脈絡（來源為新聞，未經工具驗證）: 11 月下跌約 13%，12 月 3 日一則報導稱上漲 18.4% 至 USD 34.09。另一則報導稱 2026 年迄今仍下跌約 23%。
- 基本面脈絡（搜尋摘要，未驗證）: 全年營收指引上修至 USD 505–515M（原 USD 450–460M）；市值約 USD 11.2B，約 29x trailing revenue。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 均回傳 "unable to fetch"，無法評估討論量與多空傾向。
- StockTwits / X: StockTwits API 因 api.stocktwits.com 無法解析（DNS 失敗）而不可用，需在 session 網路設定中放行。X 無直接資料，僅有媒體標題:
  - 247wallst（12/01）：「$20 是否為 IONQ 的 forever floor？」，偏質疑。
  - tikr：「IonQ 一週上漲 13%，量子股選擬結束了嗎？」，偏中性偏多。
  - tikr：「Q-Day 來得比預期快」，仍下跌 23%，「是否已觸底？」，中性。
  - 這些是媒體內容，不是散戶發言，不能當作散戶情緒。
- 聲量: 無法量化，無法與常態比較。
- 主要議題（僅依媒體標題歸納）: 估值（約 29x 營收）、獲利能力仍未解決、量子股整體輪動、2027 年產能已售罄的正面說法。

## Insider activity
過去 6 個月（2026-06-08 至 2026-12-08，yf insider，金額單位 USD）:
- 買入: 0 筆，USD 0
- 賣出: 4 筆，共 USD 0.60M（約 USD 602,780），涉及 3 位董事
- 淨額: 約 -USD 0.60M（淨賣出）

明細:
- 2026-06-18 Raymond John W.（Director）賣出 3,815 股，約 USD 0.21M（@ $55.01）
- 2026-06-18 Toledano Gabrielle B.（Director）賣出 2,757 股，約 USD 0.15M（@ $55.01）
- 2026-06-18 Chou Kathryn K.（Director）賣出 2,757 股，約 USD 0.15M（@ $55.02）
- 2026-09-10 Raymond John W.（Director）賣出 2,407 股，約 USD 0.09M（@ $37.21）

其他非現金交易: 2026-06-17 五位董事取得 4,526 股股票獎勵；2026-08-24 兩位董事取得 5,540 股股票獎勵，皆為 $0。

- 未見 CEO、CFO 等執行長級別的交易紀錄。
- 規模: 淨賣出約 USD 0.6M，相對約 USD 11.2B 市值極小，屬於董事獲利了結或例行性出售。

## Ownership
- 機構持股: 41.4%（institutionsPercentHeld 0.414），機構數 1,010
- 內部人持股: 0.62%
- 只有單一時點快照，無歷史序列，無法判斷機構集中度趨勢。

## Net sentiment score
- 分析師面: 偏多（12 buy vs 0 sell，但四個期間都沒變，動能偏靜態）
- 散戶面: 無資料（Reddit、StockTwits 不可用，X 僅有媒體標題）
- 內部人面: 中性偏空（6 個月淨賣出約 USD 0.6M，皆為董事，無公開市場買入）
- 綜合: 中性偏多（neutral-to-bullish）。信心: 低至中，因散戶端完全缺漏，且內部人與目標價資料未經完整驗證。

Divergence flag: 無法判定。散戶端無資料，無法比較散戶與分析師傾向。分析師（偏多）與內部人（淨賣出）之間有部分分歧，但董事賣出多與股票獎勵併發，常屬例行性質，訊號強度有限。

SENTIMENT REPORT COMPLETE
