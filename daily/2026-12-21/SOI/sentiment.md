# Sentiment — SOI as of 2026-12-21

> 資料狀態：**資料不足，無法給出可靠情緒評分。** 本次取得的資料多數無法對應到 SOI，請勿據此做決策。
> 注意事項：今日系統日期為 2026-12-20，as-of 日期 2026-12-21 尚未到達；本報告只採用當下可取得、日期不晚於 2026-12-21 的資料。

## Analyst consensus
無法取得 SOI 的 buy / hold / sell 分布。yf 工具（rec_summary、recommendations）連線 Yahoo Finance 遭 proxy 403 拒絕，回傳空值。
- 近期升降評等：無資料
- 目標價變動：無資料

參考（僅供辨識問題，非 SOI 資料）：網路搜尋顯示 Solaris Energy Infrastructure 在 NYSE 的代號為 **SEI**，並非 SOI。來源包括 Bullstory 2026-12-02 頁面（14 位分析師平均目標價約 $107.77，區間 $65–$140，股價紀錄 $71.00）；Raymond James 2026-11-06 升為 Strong Buy；另有 StreetInsider 頁面顯示 12 個月平均目標價 $85。各來源數字不一致，且不應套用於 SOI。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回傳 "unable to fetch"，判定為連線限制，未取得任何貼文樣本，故無 tilt 判斷。
- StockTwits：無法取得。api.stocktwits.com 無法解析（DNS 失敗），需在 session 網路設定中開放該網域後才能重試。
- X / 新聞輿情：WebSearch 僅回傳 SEI 相關舊聞與分析頁面，未找到 SOI 的 2026-12 社群討論。
- 聲量（相對一般水準）：無法評估。
- 主要主題：無資料。

## Insider activity
Net 6mo：無法取得（yf insider 工具遭 403 拒絕）。
- Notable：無資料

## Ownership shifts
major_holders 工具同樣遭 403 拒絕，機構持股集中度趨勢無法判斷。

## Identity check（阻斷問題）
- repo 內 `daily/` 的掃描範圍（AMD、NVDA、MU、台股代號等）與 `pipeline/universe.py`、`held_tickers.txt` 中均**未出現 SOI**。
- WebSearch 對 "NYSE SOI" 查無 2026 年現行上市資訊；印象中 SOI 曾為 Solaris Oilfield Infrastructure 的 NYSE 代號，但已被 Solaris Energy Infrastructure（SEI）取代，此為未經驗證的推測。
- 建議先確認 SOI 是否為正確代號（或是否應為 SEI），再重跑本任務。

## Net sentiment score
Composite: **無法評分（insufficient data）**，信心：極低。
Divergence flag: **無法判斷**（分析師與散戶兩側皆缺資料）。

## 後續需要的條件
1. 在 session 網路設定開放 query1/query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com（yf 工具需要）。
2. 開放 api.stocktwits.com；Reddit JSON 端點需開放 www.reddit.com。
3. 確認 SOI 代號是否正確。

SENTIMENT REPORT COMPLETE
