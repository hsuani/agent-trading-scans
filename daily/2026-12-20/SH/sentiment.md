# Sentiment — SH as of 2026-12-20

> 標的性質: ProShares Short S&P500 (SH) 為 -1x 反向 ETF, 報價上漲代表 S&P 500 下跌。本報告以「S&P 500 風險情緒 / 恐懼貪婪」為主軸, 不套用個股分析師評級框架。
> 資料缺口: Reddit、StockTwits 無法取得原始貼文 (見下文), 本節以搜尋摘要替代, 信心度降低。

## Analyst consensus
不適用 (ETF 無分析師覆蓋)。`yf SH rec_summary` 與 `yf SH recommendations` 皆回傳空陣列, 無 buy/hold/sell 分布與評級變動。
最近一次報價: SH 約 34.60 (2026-12-17 盤中, 下跌 1.07, -2.99%), 52 週區間約 31.64 – 39.20。
替代指標 (機構/選擇權端): 12/15 Unusual Whales 報導 SPY/QQQ 下跌日 put/call 比升至 1.02, 為 11/20 以來最高。Helene Meisler (12/15) 指出 12/3 equity put/call 為 0.47 (偏樂觀), 月中 total put/call 接近 0.98。

## Retail social
- Reddit: **無法取得**。WebFetch 對 r/wallstreetbets 與 r/stocks 的 search.json 皆回傳無法存取錯誤 (非 403/429 型態, 而是 fetch 層級拒絕), 未取得 12 月貼文樣本。WSB 相關搜尋結果多為 2026 年 2 月、3 月舊文, 不可作為 12 月情緒依據。
- StockTwits / X: StockTwits API 因 DNS 無法解析 (api.stocktwits.com) 而跳過, 需由 session 網路設定允許該 host 後方可重試。X 端無可用的 12 月個別貼文摘要。
- 媒體與聚合站摘要 (替代來源):
  - 12/16 InsiderFinance newsletter: Net premium -2.2B USD, put 佔淨流量 70%, 合約數 8.3M, 技術面 RSI 26 (超賣)。
  - 12/15 Meisler 評論: 情緒「轉為陰鬱但未到看空」。
  - 12/10 Tickeron (AI 自動化訊號): RSI 於 11/23 脫離超買, 同時 MACD 於 12/10 轉正, 訊號互相矛盾。
- Themes (由媒體摘要歸納, 非 Reddit 原文):
  1. 對 S&P 500 短線下行的對沖需求升高 (put 買盤增加)。
  2. 對 2027 年利率與債務再融資的擔憂 (2026 年多篇報導反覆出現)。
  3. 超賣與反彈的爭論: RSI 超賣被部分解讀為逆向買進訊號。
- Tilt: 整體偏空 (對 S&P 500), 即對 SH 偏多。信心度低, 因缺乏散戶原始樣本。

## Fear / greed readings
| 來源 | 日期 | 讀數 | 備註 |
|---|---|---|---|
| CNN Fear & Greed (Eulerpool 追蹤) | 約 12 月中 | 22 (Extreme Fear) | 前收 24, 一週前 31; 非官方頁面, 時間戳不明確 |
| InsiderFinance (非 CNN) | 12/9 | 21 (Extreme Fear) | 非 CNN 指數, 不可直接比較 |
| CNN (11/20 事件) | 11/20 | 14 或 9.7 (來源不一致) | 無法確認哪一值正確 |
| Put/call (SPY/QQQ 市場) | 12/15 | 1.02 | 11/20 以來最高 |

說明: CNN 官方頁面 (money.cnn.com/data/fear-and-greed) 本次未取得即時數值。各來源讀數不一致, 整體判斷為「恐懼至中性」, 精確數字不可靠。

## Insider activity
不適用 (依任務指示略過; ETF 無個別內部人交易)。

## Ownership shifts
不適用 (依任務指示略過)。

## Net sentiment score
- Composite: **偏空 (對 S&P 500) / 對 SH 偏多**, 信心度: **低 (low)**。
- 依據: 選擇權 put/call 上升、put 淨流量佔比 70%、CNN 類指數落在極度恐懼區間 (21–22)。反向因素: 技術面超賣與 MACD 轉正, 以及部分資料源 (Eulerpool 31 週前、put/call 0.89 等) 顯示情緒並非極端。
- 信心度受限原因: (1) Reddit 與 StockTwits 均未取得; (2) CNN 官方即時值缺失; (3) 不同來源讀數差距大 (21 vs 31); (4) 多數資料為聚合站或 AI 自動生成訊號。

Divergence flag: **否 (N/A)**。ETF 無分析師評級可比較, 無法判定散戶與分析師方向是否背離。若以選擇權流向與恐懼指數為代理, 兩者同向偏空 S&P 500, 未見明顯背離。

## 資料來源與限制
- yf rec_summary / recommendations: 空陣列 (Yahoo 主機於此 session 被代理拒絕 403)。
- Reddit search.json (r/wallstreetbets, r/stocks): 無法存取。
- api.stocktwits.com: DNS 解析失敗, 需 session 網路設定允許。
- WebSearch 摘要來源包括: Unusual Whales (2026-12-15)、InsiderFinance newsletter (2026-12-16)、Eulerpool fear index、Tickeron 技術訊號、pro.thestreet.com 市場評論。

SENTIMENT REPORT COMPLETE
