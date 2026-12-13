# Sentiment — ARM as of 2026-12-14

資料可得性說明: 分析師評等與內部人交易來自 yfinance 工具 (live snapshot, 無法驗證抓取時點是否嚴格為 12-14)。Reddit 與 StockTwits 無法取得 (見下方), X/新聞搜尋結果皆為 2024–2025 舊資料, 未找到 2026-12 的散戶情緒來源。12-14 之後的資料一律視為未知, 未納入。

## Analyst consensus

目前 44 位分析師: 9 strongBuy / 21 buy / 13 hold / 1 sell / 0 strongSell。買方占比 (strongBuy + buy) 約 68% (30/44), hold 約 30% (13/44), sell 約 2% (1/44)。

近四個月趨勢 (period 0m 對比 -1m / -2m / -3m):
- strongBuy: 9 / 8 / 8 / 8 — 最新一期小幅增加 1 位
- buy: 21 / 21 / 20 / 21 — 基本持平
- hold: 13 / 14 / 14 / 12 — 近期減少 1 位, 整體在 12–14 間波動
- sell: 1 / 1 / 1 / 1 — 穩定
- strongSell: 0 / 0 / 0 / 1 — 三個月前有 1 位, 目前已無

Recent moves: yfinance `recommendations` 工具只回傳彙總計數, 沒有個別券商的升評 / 降評明細, 因此無法列出具體 upgrade / downgrade 事件, 也無法確認 target price 變動。網路搜尋找到的 target price 數字 (例如 Avg PT $266–272, 最高 $500, 最低 $140) 來源皆無日期且彼此矛盾, 不採用。結論: 分析師層面趨勢穩定偏多, 沒有明顯的評等轉向訊號。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 請求皆被拒絕 (Claude Code unable to fetch from www.reddit.com), 無法抽樣熱門串或計算提及量。
- StockTwits: 無法取得。api.stocktwits.com 無法解析 (DNS 失敗, 疑為 session 網路白名單未開放)。需由使用者在 session 網路設定中允許此網域後才能重試。
- X / 新聞: WebSearch 僅回傳 2024–2025 的舊文 (如 StockTwits 2024 年 11 月 retail sentiment 達 92/100 的歷史紀錄), 不代表 2026-12 現況, 不列入評分。
- 提及量 (qualitative): 無法評估, 無法與常態比較。
- Tilt: 無法判定 (bullish / bearish / mixed 皆無足夠樣本)。
- Themes: 無可引用的 12 月散戶文本, 無法列出近期主題。僅能從分析師面推測市場關注點為 AI 資料中心 CPU 與估值溢價 (屬於 2025 年的舊文脈絡, 僅供背景參考)。

## Insider activity

視窗: 2026-06-14 至 2026-12-14 (6 個月)。

以 USD M 計價 (已將原始 USD 換算):

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 價格 (USD) | 金額 (USD M) |
|---|---|---|---|---|---|---|
| 2026-08-27 | Jason E. Child | CFO | 賣出 | 10,400 | 255.33 | 2.66 |
| 2026-09-21 | Jason E. Child | CFO | 賣出 | 10,400 | 300.00 | 3.12 |
| 2026-11-17 | Richard R. Grisenthwaite | Officer | 賣出 | 5,762 | 180.40 | 1.04 |
| 2026-11-19 | Jason E. Child | CFO | 賣出 | 10,400 | 189.73 | 1.97 |

- 6mo 買入 (open market): 0 筆, $0 M。
- 6mo 賣出 (有價格): 4 筆, 合計約 USD 8.79 M (其中 CFO 三筆合計約 USD 7.75 M)。
- 其他: 2026-08-31 CEO René Haas 獲發 64 股 grant (約 USD 0.015 M, 屬授予而非市場買入); 2026-08-07 Jeffrey Sine (Director) 贈與 9,572 股 (無金額); 2026-08-17 與 2026-11-16 有多筆無價格交易 (合計約 12.6 萬股, 含 CFO、Abbey、Collins、Eaton、Grisenthwaite、Bartels), 性質不明, 較可能是 RSU 歸屬或稅款相關處置, 未計入淨額。
- 視窗外 (僅供參考, 未計入): 2026-06-01 Abbey 賣出 USD 2.64 M、2026-06-02 Bartels 賣出 USD 4.44 M。
- 驗算: CFO 2026-11-19 為 10,400 × 189.73 ≈ USD 1.97 M, 與工具回傳值一致。

Notable: CFO Jason Child 在視窗內三度賣出固定 10,400 股, 間隔約數週至一個月, 形式較像預定交易計畫 (推測, 未能由工具確認)。CEO 6 個月內無公開市場買入或賣出, 僅有授予。整體內部人淨額為賣出, 沒有任何公開市場買入。

## Ownership shifts

- 機構持股: 95.8%; 機構數 1,311 家; 內部人持股 0.08%。
- 趨勢: 工具只給單一時點快照, 無歷史比較, 無法判定集中度是增加或減少。
- 解讀: 持股高度機構化, 內部人持股極低, 內部人賣出的利益與股東結構的關聯有限。

## Net sentiment score

- 分析師面: 偏多 (買方 68%, 無賣出評等轉向), 信心: 中。
- 內部人面: 偏空 (6 個月全為賣出, 無公開買入), 信心: 中 (樣本集中於 CFO, 且含預定計畫的可能性)。
- 散戶面: 無資料, 不納入評分。
- 綜合: 中性 (分析師偏多與內部人淨賣出互相抵銷), 信心: 低 (散戶端完全缺失, 且 yfinance 為 live snapshot 無法驗證時點)。

Divergence flag: 無法判定 (散戶無資料)。但分析師與內部人之間存在方向分歧: 分析師評等偏多, 內部人在 6 個月內持續淨賣出。這種分歧本身是需要留意的訊號, 但不是散戶 vs 分析師的分歧。待 Reddit / StockTwits 可用後, 應重新評估此旗標。

## 資料缺口與待辦

1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. Reddit 來源需確認 www.reddit.com 是否可連線, 目前被 session 拒絕。
3. recommendations 工具需要個別券商明細才能判斷 upgrade / downgrade 時序, 目前無法取得。
4. 所有分析師與持股數字皆為抓取當下快照, 建議在 12-14 收盤後確認時點。

SENTIMENT REPORT COMPLETE
