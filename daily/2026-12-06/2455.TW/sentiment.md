# Sentiment — 2455.TW (全新) as of 2026-12-06

> 資料完整度低：Reddit、StockTwits 無法存取，PTT / CMoney 無有效討論內容，內部交易資料為空。以下結論多數依賴分析師評等快照與少量新聞，信心偏低。

## Analyst consensus

目前 (0m) 共 11 家：2 strong buy / 8 buy / 1 hold / 0 sell，即 10 買進、1 持有、0 賣出。
- 近一個月 (-1m) 與兩個月前 (-2m) 為 3 strong buy / 7 buy / 1 hold / 0 sell，評等結構穩定，唯 strong buy 由 3 降為 2。
- yf `recommendations` 歷史評等變動清單為空，無法確認近期 upgrade / downgrade 或目標價調整明細。
- Investing.com 評等共識為「強力買入」，列出 9 買 / 1 持有 / 0 賣，12 個月平均目標價 NT$391，但頁面未標註日期，僅供參考。與 yf 的家數略有出入，以 yf 為主。
- 目標價與當前股價的相對位置無法可靠判定：新聞快照顯示 12/01 約 NT$347 (單日 +9.98%)，另一頁面顯示 NT$512 但日期不明。

## Retail social

- Reddit (r/wallstreetbets、r/stocks)：WebFetch 遭拒絕存取，無資料。依 soft-fail 規則略過。
- StockTwits：api.stocktwits.com 無法解析 (DNS 失敗)，需要在 session 網路設定中允許該網域後才能重試。無資料。
- X / 新聞討論：無法量化聲量。搜尋結果主要是行情與籌碼頁面，未見 12 月散戶言論。
- PTT / CMoney：搜尋未找到 PTT 全新相關討論串；CMoney 全新討論區顯示無討論。
- 聲量相對基準：無法判定，不寫推定數字。
- 主要公開話題（來自財經新聞，非社群原文）：
  - 高速光通訊與磷化銦 (InP) 晶片需求，新聞提到訂單排至年底。
  - 估值偏高：2026 年 6 月被證交所列為注意股，當時本益比 135.02、股價淨值比 21.58。
  - 外資與投信在春季進出方向相反，外資曾連續大幅賣超。
  - 波動劇烈：10 月底至 11 月初連跌 4 日，累計 -29.03%；12/01 單日大漲近 10%。

- Themes：成長動能 (光通訊需求)、高估值風險、籌碼與外資動向、股價波動。
- Tilt：無法從散戶來源判定。新聞與媒體語氣以「基本面強、估值高、波動大」為主，屬中性偏多的描述，不等同散戶情緒。

## Insider activity

Net 6mo: 資料不可得。yf `insider` 回傳空清單，無法判定買賣方向、金額或身分 (CEO / CFO / 其他)。
- 持股結構快照：內部人持股 5.12%，機構持股 32.94%，機構家數 75。

## Ownership shifts

- 機構持股 32.94%，流通股口徑 34.72%，持有機構 75 家。
- 僅有單一時點快照，無法計算機構持股的季度變化趨勢。

## Net sentiment score

Composite: **neutral-to-bullish，信心低**。
- 分析師端：偏多且穩定 (10 買 / 1 持有 / 0 賣)，信心中等，因資料未標註日期且無評等變動明細。
- 散戶端：無有效資料，無法納入評分。
- 內部人端：無資料。
- 新聞/行情面：基本面描述正面，但估值與波動風險被反覆提及。

Divergence flag: **無法判定 (no)**。缺乏散戶資料，無法確認散戶傾向是否與分析師相反。待 Reddit / StockTwits 可存取後再重新評估。

## 資料缺口與後續

1. 允許 api.stocktwits.com 網域，重試 StockTwits。
2. Reddit 可存取後重新抓取 r/wallstreetbets 與 r/stocks 的 2455.TW 搜尋結果。
3. yf `insider` 與 `recommendations` 回傳空值，需確認是資料源缺漏或該股票確實無相關紀錄。
4. 價格快照日期不一致 (NT$347 vs NT$512)，需以當日收盤價校正後再使用目標價比較。

SENTIMENT REPORT COMPLETE
