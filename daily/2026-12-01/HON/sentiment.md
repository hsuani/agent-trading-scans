# Sentiment — HON as of 2026-12-01

資料狀態：yf 分析師彙總 (recommendations / rec_summary)、insider、inst_holders、major_holders 均已取得。Reddit 與 StockTwits 於沙盒被封鎖，未重試，標記為 DATA_UNAVAILABLE。WebSearch 僅作為新聞與散戶語氣的補充訊號。價格與目標價取自 prices/yf/HON.json 快取的 info 欄位，快取日期未驗證。

## Analyst consensus

目前分析師評等分布 (rec_summary 0m) 與約三個月前 (-3m) 對照：

| 評等 | 目前 (0m) | 約 -3m |
|---|---|---|
| Strong Buy | 3 | 3 |
| Buy | 11 | 12 |
| Hold | 9 | 8 |
| Sell | 0 | 0 |
| Strong Sell | 1 | 1 |
| 合計 | 24 | 24 |

目前 24 家中買入側 (Strong Buy + Buy) 為 14 家 (58%)，持有 9 家 (38%)，賣出側 1 家 (4%)。過去三個月僅有一家由 Buy 轉為 Hold，發生在 -3m 至 -2m 之間，最近兩個月計數未變。

近期升降評等：yf 工具只提供月度彙總計數，無法列出個別券商的升降評等事件，因此不能逐家列出。WebSearch 出現一則標題為 "Double-Downgraded After Its Solstice Spinoff" 的文章，日期不明，未能在此驗證，只列為待核對。另一筆 BofA Underperform 目標價 205 美元的評等為 2025 年 11 月舊聞，非現況。

目標價 (快取 info 欄位)：平均 253.87 USD，最高 290.00，最低 186.00，分析師數 23。以快取現價 226.73 USD 計算，平均目標價隱含上行約 12%。WebSearch 另有 Benzinga 於 2026-11-09 顯示股價約 229.61 USD，但其共識目標價 350.78 明顯偏離其他來源，不採用。TipRanks 近三個月為 8 買 / 5 持 / 0 賣，Investing.com 為 13 買 / 9 持 / 1 賣，各來源計數與口徑不同，本報告以 yf rec_summary 為主。

## Retail social

- Reddit (r/wallstreetbets, r/stocks)：DATA_UNAVAILABLE（沙盒封鎖，未重試）。
- StockTwits：DATA_UNAVAILABLE。
- X 與新聞討論 (WebSearch)：搜尋結果以分析師文章與新聞彙整為主，未取得可辨識的散戶貼文，無法引用散戶原文。
- 討論量：無法量化，DATA_UNAVAILABLE。
- 語氣傾向：無法判定。不宣稱散戶偏多或偏空。
- 新聞主題 (非散戶來源，僅供參考)：AI 工業應用部署、與 Royal Caribbean 的 connected cabins 合作、上調全年銷售指引、Solstice 分拆後的評等爭議、航太與自動化分拆進度待確認。
- 選擇權流向：Benzinga 於 2026-08 的搜尋摘要稱近期選擇權成交偏向負面，日期較舊，僅作弱訊號。

## Insider activity

統計區間：2026-06-01 至 2026-11-30，最新一筆為 2026-10-26。金額單位為 M USD。

| 類別 | 筆數 | 金額 (M USD) |
|---|---|---|
| 公開市場買入 | 0 | 0 |
| 公開市場賣出 (Sale) | 4 | 6.31 |
| 選擇權行使 (Conversion) | 3 | 4.76 (行使價值，非現金流入) |
| 淨額 (買入 - 賣出，不含行使) | | -6.31 |

另有 15 筆 Form 4 無 USD 金額欄位，交易類型未標示，可能為稅款扣繳或配股，無法歸類，未計入上表。

Notable：
- 2026-10-26 KAPUR VIMAL M (CEO)：賣出 6,459 股，約 1.43 M USD (約 221 USD/股)，同日行使 8,684 股選擇權。
- 2026-10-26 LU SU PING (General Counsel)：賣出 2,943 股，約 0.65 M USD，同日行使 4,033 股。
- 2026-07-27 WEST KENNETH J (Officer)：賣出 17,032 股，約 4.15 M USD (約 243.77 USD/股)，同時行使 17,032 股，為區間內最大單筆。
- 2026-08-03 WEST KENNETH J：賣出 316 股，約 0.08 M USD。

背景 (區間外)：2026-02 至 2026-03 有多位董事與高階主管賣出，2026-01-30 MAILLOUX ROBERT D 賣出約 2.42 M USD。

解讀：區間內賣出多與選擇權行使配對，屬於行使後出售，可能是既有選擇權到期或分散持股，不必然代表看空。區間內無公開市場買入紀錄。CEO 與 General Counsel 於 10-26 同日賣出，成交價約 221 USD，接近快取現價。內部人持股比例 0.058%，影響有限。

## Ownership shifts

- 機構持股比例 82.42%，機構數 2,846 家。內部人持股 0.058%。
- 前十大機構 (13F 申報日 2026-09-30，單季快照)：

| 機構 | 持股比例 | 股數 (M) | 市值 (B USD) | 季變動 |
|---|---|---|---|---|
| BlackRock | 7.91% | 25.09 | 5.69 | +10.2% |
| Vanguard Capital Management | 6.54% | 20.74 | 4.70 | +0.2% |
| State Street | 6.07% | 19.26 | 4.37 | +2.8% |
| Vanguard Portfolio Management | 3.99% | 12.68 | 2.87 | +61.2% |
| Invesco | 3.33% | 10.58 | 2.40 | -6.0% |
| Morgan Stanley | 3.26% | 10.36 | 2.35 | +7.6% |
| Geode | 2.50% | 7.93 | 1.80 | -3.4% |
| Newport Trust | 2.03% | 6.43 | 1.46 | -50.0% |
| Franklin Templeton | 1.61% | 5.11 | 1.16 | -21.5% |
| MFS | 1.48% | 4.70 | 1.06 | -7.3% |

前十大合計約 38.72%。工具只提供單季快照，無法判斷連續趨勢。Vanguard Portfolio Management 季增 61.2%，而 Vanguard Capital Management 持平，可能是 Vanguard 申報主體之間的移轉，而非新增部位，需驗證。Newport Trust 季減 50% 是前十大中減幅最大者。整體結構以被動型與指數型機構為主。

## Net sentiment score

- 分析師：偏多 (買入側 58%，平均目標價高於快取現價約 12%)。近三個月有一家降為 Hold，信心中等。
- 內部人：偏空至中性 (區間內無公開市場買入，約 6.3 M USD 賣出，多與選擇權行使配對)。信心中低，因行使後賣出可能屬計畫性。
- 散戶：無資料 (DATA_UNAVAILABLE)。
- 綜合：中性，信心低至中。分析師偏多與內部人淨賣並存，散戶面缺失，無法平衡兩端。

Divergence flag：無法判定。散戶資料缺失，無法比較散戶與分析師的傾向。分析師與內部人方向不一致 (分析師偏多、內部人淨賣)，但此為機構與內部人之間的差異，並非散戶背離訊號。

## 資料限制

- yf.py 無 ratings 子命令，改用 recommendations 與 rec_summary 取得分析師資料。
- 價格與目標價來自快取 info 欄位，快取日期未驗證。
- WebSearch 結果日期混雜，含 2025 年舊文，僅作參考，未用於定量結論。
- Reddit 與 StockTwits 不可用，散戶面結論信心受限。
- 本報告僅呈現情緒與資金流向訊號，不構成交易建議。

參考連結 (WebSearch 結果)：
- [Benzinga HON quote](https://www.benzinga.com/quote/HON?getReport=1)
- [TipRanks HON forecast](https://www.tipranks.com/stocks/HON/forecast)
- [Investing.com HON consensus](https://ng.investing.com/equities/honeywell-intl-consensus-estimates)
- [Barchart double-downgrade article](https://www.barchart.com/story/news/36237586/honeywell-just-got-double-downgraded-after-its-solstice-spinoff-but-analysts-think-it-can-still-gain-30-from-here)

SENTIMENT REPORT COMPLETE
