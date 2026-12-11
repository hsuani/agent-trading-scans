# Sentiment — 1815.TWO (富旭 Fulltech Fiber Glass) as of 2026-12-11

資料完整度聲明：本次僅取得部分來源。yf 分析師評級、內部人交易為空值（Yahoo 連線遭 proxy 403 拒絕）；Reddit 兩個子版與 StockTwits 皆無法取得（Reddit 無法連線、StockTwits DNS 解析失敗，需於 session 網路設定允許 api.stocktwits.com）。以下結論信心偏低，主要依賴單一網路搜尋與股東結構資料。

## Analyst consensus
無法取得。yf `recommendations` 與 `rec_summary` 皆回傳空陣列，無法統計 buy / hold / sell 分布，亦無近期升降評等與目標價變動紀錄。
唯一可見目標價來自 TradingView 摘要：單一目標價 128 TWD（來源未註明日期與券商），僅一家，不足以代表共識。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得，搜尋 API 被拒。本次未能抽樣任何討論串，不做散戶語氣判斷。
- StockTwits / X：StockTwits 無法連線。X 未取得直接貼文，網路搜尋亦未找到 2026 年 12 月的意見民調或社群情緒資料。
- 聲量：無法量化。搜尋結果僅見行情頁與技術指標頁，未見個別投資人評論。
- 主題（由新聞與行情頁摘要推得，非散戶原文）：
  - 波動大：Simply Wall St 摘要顯示一年漲幅超過 200%，平均週波動約 9.4%，約為台股平均（4.7%）的兩倍。
  - 應用題材：玻纖紗與玻纖布用於 PCB 與電子供應鏈，屬 AI 伺服器板材相關敘事（屬推論，未見直接來源佐證）。
  - 技術面轉弱：最近一筆 Investing.com 快照顯示單日跌約 10%（收 113.00 TWD），技術指標為 Strong Sell，均線訊號為 Sell。
  - 財報事件：Investing.com 標示最近一次財報發布日為 11/30。

## Price context（搜尋快照，日期不一，僅供參考）
- 12/04 MarketScreener 收盤 125.50 TWD，五日跌約 5%，年初至今約漲 40%。
- 最近快照 113.00 TWD，單日跌約 9.96%。兩筆快照的確切日期無法完全確認，判讀時以方向為主。

## Insider activity
資料不足。yf `insider` 回傳空值，無法計算 6 個月內部人淨買賣金額，亦無法判斷 CEO / CFO 是否有交易。
Notable: 無。

## Ownership shifts
- insidersPercentHeld：約 23.9%（內部人持股比例高，屬股權集中）。
- institutionsPercentHeld：約 20.9%；institutionsFloatPercentHeld 約 27.5%。
- 機構持有人數：27 家。
- 趨勢：無歷史時間序列，無法判斷機構持股是增加或減少。

## Net sentiment score
Composite: **中性偏空，信心低（low confidence）**。
- 分析師面：無有效共識資料，無法判斷。
- 散戶面：無資料，無法判斷。
- 內部人面：無資料，無法判斷。
- 價格與技術面（唯一有資料的訊號）：近期波動劇烈，最近快照為單日大跌與技術面 Strong Sell，偏空。
- 單一目標價 128 TWD 高於最近快照 113 TWD，屬不同方向的弱訊號，樣本只有一筆，不具代表性。

Divergence flag: **否（無法判定）**。分析師與散戶的資料皆缺，無法確認兩者是否背離。若補齊 Reddit / StockTwits 與 yf 資料後，應重新評估。

SENTIMENT REPORT COMPLETE
