# Sentiment — IONQ as of 2026-12-22

> 資料時間注意: 執行環境日期為 2026-12-21, 本報告以 2026-12-22 為標示日期。yf 與新聞資料實際最新只到 2026-12-15 前後, 未取得 12-21 之後的資料。Reddit 與 StockTwits 無法存取 (見下方), 散戶情緒部分為缺漏。

## Analyst consensus

rec_summary (yf) 目前分布 (期數 0m):

| 評等 | 家數 |
|---|---|
| Strong Buy | 1 |
| Buy | 12 |
| Hold | 2 |
| Sell | 0 |
| Strong Sell | 0 |

共 15 家, 約 13 買進 / 2 持有 / 0 賣出。與 3 個月前 (-3m: 1 / 11 / 2 / 0 / 0, 共 14 家) 相比, 買進類多 1 家, 無人評為賣出, 整體評等結構未轉弱。

近期動態 (新聞彙整, 日期未逐一核實):
- Canaccord Genuity 首次覆蓋, Buy, 目標價 $50。
- Mizuho 首次覆蓋, Outperform。
- Jefferies 首次覆蓋, Buy。
- Bank of America 維持 Buy, 但目標價由 $50 下調至 $42。
- 新聞彙整的目標價區間約 $40 至 $70, 中位數約 $50。

注意: yf recommendations 工具只回傳各期評等家數, 沒有逐筆升降評紀錄, 故無法確認個別券商的升降級日期。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法存取。WebFetch 回報 Claude Code 無法連線 www.reddit.com, 本次無樣本, 無法判斷討論量與多空傾向。
- StockTwits: 無法解析 api.stocktwits.com (DNS 失敗), 需在 session 網路設定中允許該網域後重試。
- X / 新聞標題: 以新聞標題作為代理, 不等同散戶情緒。近期標題多為正面 (例如 "IonQ Soars 9%, Quantinuum and Rigetti Up 14%", 股價大漲), 另有 "ionq selloff creates rare entry" 類逢低買進論調。估值疑慮 (約 29x 營收) 與 "336% 營收成長含收購晶片廠貢獻, 排除後約 127%" 的質疑也出現在評論中。
- 討論量: 無法量化, 無基準比較。
- 主要題材 (依新聞彙整推估): 量子運算龍頭地位與規模優勢、分析師目標價上修或首次覆蓋、營收成長品質與估值、股價回檔後的進場時機。

## Insider activity

6 個月區間 (2026-06-22 至 2026-12-21, yf 資料):

| 項目 | 金額 (USD M) | 筆數 |
|---|---|---|
| 公開市場買進 (Purchase) | 0.00 | 0 |
| 公開市場賣出 (Sale) | 0.09 | 1 |
| 淨額 | -0.09 | |

- 唯一賣出: Director John W. Raymond, 2026-09-10, 2,407 股, 均價 $37.21, 約 $0.09M。
- CEO 與 CFO 在區間內無公開市場買賣。CFO Gary D. Merrill 於 2026-12-03 有一筆股票獎勵 (Grant) 798,258 股, 價格 0, 屬於薪酬授予, 不是買入訊號。
- 區間外參考: 2026-06-18 有三位董事 (Toledano、Chou、Raymond) 合計賣出約 $0.51M, 均價約 $55。此筆在 6 個月窗口外, 但與近期股價相比是較早的高價出清。
- 來源與核對: yf 紀錄未見 WebSearch 提到的 2026-12-10 董事賣出 2,406 股 @ $31.17。兩者不一致, 本報告未採信, 需另行核實。

結論: 內部人淨額極小, 方向略偏賣出 (但金額不大), 無買進訊號。

## Ownership shifts

- 機構持股 41.5%, 機構數 1,016 家。
- 內部人持股 0.8%。
- 只有單一時點快照, 無法判斷近期機構增減趨勢。

## Net sentiment score

- 分析師: 偏多 (高信心), 15 家中 13 家買進類, 無賣出, 目標價中位數高於近期股價區間。
- 內部人: 中性偏空 (低信心), 6 個月僅 $0.09M 賣出, 無公開市場買進。
- 散戶: 無法評估 (資料缺漏)。
- 新聞情緒: 偏多, 但含估值與營收品質疑慮。

綜合: **偏多 (信心中低)**。主要信心來源是分析師一致性, 散戶面與內部人面的證據不足, 不宜據此提高信心。

Divergence flag: **無法判斷**。分析師傾向偏多, 而散戶傾向缺乏直接資料, 無法確認是否背離。若日後取得 Reddit 或 StockTwits 資料, 應重新檢視是否出現散戶偏空而分析師偏多的背離。

資料缺漏摘要: Reddit (WebFetch 被阻擋), StockTwits (DNS 失敗), yf 的 Yahoo cookie/crumb 取得失敗 (不影響本次回傳的資料), 內部人交易與 WebSearch 來源不一致。

SENTIMENT REPORT COMPLETE
