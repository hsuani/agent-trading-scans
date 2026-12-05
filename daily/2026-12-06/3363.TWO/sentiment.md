# Sentiment — 3363.TWO (上詮) as of 2026-12-06

> 資料完整度偏低：Reddit、StockTwits 無法取得，insider 資料為空，分析師樣本僅 3 家。以下結論信心有限。

## Analyst consensus
3 家分析師（yfinance rec_summary 當期）：2 buy（含 1 strong buy）/ 1 hold / 0 sell。
近兩個月分布變化：
- 前 2 個月（-2m）：2 strong buy / 1 buy / 0 hold / 0 sell
- 前 1 個月（-1m）：1 strong buy / 1 buy / 1 hold / 0 sell
- 當期（0m）：1 strong buy / 1 buy / 1 hold / 0 sell

近期動向：有一家由 strong buy 轉為 hold 的跡象（由計數推論，工具未標示個別券商與日期，未能確認原因）。目標價變動工具未提供。外部搜尋只找到 2025 年 8 月某外資維持「加碼」、目標價上調至 415 元的報導，已超過一年，不能代表 2026 年 12 月的評等與目標價。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得，WebFetch 遭拒（無法連線 www.reddit.com）。
- StockTwits：無法取得，api.stocktwits.com 解析失敗，需在工作階段網路設定中允許此網域。
- X / 新聞與論壇：未找到 2026 年 12 月的散戶討論。搜尋結果多為 2026 年 3 月以前的股價與籌碼快照，無法對應到本次查詢日期。
- 聲量（相對一般水準）：無法量化，資料缺口。
- 主題：無法從本次資料中歸納。
- 散戶傾向：無法判斷（bullish / bearish / mixed 皆不下結論）。

## Insider activity
Net 6mo：無法確認。yfinance insider 回傳空清單，這不等於沒有內部人交易，可能是資料源缺漏。
持股結構：內部人持股約 26.4%（major_holders），集中度高，因此內部人買賣對籌碼的影響可能比一般中小型股大，但本次無交易紀錄可供判讀。
Notable：無。

## Ownership shifts
- 機構持股約 11.2%，機構總數 38 家（yfinance major_holders）。
- 機構持股占流通股比約 15.3%。
- 趨勢（季度變化）：工具未提供歷史時間序列，無法判斷增減。

## Net sentiment score
Composite: **neutral 偏 bullish**（信心：低）
- 分析師面：2 buy / 1 hold / 0 sell，偏多但樣本只有 3 家，且近兩個月有一家降至 hold。
- 散戶面：無資料。
- 內部人面：無資料。
- 籌碼面：內部人持股高，機構覆蓋不深（38 家），流動性與關注度可能有限。

Divergence flag: **無法判斷**。散戶資料缺失，無法比較散戶傾向與分析師傾向是否相反。

## 資料缺口與後續建議
1. 取得 StockTwits 與 Reddit 資料：需允許 api.stocktwits.com 網域，並確認 Reddit 的存取限制。
2. 補充 insider 資料：可從公開資訊觀測站（MOPS）董監事持股異動申報查證。
3. 補充 2026 年下半年的券商評等與目標價變動，確認 strong buy 轉 hold 的券商與理由。

SENTIMENT REPORT COMPLETE
