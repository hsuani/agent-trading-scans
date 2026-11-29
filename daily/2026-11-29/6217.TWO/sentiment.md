# Sentiment — 6217.TWO 中探針 (C.C.P. Contact Probes) as of 2026-11-29

**注意:** 本次資料多為缺漏或過期。以下 DATA_UNAVAILABLE 項目無法確認,不應當作中性或正面訊號。

## 資料來源狀態

| 來源 | 狀態 | 說明 |
|---|---|---|
| yf rec_summary | DATA_UNAVAILABLE | 回傳空陣列,無 buy/hold/sell 分布 |
| yf recommendations | DATA_UNAVAILABLE | 回傳空陣列,無評等變動紀錄 |
| yf insider | DATA_UNAVAILABLE | 回傳空陣列,無內部人交易紀錄 |
| yf major_holders | 有資料 | 見下方持股結構 |
| yf inst_holders | 有資料但不完整 | 回傳空陣列,僅有彙總值 |
| Reddit (wallstreetbets / stocks) | 未查詢 | 依指示,此沙箱封鎖 Reddit,未嘗試 |
| StockTwits | 未查詢 | 依指示,此沙箱封鎖,未嘗試 |
| WebSearch(新聞、法人買賣超) | 有資料但日期偏舊 | 最新可確認日期為 2026-08 |

## Analyst consensus

- **分布:** DATA_UNAVAILABLE。yf 未回傳 rec_summary,無法確認 buy/hold/sell 家數。
- **評等變動與目標價:** DATA_UNAVAILABLE。搜尋結果顯示 Simply Wall St 的分析師預測資料不足,Growth Investing 顯示目前無目標價。
- **判讀:** 該股似乎幾乎沒有券商覆蓋。TradingView 的「強力買進」屬於技術面訊號,不是分析師評等,不應併入共識。

## Retail social

- **Reddit:** DATA_UNAVAILABLE(沙箱封鎖,未查詢)。
- **StockTwits / X:** DATA_UNAVAILABLE。StockTwits 未查詢;X 未搜尋到有效貼文。
- **聲量:** 無法量化。WebSearch 僅找到新聞與股市資料頁,未找到散戶論壇討論串,因此無法判斷聲量相對平時高低。
- **媒體敘事(新聞,非散戶):**
  - 多方:經濟日報報導法人預期 2026 年半導體測試針營收占比由約 20% 升至約 30%,探針卡針數由約 15 萬針升至 40-50 萬針。外資與自營商一度積極買進,股價曾強勢漲停。
  - 公司端:2026 年 8 月報導,總經理表示維持雙位數成長目標,上半年合併營收年增 37.69%。
  - 空方:2026 年 6 月下旬因股價淨值比 9.69 倍、週轉率 13.56% 被櫃買中心列為注意股,同段報導指出近 5 日外資賣超 2,153 張。
  - 財務疑慮:Statementdog 健診頁(日期不明)顯示近四季 EPS 為 -0.37 元,股價淨值比 6.54 倍。
- **主要主題:** 半導體測試針與 AI 相關訂單成長(多方);獲利轉虧與估值偏高(空方)。
- **散戶語氣判定:** 無法確認,新聞面為混合偏多。

## Insider activity

- **Net 6mo:** DATA_UNAVAILABLE。yf insider 回傳空陣列,無法確認買賣金額或身分。
- **Notable:** DATA_UNAVAILABLE。
- **持股結構參考(yf major_holders):** 內部人持股約 17.23%,機構持股約 3.77%(占流通股約 4.55%),機構數 8 家。此為持股比例,不是交易紀錄,不能推論為內部人買進或賣出。

## Institutional / foreign flow

- **外資日買賣超(WebSearch,histock / wantgoo 片段):**
  - 2026/07/16 外資賣超 184 張;2026/07/17 外資賣超 136 張。
  - 2026/08/12 外資買超 215 張;2026/08/18 外資賣超 770 張(該表單日最大賣超)。
  - 2026/08/24 為該表最後一筆可確認資料。
- **11 月資料:** goodinfo 有一筆「11/09 外資賣超 16 張、持股比 28.07%」,但頁面未標示年份,無法確認是否為 2026 年,標為 DATA_UNAVAILABLE(未確認)。
- **持股趨勢(多期變化):** DATA_UNAVAILABLE。yf 僅回傳當期彙總,無歷史序列。
- **判讀:** 2026 年 6 至 8 月外資以賣超為主但有波動,無法延伸到 11 月。

## Net sentiment score

- **Composite:** neutral(信心低)。
  - 分析師面:DATA_UNAVAILABLE,無共識可用。
  - 散戶面:DATA_UNAVAILABLE,無社群資料。
  - 內部人面:DATA_UNAVAILABLE。
  - 外資流向:2026 年中以賣超為主,但時間已過舊,權重低。
  - 媒體敘事:多空並陳,法人對營收結構轉變樂觀,但對獲利與估值有疑慮。
- **Divergence flag:** DATA_UNAVAILABLE。缺少分析師傾向,無法判斷散戶與分析師是否背離。

## 結構化摘要

- **分析師共識:** DATA_UNAVAILABLE(無 rec_summary、無評等紀錄,疑似無券商覆蓋)。
- **機構 / 外資淨流向:** 2026 年 6-8 月以外資賣超為主、單日波動大;11 月無法確認;機構持股僅 3.77%。
- **散戶語氣:** 無社群資料可用;新聞面混合,多方聚焦測試針營收成長,空方聚焦獲利轉虧與高 P/B。
- **內部人:** DATA_UNAVAILABLE。

本報告不含交易建議。SENTIMENT REPORT COMPLETE
