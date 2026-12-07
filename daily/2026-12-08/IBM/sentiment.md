# Sentiment — IBM as of 2026-12-08

注意：環境日期為 2026-12-07，任務指定 as-of 2026-12-08。

## 資料來源狀態

| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary / insider / major_holders | 成功（Yahoo cookie/crumb 失敗，資料仍有回傳） |
| Reddit r/wallstreetbets、r/stocks | 失敗：WebFetch 安全檢查被限流，未取得原始貼文 |
| StockTwits | 失敗：api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域 |
| 網路搜尋（替代） | 部分成功，多為二手轉載，日期不一致，未核對原始貼文 |

## Analyst consensus

26 位分析師：13 buy（3 strong buy + 10 buy）/ 10 hold / 3 sell（1 sell + 2 strong sell）。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買方合計 | 賣方合計 |
|---|---|---|---|---|---|---|---|
| 本期 (0m) | 3 | 10 | 10 | 1 | 2 | 13 | 3 |
| -1m | 3 | 10 | 11 | 1 | 1 | 13 | 2 |
| -2m | 3 | 9 | 11 | 1 | 1 | 12 | 2 |
| -3m | 3 | 9 | 10 | 1 | 1 | 12 | 2 |

- 近一月：買方持平（13），Hold 減 1，Strong Sell 由 1 增至 2，賣方合計由 2 增至 3。
- 近期評等動向（網路搜尋，日期未核實）：DZ Bank 由 Hold 升至 Buy，目標價 $295；UBS 由 Sell 調升為中性。
- 目標價全面調整的可確認數據缺漏。

## Retail social

- Reddit：未取得原始貼文。二手報導指 r/wallstreetbets 偏多（視跌勢為買點，讚賞 Confluent 收購），r/stocks 偏空（顧問業務約佔營收三分之一，AI 威脅）。報導稱 Reddit 情緒曾在 48 小時內由 88 跌至 32，數值來源不一，未能核實。
- StockTwits / X：StockTwits 無法存取；X 未找到可靠的 2026-12 數據。
- Buzz 量：定性判斷中高（AI 威脅相關報導仍多）。
- Tilt：偏空與多空並存，信心低。
- 主題：AI 替代風險（尤其 COBOL 現代化）、顧問業務成長、大型機升級週期、軟體授權成長放緩。

## Insider activity

6 個月窗口：2026-06-08 至 2026-12-08（金額單位 USD M）。

| 日期 | 人員 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-26 | THOMAS ROBERT DAVID | Officer | 市場賣出，均價 $230.32 | 25,000 | 5.76 |
| 2026-07-01 | ROBINSON ANNE | Officer | 無金額欄位（疑為既得股票） | 7,295 | — |

- 6 個月淨額：買入 $0M，賣出 $5.76M。
- 窗口內無 CEO / CFO 公開市場買賣。
- 窗口外買入：2026-01-30 董事 FARR DAVID N 買 1,000 股 @ $304（約 $0.30M）；2026-02-25 董事 MIEBACH MICHAEL 買 434 股（約 $0.10M）、HOWARD MICHELLE J. 買 50 股（約 $0.01M）。
- 2026-02 多筆 null 金額紀錄（KRISHNA、KAVANAUGH、COHN 等）多為歸屬或扣繳，不計入買賣判斷。
- 2026-01-30 CEO KRISHNA ARVIND 獲股票獎勵 83,028 股（無金額），屬薪酬授予，非市場買入。

## Ownership shifts

- 機構持股 64.6%，機構數 4,299 家，內部人持股 0.16%。
- 僅單一時點快照，無法判斷集中度趨勢。

## Net sentiment score

- 分析師面：偏正面但趨保守，買方占多數（13/26），賣方微增。
- 內部人面：中性偏弱，窗口內僅一筆大額賣出，未見買入。
- 散戶面：資料不足，二手報導偏空與多空並存。
- 綜合：中性（信心低）。主要缺口是 Reddit 與 StockTwits 無 2026-12 原始數據。

Divergence flag：是（有條件）。若散戶偏空的二手報導屬實，則與分析師偏多相反；但散戶端資料可信度低，僅供參考，待原始數據恢復後確認。

SENTIMENT REPORT COMPLETE

Sources (網路搜尋，日期未核實):
- https://finance.yahoo.com/markets/stocks/articles/dz-bank-upgrades-ibm-buy-155211869.html
- https://finance.yahoo.com/news/ibm-no-longer-sell-says-202100727.html
- https://247wallst.com/investing/2026/03/13/ibm-has-fallen-16-as-anthropic-puts-them-in-the-bullseye/
- https://finance.yahoo.com/news/reddit-top-ai-stocks-why-211729252.html
- https://www.tradingkey.com/news/market-movers/262333488-market-movers-ibm-20261203
