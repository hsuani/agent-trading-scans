# Sentiment — CEG as of 2026-12-29

資料可信度提醒: yf 快取未附抓取時間,analyst 與 insider 數字以快取內容為準。Yahoo 相關連線在本次執行中遭 proxy 拒絕 (403),crumb 與 cookie 取得失敗,但 recommendations / rec_summary / insider / major_holders 皆有回傳資料。Reddit 與 StockTwits 未以 WebFetch 讀取 (依任務限制),社群面僅來自 WebSearch 摘要,樣本量薄弱。

## Analyst consensus

| 項目 | 數值 |
|---|---|
| 目前 (0m) 分布 | 19 buy (6 strong buy + 13 buy) / 7 hold / 0 sell,共 26 家 |
| 3 個月前 (-3m) | 18 buy (6 + 12) / 4 hold / 0 sell,共 22 家 |
| 評等趨勢 | hold 由 4 增至 7;buy 由 12 增至 13 (中途曾到 14);無 sell |
| 目標價 | DATA_UNAVAILABLE (yf 未提供);WebSearch 一則未標日期的 Investing.com 快照顯示平均目標價約 352.86 USD,僅供參考,未經確認 |
| 個別升降評 | DATA_UNAVAILABLE (recommendations 工具只回傳彙總計數,無券商名稱與動作) |

Recent moves: 分布顯示覆蓋家數增加,buy 比例仍高 (約 73%),但 hold 在 3 個月內增加 3 家,方向上是評等趨於保守,並未出現任何 sell 評等。

## Retail social

- Reddit: 本次未取得 r/wallstreetbets 或 r/stocks 的直接討論串 (WebSearch 查無 2026-12 相關 thread)。第三方 AltIndex 頁面顯示約 0 mentions/day,但日期不明,僅能作為「討論量低」的弱訊號。24/7 Wall St 報導 (2026-02) 指出 r/stocks、r/options 在 1 月偏多頭討論,2 月中轉為 r/stockmarket 的多空交錯辯論。
- StockTwits / X: 本次未取得 StockTwits 串流 (依任務限制不 WebFetch);X 端 WebSearch 無可引用的 2026-12 貼文。 DATA_UNAVAILABLE。
- 新聞端摘要: Quiver Quant 的 AI 彙整指出近期股價下跌多歸因於大盤與年底交易清淡,另有聲音認為基本面仍強。Trefis 記錄 2026-12-17 當日 CEG 上漲 6.4%,同日 S&P 500 上漲 3.2%。
- Tilt: 混合偏弱 (mixed-to-bearish),信心低。依據是股價在 2026 年內表現落後大盤的敘述較多,但未見具體的看空論點集中出現。
- Themes: (1) AI 資料中心用電需求與核電題材 (2) 2026 年股價落後與估值爭議 (TIKR 與 TipRanks 對估值看法不一) (3) 監管與資料中心合約不確定性 (4) 年底交易清淡造成的波動

Buzz volume: 相對典型水準偏低 (qualitative,無可靠計數)。

## Insider activity

6 個月窗口 (2026-06-29 至 2026-12-29):

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-11 | CRANDALL ROGER W | Director | 公開市場買入 @ 278.62 | 1,500 | 0.42 |
| 2026-08-04 | CRANDALL ROGER W | Director | Stock award (授予) @ 267.25 | 462 | 0.12 |

Net 6mo: 公開市場買入約 $0.42M,賣出 $0.00M,淨買入約 $0.42M (不含獎勵授予)。授予另計 $0.12M。
驗算: 1,500 股 × 278.62 USD ≈ 417,930 USD,與快取 417,931 USD 吻合。

Notable: Director Roger W. Crandall 於 2026-08-11 以約 278.62 USD 買入 1,500 股,是窗口內唯一的公開市場交易。CEO Joseph Dominguez、CFO Daniel Eggers 等高階主管在窗口內無交易紀錄;其 2026-02-09 的持股紀錄屬窗口外。2026-04-28 董事批次授予 (每人約 556 股) 屬獎勵,不列入買賣淨額。
窗口外參考: 2025-02-20 Matthew Bauer 賣出 4,000 股,約 $1.24M。

## Ownership shifts

- 機構持股比例約 85.1%,機構家數 2,541 (單一快照)。
- 內部人持股約 0.35%。
- 趨勢: DATA_UNAVAILABLE (工具只提供單一時點快照,無法判定集中度變化方向)。

## Net sentiment score

Composite: **neutral-to-bullish (信心中等)**

- 分析師面: 偏多,信心高 (19 buy / 0 sell,無賣出評等)。但 hold 在 3 個月內增加,方向偏保守。
- 內部人面: 偏多但樣本小,信心中低 (一筆 $0.42M 董事公開市場買入,無高階主管買賣)。
- 散戶面: 混合偏弱,信心低 (樣本薄弱,StockTwits/X 缺漏)。

Divergence flag: **否 (無法確定)** — 散戶 tilt 為混合偏弱,分析師為偏多,方向上有分歧傾向,但散戶端樣本不足,無法作為可靠的背離訊號。若後續取得完整社群資料再複核。

資料缺口: 目標價、個別評等變動、StockTwits、X、Reddit 直接貼文、ownership 趨勢。

SENTIMENT REPORT COMPLETE
