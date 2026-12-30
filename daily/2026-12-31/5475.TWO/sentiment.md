# Sentiment — 5475.TWO (德宏工業) as of 2026-12-31

資料狀態：Yahoo Finance 相關端點（recommendations、rec_summary、insider）在本次執行時因代理層 403 無法取得，全部標為 DATA_UNAVAILABLE。Reddit 與 StockTwits 無法連線（Reddit 被擋、StockTwits 網域無法解析），同樣標為 DATA_UNAVAILABLE。本報告僅能以 WebSearch 公開新聞與 major_holders 為依據，可信度因此偏低。未使用任何舊版 daily/ 報告。

## Analyst consensus
DATA_UNAVAILABLE：rec_summary 與 recommendations 皆回傳空值，無法取得買進 / 持有 / 賣出家數與近期評等變動、目標價變動。搜尋結果中也未找到券商評等資料。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 搜尋端點無法連線）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中放行）。
- PTT / 股吧 / X：WebSearch 未找到可用的網友討論，僅有媒體報導與交易資訊。
- 聲量概況（定性）：媒體層面的關注度高，多次被櫃買中心列為注意股，並曾列入處置股（2026/10/28 至 11/03，每 2 分鐘撮合一次）。散戶討論量無法量化。
- 媒體報導中的 Investing.com 頁面顯示技術分析偏賣出、會員觀點偏看衰，但時間點為 2026/10/01，且來源屬於聚合頁面，不足以代表散戶情緒。
- Themes（由新聞與公開頁面歸納）：
  - 估值極高：本益比在不同報導中從約 139 倍到約 780 倍不等，股價淨值比約 24 倍，遠高於同業。
  - 高週轉與短線炒作：多日累積漲幅 25% 至 32%，單日週轉率高，由單一券商大量買賣推升。
  - 財務體質風險：財報狗健診僅通過 33% 排除地雷股檢查項目。
  - 公司治理與資本動作：獨立董事、審計委員會與薪酬委員會委員逝世後解任（09/16）；2026 年現金增資認股基準日相關程序。

## Insider activity
DATA_UNAVAILABLE：yf insider 無法取得，無法計算 6 個月內的淨買賣金額。
- 替代資料：histock 列出的董監持股比例在 2026 年 5 月至 7 月多筆紀錄中皆為 10.10%，無明顯變動。
- yf major_holders：insidersPercentHeld 約 27.93%，與 histock 的 10.10% 口徑不一致，需向公開資訊觀測站查證。
- 2026 年 2 月外資曾連續買超後轉賣超（2026/02/09 賣超 1,467 張），屬於外資籌碼訊號，非內部人交易。
- 現金增資是否有董監參與認購，搜尋結果未說明。

## Ownership shifts
- yf major_holders（時點未明）：institutionsPercentHeld 約 2.73%，institutionsFloatPercentHeld 約 3.79%，機構家數 6 家。機構持股比例極低，集中度由內部人與大股東主導。
- 趨勢：無可靠的歷史序列，無法判斷增減方向。

## 資料一致性注意事項
- 多篇報導的股價與本益比彼此矛盾（例如 179.50 元同時對應本益比約 139 倍與約 780 倍），顯示各來源時點與口徑不同，數字僅供參考。
- 搜尋結果的日期分散在 2026/01 至 2026/11，無法確認本報告 as-of 2026-12-31 當日的最新狀態。
- 金額單位：本報告未引用可靠的市值或成交金額。若後續取得，TWD 金額需以億為單位，不與 B 混用。

## Net sentiment score
Composite: **neutral，信心低**（主要因資料缺口大）。
- 媒體與公開資訊偏向負面面：極高估值、財務風險、多次注意股與處置股紀錄。
- 短線情緒偏投機：多次大漲與高週轉，屬於資金炒作特徵，而非內部人或法人一致看多。
- 內部人與分析師面向無資料，無法形成可靠判斷。

Divergence flag: **無法判定**。分析師面（DATA_UNAVAILABLE）與散戶面（DATA_UNAVAILABLE）皆缺資料，無法確認兩者是否反向。

SENTIMENT REPORT COMPLETE
