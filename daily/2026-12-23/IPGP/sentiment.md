# Sentiment — IPGP as of 2026-12-23

資料限制: pipeline/tools/yf 的 Yahoo 請求因代理 403 失敗（query2.finance.yahoo.com、fc.yahoo.com 等），回傳內容可能來自快取。三個區間的分析師評等數字完全相同，應視為可能過期。Reddit 與 StockTwits 未取得可用的直接資料，依規定軟失敗處理。

## Analyst consensus

9 家: 6 buy（strongBuy 2 + buy 4）/ 2 hold / 1 sell（strongSell 1）。
最近動向: yf 三期（0m、-1m、-2m）計數完全一致，無可見評等變動。網路搜尋（日期不一，需再核實）顯示: Needham 於 2026-05-06 由 Hold 升為 Buy（目標 $110）；Raymond James 於 2026-02 由 Strong Buy 降為 Outperform、目標由 $97 升至 $180；Stifel 於 2026-05 把目標由 $165 降至 $125（維持 Buy）；Citigroup 於 2026-05 設定目標 $150。MarketBeat 無日期快照的平均目標約 $131、區間 $97–$180。另一份 2026-12-05 頁面列平均目標 $105.14，與現價 $67.84 並列，時點不明，不宜直接採用。

## Retail social

- Reddit: WebSearch 未回傳 r/wallstreetbets 或 r/stocks 的 IPGP 討論串，無法判定討論量與多空傾向。
- StockTwits / X: 無清楚的當前多空比。某份無日期快照顯示 "Bearish Sentiment" 標籤與 34 則留言，但無多空拆分，可信度低。TipRanks 部落客觀點為 neutral，樣本僅 2 則。
- 做空比例: Benzinga 顯示 short float 約 21.9%，日文版本為 23.4% 並標示上升，屬偏空訊號。
- 主題（新聞層級，非論壇）: 2026-02 財報後股價大漲約 35%–42%，伴隨回購計畫，部分分析認為是空單回補；Simply Wall St (2026-11-20) 認為利潤率回升為主驅動，需求疲弱限制上檔。
- 討論量: 無可量化樣本，無法與基準比較，標為「無法判定」。

## Insider activity

6 個月區間: 2026-06-23 至 2026-12-23。
- 買入: $0.20M（1 筆，Director John R. Peeler，2026-08-26，約 2,710 股）
- 賣出: $23.38M（共 13 筆）
- 淨額: 約 -$23.2M

依持有人分類:
- 10% 以上受益人（Valentin Gapontsev Trust I、IP Fibre Devices Ltd）: 賣出 $22.72M（Gapontsev $9.38M、IP Fibre $13.34M）。其交易規模大，但性質為大股東減持，不宜直接解讀為管理層看空。
- 董事與高管: 賣出 $0.66M（Director Eugene A. Scherbakov $0.55M；General Counsel Angelo P. LoPresti $0.11M），買入 $0.20M，淨額約 -$0.46M。
- CEO Mark M. Gitin: 區間內僅有 2026-02-18 的股票獎勵（19,887 股），無公開市場買賣。
- CFO Timothy P.V. Mammen: 2026-05-22 賣出 $1.20M，已在區間外。
- Director Agnes Tang: 2026-06-22 賣出 $0.18M，剛好在區間外。

注意: 金額以 Yahoo 成交價乘以股數估算，仍需與 SEC Form 4 核對。

## Ownership shifts

- insidersPercentHeld: 38.96%
- institutionsPercentHeld: 79.59%
- institutionsCount: 486
- institutionsFloatPercentHeld: 130.38%，超過 100%，資料內部不一致，不採用。
- 無歷史快照，無法判定機構持股趨勢。
- 大股東（10% 以上）為集中持股結構，減持集中於其身上，因此 float 結構有賣壓來源的可能性。

## Net sentiment score

- 分析師: 偏多（6/9 buy，中等信心）。
- 內部人: 偏空（淨賣，但大部分來自 10% 以上持有人，董事與高管淨額小，中等信心）。
- 散戶: 無法判定。做空比例約 22–23% 偏空，但無論壇資料。
- 綜合: 中性，略偏空（低信心）。

Divergence flag: 否（無法確認）。散戶資料不足，無法判定與分析師方向是否相反。分析師偏多與內部人淨賣之間存在落差，但這屬於分析師與內部人之間的分歧，不是散戶與分析師的分歧。

## Summary table

| 面向 | 數據（單位標示） | 傾向 | 信心 |
|---|---|---|---|
| Analyst consensus | 6 buy / 2 hold / 1 sell（9 家）；平均目標約 $131（區間 $97–$180，時點不一） | 偏多 | 中 |
| Institutional flow | institutionsPercentHeld 79.59%、486 家；趨勢無資料；6 個月內部人淨賣 $23.2M（USD M，多為 10% 以上持有人） | 偏空（稀釋解讀） | 中低 |
| Retail sentiment | Reddit 無資料；StockTwits 無可靠多空比；short float 約 22–23%（偏空） | 無法判定（偏空訊號） | 低 |

SENTIMENT REPORT COMPLETE
