# Sentiment — 3587.TWO (閎康) as of 2026-12-22

資料來源狀態:
- yf recommendations、rec_summary、insider 本次皆回傳空陣列; prices/yf/3587.TWO.json 快取 (refreshed 2026-12-22T13:52:21Z) 中這三項也是空的, 故快取無法補足。Yahoo 端點遭 proxy 403 阻擋。
- major_holders 有取得 (快取與即時一致)。
- Reddit www.reddit.com 無法存取 (工具回報 unable to fetch)。
- StockTwits api.stocktwits.com 網域解析失敗, 需由 session 網路設定允許後才能重試。
- WebSearch 可取得結果, 但多數資料日期在 2026 年 3 月至 8 月之間, 2026 年 12 月的社群與分析師資料幾乎找不到。

## Analyst consensus

| 項目 | 數值 | 來源 / 日期 | 備註 |
|---|---|---|---|
| 評等分布 (買入 / 持有 / 賣出) | 3 / 0 / 0 (買入 100%) | Investing.com 共識頁 (日期不明, 頁面線索約 2026 年 7 月) | 樣本僅 3 位, 參考性低 |
| 12 個月平均目標價 | 365.67 元 (TWD) | Investing.com | 日期不明; 同一頁股價約 249.5 至 251.5 元 |
| 目標價區間 | 最高 450 元 / 最低 300 元 (TWD) | Investing.com | 同上 |
| 另一份較保守共識 | 平均 235.33 元, 區間 215 至 250 元, 標示 Strong Buy (3 位) | Investing.com 另一頁 | 日期不明, 與上列數字矛盾 |
| FactSet 目標價中位數 | 250 元 (TWD), 由 264 元下修約 -5.3%; 6 位分析師, 高 320 / 低 210 元 | 鉅亨速報 (Yahoo 新聞轉載) | 發布日期未標示, 文中股價約 175 元, 疑為較早資料 |
| yf rec_summary / recommendations | DATA_UNAVAILABLE | yf 空回傳, 快取亦空 | — |

- 買入比例: 以 Investing.com 3 位樣本計為 100% 買入; 以 FactSet 6 位分析師計 DATA_UNAVAILABLE。
- 近期調整: 唯一可辨識的目標價變動為 FactSet 中位數 264 至 250 元。升評 / 降評時間線 DATA_UNAVAILABLE。
- 目標價分歧: 365.67 元 (Investing.com) 與 250 元 (FactSet) 相差很大, 且來源日期皆不確定, 不宜視為明確共識。

## Retail social

- Reddit: DATA_UNAVAILABLE (www.reddit.com 無法存取, 未取得 r/wallstreetbets 或 r/stocks 貼文)。
- StockTwits: DATA_UNAVAILABLE (網域未允許)。
- X: 本次搜尋未找到 2026 年 12 月的可用貼文。
- 台灣論壇: CMoney 股市討論區有閎康頁面, 但搜尋結果未取得可讀留言或情緒統計。
- 聲量 (buzz volume) 相對基準: DATA_UNAVAILABLE。
- 散戶語氣: 無直接樣本, 無法判定 bullish / bearish。

- 媒體與事件題材 (可取得的間接訊號, 非散戶貼文):
  - 2026 年 3 月至 4 月: 櫃買中心將閎康列為注意股 (異常交易); 報導提及 4 月 17 日收盤約 367 元, 本益比約 60 倍, 當沖比約 30%。
  - 2026 年 8 月: 公司宣布出售中國子公司 8 成股權, 股價連續兩日漲停, 法人認為資源將轉向日本與美國市場。
  - 2026 年 3 月: 董事長表示日本與美國市場為今年營收成長主要動力; 2 月單月獲利較去年同期略減。
  - 主要題材: 先進製程與 ASIC 分析需求、矽光子 / CPO、日本與美國市場拓展。
- 主要題材整理: 成長敘事集中在海外市場與先進製程; 風險面為估值偏高 (2026 年 4 月本益比約 60 倍) 與短線交易過熱 (注意股, 高當沖比)。

## Insider activity

Net 6mo: DATA_UNAVAILABLE (yf insider 空回傳, 快取亦空; 無法計算買賣金額, 亦無法辨識 CEO / CFO 身分)。

- 董監持股: yf insidersPercentHeld 為 27.22% (快取, 本次取得)。
- 質押比例: 前一日 (2026-12-21) 報告引用 goodinfo 數據, 董監質押比約 41.6%; 本次未重新核對, 僅供參考, 此為需留意的風險因子, 不據此推定內部人交易方向。

## Ownership shifts

- yf major_holders (本次取得): 內部人持股 27.22%; 機構持股 8.50%; 占流通股 11.68%; 機構家數 16。
- inst_holders: DATA_UNAVAILABLE, 無法判斷機構持股時間趨勢。
- 外資 / 投信 (WebSearch 摘錄 goodinfo / Yahoo / Histock, 非原始交易所資料, 以下數字未經交叉核對):
  - 2026-12-11: 外資賣超約 67 張, 外資持股約 11,141 張 (占 15.65%); 投信無買賣; 自營商無明顯動作。
  - 2026-07-09 (Histock 近 30 日): 外資賣超約 55 張; 投信無買賣。
  - 2026-01-19 (Yahoo): 外資賣超約 213 張; 投信無買賣。
  - 整體: 外資進出頻繁, 多數時點偏賣; 投信幾乎沒有動作。12 月完整月統計 DATA_UNAVAILABLE。

## Net sentiment score

- 分析師面: 偏多 (Investing.com 3 位皆買入, 目標價高於現價), 但樣本極少、日期不明, 且 FactSet 中位數 250 元與之有明顯落差, 信心低。
- 機構資金面: 中性偏弱 (外資多數時點賣超, 投信無動作)。
- 內部人面: DATA_UNAVAILABLE; 質押比例偏高為負面風險因子 (數字未經本次核對)。
- 散戶面: DATA_UNAVAILABLE; 僅有媒體與事件題材, 無法代表散戶情緒。

Composite: **neutral (中性)**, 信心 **低 (low)**。分析師偏多訊號因樣本少、日期不明、目標價來源衝突而不足以支撐明確偏多結論; 機構與內部人面資料不完整; 散戶面完全缺失。

Divergence flag: **DATA_UNAVAILABLE** (無散戶語氣樣本, 無法判斷散戶與分析師是否方向相反)。

## 缺口與後續

- 需 session 網路允許 api.stocktwits.com 與 reddit.com 才能補散戶面。
- 需 Yahoo (query2.finance.yahoo.com) 可達才能補 recommendations、rec_summary、insider。
- 目前無法確認任何 2026 年 12 月的分析師評等變動或內部人交易。

SENTIMENT REPORT COMPLETE
