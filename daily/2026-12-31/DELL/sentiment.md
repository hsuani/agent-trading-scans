# Sentiment — DELL as of 2026-12-31

資料來源狀態: yf 工具可用 (rec_summary / recommendations / insider / major_holders，Yahoo cookie 取得失敗，改用快取與無 crumb 回傳)。Reddit 與 StockTwits 皆無法取得 (見下方)。WebSearch 可取得部分新聞與分析師摘要。

## Analyst consensus

yf rec_summary (期間 0m，即當前快照):

| 評等 | 家數 |
|---|---|
| Strong Buy | 5 |
| Buy | 15 |
| Hold | 10 |
| Sell | 0 |
| Strong Sell | 0 |
| 合計 | 30 (Buy 合計 20 / 佔比約 67%) |

近四個月趨勢 (Buy 合計 / Hold / Sell):
- 0m: 20 / 10 / 0
- -1m: 21 / 9 / 0
- -2m: 19 / 10 / 0
- -3m: 20 / 9 / 0

Recent moves: 近一個月 Buy 家數減少 1、Hold 增加 1，屬小幅往中性移動，沒有任何 Sell 評等。yf recommendations 只回傳彙總計數，未提供個別券商升降評等明細，因此個別升降級 = DATA_UNAVAILABLE。

目標價: 單一次要來源 (Bullstory，2026-12-13) 顯示 25 位分析師 Buy 共識，平均目標價 $477.24；另一追蹤站 (2026-12-11) 數字為 19 Buy / 9 Hold / 0 Sell，兩來源家數不一致，以 yf 為主。本報告未取得可驗證的 12/31 股價，因此無法精確計算上檔空間；僅可記錄 12 月內部交易價區間約 $301–339 (見內部人段落)，與目標價落差大，需由後續價格報告確認。

分析師論調 (WebSearch 摘要): Susquehanna 於 11/25 認為 Dell AI 營收預測「不夠亮眼」，屬少數保留觀點；多數報導語氣為「AI 需求驅動成長、但產業風險與成本上升」。

## Retail social

- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 public JSON 搜尋皆被拒絕 (Claude Code 無法抓取 www.reddit.com)，未取得 12 月貼文樣本。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (DNS 不在本 session 允許網域)，需在 session 網路設定中允許後再試。
- X / 新聞聊天: WebSearch 結果多為新聞摘要與分析師報告，未能取得 12 月的散戶貼文量。能找到的 retail 情緒資料 (AltIndex、24/7 Wall St.、StockTwits 新聞稿) 屬於 2026 上半年或更早的快照，不代表 12/31 狀況，本報告不納入評分。
- 散戶聲量: 無法與常態基準比較 (DATA_UNAVAILABLE)。
- Themes (僅就新聞與分析師文章的敘述整理，非散戶原文): AI 伺服器需求與營收動能、PC 市場疲弱、股價自高點大幅回落 (有文章指出約 46%)、資本配置 (股息與回購) 是否被視為信心訊號。

## Insider activity

Net 6mo (yf insider 回傳 150 筆，最早至 2026-07-06；6 個月窗口起點 2026-06-30 未完全涵蓋，屬 DATA 上限風險):

| 類別 | 買入 (USD M) | 賣出 (USD M) | 備註 |
|---|---|---|---|
| 全部內部人 | 0 | 約 999 (≈ $1.0B) | 無公開市場買入 |
| Silver Lake 相關實體 (10% 股東 / 董事關聯) | 0 | 約 937 | 2026-07 至 2026-10 多次大額出售 |
| 高階主管與董事 (個人) | 0 | 約 62 | 見下表 |

個人主管 / 董事主要賣出 (USD M，取自 yf 申報金額):

| 日期 | 人員 | 職位 | 交易 | 金額 (USD M) |
|---|---|---|---|---|
| 2026-09-11 | Trizzino, Peter | Officer | 賣出 37,735 股 @ $560 | 21.1 |
| 2026-09-17 | Kennedy, David Alan | CFO | 賣出 23,896 股 @ $585 | 14.0 |
| 2026-09-04 | Saavedra, Jennifer D. | Officer | 賣出 25,251 股 @ $520 | 13.1 |
| 2026-09-04 | Tunnell, Jane | Officer | 賣出 5,436 股 @ $524 | 2.8 |
| 2026-09-11 / 09-17 | Rothberg, Richard Jay | General Counsel | 賣出合計 10,000 股 | 5.6 |
| 2026-07-22 至 12-22 (每月) | Radakovich, Lynn | Director | 行使選擇權後賣出，約 2,022 股/月，單筆 $0.7–1.1 | 約 5.2 (6 筆) |
| 2026-12-11 | Sharp, Richard Troy | Officer | 賣出 1,177 股 @ $301 | 0.35 |
| 2026-12-17 | Clarke, Jeffrey W. | COO | 贈與 25,500 股 (無對價) | 0 |

Notable:
- CEO (Michael Dell) 未出現在回傳的交易紀錄中。
- 出售集中於 2026-07 至 2026-10 股價區間 $420–590，12 月出售價 $301–339 的紀錄僅見董事與一位 Officer，樣本量小。
- Radakovich 的交易為定期行使選擇權後賣出，屬常態化模式，不宜視為強烈偏空訊號。
- Silver Lake 大額出售為主要賣壓來源，動機 (例如基金退出) 無法由本資料判斷。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 約 7.9%
- 機構持股 (institutionsPercentHeld): 約 78.5%；佔流通股約 85.2%
- 機構家數: 約 3,065
- 趨勢: yf major_holders 僅提供單一時點快照，無歷史比較，集中度趨勢 = DATA_UNAVAILABLE。

## Net sentiment score

Composite: **中性偏空 (信心: 低)**

依據:
- 分析師面 (偏多，權重中): 20/30 Buy、0 Sell，但近月 Buy 微降，目標價來源不一致。
- 內部人面 (偏空，權重中高): 6 個月約 $1.0B 賣出、0 買入，其中約 94% 來自 Silver Lake 相關實體；個人主管亦有大額賣出。
- 散戶面 (無法評估，權重 0): Reddit / StockTwits / 當期 X 資料皆無法取得。

Divergence flag: **是 (分析師與內部人方向相反)**；散戶面為 DATA_UNAVAILABLE，無法判定是否與分析師相反。

信心偏低的原因: 散戶來源全數缺失、目標價與股價缺乏 12/31 驗證、持股趨勢無歷史資料。下一步若要提高信心，應先取得 StockTwits / Reddit 的當期資料，以及 12/31 收盤價。

## 來源 (WebSearch)
- [Dell Technologies analyst consensus (Bullstory)](https://bullstory.io/en/stocks/dell/forecast/analyst-rating)
- [Dell stock down 46%, why it's a buy (Motley Fool, 2026-12-01)](https://fool.com/investing/2026/12/01/dell-stock-down-46-why-it-s-a-buy-before-2027)
- [Dell Technologies Stock Outlook: Wall Street Bullish or Bearish? (Yahoo Finance)](https://finance.yahoo.com/news/dell-technologies-stock-outlook-wall-115146965.html)

SENTIMENT REPORT COMPLETE
