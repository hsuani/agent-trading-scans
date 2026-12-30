# Sentiment — 2317.TW (鴻海) as of 2026-12-31

資料完整度：分析師評等 (yf) 可用；內部人交易 (yf) 回傳空清單；Reddit 與 StockTwits 無法取得；X / 新聞以 WebSearch 補充，但搜尋結果多停在 2026 年初，2026 年 12 月的即時情緒資料缺口明顯。整體信心偏低。

## Analyst consensus
目前 (0m) rec_summary：21 buy（strongBuy 9 + buy 12）/ 0 hold / 0 sell。
- 近 1 個月 (-1m) 無變動。
- 近 2 個月 (-2m) 與 3 個月 (-3m)：strongBuy 7 + buy 12 = 19 buy / 1 hold / 1 strongSell。換言之，最近一個月內有一名分析師由偏空／中性位置轉為買進或以上評等，但 yf 的 `recommendations` 未回傳個別評等變動明細，無法確認是哪家券商、何時調整。
- 目標價變動：yf 無此欄位。新聞報導中可查到的目標價多為 2025 年底至 2026 年初發布，時點與 12 月相距甚遠，僅供參考：
  - 大摩：優於大盤，目標價 317 NT$，樂觀情境 444 NT$
  - 高盛：買進，目標價 400 NT$，2026 年 EPS 預估 19.06 NT$
  - 本土投顧：買進，目標價由 316 NT$ 下修至 278 NT$（理由：GB300 出貨不如預期）
  - 其他 (2025 年底)：凱基 340、兆豐 310、永豐 303、國票 290 NT$
- 聚合網站顯示平均目標價約 314 至 341 NT$，但兩者日期不明，不可直接採信。
- 12 月價格參考：一家韓國網站標示 2026-12-18 收盤 222.50 NT$（來源單一，未交叉驗證）。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 WebFetch 皆被阻擋，無法取得討論串、熱度與多空傾向。
- StockTwits / X：StockTwits 因網域無法解析而失敗（api.stocktwits.com 未在允許網域內），視為 DATA_UNAVAILABLE。X 無直接貼文可讀取，僅有新聞型網頁搜尋結果。
- 討論量：無法量化（無 Reddit / StockTwits 計數），無法與常態比較。
- 多空傾向：無法判定。
- 主題（僅從新聞與財經媒體推測，非散戶原文）：
  - AI 伺服器出貨量與市占（2025 年出貨約 1.47 萬櫃，占全球供應一半以上）
  - GB300 出貨進度是否如預期，是分歧焦點
  - 目標價上修與下修並存，市場關注 EPS 預估分歧（18.56 下修至 16.96 NT$ 的案例）

## Insider activity
Net 6mo：資料不足。yf `insider` 回傳空清單，無法區分「確實無交易」與「資料源缺漏」，標示為 DATA_UNAVAILABLE，不應解讀為零交易。
- Notable：無可引用的交易紀錄。

## Ownership shifts
- 內部人持股 (insidersPercentHeld)：12.36%
- 機構持股 (institutionsPercentHeld)：32.32%；浮通股口徑 36.87%
- 機構家數：440
- 趨勢：yf 僅提供單一時點快照，無法判斷增減趨勢。判定為 DATA_UNAVAILABLE（趨勢部分）。

## Net sentiment score
Composite：**偏多 (bullish)，信心低**。
- 分析師面：強烈偏多（21 買 / 0 賣，近期無顯著下調）。
- 散戶面：無資料。
- 內部人面：無資料。
- 扣分因素：近 2 至 3 個月存在 1 hold 與 1 strongSell 紀錄；目標價在 2026 年初即已出現下修案例；12 月新聞覆蓋不足。

Divergence flag：無法判定（缺散戶資料，無法比較散戶與分析師方向是否相反）。若後續補齊 Reddit / StockTwits 資料，應優先檢視兩者是否背離。

SENTIMENT REPORT COMPLETE
