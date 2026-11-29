# Sentiment — 2344.TW (華邦電 Winbond) as of 2026-11-29

資料狀態說明：Reddit、StockTwits 依指示未抓取（sandbox egress 封鎖），標記 DATA_UNAVAILABLE。yf 工具的 Yahoo 端點無法連線（403 / cookie 失敗），`rec_summary` 與 `major_holders` 可能來自 repo cache，快照日期未在輸出中標示，視為未完全確認。`insider` 與 `inst_holders` 回傳空陣列。

## Analyst consensus

rec_summary（最新期 0m）：**7 buy（含 3 strongBuy + 4 buy）/ 1 hold / 0 sell**，共 8 家。

| 期間 | strongBuy | buy | hold | sell | strongSell | 合計 |
|---|---|---|---|---|---|---|
| 0m（最新） | 3 | 4 | 1 | 0 | 0 | 8 |
| -1m | 4 | 4 | 0 | 0 | 0 | 8 |
| -2m | 4 | 4 | 0 | 0 | 0 | 8 |
| -3m | 4 | 3 | 0 | 0 | 0 | 7 |

- 近一季趨勢：評等結構仍以買進為主，最新期首次出現 1 家持有，strongBuy 由 4 降為 3。賣出評等全期為 0。
- 目標價變動（DATA_UNAVAILABLE 為方向性確認）：
  - 媒體稱中信投顧因估值調整下修目標價，今、明年 EPS 估 23.85 元、50.08 元（TWD）。
  - 另一則搜尋結果稱中信將評等調升為「買進」、目標價 200 元。兩者時間點與方向互相矛盾，無法確認哪一則為最新。
  - 其他外電標題（Nasdaq / Fintel）「目標價調升 73.14% 至 51.51」、「調升 41.40% 至 97.54」，日期與幣別皆無法確認，不採用。
- 個別券商（搜尋轉述，未確認）：JPMorgan 維持 Buy；Morgan Stanley 2026 年 3 月下調至 Hold，目標價 155（幣別未確認）。
- 法人整體：多數維持買進，但報導指出記憶體股 10 月以來幾乎全遭法人砍目標價。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 未抓取）。
- StockTwits：DATA_UNAVAILABLE。
- X / 社群聲量：DATA_UNAVAILABLE（僅有媒體轉述）。
- PTT（經由媒體轉述，非原始討論串）：多空分歧。
  - 多方：AI 需求推動記憶體成長，持續加碼。
  - 空方：市場資金轉向其他族群，短期缺乏上漲動能。
  - 注意：搜尋結果中的 PTT 圖片時間點為 2026 年 4 月，非 11 月最新討論，此部分時效性低。
- 媒體情緒（時效性較高）：
  - LTN 標題「記憶體股殺聲隆隆！華邦電盤中摜破 100 元大關」，並附股民留言「記憶體 is over」。
  - 聲量定性：11 月法說會前後與股價大跌期間，媒體報導量明顯高於一般水準；無定量提及次數，標記 DATA_UNAVAILABLE。
- 散戶語調：偏空至中性。價格走勢弱，但基本面敘事（產能擴張、NOR Flash 供需轉緊）仍被多方引用。

## Price context（影響情緒的背景）

- 11/3 法說會前股價一度跌停；11/4 早盤回測約 140 元。
- 11/13 收盤 125 元（-1.96%）。
- 11/19 盤中一度跌破 100 元，已連續 5 個交易日走跌（媒體報導）。
- 11/14 外資賣超 42,266 張（媒體報導）。
- 注意：11/13 收盤至 11/19 盤中跌破 100 元，隱含約 20% 週跌幅，此價格路徑未經行情來源核對，列為未確認。

## Insider activity

Net 6mo：yf `insider` 回傳空陣列，**DATA_UNAVAILABLE**（無法確認 6 個月淨買賣金額，亦無法區分 CEO/CFO 與其他董監）。

## Institutional / ownership

yf `major_holders`（快照日期未標示，可能為 cache）：
- insidersPercentHeld：28.85%
- institutionsPercentHeld：23.90%（float 內佔比 33.58%）
- institutionsCount：223 家

`inst_holders` 回傳空陣列，機構持股的季度變化趨勢：**DATA_UNAVAILABLE**。
媒體另報外資 11/14 單日賣超 42,266 張，顯示近期外資屬淨賣方，但無法確認是否延續為整體籌碼趨勢。

## Fundamentals cross-check（用於校驗單位）

- 第 3 季稅後純益 354.22 億 TWD，單季 EPS 7.58 TWD。反推流通股數：354.22 億 ÷ 7.58 ≈ 4.67 億股，與 Winbond 已知股本量級一致，數字單位正確。
- 前 3 季累計 EPS 15.32 TWD。
- 第 3 季毛利率 70.6%，較上季 +4.4 個百分點。
- 2026 年全年資本支出約 395 億 TWD（約 95% 為產線設備）。
- 董事會核准高雄廠擴建資本支出約 731.63 億 TWD，預計 2029 年下半年小量出貨。
- 管理層（陳沛銘）：第 4 季非 AI 需求偏弱，整體營運仍預期成長但力道低於第 3 季；2027、2028 年市況被形容為無虞。

## Net sentiment score

- **分析師（Analyst）**：偏多（bullish）。7/8 家買進、0 家賣出；最新期出現 1 家持有，為近期小幅轉弱跡象。信心：中。（樣本僅 8 家，快照日期未確認。）
- **散戶與媒體（Retail / media）**：偏空至中性（bearish-to-neutral）。股價 11 月大幅走弱、外資連續賣超，PTT 意見分歧。信心：低（缺少 Reddit / StockTwits 等定量來源，PTT 內容為轉述且時效性不足）。
- **內部人（Insider）**：DATA_UNAVAILABLE，不納入評分。
- **機構籌碼（Institutional flow）**：偏空（外資單日大幅賣超），趨勢無法確認。信心：低。

**綜合（Composite）**：中性偏多（neutral-to-bullish）的分析師評等，與偏空的價格動能與籌碼面並存。整體信心：低至中（資料缺口多，多項數字來自媒體轉述或快照時間不明）。

**Divergence flag：YES。** 分析師評等偏多，而散戶與媒體語調及股價動能偏空，兩者方向相反。此類背離常見於基本面仍獲上調、但短線籌碼被賣壓壓低的情境，值得下游 debate 階段檢視是否屬於「評等滯後」或「共識已反映」。

## Structured summary

- 分析師共識：8 家中 7 買進 / 1 持有 / 0 賣出；近 3 個月買進家數略增，最新期出現 1 家持有。
- 機構與內部人淨流向：外資 11/14 單日賣超 42,266 張（媒體）；內部人 DATA_UNAVAILABLE；機構持股 23.90%，家數 223，季度趨勢 DATA_UNAVAILABLE。
- 散戶情緒語調：偏空至中性，PTT 多空分歧，Reddit / StockTwits DATA_UNAVAILABLE。
- 背離旗標：YES（分析師偏多 vs 散戶與價格動能偏空）。

## Unconfirmed / DATA_UNAVAILABLE 清單

1. Reddit、StockTwits、X 定量聲量與情緒：DATA_UNAVAILABLE。
2. 目標價調整方向（中信下修 vs 調升至 200 元）：互相矛盾，未確認。
3. 外電目標價（51.51、97.54）：日期與幣別未確認，未採用。
4. JPMorgan、Morgan Stanley 評等：來自搜尋轉述，未經 yf 核對。
5. 內部人 6 個月淨買賣：DATA_UNAVAILABLE。
6. 機構持股季度趨勢與 inst_holders 明細：DATA_UNAVAILABLE。
7. rec_summary 與 major_holders 的快照日期：未標示，可能為 cache。
8. 11/19 跌破 100 元與 11/13 收盤 125 元之間的價格路徑：未經行情來源核對。

SENTIMENT REPORT COMPLETE
