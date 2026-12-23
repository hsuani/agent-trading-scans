# Sentiment — ARM as of 2026-12-23

資料來源狀態:
- yf 工具 (recommendations / rec_summary / insider / major_holders): 成功。
- Reddit (r/wallstreetbets, r/stocks): 失敗，WebFetch 回報 "unable to fetch from www.reddit.com"，無法取得貼文樣本。
- StockTwits (api.stocktwits.com): 失敗，DNS 無法解析 (ENOTFOUND)，該主機不在本次 session 允許網域內。依規定未重試。
- WebSearch: 成功，但結果大多為 2025 年底至 2026 年初的舊文。2026-12 的資料僅有一則 headline。
- 注意: yf 工具的 Yahoo 端點 (guce / query2) 遭 proxy 403，但 yf 仍回傳資料，已採用。

## Analyst consensus
目前 44 家評等: 8 Strong Buy / 22 Buy / 13 Hold / 1 Sell / 0 Strong Sell。買進率約 68% (30/44)，持有約 30% (13/44)，賣出約 2% (1/44)。

三個月走勢 (rec_summary 歷史欄位):

| 期間 | Buy (含 Strong Buy) | Hold | Sell (含 Strong Sell) | 合計 |
|---|---|---|---|---|
| 本月 (0m) | 30 | 13 | 1 | 44 |
| -1m | 29 | 14 | 1 | 44 |
| -2m | 28 | 14 | 1 | 43 |
| -3m | 29 | 12 | 2 | 43 |

近三個月買進數大致持平，持有數小幅上升 (12 至 13 至 14 再回到 13)。沒有明顯的集體降評趨勢。

Recent moves: yf 的 recommendations 工具只回傳彙總次數，沒有逐家券商的升降評與目標價變動明細，因此無法確認個別事件。WebSearch 找到的 Goldman Sachs 降評至 Sell、目標價 $120 (由 $160 下調)，報導寫為 "December 15"，但搜尋結果未標示年份，無法確認是否為 2026 年 12 月，列為待證實。William Blair 於 12 月重申 Outperform 也屬同類情況。另有 247wallst 2026-12-21 報導標題: Barclays 認為股價跌逾半年後仍有約 70% 上漲空間 (僅見標題，內文未取得)。

## Retail social
- Reddit: 無資料 (主機封鎖)。
- StockTwits / X: StockTwits 無資料 (主機無法解析)。X 無直接資料，僅有新聞彙整。
- 新聞與論壇側的情緒 (WebSearch，多為舊文，僅作參考):
  - 偏空主題: SoftBank 質押持股與貸款疑慮、Hunterbrook 指稱 SoftBank 在「支撐」ARM 股價、估值偏高 (Zacks 指約 60 倍前瞻 EPS，高於產業平均約 37 倍)、Goldman 降評。
  - 偏多主題: 長期 AI/授權成長動能、William Blair 與 Barclays 的看多觀點。
  - 期權流動性: 一則文章提及近期 ARM 選擇權交易偏負面。
- 聲量: 無法量化。本次未取得社群提及次數，無法與常態比較。
- 語氣: 無法依社群樣本判斷，僅能從新聞側看出多空分歧。
- 主題: SoftBank 槓桿與股權質押、估值、AI 循環與授權收入的關聯。

## Insider activity
資料窗口: 2026-06-23 至 2026-12-23 (近 6 個月)。以下金額為 USD。

Net 6mo: 公開市場買入 $0.0M，公開市場賣出約 $8.8M (4 筆有價值的賣出，合計約 8.79M USD)。

| 日期 | 人員 | 職位 | 交易 | 金額 (USD M) |
|---|---|---|---|---|
| 2026-11-19 | CHILD JASON E | CFO | 賣出 10,400 股 @ 189.73 | 1.97 |
| 2026-11-17 | GRISENTHWAITE RICHARD ROY | Officer | 賣出 5,762 股 @ 180.40 | 1.04 |
| 2026-09-21 | CHILD JASON E | CFO | 賣出 10,400 股 @ 300.00 | 3.12 |
| 2026-08-27 | CHILD JASON E | CFO | 賣出 10,400 股 @ 255.33 | 2.66 |

其他記錄:
- CEO HAAS RENE A 於 2026-08-31 有股票授予 (64 股，約 0.02M USD)，屬獎酬性質而非買入。
- 2026-05-15 有大量獎酬性股票授予 (CEO 265,643 股，CFO 81,359 股等)，屬例行發放，不列為買入或賣出信號。
- 2026-11-16 有多筆無金額的交易 (多位高階主管，約 3 萬至 4 萬股)，性質未標示，可能為獎酬歸屬或稅款代扣，無法判定方向，未納入計算。
- 2026-06-01/02 的賣出 (Bartels、Abbey，合計約 7.1M USD) 落在窗口之外，未計入。

判讀: 窗口內全部有價值的公開市場交易均為賣出，且集中於 CFO 本人。沒有任何董事或高階主管於窗口內買入。股價自 2026 年 9 月的約 300 美元下跌至 11 月的約 180 至 190 美元，CFO 仍在低點附近賣出，此點偏空。但金額相對於公司規模不大，且多數屬例行的計畫性出售，無法確認是否為預先排定的交易。

## Ownership shifts
- 機構持股: 95.8%，機構數 1,315 家。
- 內部人持股: 0.08%。
- 趨勢: 本次工具只提供當期快照，無法比較季度變化，因此無法判斷機構集中度是上升或下降。
- 大股東: 依 WebSearch 結果，SoftBank 持有絕大多數股份並以其股權質押貸款，為主要所有權風險來源。此為新聞敘述，未經工具驗證。

## Net sentiment score
Composite: **中性 (neutral)**，信心 **低**。

理由:
- 分析師面偏多: 68% 買進、無賣出集中潮，評等結構近三個月穩定。
- 內部人面偏空: 窗口內僅有 CFO 與數名高階主管的公開市場賣出，無買入。
- 散戶面無資料: Reddit、StockTwits 皆失敗，無法評估散戶語氣與聲量。
- 新聞面分歧: 偏空主題 (SoftBank 槓桿、估值、Goldman 降評) 與偏多主題 (Barclays 70% 上漲空間、長期 AI 成長) 並存。

Divergence flag: **無法判定**。因為散戶語氣無資料，無法確認散戶與分析師是否方向相反。可觀察到的分歧是「分析師多數買進」與「CFO 窗口內持續賣出」之間的不一致，此點值得注意，但不構成完整的散戶對立信號。

待補項目: (1) 取得 Reddit 與 StockTwits 資料 (需允許 api.stocktwits.com，Reddit 需解除封鎖)；(2) 確認 Goldman 降評與 Barclays 目標價的實際日期與內容；(3) 取得逐家券商的評等變動明細以確認近期升降評。

SENTIMENT REPORT COMPLETE
