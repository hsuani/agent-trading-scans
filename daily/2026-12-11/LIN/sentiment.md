# Sentiment — LIN as of 2026-12-11

資料來源狀態：yf 工具的分析師評級、內部人交易與持股資料可用（來自 prices/yf 快取，非即時）。Reddit（r/stocks、r/wallstreetbets）與 StockTwits 無法取得（Reddit 連線被拒、StockTwits 網域無法解析），以 WebSearch 聚合結果替代，零星且時效不明。

## Analyst consensus
目前 29 家：23 buy（strongBuy 5 + buy 18）/ 5 hold / 1 sell / 0 strongSell。買進比例約 79%。

趨勢（yf 評級分布，0m / -1m / -2m）：

| 期間 | Buy 合計 | Hold | Sell |
|---|---|---|---|
| 0m（當前） | 23 | 5 | 1 |
| -1m | 23 | 5 | 1 |
| -2m | 22 | 5 | 1 |

近期動向：買進家數近兩個月持平至微增，未見降評跡象；hold 與 sell 數量穩定。yf 回傳的 recommendations 與 rec_summary 內容相同，只有彙總分布，沒有逐家券商的升降評明細，因此無法列出具體 upgrade / downgrade 與目標價異動的時間與機構。

目標價：WebSearch 找到的 Fintel 頁面（日期標示 2026-12-01）顯示一年期中位數目標價約 USD 576，區間 USD 424–631。該頁面的現價欄位空白，無法核對目標價相對現價的上行空間。其餘 BMO（USD 501）、Mizuho（USD 495）評等多半是 2025 年 12 月的舊資料，不採計為當前動向。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/stocks 與 r/wallstreetbets 的 JSON 端點連線被拒，無法取樣 thread 與計算語氣。WebSearch 未找到 r/wallstreetbets 上關於 LIN 的討論串。
- StockTwits / X：StockTwits 無法解析，DATA_UNAVAILABLE。WebSearch 僅得到聚合頁與舊的 Seeking Alpha 留言，沒有可量化的 bullish / bearish 標記數。
- 討論量：無法量化。以搜尋結果判斷，LIN 在散戶社群的能見度偏低，沒有明顯的熱度事件。
- 語氣傾向：無法判定（僅有少量偏多的論述）。WebSearch 中較具代表性的一則為 Yahoo 轉載的 r/investing_discussion 貼文，主軸是長期合約營收與 take-or-pay 定價權，語氣偏多。另有 Seeking Alpha 留言稱 LIN 為「never sell」型持股，同樣偏多。這兩則屬於少數樣本，不能代表整體散戶情緒。
- 主要主題（僅來自上述少量樣本）：長期合約、基礎建設型現金流穩定、定價權。

## Insider activity
資料區間：2026-06-11 至 2026-12-11（6 個月）。

淨額 6mo：買進約 USD 0.05M（1 筆）/ 賣出約 USD 4.85M（1 筆）。淨賣出約 USD 4.80M。

明細：
- 2026-11-02，Guillermo Bichara（Officer），賣出 9,350 股 @ USD 518.91，約 USD 4.85M。同日有 26,155 股的選擇權行使（行使價 USD 173.13，約 USD 4.53M），屬於行使後賣出，並非公開市場的看空加碼，但仍是 6 個月內金額最大的一筆賣出。
- 2026-08-18，Paula Rosput Reynolds（Director），買進 100 股 @ USD 479.12，約 USD 0.05M。金額很小，較像象徵性的加碼。
- 其他：2026-06-08 Stefanos Innocenzi（Officer）4,035 股，無金額與明細，無法判定性質，未計入淨額。2026-05-15 Robert Wood（Director）賣出約 USD 2.64M，落在 6 個月窗口之外，不計入。
- CEO Sanjiv Lamba 在 2025-12-08 有一筆 USD 1.0M 買進，已超出 6 個月窗口。
- 本窗口內沒有 CFO（Matthew White）的公開市場交易。

與 WebSearch 的對照：Quiver Quantitative 聚合頁稱 6 個月內有 6 筆內部人交易（1 買 5 賣）。與 yf 的明細不一致，yf 窗口內只找到 1 筆賣出加 1 筆買進，差異可能來自窗口或計數口徑，無法調和，以 yf 明細為準。

解讀：6 個月內以金額計為淨賣出，但主要賣方為一名 officer 在選擇權行使後的賣出，且沒有 CEO 或 CFO 的公開市場大額賣出。金額信號偏弱。

## Ownership shifts
- 機構持股比例約 90.5%（institutionsPercentHeld 0.9046），機構家數約 3,408。
- 內部人持股約 0.25%。
- 集中度趨勢（季度變化）：DATA_UNAVAILABLE。yf 只提供當前快照，無法比較機構持股的增減。

## Net sentiment score
Composite：偏多（信心中低）。

依據：
- 分析師面（權重高）：79% buy、近兩個月無降評，偏多且穩定。
- 內部人面（權重中）：6 個月淨賣出約 USD 4.8M，但主要來自單一 officer 的選擇權行使後賣出，且有小額董事買進。信號偏空但強度有限。
- 散戶面（權重低，資料不足）：無法量化，僅有少量偏多的論述，不足以定調。

信心偏低的原因：散戶與社群資料缺失，WebSearch 的分析師與價格資訊多為舊資料或無年份標示，現價無法確認。

Divergence flag：無法判定。散戶語氣未取得，無法確認是否與分析師傾向相反。目前唯一的不一致在於分析師偏多與內部人淨賣出之間，但這屬於內部人面的選擇權行使特性，不應解讀為散戶與分析師的背離。

SENTIMENT REPORT COMPLETE
