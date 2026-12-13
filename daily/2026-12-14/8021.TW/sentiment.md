# Sentiment — 8021.TW (尖點) as of 2026-12-14

> 資料完整度低：Yahoo Finance 端點 (recommendations / rec_summary / insider) 被代理層 403 封鎖，回傳空值；Reddit 與 StockTwits 無法連線；僅能以新聞搜尋結果與 Goodinfo 快照拼湊。以下結論信心偏低。
> 注意：系統日期為 2026-12-13，本報告 as-of 日期 2026-12-14 晚於系統日期。2026-12-14 以後的資料一律視為未知，本報告未使用。

## Analyst consensus
資料不足，無法列出完整 buy / hold / sell 分布 (rec_summary 回傳空值)。
- 唯一可確認的評等：工商時報 2026-07 報導引述法人維持「買進」，理由為 AI 伺服器推動 PCB 製程升級、高階鑽針供需吃緊、新產能陸續開出。券商名稱與目標價未在報導中揭露。
- 2021 年統一投顧「買進」、合理股價 56 元，已過時，不作為現況參考。
- 近期 upgrade / downgrade 與目標價變動：無法取得。

## Retail social
- Reddit (wallstreetbets / stocks)：無法連線 (WebFetch 錯誤)，無樣本、無 tilt 判讀。
- StockTwits：api.stocktwits.com 無法解析 (DNS 失敗)，需在 session 網路設定中放行。
- PTT 股板：搜尋未找到相關討論串，無法判讀。
- X / 新聞鏈：以新聞與分析師文章代替，未見明顯散戶情緒訊號。
- 討論量：無法量化，定性判斷為中低。
- 主要議題 (取自新聞與分析文章，非散戶原文)：
  - 多方論點：鍍膜鑽針占比提升、ASP 與毛利率改善、AI 高階板材規格提高。
  - 保守論點：鎢粉現貨價格自 2026 年 Q1 高點回落約 50%，市場擔心鑽針漲價動能放緩；鎢棒供應商 4 月調價並改採短期合約，成本波動仍在。
  - 產能：中壢新廠土建預計 9 月完成，大量生產要等明年。
  - 籌碼稀釋：現金增資募資 15.52 億元 (每股 388 元)，11/6 新股上市後股價一度跌停。

## Insider activity
Net 6mo: 資料不足 (insider 回傳空值)。
- 無法判定 CEO / CFO 或其他董監事的買賣方向與金額。
- Major holders (yf)：insidersPercentHeld 約 9.8%，institutionsPercentHeld 約 16.3%，institutionsCount 28。僅為單點快照，未見時序，無法判斷集中度趨勢。
- 新聞提及外資近期連續賣超、投信買超 (時點不明，來源為 2026-08 附近的 Yahoo 頁面快照)，僅供參考。

## Net sentiment score
Composite: neutral (confidence: low)
- 分析師端：僅見一家「買進」(2026-07)，偏多但樣本極少且已逾數月。
- 散戶端：無可用樣本，無法判讀。
- 內部人：無資料。
- 價格與估值背景：Goodinfo 快照 (約 11/13) 顯示 P/E 約 53、P/B 約 8.4，估值相對同業偏高；不同來源的股價數字互相矛盾 (約 247 / 385 / 434 / 518 元)，時點不一致，未採用為現價依據。
- 基本面：2025 年營收 44.1 億元 (年增 24.5%)，歸屬母公司淨利 3.89 億元，EPS 2.75 元。2026 前三季稅後純益 8.99 億元 (年增約 2.75 倍)，EPS 6.18 元。Q3 之後數字與 EPS 口徑需以公司公告確認。資本支出預計今、明年各約 36 億元。

Divergence flag: 無法判定。散戶端無樣本，無法與分析師端比對是否反向。

Data gaps to resolve before relying on this file:
1. Yahoo Finance 端點放行後重跑 recommendations / rec_summary / insider。
2. api.stocktwits.com 與 Reddit 放行後補抓散戶樣本。
3. 核對 12 月營收公告 (通常次月初) 與最新券商目標價。

SENTIMENT REPORT COMPLETE
