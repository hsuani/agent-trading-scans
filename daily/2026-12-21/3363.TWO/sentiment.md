# Sentiment — 3363.TWO (上詮) as of 2026-12-21

## 資料來源狀態

| 來源 | 狀態 | 說明 |
|---|---|---|
| yf rec_summary / recommendations | 使用快取 | Yahoo 即時連線遭 proxy 403 阻擋, 改用 prices/yf/3363.TWO.json (2026-12-21 14:54 UTC 刷新, 同日資料) |
| yf insider | DATA_UNAVAILABLE | 快取與即時回傳皆為空陣列, 無法區分「無交易」與「資料缺漏」 |
| yf major_holders | 使用快取 | 同上 |
| yf inst_holders | DATA_UNAVAILABLE | 快取為空陣列, 無機構持股明細與趨勢 |
| Reddit (r/wallstreetbets, r/stocks) | DATA_UNAVAILABLE | WebFetch 無法存取 reddit.com |
| StockTwits | DATA_UNAVAILABLE | api.stocktwits.com 解析失敗 (不在 session 允許網域內), 未再重試 |
| WebSearch (X / 新聞) | 部分可用 | 結果多為 2025 或 2026 年 9 月前的資料, 無 12 月輿情內容 |

## Analyst consensus

3 位分析師 (yf, 快取): 2 buy (strongBuy 1 + buy 1) / 1 hold / 0 sell。買進比例 67%, 持有 33%, 賣出 0%。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 當月 (0m) | 1 | 1 | 1 | 0 | 0 |
| 前 1 個月 (-1m) | 1 | 1 | 1 | 0 | 0 |
| 前 2 個月 (-2m) | 2 | 1 | 0 | 0 | 0 |

近期變化: 相較 2 個月前, strongBuy 由 2 減為 1, hold 由 0 增為 1, 出現一筆評級下調 (強力買進 → 持有), 買方比例由 100% 降至 67%。
目標價: yf targetMeanPrice 751.33 TWD (3 位分析師平均)。未取得各家目標價調整明細。
外部資料 (WebSearch, 2026 年 9 月): 統一證券給予中立評等, 理由是股價已反映 CPO 量產與中長期成長預期, 未列目標價。預估 2026 年 EPS -1.4 TWD、2027 年 EPS 8.38 TWD。
外部資料 (WebSearch, 2025 年 8 月, 已過時): 美系外資加碼, 目標價 415 TWD, 不作為現況參考。

## 機構與股權

- 內部人持股 26.4%, 機構持股 10.8% (float 口徑 14.7%), 機構家數 35 家 (yf major_holders, 快取)。
- 機構持股趨勢: DATA_UNAVAILABLE (無季度變化資料)。

## Retail social

- Reddit: DATA_UNAVAILABLE (存取遭阻擋, 無法評估討論量與語氣)。
- StockTwits / X: StockTwits DATA_UNAVAILABLE。X 無可用搜尋結果。
- WebSearch 新聞與論壇標題 (2026 年 9 月前後): 有「光通訊族群」題材上漲與「注意股」相關報導, 亦有近期虧損與短線回檔的描述, 語氣偏混合。PTT 相關標題引述 115 年 Q1 EPS -0.98 TWD。這些是媒體與論壇標題的摘要, 並非 12 月的散戶情緒抽樣。
- 討論量 (相對一般水準): DATA_UNAVAILABLE。
- 主要題材 (依現有搜尋結果): CPO / 矽光子 / 光通訊族群熱度; 獲利轉虧與股價波動。

## Insider activity

Net 6mo: DATA_UNAVAILABLE (yf insider 為空, 無法確認買賣金額與人員)。
注意: 空陣列不能當成「無內部人交易」的證據。

## 營收與價格參考 (用於換算檢核)

- 市值: 27,614,658,560 TWD ≈ 276.1 億 TWD (yf info, 快取)。
- 股價參考: 2026 年 9 月下旬約 652 TWD (nStock 摘要); 12 月股價無可靠資料。以 751 TWD 目標均價相對 652 TWD 估算約 +15%, 但價格基準已過時, 僅供數量級參考。
- 2026 年 8 月營收約 2.04 億 TWD, 年增 13.2% (WebSearch 摘要)。

## Net sentiment score

- 分析師面: 偏多但轉弱 (67% 買進, 近 2 月一筆下調, 0 賣出, 樣本僅 3 家)。
- 散戶面: DATA_UNAVAILABLE。
- 內部人: DATA_UNAVAILABLE。
- 機構: 持股偏低 (10.8%), 趨勢未知。

綜合評分: 中性 (neutral), 信心低。理由是可用來源只有樣本很小的分析師評等, 散戶與內部人資料全部缺漏。

Divergence flag: DATA_UNAVAILABLE。無法比較散戶語氣與分析師語氣, 因此無法判定是否背離。

## 缺口與待補

1. 即時 Yahoo 資料 (insider、inst_holders、ratings 明細) 在本 session 無法連線, 需於具備外網的排程環境重新刷新快取。
2. Reddit 與 StockTwits 在本 session 不可達; StockTwits 需由使用者確認 api.stocktwits.com 已加入允許網域後才能重試。
3. 2026 年 12 月的評等、目標價與股價未取得, 目前所有評等均為 9 月前之資料或快取值。

SENTIMENT REPORT COMPLETE
