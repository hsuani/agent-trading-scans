# Sentiment — LAES as of 2026-12-08

## Analyst consensus
2 buy（含 1 strong buy）/ 0 hold / 0 sell（yfinance rec_summary，0m 與 -1m 數字相同，近一個月無評等變動）。
近期升降評: 無可見 upgrade / downgrade。覆蓋家數只有 2 家，樣本很薄。
目標價: 工具未提供。網路搜尋找到的平均 12 個月目標價 5.875 來源為 investing.com 快照，日期不明（部分片段提到 2026 年 4 月），與近期股價約 1 美元差距過大，視為過期資料，不採信。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 JSON 搜尋於 WebFetch 被限流（safety check rate-limited），重試後仍失敗，無法計算提及量或語氣。
- StockTwits / X: StockTwits API 無法解析網域（api.stocktwits.com 不在允許網路清單內），跳過。X 無直接資料。
- 新聞 / 媒體語氣（替代觀察）: 11 月出現明顯下跌報導。AAII 動能分數 8，評為 Very Weak。Tickeron 認為無公司層面催化劑，歸因於量子運算類股的 sympathy selling，並提到 Euronext Paris 次級上市（不增發、不募資）與股份數增加造成稀釋。另有一則 11 月下旬反彈報導（AAII，內容未讀取）。
- Themes（僅依新聞推估）: 量子類股連動賣壓、稀釋疑慮、跌破長期均線、股價趨勢轉弱。
- Retail tilt: 無法判定（資料缺口）。

## Insider activity
過去 6 個月（2026-06-08 至 2026-12-08）以公開市場交易計:
- 買入: 0 股 / $0M
- 賣出: 約 115,000 股 / 約 $0.25M（全部為 ENGUENT JEAN-PIERRE，職稱 Officer，職稱細節未提供）
- 賣出時間分散於 2026-07-08、08-05、09-03、10-06、11-03，每次 15,000 或 35,000 股，價位約 $1.38–$2.82，呈規律性出清。

Notable:
- ENGUENT JEAN-PIERRE, Officer, 規律性賣出（最近一筆 2026-11-03，35,000 股 @ $1.38，約 $48K）。
- CEO MOREIRA CARLOS CREUS 與 CFO O'HARA JOHN CHARLES: 6 個月窗口內無公開市場賣出。他們在 2026-05-29 至 06-05 間以約 $3.50 賣出（窗口之外）。
- 2026-11-13 CEO 以 $0.01 行使衍生證券 1,606,226 股（行使成本約 $16K，非買入）；2026-11-16 CFO 行使 160,624 股。工具資料未顯示行使後是否賣出，需追蹤後續 Form 4。
- 解讀: 無內部人買入，賣出集中於單一高階員工，且 CEO/CFO 在股價崩跌後未在公開市場賣出，也未買入。淨情緒偏空但金額小。

## Ownership shifts
- 內部人持股 3.79%；機構持股 7.53%（float 口徑 7.82%）；機構家數 119。
- 僅有單一快照，無法判斷趨勢。機構持股比例低，籌碼偏散。

## Net sentiment score
Composite: **偏空（bearish），信心：低-中**
- 分析師（2 buy / 0 sell）偏多，但樣本薄、目標價資料過期，權重低。
- 內部人: 無買入、有規律賣出，偏空，金額小。
- 價格與新聞: 股價自 2026 年 6 月約 $3.5 一路下跌至 11 月低點約 $1 區間（來源數字不一致，需以即時報價核對），動能與趨勢偏空。
- 散戶: 無資料，無法納入。

Divergence flag: **部分分歧（yes，限分析師 vs 內部人/價格）**。分析師評等偏多，與內部人賣出及股價走弱方向相反。散戶端資料缺失，無法確認是否完整分歧。

## 資料缺口與限制
- Reddit、StockTwits 無法取得；散戶部分只能以新聞替代。
- 股價數字在不同來源差異很大（約 $0.96 至 $2.37 不等），本報告僅引用方向性描述，使用前須以即時報價核對。
- 本報告日期標示為 2026-12-08（任務指定）；系統時鐘顯示為 2026-12-07，請留意。
- 本報告僅為情緒分析，不構成交易建議。

SENTIMENT REPORT COMPLETE
