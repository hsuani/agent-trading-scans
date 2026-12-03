# Sentiment — LIN as of 2026-12-04

## 資料來源狀態
- pipeline/tools/yf: recommendations、rec_summary、insider、major_holders、inst_holders、info 皆有回傳。yf 的 Yahoo cookie/crumb 取得失敗，僅使用快取或無 crumb 的資料，info 的報價時間戳不明。actions（升降評等紀錄）回傳空白，無法取得有日期的升降評等明細。
- Reddit (r/wallstreetbets, r/stocks): WebFetch 回報 "unable to fetch from www.reddit.com"，視為不可用。WebSearch 也未找到 LIN 相關的 Reddit 討論串。
- StockTwits: 依指示避免直接抓取金融站台。搜尋結果中的 StockTwits 頁面看似過時，未取得可用讀數。
- X: 搜尋未找到 2026 年 11 月下旬的 X 貼文。
- 資料時效: 本次只採用 2026-12-04 以前的資料，最新一筆為 2026-11-27 前後的報價與分析師動態。

## Analyst consensus
目前 29 家: 23 buy（strongBuy 5 + buy 18）/ 5 hold / 1 sell / 0 strongSell（yf rec_summary, 0m）。yf info 的 numberOfAnalystOpinions 為 27，兩者略有差異。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 目前 (0m) | 5 | 18 | 5 | 1 | 29 |
| -1m | 6 | 17 | 5 | 1 | 29 |
| -2m | 5 | 17 | 5 | 1 | 28 |

評等分布兩個月幾乎沒變，buy 陣營由 22 增至 23，hold 維持 5。

目標價（USD, yf info）: 平均 557.2 / 最高 601.0 / 最低 420.0。以 yf 價格 523.16 計，平均目標價隱含約 +6.5% 上檔空間。Benzinga 另列共識目標 529.41（25 家）。

近期動態（由 WebSearch 取得，多為二手來源，需留意）:
- 2026-11-19 Kepler Cheuvreux 由 Hold 升至 Buy，目標價由 490 升至 601 USD（來源為德文 aktiencheck 報導）。601 與 yf 的最高目標價一致。yf 的 0m 評等計數中 hold 並未減少，因此這次升評可能尚未反映在計數中。
- 2026-09-11 KeyBanc 首次給予 Overweight。
- 2026-03-13 JP Morgan 由 Neutral 升至 Overweight。
- 2026 年 4 月 Citi 目標價由 545 升至 580（Buy 維持）。
- Morgan Stanley 目標價由 495 升至 530（Overweight 維持，日期不明）。

## Retail social
- Reddit: 無法取得（站台封鎖），未取得任何討論串樣本，無法判定語氣。
- StockTwits / X: StockTwits 無可用讀數。AltIndex 快照（日期不明）顯示 StockTwits 提及約 2 次、X 追蹤者約 1.5 萬，社群討論量很低。TipRanks 投資人情緒標示 "Very Positive"，但此指標以投資組合行為為基礎且無日期。
- 聲量判定: 低於一般大型股，屬於定性判斷，無精確提及數。
- 語氣傾向: 偏正面，但證據薄弱，信心低。
- 主要主題（由新聞摘要彙整，非直接引用貼文）:
  - 第三季 2026 財報後的延遲正面反應，以及全年獲利指引上修（Trefis）。
  - 2026 年獲利成長加速是多方論點（Simply Wall St）。
  - 利率上升是估值逆風（Trefis 較早期更新）。
  - Jim Cramer 在股價下跌期間的批評曾引起關注（Simply Wall St）。
- 本次未取得可直接引用的散戶貼文，因此無貼文引句。

## Insider activity
6 個月區間（2026-06-04 至 2026-12-04）open-market 交易:
- 買進: 約 USD 0.05M（Reynolds Paula Rosput, 董事, 2026-08-18, 100 股, 單價 479.12）。
- 賣出: 約 USD 4.85M（Bichara Guillermo, Officer, 2026-11-02, 9,350 股, 單價 518.91）。同日另有衍生性證券行使 26,155 股（行使價 173.13，約 USD 4.53M），非公開市場買賣。
- 淨額: 約 -USD 4.80M（open-market 口徑）。
- 其他: Innocenzi Stefanos（Officer）2026-06-08 有 4,035 股變動，無金額，應為獎酬或授予，未計入。

脈絡（6 個月區間外）:
- CEO Lamba Sanjiv 於 2025-12-08 以 396.68 買進 2,520 股（約 USD 1.0M），是近一年較明確的高層買進。
- 2026-03 有多筆高層賣出（Durbin Sean COO 約 USD 3.1M、Bichara 約 USD 2.1M），均早於 6 個月區間。
- 2026-03-09 有多位董事與高層的無金額股份變動，應為年度授予。

解讀: 近 6 個月的內部人淨賣出集中在單一高階主管，金額相對 USD 240B 市值很小，且與衍生性證券行使同日發生。不能將其視為強烈看空訊號。

## Ownership shifts
- 機構持股 90.4%（3,396 家機構）；內部人持股 0.25%；空單佔流通股 1.62%（yf info）。
- 持股資料日期為 2026-09-30（13F）。前十大:
  - BlackRock 7.81%（季變 +1.46%）
  - Vanguard Capital 6.22%（-0.13%）
  - State Street 4.17%（-0.62%）
  - Capital Research Global 3.65%（+1.62%）
  - Invesco 3.14%（-0.63%）
  - Vanguard PM 2.66%（+3.6%）
  - Geode 2.50%（+1.31%）
  - T. Rowe Price 2.32%（-5.11%）
  - JPMorgan 1.51%（+12.2%）
  - FMR 1.49%（-13.3%）
- 趨勢: 指數型基金集中度穩定，主動型基金有加減碼分歧，沒有單一方向的明顯集中或撤出。

## Net sentiment score
- 分析師面: 偏多（23/5/1，目標價隱含約 +6.5%，近期有 Kepler 升評）。信心: 高。
- 內部人面: 近 6 個月 open-market 淨賣出約 USD 4.8M，集中在一位高階主管，金額小。信心中等，整體偏中性至略偏空。
- 散戶面: 偏正面，但資料嚴重不足（Reddit、StockTwits 無資料，X 幾乎無討論）。信心: 低。
- 綜合: **偏多（中低信心）**。主要來自分析師共識；內部人與散戶端證據不足，無法提高信心。

Divergence flag: **部分是**。分析師偏多，內部人 open-market 為淨賣出；散戶端無足夠資料可比較。內部人賣出多與選擇權或流動性安排有關，不一定代表對基本面的判斷。

## 資料缺口與注意事項
- 股價來源不一致: yf info 為 523.16（時間戳不明）；WebSearch 顯示 2026-11-20 收盤 502.83、2026-11-27 為 531.77。上述目標價隱含上檔以 523.16 計算，實際空間需以當日價格重算。
- 目標價與評等來自 yf 快照與二手報導，未能核對 2026-12-04 當日的正式更新。
- Reddit 與 StockTwits 為缺口，散戶判斷只能視為定性推論。
- 本報告不構成交易建議。

SENTIMENT REPORT COMPLETE
