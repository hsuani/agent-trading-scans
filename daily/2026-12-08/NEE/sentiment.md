# Sentiment — NEE as of 2026-12-08

資料可得性說明: Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 本次皆無法連線 (WebFetch 遭拒, curl 無回應, api.stocktwits.com 無法解析), 散戶情緒部分為空白。X / 新聞搜尋只找到 2025 年底至 2026 年初的分析師文章, 沒有 2026-12 的散戶評論。系統日期為 2026-12-07, 本報告以 2026-12-08 標示, 數據為本次執行時取得的快照。

## Analyst consensus

資料單位: 分析師家數 (人)、目標價 (USD)

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當前 (0m) | 2 | 12 | 7 | 1 | 0 | 22 |
| -1m | 2 | 12 | 7 | 1 | 0 | 22 |
| -2m | 2 | 12 | 7 | 1 | 0 | 22 |
| -3m | 3 | 11 | 6 | 1 | 0 | 21 |

現況: 14 買 / 7 持有 / 1 賣 (買方占約 64%, 持有約 32%, 賣方約 5%)。

近期變化: 過去三個月 Strong Buy 由 3 降為 2, Hold 由 6 增為 7, 總家數由 21 增為 22。yfinance 彙總只給計數, 無個別評等異動明細, 因此無法確認是哪一家下評等。

個別券商與目標價 (來自網路搜尋, 日期不一):
- Evercore ISI: Buy, 目標價 $107 (2026-07-28 維持)
- BMO: Outperform, 目標價上調至 $104 (2026-04)
- BofA: Neutral, 目標價 $87 (2026-01)
- TipRanks 聚合: 平均目標價 $93.06 (17 位分析師, 日期未標示)
- Barchart 聚合: 「Moderate Buy」, 21 位分析師, 其數字為 12 Strong Buy / 8 Hold / 1 Strong Sell, 與 yfinance 的分類不一致, 兩家資料來源的分類口徑不同, 應以 yfinance 計數為準, 另行標示差異。

## Retail social
- Reddit: 無資料 (WebFetch 與 curl 皆失敗, 來源失效)。
- StockTwits / X: StockTwits 無資料 (網域無法解析)。X 與新聞搜尋未找到 2026-12 的散戶貼文或可引用的摘錄。
- 散戶情緒傾向: 無法判定。
- 聲量相對一般水準: 無法判定。
- 主題: 無可靠樣本, 不列主題。

## Insider activity

6 個月區間 (2026-06-08 至 2026-12-08) 的公開市場交易:
- 買入: $0M (0 筆)
- 賣出: $0.59M (1 筆)
- 淨額: 約 -$0.59M (賣超)

Notable: Michael Dunne (Chief Financial Officer), 2026-11-02, 公開市場賣出 6,888 股, 價格 $85.00, 金額 $0.59M, 持股形式為直接持有 (D)。

資料中的其他交易僅為期權轉換與股票授予 (金額為 $0, 不計入淨額)。

背景 (超過 6 個月的交易, 供參考): 2026-02 至 2026-03 密集出現高階主管 (CEO John W. Ketchum 2026-02-09 賣出約 $8.9M, Charles E. Sieving 2026-02-04 賣出 $2.7M, Ronald R. Reagan 2026-02-04 與 2026-01-22 合計約 $2.6M, Terrell Kirk Crews II 2026-03-09 賣出 $1.8M, 其餘 Officer 數筆) 多為「期權轉換後賣出」。Feb 至 Mar 2026 的公開市場賣出合計約 $17.0M, 2025 年 11 月另有 Director Armando Pimentel Jr. 賣出約 $12.2M。這些交易以期權到期或既有持股變現為主要模式, 無一筆公開市場買入。

## Ownership shifts
- 機構持股比例: 87.87% (3,795 家機構)。
- 內部人持股比例: 0.25%。
- 機構持股趨勢: 只有單一時點快照, 無法判斷集中度是增加還是減少。

## Net sentiment score

綜合判斷: 偏多 (neutral-to-bullish lean), 信心低。

依據:
- 分析師面 (偏多, 信心中): 64% Buy, 5% Sell, 近三個月 Strong Buy 減 1、Hold 增 1, 共識仍偏正面但有轉弱跡象。
- 內部人面 (中性偏空, 信心中): 6 個月淨賣 $0.59M, 金額小, 但 2026 年初有大額高階主管賣出, 整體屬於獲利了結。
- 散戶面 (無資料): 無法納入評分。
- 機構面: 持股高度集中於機構 (87.9%), 無趨勢資料。

信心低的原因: 散戶來源全部失效, 且分析師評等沒有個別異動明細。

Divergence flag: 無法判定 (no) — 缺乏散戶傾向資料, 無法比較與分析師傾向是否相反。待 Reddit 或 StockTwits 恢復後再補。

需要補充的資料:
1. Reddit r/wallstreetbets 與 r/stocks 的 NEE 搜尋 (允許網路連線後重跑)
2. api.stocktwits.com 網域加入白名單後重跑
3. 近期個別評等異動 (升降評), 可用 yfinance 的 upgrades_downgrades 或券商公告確認

SENTIMENT REPORT COMPLETE
