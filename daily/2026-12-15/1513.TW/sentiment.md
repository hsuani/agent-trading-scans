# Sentiment — 1513.TW 中興電 as of 2026-12-15

> 資料時效注意：本報告以 repo cache（`prices/yf/1513.TW.json`，於 2026-12-14 09:43 UTC 更新）為主，為 Yahoo 即時 feed 被 proxy 阻擋時的備援。最新收盤價為 2026-12-14 cache 值 134.0 TWD，無 2026-12-15 行情。Retail 搜尋結果時間點分散，多數不在 12 月。

## Analyst consensus

8 位分析師：1 strongBuy / 6 buy / 1 hold / 0 sell（等同 7 買進、1 持有、0 賣出，買進比重約 88%）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 目前 (0m) | 1 | 6 | 1 | 0 | 0 |
| -1m | 1 | 6 | 1 | 0 | 0 |
| -2m | 1 | 6 | 1 | 0 | 0 |

- 近三個月評等分布未變，無升評或降評紀錄（cache 只有三個快照，無逐筆評等變動）。
- 目標價（Yahoo cache，8 位）：平均 183.9 TWD、最高 214、最低 166。相對 134 TWD 收盤，平均目標價隱含約 +37% 上行空間。
- 目標價時間序列（新聞搜尋，非 cache，僅供參考）：2025-10 有投顧目標價由 200 下修至 176；2026-01 有 219；2026-04 台新 186；2026-06 上看 195；2026-08 Investing.com 平均 185.5。近期法人目標價集中於 186 至 195。
- 2026 EPS 預估分歧大，搜尋結果提及區間約 8.53 至 12.29 TWD（來源為新聞摘要，未逐一驗證）。
- 業績 vs 預期（cache earnings_dates）：2026-11-12 公布 Q3 EPS 2.61 vs 預估 2.50（+4.4%）；2026-08-12 Q2 EPS 2.56 vs 2.21（+16.1%）；2026-05-14 Q1 EPS 1.00 vs 1.82（-45.0%）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次未直接查詢。任務要求以 WebSearch 取代 WebFetch，且 Reddit 對台股個股討論覆蓋有限。結果：DATA_UNAVAILABLE。
- StockTwits：未查詢（台股個股覆蓋極少）。DATA_UNAVAILABLE。
- PTT 股版 / Dcard：WebSearch 未找到 2026 年 12 月的討論串，僅有新聞與法人分析。DATA_UNAVAILABLE（無直接 retail 文本可引用）。
- X / 新聞鏈接：未發現可引用的 retail 論述。
- 間接活躍度指標：Goodinfo 搜尋摘要顯示 12/11 當沖成交 823 張、當沖率約 45%（非 cache 數據，來源為搜尋摘要，未驗證）。10 日均量 1.32M 股，3 個月均量 1.96M 股。整體顯示短線交易比重偏高。
- Retail 聲量：無可計算的提及次數。定性判斷為低於產業龍頭水準，但缺乏樣本，不作為結論。
- Retail 傾向：無法判定（樣本不足）。

主要題材（新聞與法人報告中反覆出現，非 retail 原文）：
- AI 資料中心與半導體擴廠帶動 GIS（氣體絕緣開關）需求，管理層表示「只要用電就需要 GIS」。
- 台電強韌電網計畫與民間電廠 EPC 為明年成長動能。
- 在手訂單高檔：法說會提及在手訂單約 431 億 TWD（新聞引述）。
- 台積電美國亞利桑那二期供應鏈訂單，被視為利多。
- Q2 毛利率回升至 28.44%（新聞引述）。
- 股價風險：2026-06-04 高點 201，11-20 低點 127，現價 134，較高點回檔約 33%。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`insider` 工具回傳空陣列（live feed 被 403 阻擋，cache 亦為空）。空陣列無法區分「期間內無申報」與「資料缺漏」，故不能判定為零淨買賣。未找到 CEO/CFO 或其他董監事買賣紀錄。

## Ownership shifts

- 內部人持股 19.94%（單一快照）。
- 法人持股 14.37%，法人流通股占比 17.95%，法人家數 56 家（單一快照）。
- 趨勢：無時間序列（cache 只有單一時點快照，inst_holders 為空），無法判定集中度變化方向。

## Net sentiment score

- 分析師面：偏多。7 買 / 1 持有 / 0 賣，目標價平均高於現價約 37%，但近三個月無評等變動。信心：高（分布）。
- 內部人面：無法判定（DATA_UNAVAILABLE）。
- Retail 面：無法判定（樣本不足）。
- 價格動能面：偏弱。現價 134 仍在 52 週區間下半部，較高點回檔約 33%，儘管 Q2、Q3 連續 EPS 超預期。

**Composite: 偏多（analyst-driven），信心：中低。** 結論主要依賴分析師評等，缺少 retail 與 insider 驗證，缺乏逐筆評等變動也降低時序判斷力。

**Divergence flag: 是（價格面 vs 分析師面）。** 分析師全面偏多、EPS 連續超預期，但股價自 6 月高點回落約 33%。Retail 傾向無法判定，故無法判斷 retail 與分析師是否背離。本報告不給出交易建議。

## Data gaps

- 即時 Yahoo feed 因 proxy 403 無法連線（fc.yahoo.com、query1/query2.finance.yahoo.com、guce.yahoo.com）。所有數值取自 2026-12-14 cache。
- Reddit、StockTwits、PTT、Dcard：未取得可用樣本。
- insider 與 inst_holders：cache 為空陣列。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 收盤價（cache，2026-12-14） | 134.0 | TWD |
| 市值 | 約 662 | 億 TWD（134 × 4.94 億股，ret. marketCap 662.06 億） |
| 分析師家數 | 8 | 位 |
| 買進 / 持有 / 賣出 | 7 / 1 / 0 | 含 strongBuy 1 |
| 買進比重 | 87.5% | 7 / 8 |
| 目標價 平均 / 高 / 低 | 183.9 / 214 / 166 | TWD |
| 目標價隱含上行（平均） | +37.2% | 相對 134.0 |
| 52 週高 / 低 | 201 / 127 | TWD |
| 距 52 週高 | -33.3% | 相對 201 |
| Trailing P/E | 14.6 | 倍 |
| Forward P/E | 12.8 | 倍 |
| Trailing EPS | 9.19 | TWD |
| Q3 2026 EPS（實際 / 預估） | 2.61 / 2.50 | TWD，+4.4% 超預期 |
| Q2 2026 EPS（實際 / 預估） | 2.56 / 2.21 | TWD，+16.1% 超預期 |
| Q1 2026 EPS（實際 / 預估） | 1.00 / 1.82 | TWD，-45.0% 低於預期 |
| 10 日平均成交量 | 132 萬股 | 約 1,323 張 |
| 3 個月平均成交量 | 196 萬股 | 約 1,955 張 |
| 當沖率（12/11，搜尋摘要） | 約 45% | 未驗證 |
| 內部人持股 | 19.9 | % |
| 法人持股 | 14.4 | %（56 家） |
| Insider 6mo 淨買賣 | DATA_UNAVAILABLE | 空陣列，不可判定 |
| Retail 傾向 | DATA_UNAVAILABLE | 無可引用樣本 |
| 綜合情緒 | 偏多（信心 中低） | 分析師驅動 |
| 背離旗標 | 是 | 價格面偏弱 vs 分析師偏多 |

SENTIMENT REPORT COMPLETE
