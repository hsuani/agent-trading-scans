# Sentiment — GFS (GlobalFoundries) as of 2026-12-13

注意事項：
- 任務指定的子命令 `ratings`、`holders` 在 `pipeline/tools/yf.py` 不存在，改用 `recommendations`/`rec_summary`（評等）、`major_holders`/`inst_holders`（持股）。
- Yahoo 相關主機經 proxy 回 403，部分資料來自 repo 快取（fast_info 快取時間 2026-12-12 11:32 UTC）。
- 金額單位：USD，以 M（百萬）或 B（十億）標示。

## 分析師共識 (Analyst consensus)

| 項目 (單位) | 0m（最新） | -1m | -2m |
|---|---|---|---|
| Strong Buy | 3 | 3 | 4 |
| Buy | 10 | 10 | 10 |
| Hold | 9 | 9 | 8 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 1 | 1 | 1 |
| 家數合計 | 23 | 23 | 23 |

最新分布：**13 買進 / 9 持有 / 1 賣出**（買方佔 56%，持有 39%，賣方 4%）。兩個月內買方端由 14 降為 13，持有端由 8 升為 9，趨勢略向持有移動。

近期評等變動：
- `recommendations` 只回傳彙總列，沒有逐筆升降評紀錄，升降評明細 DATA_UNAVAILABLE。
- 網路搜尋找到的升降評（Cantor Fitzgerald 升至 Overweight，2026-05-04；Evercore ISI 維持 Outperform，2026-05-19 前後；BofA 2026-04-15 目標價由 $62 降至 $55）皆為 2026 年春季，之後未找到 11–12 月的變動紀錄。
- 目標價來源互相矛盾，且多數無日期：Susquehanna $125（Buy）、Cantor $100（Buy）、UBS $77（Hold）；另有報導目標價被下修至約 $43–56。Investing 共識平均約 $80（21 家，區間 $60–125）。無法判定目前平均目標價。
- 搜尋摘要內另有 Wedbush 降評、Arete 升至 Neutral（目標價 $37）、BofA 降至 Neutral、BNP Paribas 升至 Hold 等標題，皆未標示日期，僅作為分歧存在的參考。

## 機構持股 (Institutional ownership and flow)

- 機構持股比例 97.2%（institutionsPercentHeld），機構家數 607。
- 內部人持股 0.12%。浮動股比例機構佔 97.3%。
- 控股股東 Mubadala Investment Co PJSC 持股 **72.8%**（399.6M 股，市值約 $14.75B），2026-09-30 無變動。實際可自由交易的流通股比例很低，為重要的結構性特徵。
- 2026-09-30 季報主要持股變化：

| 機構 | 持股比例 | 持股數 (M 股) | 市值 (USD M) | 季變化 |
|---|---|---|---|---|
| FMR, LLC | 8.2% | 45.0 | 1,663 | -35.5% |
| Victory Capital | 1.29% | 7.06 | 261 | +128% |
| Two Sigma | 1.23% | 6.78 | 250 | +98% |
| Morgan Stanley | 0.67% | 3.69 | 136 | +19% |
| Qube Research | 0.65% | 3.58 | 132 | +195% |
| BlackRock | 0.64% | 3.50 | 129 | +10% |
| Millennium | 0.59% | 3.23 | 119 | +84% |
| Bessemer | 0.55% | 3.01 | 111 | +7% |
| Marshall Wace | 0.50% | 2.76 | 102 | -40% |

解讀：中小型量化與避險資金在 Q3 明顯加碼（Qube、Victory、Two Sigma、Millennium），但最大的主動型基金 FMR 減碼 35.5%，Marshall Wace 減碼 40%。機構淨流向偏混合，量化資金加碼幅度較大。此資料為季度資料，延遲約 45 天，不代表 12 月的即時流向。

## 內部人交易 (Insider transactions, 6 個月：2026-06-13 至 2026-12-13)

| 日期 | 內部人 | 職位 | 性質 | 股數 | 金額 (USD K) | 價格 (USD) |
|---|---|---|---|---|---|---|
| 2026-11-06 | LAZAR JACK R | Director | 買進 | 10,000 | 380 | 38.00 |
| 2026-07-20 | DORCHAK GLENDA MARY | Director | 賣出 | 4,000 | 233 | 58.22 |
| 2026-06-10 ~ 07-22 | HOGAN MICHAEL JAMES | Officer | 賣出（共 4 筆） | 10,900 | 666 | 58–84 |
| 2026-08-18、09-28 | RAMAN PRADHEEPA | Officer | 賣出（共 2 筆） | 8,905 | 450 | 49–51 |
| 2026-06-18 ~ 11-27 | AZAR SAMAK L | Officer | 賣出（約每月數筆） | 約 8,000 | 283 | 37–87 |

合計（6 個月）：買進 $0.38M（僅 1 筆，Director Jack Lazar，11/06，$38.00）；賣出約 $1.63M（4 位內部人）；淨額約 -$1.25M，賣買比約 4.3:1。

重點觀察：最大賣方 Officer Michael James Hogan（約 $666K），賣出價格從 $84 降至 $58；Officer Samak L. Azar 規律性小額賣出，每 1–2 週一筆，是否為 Rule 10b5-1 預定計畫無法確認；唯一的公開市場買進來自 Director Lazar，發生在股價接近 52 週低點的 $38；內部人於 6–7 月高點（約 $70–87）賣出，目前約 $36.91，跌幅約 57%。

## 散戶與社群情緒 (Retail / social sentiment)

- Reddit：無法存取（403），搜尋亦無 GFS 相關貼文結果，DATA_UNAVAILABLE。
- StockTwits：DNS 解析失敗；搜尋結果僅為 2025 年的情緒讀數（已過時，不採用）。
- 聲量估計：AltIndex 估計 StockTwits 每日提及約 18 次（來源不明、日期不明，低可信度），聲量判定：低（定性）。
- TipRanks 標示 "Very Positive" 投資人情緒（樣本 820,848 位投資人），平台標籤，無法獨立驗證。
- X 與新聞主題：Q4 財報超預期、紐約兩座晶圓廠新增產能、紐約先進封裝中心、Morgan Stanley 長期樂觀評論、2026-12-09 因晶片同業上漲而上漲 3.6%（新聞標題，非散戶情緒直接測量）。
- 散戶語氣傾向：DATA_UNAVAILABLE。

## 情緒分歧旗標 (Divergence flags)

- 散戶 vs 分析師：無法判定（散戶資料缺失）。
- 內部人 vs 分析師：分歧。分析師買方端佔 56%，但內部人淨賣出約 $1.25M，多數賣方為 Officer，唯一買方為 Director。
- 價格 vs 分析師：股價 6 個月下跌約 57%，接近 52 週低點，但分析師評等仍以買進為主，評等落後於價格。

## 綜合情緒評分 (Net sentiment score)

- 分析師共識：中性偏多（買方 56%，但來源有衝突）。可信度：中。
- 內部人交易：偏空（淨賣約 $1.25M，賣買比 4.3:1）。可信度：中。
- 散戶/社群：無資料。
- 機構流向：混合（量化資金加碼，主動型基金減碼）。可信度：中低。

**綜合：中性（偏空傾向），可信度中低。** 缺少散戶資料，且分析師與內部人方向分歧，綜合判斷不宜過度確定。

## 摘要表

| 面向 | 結論 | 可信度 | 資料狀態 |
|---|---|---|---|
| 分析師共識 (23 家) | 13 買 / 9 持有 / 1 賣，略向持有移動 | 中 | 有分布，升降評明細缺 |
| 目標價 | 來源衝突（$43–125） | 低 | 日期不明 |
| 機構持股 | 97.2%，控股 Mubadala 72.8%，季度混合 | 高（結構）/ 中（流向） | 2026-09-30 資料 |
| 內部人 (6 個月) | 買 $0.38M / 賣 $1.63M，淨 -$1.25M | 中 | 完整 |
| Reddit | DATA_UNAVAILABLE | - | 存取被拒 |
| StockTwits | DATA_UNAVAILABLE | - | 網路限制 |
| X / 新聞 | 主題偏正面，無直接情緒量測 | 低 | 新聞標題 |
| 散戶聲量 | 低（定性，來源不明） | 低 | 估計值 |
| 綜合 | 中性偏空 | 中低 | - |

資料缺口：Reddit、StockTwits 即時資料、逐筆升降評紀錄、目前平均目標價、即時股價、SEC Form 4 是否含 10b5-1 註記。

本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
