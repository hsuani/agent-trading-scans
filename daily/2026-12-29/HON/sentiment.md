# Sentiment — HON as of 2026-12-29

資料狀態：Reddit（r/wallstreetbets、r/stocks）與 StockTwits 皆無法連線（Reddit 被擋、api.stocktwits.com 無法解析），零售情緒相關欄位全部標為 DATA_UNAVAILABLE。yf 的 Yahoo 端點部分失敗（cookie/crumb 取得失敗），但 recommendations、insider、major_holders 有回傳資料。價格與目標價取自單一次級彙整來源，未經 yf 交叉驗證。

## Analyst consensus
24 家覆蓋：3 strongBuy / 10 buy / 10 hold / 0 sell / 1 strongSell（Buy 側 13、Hold 10、Sell 側 1）。
近 4 個月分布：-3m 至 -1m 皆為 Buy 側 14、Hold 9、Sell 側 1；本月（0m）Buy 側降為 13、Hold 升為 10，推估有 1 家 Buy 降至 Hold（個別券商未確認）。

| 項目 | 數值 | 來源 / 備註 |
|---|---|---|
| 近期調整 | BNP Paribas 目標價 240 → 230（2026-12-17） | 次級彙整來源，未經 yf 驗證 |
| 近期調整 | Wells Fargo（Stephen Tusa）Equal Weight，目標價 231 → 213（2026-12-15） | 同上 |
| 最近收盤價 | USD 229.60（2026-12-21） | 次級彙整來源 |
| 平均目標價 | 約 USD 252，較收盤約 +10% | 次級來源列 16 家，與 yf 的 24 家計數不一致 |
| EPS 預估 | 2026e 8.42、2027e 9.87 | 與年初引用的約 10.54 共識不可直接比較 |

yf recommendations 工具僅回傳月度分布快照，沒有逐筆升降評等紀錄，因此無法列出個別券商的完整升降評歷史。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（連線遭拒）
- StockTwits：DATA_UNAVAILABLE（DNS 解析失敗，需於 session 網路設定允許該網域）
- X / 新聞輿情：WebSearch 僅回傳分析師目標價與評等新聞，未找到散戶觀點貼文，無法判斷聲量與多空傾向。
- 聲量相對基準：DATA_UNAVAILABLE
- 散戶多空傾向：DATA_UNAVAILABLE（不可假設為中性）
- 主題：DATA_UNAVAILABLE

## Insider activity
Net 6mo（2026-06-29 至 2026-12-28）：約 $0 買入，約 $6.31M 賣出（公開市場 Sale 交易，依 yf 申報價值加總）。
沒有觀察到 open-market purchase。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-07-27 | WEST KENNETH J | Officer（前 CEO） | Sale @243.77，另有同日 derivative conversion 17,032 股 | 17,032 | 4.15M |
| 2026-10-26 | KAPUR VIMAL M | CEO | Sale @220.99，另有同日 derivative conversion 8,684 股 | 6,459 | 1.43M |
| 2026-10-26 | LU SU PING | General Counsel | Sale @221.18，另有同日 derivative conversion 4,033 股 | 2,943 | 0.65M |
| 2026-08-03 | WEST KENNETH J | Officer | Sale @245.47 | 316 | 0.08M |

備註：
- 窗口內有多筆 derivative conversion（選擇權行使），大多與同日賣出配對，屬行使後出售，不等同於看空公開市場買賣的「新增部位」判斷。
- 窗口內另有大量 Value 為空的小額紀錄（多為 RSU / 獎勵股歸屬，非公開市場交易），未計入金額。
- 窗口前的大額賣出（2026-02 至 2026-03，CEO 以外之多位高階主管）未納入 6mo 計算，僅作為背景。
- 無法從資料判斷這些賣出是否屬於 10b5-1 預排計畫。

## Ownership shifts
- 機構持股：82.78%（institutionsCount 2,864）
- 內部人持股：0.058%
- 趨勢：DATA_UNAVAILABLE（僅有單一時點快照，無法比較季度變化）

## Net sentiment score
Composite：中性偏空（信心：低）
- 分析師側：偏多但微幅下修（Buy 側 14 → 13，近期兩家目標價下調）
- 內部人側：偏空（6mo 約 $6.31M 賣出、無公開市場買入）
- 零售側：DATA_UNAVAILABLE，無法納入
- 信心偏低的原因：散戶資料全缺、價格與目標價來自單一次級來源、yf 部分端點失敗。

Divergence flag：無法判定（零售資料缺失）。
可記錄的內部分歧：分析師整體仍偏多，但內部人以賣出為主，兩者方向不一致，值得後續追蹤。

SENTIMENT REPORT COMPLETE
