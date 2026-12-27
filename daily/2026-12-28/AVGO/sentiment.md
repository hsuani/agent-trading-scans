# Sentiment — AVGO as of 2026-12-28

資料來源狀態: yf (rec_summary、insider、major_holders) 可用; recommendations 僅回傳四期彙總, 無逐家評等異動明細; Reddit 與 StockTwits 無法連線 (DATA_UNAVAILABLE); 目標價變動 DATA_UNAVAILABLE; WebSearch 為唯一的散戶/媒體來源, 日期混雜, 可信度低。

## Analyst consensus

| 評等 | 家數 | 占比 |
|---|---|---|
| Strong Buy | 9 | 17.6% |
| Buy | 39 | 76.5% |
| Hold | 3 | 5.9% |
| Sell / Strong Sell | 0 / 0 | 0% |

共 51 家, Buy 系 (Strong Buy + Buy) 合計 48 家, 約 94%。

近四期趨勢 (0m / -1m / -2m / -3m):
- Strong Buy: 9 / 8 / 8 / 7
- Buy: 39 / 39 / 40 / 40
- Hold: 3 / 3 / 2 / 3
- Sell: 0 / 0 / 0 / 0

Recent moves: 彙總數字在三個月內變動很小, Buy 系佔比維持高位, 無賣出評等。逐家升降評與目標價調整的明細 DATA_UNAVAILABLE。WebSearch 的 StockTwits 預覽文章提到 47 家 Buy 以上、3 家 Hold, 與 yf 數字大致吻合。

## Retail social

- Reddit: DATA_UNAVAILABLE (r/wallstreetbets、r/stocks 搜尋請求遭拒, 無法取得貼文樣本與情緒比例)。
- StockTwits / X: StockTwits API 無法解析 (DNS 失敗, 需於 session 網路設定允許 api.stocktwits.com); 無訊息量與多空標籤統計。唯一可用的散戶語氣來自 StockTwits 新聞預覽文章, 其中稱散戶情緒為 "bearish", 且一週內未變。文章標題引述: "retail says no way so many analysts can be wrong" (≤15 字引用)。
- 訊息量: 無法量化 (DATA_UNAVAILABLE)。
- Themes (僅來自媒體摘要, 未逐篇驗證):
  - 多頭: AI 晶片需求與訂單積壓, 分析師普遍 Buy, 目標價遠高於近期價格。
  - 空頭: 市場對 AI 資本支出持續性的疑慮, 以及 Google TPU 競爭對 Broadcom 地位的擔憂。
  - 管理層限制: 土地、電力、基板、HBM 記憶體等供應約束被提及, AI 展望依賴六家 XPU 客戶。
- 時間點限制: 摘要提到 FQ4 財報預計 12 月 9 至 10 日公布, 但搜尋結果中找不到實際財報後的討論, 無法確認財報後的散戶反應。另一條摘要稱股價自 6 月高點回落約 35%, 年初至今下跌 11%, 但該數字無明確日期, 且與 yf 內部人交易價格 (12 月約 $350 至 $396) 的走勢不易對照, 未採信。

## Insider activity

查詢區間: 2026-06-28 至 2026-12-28 (近 6 個月)。金額單位: USD M。

Net 6mo: $0.0M buys, $297.1M sells (不含 $0 的 Stock Gift 與 Stock Award)。淨賣出約 $297.1M。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-12-14 | SAMUELI HENRY | Director | Sale ($349–366) | 631,624 | 225.0 |
| 2026-12-14 | SAMUELI HENRY | Director | Sale ($349–366) | 70,182 | 25.0 |
| 2026-12-23 | TAN HOCK E | CEO | Sale ($390–396) | 43,836 | 17.2 |
| 2026-07-10 | BRAZEAL MARK DAVID | Officer | Sale ($401) | 25,000 | 10.0 |
| 2026-07-08 | BRAZEAL MARK DAVID | Officer | Sale ($379) | 25,000 | 9.5 |
| 2026-12-23 | BRAZEAL MARK DAVID | Officer | Sale ($399) | 12,657 | 5.0 |
| 2026-12-21 | KAWWAS CHARLIE B | Officer | Sale ($396) | 9,190 | 3.6 |
| 2026-07-08 | DELLY GAYLA J | Director | Sale ($385) | 1,890 | 0.7 |
| 2026-06-29 | PAGE JUSTINE F. | Director | Sale ($374) | 1,602 | 0.6 |
| 2026-12-21 | O'TOOLE AMIE THUENER | CFO | Sale ($394) | 787 | 0.3 |

Notable:
- CEO TAN HOCK E 於 12 月 23 日賣出約 43.8 千股, 約 USD 17.2M; 另有 2026-04-08 之 22,000 股 Stock Gift (金額 0, 不計入)。
- 董事 SAMUELI HENRY 於 12 月 14 日合計賣出約 70 萬股, 約 USD 250M, 為區間內最大單筆賣出; 為董事層級, 是否屬預定交易計畫 (10b5-1) 無法由資料判斷。
- 6 月 11 日 DIRECTOR YOU HARRY L 買進 1,000 股 (USD 0.37M), 但在 6 個月區間之外, 不計入。
- 區間內無內部人公開市場買進。
- 注意: 此處未核對 Form 4 原文的 "D/I" 持有性質, 也未逐筆核對 10b5-1 註記。

## Ownership shifts

- insidersPercentHeld: 1.95%
- institutionsPercentHeld: 79.56% (float 佔比 81.14%)
- institutionsCount: 6,323
- 趨勢: 目前僅有單一時點快照, 無歷史季度變化, 機構持股趨勢 DATA_UNAVAILABLE。

## Net sentiment score

Composite: **中性偏空 (confidence: 低)**

- 分析師: 強烈偏多 (94% Buy 系, 0 Sell, 高置信度, 數字來自 yf 單一來源)。
- 內部人: 偏空 (6 個月淨賣出約 $297M, 無買進, 12 月賣出集中; 置信度中, 因不確定是否為預定交易)。
- 散戶: 偏空 (僅一篇媒體摘要, 置信度低; Reddit 與 StockTwits 缺失)。
- 權重說明: 因散戶端資料缺失, 合成分數主要反映分析師與內部人兩項。

Divergence flag: **yes** — 分析師高度看多, 而散戶 (依媒體摘要) 與內部人實際賣出方向偏空。此背離本身具參考價值, 但散戶端證據薄弱, 需補充 Reddit / StockTwits 資料後再確認。

SENTIMENT REPORT COMPLETE
