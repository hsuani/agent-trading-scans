# Sentiment — IPGP as of 2026-12-30

資料來源狀態: yf 工具為 repo cache（Yahoo 直連被擋，屬正常）；Reddit、StockTwits 不可用；WebSearch 可用但多為數據聚合站。

## Analyst consensus

共 9 家覆蓋: 6 buy（含 strong buy 2）/ 2 hold / 1 sell（strong sell 1）。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（當前） | 2 | 4 | 2 | 0 | 1 |
| -1m | 2 | 4 | 2 | 0 | 1 |
| -2m | 2 | 4 | 2 | 0 | 1 |

- 近期評等變動: 近兩個月分布無變化，工具未顯示任何上調或下調。WebSearch 結果中有 "Needham upgrades IPG Photonics" 的連結標題，但無日期、無內容可驗證，未採計。
- 目標價: CleaRank 引用的 12 個月中位數目標價為 $100.00（9 家，快照約 2026-12-17）。Investing.com 共識頁顯示平均目標約 $96.92，但其價格數字與 12 月資料不符，判定可能過期，僅供參考。逐家目標價變動: DATA_UNAVAILABLE。
- 價格背景（僅供對照，非本報告結論）: 同一 CleaRank 快照指 IPGP 約 $69.04（2026-12-17），低於 50 日均線 $69.33 與 200 日均線 $93.83。實際報價請以 ta / pricefeed 為準。

## Retail social

- Reddit: r/wallstreetbets 與 r/stocks 的搜尋請求皆被拒絕存取（soft-fail）。討論量與多空傾向: DATA_UNAVAILABLE。
- StockTwits: api.stocktwits.com 無法解析（不在允許網域內，soft-fail）。訊息量與多空標記: DATA_UNAVAILABLE。
- X / 新聞: WebSearch 找不到 2026-12 內的散戶情緒調查，也找不到具日期的個人意見文章。結果多為 CleaRank、Macroaxis、Investing.com、Benzinga 等數據頁。
- 散戶聲量（buzz volume）: DATA_UNAVAILABLE，無法與歷史基準比較。
- 散戶多空傾向: DATA_UNAVAILABLE。
- 主題（Themes）: 無可用的散戶原文，無法歸納散戶主題。以下為數據頁反覆出現的敘述，屬媒體與數據站觀點，不代表散戶情緒:
  1. 股價位於 200 日均線下方（CleaRank 指低於約 26%），Macroaxis 於 2026-12-15 標示為 downtrend。
  2. 獲利趨勢轉弱: Benzinga 指 IPGP 近三年獲利下滑。該報告最後更新於 2026-09，時效性不足。

## Insider activity

統計窗口: 2026-06-30 至 2026-12-30。工具最新一筆交易日為 2026-11-03。以 USD M 計，已排除 grant 與選擇權轉換。

| 類別 | 筆數 | 金額（USD M） |
|---|---|---|
| 公開市場買入 | 1 | 0.20 |
| 公開市場賣出 | 8 | 16.31 |
| 淨額 | — | -16.11 |

依申報人:

| 申報人 | 身分 | 方向 | 筆數 | 金額（USD M） |
|---|---|---|---|---|
| Valentin Gaponstev Trust I | 10% 以上大股東 | 賣 | 3 | 9.38 |
| IP Fibre Devices Ltd | 10% 以上大股東 | 賣 | 3 | 6.53 |
| Eugene A. Scherbakov | 董事（亦為 10% 以上持有人） | 賣 | 2 | 0.39 |
| John R. Peeler | 董事 | 買 | 1 | 0.20 |

重點:
- 最大單筆: Gaponstev Trust I，2026-07-21，賣出 56,316 股，約 $5.76M，成交價區間 $100.08–103.00。
- 窗口內無 CEO（Mark Gitin）與 CFO（Timothy Mammen）的公開市場交易。CFO 最近一次賣出為 2026-05-22（窗口外）。
- 窗口內唯一買入: 董事 John R. Peeler，2026-08-26，買入 2,710 股，約 $0.20M，成交價區間 $72.84–74.57。
- 窗口內的賣出價格多落在 $75–$103。若 CleaRank 的 12/17 參考價約 $69 屬實，後續價格低於多數賣出價。此為事實對照，不推論內部人資訊。
- 10% 以上大股東的賣出是否依 10b5-1 計畫執行: DATA_UNAVAILABLE（工具未提供計畫註記）。信託與關聯實體的分散出售也可能是非方向性交易。
- 邊界: 2026-06-29 的數筆賣出（General Counsel LoPresti、IP Fibre、Scherbakov）落在窗口外一天，未計入。

## Ownership shifts

- 內部人持股比例（insidersPercentHeld）: 38.96%
- 機構持股比例（institutionsPercentHeld）: 79.59%
- 機構家數（institutionsCount）: 486
- 工具回傳的 institutionsFloatPercentHeld 為 130.39%（超過 100%），數值異常，未採用。
- 機構持股趨勢（季度變化）: DATA_UNAVAILABLE，工具僅提供單一快照。
- 觀察: 內部人與大股東合計持股約 39%，高度集中。大股東近六個月持續出售，對流通股供給的影響無法量化（DATA_UNAVAILABLE）。

## Net sentiment score

| 來源 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師 | 偏多 | 中 | 6/9 buy，兩個月無評等變動；目標價中位數高於 12/17 參考價 |
| 內部人 | 偏空 | 中 | 窗口內淨賣出約 $16.1M，買入僅 $0.2M；賣方以 10% 以上大股東為主 |
| 散戶 | 無資料 | — | Reddit、StockTwits 不可用，X / 新聞無可用原文 |

- 綜合評分: 中性偏空（neutral leaning bearish），信心: 低。理由: 散戶資料完全缺漏；內部人賣出的一部分來自大股東，性質未確定；分析師快照無日期。
- 背離旗標（Divergence flag）: 是。分析師傾向（偏多）與內部人淨賣出（偏空）方向相反。散戶傾向無資料，無法確認是否同樣與分析師相反。

## 資料缺口

- Reddit（r/wallstreetbets、r/stocks）: 被拒絕存取
- StockTwits: 網域不可解析
- 散戶聲量與多空傾向: 無來源
- 分析師目標價逐家變動與評等日期: 無來源
- 機構持股季度趨勢: 無來源
- 大股東出售的 10b5-1 註記: 無來源

SENTIMENT REPORT COMPLETE
