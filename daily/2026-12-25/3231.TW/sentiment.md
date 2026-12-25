# Sentiment — 3231.TW (緯創) as of 2026-12-25

資料品質說明：yf 工具的 cookie/crumb 取得失敗，rec_summary 與 recommendations 無日期戳記；insider 回傳空陣列；Reddit 與 StockTwits 不在本次允許來源範圍內（僅用 WebSearch 與 yf），故社群聲量數字標為 DATA_UNAVAILABLE。WebSearch 結果日期跨度從 2025 年到 2026 年底，且目標價數字互相矛盾，以下只採用可交叉比對的部分。

## Analyst consensus

目前（yf rec_summary，無日期戳記，視為最新快照）：5 strongBuy / 11 buy / 1 hold / 0 sell / 0 strongSell，合計 17 家，sell-side 偏多。近四個月（-1m 至 -3m）幾乎無變化，僅 -3m 時 strongBuy 為 6、之後降為 5，屬小幅調整。yf recommendations 無個別升降評等紀錄，無法列出具名的 upgrade / downgrade。

目標價（WebSearch，來源不一）：

| 來源 | 目標價 (TWD) | 日期 |
|---|---|---|
| 本土金控旗下投顧（首次買進） | 175 | 2026-12 |
| 法人維持買進（主要客戶上調 AI 伺服器展望後） | 240 | 2026-06 |
| stockanalysis 共識快照 | 約 203 (USD 203.07 換算來源，幣別待確認) | 2026-06 |
| 多家平台平均 | 約 217–254 | 日期不明 |
| 某國際財經頁（未標日期） | 約 268.71 | 日期不明，與其他來源差距大，不採用 |

Nasdaq 轉載標題「Price Target Increased by 12.89% to 200.94」，日期不明，僅列為方向性參考（目標價上修）。

## Retail social

- Reddit: DATA_UNAVAILABLE（本次未使用 Reddit JSON，且 WebSearch 未找到 r/wallstreetbets 或 r/stocks 相關貼文）。
- StockTwits / X: DATA_UNAVAILABLE（StockTwits 不在允許來源內；X 無可用的 2026-12 貼文摘錄）。
- PTT / Dcard（經 WebSearch 新聞與專欄間接取得，非原始貼文）：
  - 有網友在毛利率大幅下滑、股價回檔後加碼，認為是潛在爆發力（日期約 2025 年 9 月前後）。
  - 2026 年 1 月財報毛利率季減 1.8 個百分點、低於預期，單季 EPS 2.59 元引發討論，股價一度跌破 140 元。
  - 一篇 2026 年 7 月存股文章主張用股東權益報酬率取代毛利率評估，作者約 145 元開始建倉。
- 聲量：無法取得提及次數，相對常態只能定性判斷為中等偏低（信心低）。

Themes（依出現頻率排序）：
1. AI 伺服器出貨放量與 Vera Rubin 機櫃（多方主軸）
2. 毛利率持續承壓，預期跌破 5%（空方主軸）
3. 股價相對大盤偏弱，「利多不漲」論調（中性偏空）
4. 融券增加（一篇分析文提及過去 10 個交易日融券餘額增約 7,000 張，來源日期不明，僅供參考）

Retail tilt: 兩極分歧（mixed），並未形成一致偏多或偏空。

Representative quotes（短摘）：
- 「毛利率下滑反而是潛在爆發力」（PTT 網友意見，經媒體轉述）
- 「股東權益報酬率比毛利率更值得看」（2026-07 存股文）

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列，無法確認是否為真的無交易或資料缺漏，不推論為零。
Notable: 無可驗證的 CEO / CFO 或其他內部人交易紀錄。

Ownership (yf major_holders)：
- 內部人持股 約 4.77%
- 機構持股 約 34.45%（浮動股比例約 36.18%）
- 機構家數 260
- 無歷史時間序列，無法判斷集中度趨勢（趨勢：DATA_UNAVAILABLE）
- WebSearch 報導：外資持股約 33.99%、投信約 14.86%、自營商約 10.49%（2026-12-18 前後，單日三大法人合計買超約 1.09 萬張，投信買超較多）。此為單日資料，不代表趨勢。

## Net sentiment score

Composite: **偏多 / neutral-to-bullish（信心：低）**
- 分析師面：偏多（17 家中 0 賣，多數買進，目標價方向為上修）
- 散戶面：分歧，無明確一致方向
- 價格與資金面：股價弱於大盤（2026-12-17 約 144 元，漲約 0.7%，落後大盤），法人於 12-18 有單日買超，資金面中性
- 內部人面：DATA_UNAVAILABLE，不計入分數

信心偏低的原因：價格快照日期不一（137–193 TWD 皆有出現）、目標價互相矛盾、散戶與內部人資料缺漏、無 2026-12-25 當日數據。

Divergence flag: **否（無明確反向）**。分析師偏多與散戶分歧並存，但並非散戶明確偏空對立於分析師偏多。需留意的是「分析師偏多 vs 股價落後大盤」的價格與共識落差，以及技術面指標偏弱（WebSearch 來源之一顯示短線技術評級為 Sell，RSI 約 40.8，價格快照約 156.5 TWD，日期不明）。

SENTIMENT REPORT COMPLETE
