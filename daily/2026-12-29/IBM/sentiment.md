# Sentiment — IBM as of 2026-12-29

資料狀態: Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 無法連線 (DATA_UNAVAILABLE); yf 雅虎端點部分被代理拒絕，但 recommendations / rec_summary / insider / major_holders 有回傳本地快取值。WebSearch 結果來源為二手新聞與聚合站，已標註。

## Analyst consensus

| 評等 | 家數 |
|---|---|
| Strong Buy | 3 |
| Buy | 10 |
| Hold | 11 |
| Sell | 1 |
| Strong Sell | 1 |
| 合計 | 26 |

即 13 buy / 11 hold / 2 sell (含 strong)。

近 3 個月趨勢 (yf recommendations): Buy 由 9 增至 10，Hold 由 10 增至 11，Sell 維持 1，Strong Sell 維持 1，Strong Buy 維持 3。近一個月無評等數量變化。

Recent moves (WebSearch 彙整，需獨立核對):
- 目標價上修 (12 月): Citi 由 $280 上調至 $345; Jefferies 由 $280 上調至 $330 (Buy); Barclays 由 $277 上調至 $320 (Overweight); Yorkville Ives 由 $275 上調至 $305 (Outperform); Bank of America 由 $280 上調至 $300 (Buy)。主要來源為單一聚合站 aktiencheck.de，未經券商原文核對。
- 評等升級: UBS 於 2026-02 由 Sell 調為 Neutral。DZ Bank 升至 Buy (文章標題，日期未確認)。
- 共識目標價: 聚合站給出 26 家平均目標價約 $276.35，低於文中收盤價 $281.44 (來源未註明日期，可能與上述個別目標價不同步)。
- 來源衝突: TipRanks 轉述為 13 buy / 7 hold / 0 sell，與 yf 的 hold / sell 數字不一致。本報告以 yf 為主。

## Retail social

- Reddit: DATA_UNAVAILABLE (r/wallstreetbets、r/stocks 搜尋回 www.reddit.com 無法連線)。
- StockTwits / X: StockTwits API 無法解析 (api.stocktwits.com DNS 失敗，需於 session 網路設定開放)。WebSearch 轉述一篇 StockTwits 新聞稱，過去一個月 IBM 在該平台的散戶情緒仍處於 "extremely bullish" 區間，但此為二手轉述，非原始資料。另一篇 DZ Bank 相關文章則指散戶態度偏保留。
- 提及量 (buzz volume): 無法量化，僅能定性判斷 — 無原始貼文計數可用。
- Themes (由新聞標題推論，非社群原文): 後量子加密 (post-quantum cryptography) 被視為 2027 年潛在營收來源 (Goldman 觀點); AI 支出與估值爭議。
- 散戶傾向: 僅有二手資料，暫定偏多 (低信心)。

## Insider activity

查詢區間: 2026-06-29 至 2026-12-29 (6 個月)。

Net 6mo: 約 $0 buys, 約 $5.76M sells (USD)。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-26 | THOMAS ROBERT DAVID | Officer | Sale @ $230.32 | 25,000 | 5.76 |
| 2026-07-01 | ROBINSON ANNE | Officer | 無文字說明 (疑為歸屬或稅務扣抵，未確認) | 7,295 | 無數值 |

Notable: 
- 區間內唯一有金額的公開市場交易為 THOMAS ROBERT DAVID (Officer) 的 25,000 股賣出，約 $5.76M。
- 未見 CEO (ARVIND KRISHNA) 或 CFO (JAMES KAVANAUGH) 於區間內的公開市場買賣。
- 區間外參考: 2026-02-25 director 小額買進 (HOWARD MICHELLE J.、MIEBACH MICHAEL)；2026-01-30 director FARR DAVID N 買進 1,000 股 @ $304。
- 其餘多筆為 RSU/獎勵授予或贈與 (金額為 0 或空值)，未計入淨買賣。

## Ownership shifts

- 機構持股比例: 64.8% (機構數 4,298)。
- 內部人持股比例: 0.16%。
- 趨勢: yf major_holders 僅提供單一快照，無歷史序列，無法判斷集中度變化方向 — DATA_UNAVAILABLE (趨勢)。

## Net sentiment score

Composite: neutral 偏 bullish (信心: 低)。

- 分析師端 (中高信心): 13 buy vs 2 sell，偏多；近 3 個月 buy 微增，無大規模下修。
- 內部人端 (中信心): 6 個月內無內部人淨買入，唯一大額為 CEO/CFO 以外的 officer 賣出，訊號偏中性至偏空。
- 散戶端 (低信心): 僅有二手新聞轉述，偏多但無原始資料佐證。
- 資料缺口: Reddit、StockTwits 全數缺漏，散戶面的結論不可靠。

Divergence flag: 無法判定 — 散戶原始資料缺漏，僅能比較二手轉述的散戶偏多與分析師偏多，兩者方向一致，故目前不標記為背離。待 Reddit / StockTwits 可用後重算。

SENTIMENT REPORT COMPLETE
