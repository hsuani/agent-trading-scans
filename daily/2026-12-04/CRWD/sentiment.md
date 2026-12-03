# Sentiment — CRWD as of 2026-12-04

> 資料時點: 所有資料以 2026-12-04 為截止，未採用該日之後的資訊。

## Analyst consensus

yfinance 快照 (`rec_summary`，期間 0m):

| 評等 | 家數 | 佔比 |
|---|---|---|
| Strong Buy | 8 | 16% |
| Buy | 31 | 63% |
| Hold | 10 | 20% |
| Sell | 0 | 0% |
| Strong Sell | 0 | 0% |
| 合計 | 49 | 100% |

Buy 系 (Strong Buy + Buy) 合計 39 家，約 80%，沒有 Sell 評等。

近 3 個月快照變化:
- 2 個月前 (-2m): 53 家 (SB 10 / B 30 / H 12 / S 0 / SS 1)
- 1 個月前 (-1m) 與目前 (0m): 49 家 (SB 8 / B 31 / H 10 / S 0 / SS 0)
- 合計減少 4 家，唯一的 Strong Sell 已移除，Hold 減少 2 家，Buy 增加 1 家。

近期目標價與評等變動 (WebSearch，來源品質中等，需以正式資料核實):
- Deutsche Bank 於 11/2 由 Hold 上調為 Buy，目標價 $240 升至 $300。
- beinsure 整理的其他目標價: UBS $310、Wells Fargo $300、Citigroup $295、BofA $290 (Hold)、Mizuho $275、Morgan Stanley $254、Jefferies $240。該文列出平均目標約 $248。
- DZ Bank 給予 Sell，論點為估值偏高、競爭與 2024 年七月事故的影響。日期不明。
- Berenberg 上調為 Buy，依據為估值修正。日期不明。
- 資料衝突: 另一篇 MarketBeat 系列文章引用的平均目標與高低價區間明顯不同 (最高 $800、最低 $515、共識 $537)。目標價數字不一致，本報告不採用目標價作為結論依據。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: 因任務限制未直接 WebFetch Reddit，僅以 WebSearch 取得間接資料。
  - 2026-02 的 WSB 熱門貼文 (逾 1,200 upvotes) 將 CRWD 約 10% 的跌幅歸因於 Anthropic 推出的程式碼安全工具，屬 AI 取代焦慮的情緒。
  - 一個訊號追蹤網站顯示 Oct–Nov 2026 約 371 則 Reddit 提及 (7 日內，較前 7 日 -4%)，淨情緒 +0.02 (接近中性)。主要討論版為 r/cybersecurity、r/crowdstrike、r/wallstreetbets (後者僅 17 則)。
  - 聲量: 整體偏平穩，未見異常放大。
  - 語氣: 整體中性偏多，但 WSB 內對 AI 競爭的擔憂明顯。
- **StockTwits**:
  - 2026-09-18 的情緒讀數轉為 bearish，訊息量高，當時分析師同步上調目標價。這是可取得的最新讀數，但已超過兩個月。
  - 早先 (Fal.Con 2026 前) 情緒曾為 extremely bullish，日期不確定。
  - 2026-02 AI 軟體股拋售期間為 neutral。
  - StockTwits 投票中約 47% 使用者認為 CRWD 為 12 個月內表現最佳的資安股。
  - 直接抓取 StockTwits API 未執行 (任務限制)。
- **X**: 本次未取得可用的 X 資料。
- **主要主題 (Themes)**:
  1. AI 威脅 (Anthropic 相關工具與模型引發資安股拋售)，是最主要的看空論點。
  2. 估值偏高 (約 80 倍前瞻本益比的說法來自二手來源)。
  3. 股票分割 (4 拆 1) 與回購擴大的討論，偏多。
  4. Fal.Con 2026 與 AI 安全題材，偏多。
  5. DZ Bank Sell 與 2024 年事故的長期信任問題，偏空。

## Insider activity

6 個月區間: 2026-06-04 至 2026-12-04。

| 項目 | 金額 (USD M) | 筆數 |
|---|---|---|
| 公開市場賣出 (報告值) | 439 | 97 |
| 公開市場買進 | 0 | 0 |
| 調整後賣出估算 (排除明顯單價異常) | 約 420 | 97 |
| 股票獎勵 / 贈與 | 不計入金額 | 16 |

**淨額**: 6 個月淨賣出約 $420M–$439M，無公開市場買進。

**賣出者 (報告值, USD M)**:
- CEO George Robert Kurtz: 約 302 (約佔 69%)。自 2026-04 起幾乎每 2–3 個交易日賣出約 20,000 股，節奏規律，推測為預定交易計畫 (10b5-1)，屬推論。
- Director Gerhard Watzinger: 約 36
- Director Sameer K. Gandhi: 約 30
- President Michael Sentonas: 約 20
- CFO Burt W. Podbere: 約 17
- Director Roxanne Schuh Austin: 約 12 (含 9/14 一筆 50,000 股的無金額交易，未歸類)
- Officer Anurag Saha: 約 10
- Director Cary J. Davis: 約 7
- 其他 (O'Leary、Flower): 合計約 5

**資料品質警示**:
- 2026-06-30 (2,370 股)、2026-07-01 (2,500 股)、2026-07-06 (20,000 股，Kurtz) 三筆 Value 與單價不一致，疑為股票分割前後價格未調整，可能高估約 $20M。上表的「調整後」已排除此三筆並以約當價格重估。
- 2026-09-14 Austin 一筆 50,000 股無金額，可能為選擇權行權，未納入金額。
- 2026-07 前後股價出現約 4:1 的斷層 (約 $700 → 約 $190)，與分割相符，但來源未明確證實。

## Ownership shifts

yfinance `major_holders`:
- 機構持股比例: 77.9% (自由流通 79.0%)
- 機構家數: 3,517
- 內部人持股: 1.35%

工具僅提供單一時點快照，無法判定機構持股的季度變化趨勢，本項標記為資料不足。

## Net sentiment score

- **分析師**: 偏多。約 80% Buy、0 Sell，近 2 個月 Strong Sell 已移除。
- **內部人 (6 個月)**: 偏空。大額持續賣出，CEO 為主，無公開買進。雖多為規律性售股，但規模大，市場解讀可能偏負面。
- **零售**: 中性。最新可取得的 StockTwits 讀數為 bearish (2026-09)，Reddit 淨情緒接近中性 (+0.02)，聲量持平。
- **綜合**: **中性** (信心: 中低)。分析師面偏多，內部人面偏空，零售面中性偏空且資料較舊。

**分歧旗標 (Divergence)**: 部分分歧。分析師偏多 vs 零售與內部人偏空。零售與分析師未呈現完全相反的傾向，但內部人賣出與分析師評等方向不一致，值得留意。

## 資料限制

1. yfinance 的 Yahoo cookie / crumb 取得失敗，資料可能來自快取，最新性未完全確認。
2. 目標價來源互相矛盾，未採用。
3. Reddit 與 StockTwits 直接抓取未執行 (任務限制)，僅有 WebSearch 的間接結果，多數為二手聚合頁面，日期混雜。
4. 股價分割 (4 拆 1) 的時點與細節未經核實，只能從交易價格推斷。
5. 機構持股僅一個時點，無趨勢。
