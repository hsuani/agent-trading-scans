# Sentiment — SNDK (SanDisk) as of 2026-12-02

資料時點說明：yf 工具的 Yahoo 直連失敗，分析師評等與目標價採用 `pipeline/tools/yf.py` 快取（快取時間 2026-12-01）。散戶與新聞情緒以 WebSearch 為主，Reddit / StockTwits 直連遭封鎖，未取得即時貼文樣本。本報告不含 2026-12-02 之後的資料。

股價注意：SNDK 於 2026-11-19 完成 8-for-1 股票分割（11-20 起以分割後股價交易）。以下 11 月前的價格與目標價若為分割前數字，已標註「拆後換算（÷8）」。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| 評等分布（當期） | 5 Strong Buy / 17 Buy / 3 Hold / 0 Sell / 0 Strong Sell | 共 25 筆，yf 快取 |
| 偏多比例 | 約 88%（22/25 買進系） | |
| 目標價（USD，拆後） | 均值 238.9 / 中位數 250 / 最高 375 / 最低 85 | yf 快取；約 24 位分析師 |
| 目標價（USD，拆後換算） | Evercore ISI 2,500 → 312.5；Bernstein 3,000 → 375；Susquehanna 2,000 → 250 | 原始為拆前數字 ÷8 |
| 現價參考（USD） | 89.83 | yf 快取 2026-12-01，市值約 102.3 B USD |

近期變動：
- 過去三個月買進系由 16 增至 17，持有維持 3，無賣出評等。
- 近一個月 Strong Sell 由 1 降為 0，Strong Buy 由 4 增為 5，評等結構微幅偏多。
- 11-02：Fox Advisors 降評至 Equal-Weight；24/7 Wall St 先 Buy（目標 1,458.63 拆前）後改 Hold（目標 1,500 拆前）。
- 11-11：Evercore ISI 維持 Outperform，目標 2,500 拆前。
- 11-12：Bernstein 目標由 1,700 上調至 3,000 拆前，理由為新長期合約。
- 11 月中：Susquehanna 財報後目標價加倍至 2,000 拆前，評等 Positive。
- 目標價區間 85 至 375 USD（拆後）跨度大，最低目標已接近現價，顯示分歧存在。

## Retail social

- Reddit：本輪未取得 r/wallstreetbets 與 r/stocks 即時搜尋結果（直連封鎖，無法取樣）。以 WebSearch 間接資料看，7 月時主要社群熱度低，r/options 情緒偏多但樣本小。近期無可靠的 11 月 Reddit 熱度數據。Tilt：無法判定（資料缺口）。
- StockTwits：10-30（分割公告次日）曾標記為「extremely bullish」且訊息量高。11 月初股價重挫 30% 以上後，情緒轉為 neutral（由 bearish 轉回）。標題樣本：「Retail Traders Debate Whether $1,000 Will Hold」。另有「Retail Turns Bullish」與「Retail Traders Still Buying The Memory Theme」等標題，但發布日期無法確認（可能早於 11 月下跌），僅作為散戶逢低買盤敘事的參考，不計入本期權重。Tilt：中性，偏空情緒有下跌期間出現，但缺乏 11 月中下旬的即時讀數。
- X / 新聞：11-05 SNDK 單日下跌 22.26% 收於 806.43 USD（拆前價格）；11-13 另有下跌報導。主流媒體敘事為半導體與 AI 供應鏈輪動，非公司基本面惡化。Tilt：偏空敘事為主，但多數文章帶有「便宜」或「過度下殺」的對照論點。
- 量化參考：AltIndex 7 月聚合分數為 65/100（偏多），時點已過舊，僅作背景。
- 散戶 vs 分析師：散戶情緒在 11 月明顯降溫，分析師評等未同步下調。

Themes（重複出現的主題）：
1. 「AI 需求是否到頂」：對 HBM/NAND 需求週期的擔憂是最常見的空方論點。
2. 「分割後是否反轉」：分割被視為散戶利多，但分割後股價續跌，市場對分割效果出現懷疑。
3. 「估值便宜」：Motley Fool 等文章提及 SNDK 約 16x 本益比、5x 遠期本益比，成為多方主要論據。
4. 「中國競爭與 NAND 份額」：空方次要論點，與 Western Digital、SK hynix 同業比較有關。
5. 「記憶體超級循環是否結束」：多空雙方共同討論的主軸。

## Insider activity

以 2026-06-02 至 2026-12-02 為 6 個月窗口（不含 06-01、05-12 等窗口外交易；不含 Stock Award 與 Gift）。

Net 6mo：約 $125.7M 賣出，$0 公開市場買入。以下為 USD 百萬（M）。

| 日期 | 內部人 | 職稱 | 交易 | 股數（拆前） | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-09-14 | GOECKELER DAVID V | CEO | 賣出 @ 1,522.59–1,541.88 | 33,838 | 51.7 |
| 2026-09-17 | GOECKELER DAVID V | CEO | 賣出 @ 1,567.26–1,587.00 | 33,841 | 53.3 |
| 2026-09-03 | ILKBAHAR ALPER | CTO | 賣出 @ 1,513–1,571 | 5,112 | 7.9 |
| 2026-09-08 | SHEK BERNARD | Officer | 賣出 @ 1,767.33 | 2,308 | 4.1 |
| 2026-09-15 | VISOSO LOMELIN LUIS FELIPE | CFO | 賣出 @ 1,568.83 | 1,000 | 1.6 |
| 2026-11-23 | POKORNY MICHAEL | Officer | 賣出 @ 90.99（拆後） | 26,016 | 2.4 |
| 2026-11-23 | ILKBAHAR ALPER | CTO | 賣出 @ 98.01（拆後） | 1,968 | 0.2 |
| 2026-11-02 | SHEK BERNARD | Officer | 賣出 @ 1,158.26（拆前） | 600 | 0.7 |
| 2026-06-03 / 07-01 / 08-03 / 09-01 | SHEK BERNARD | Officer | 每月約 600 股之小額賣出（規律性） | 600 each | 1.0 / 1.3 / 0.7 / 0.9 |

分項合計（USD M）：CEO 約 105.0、CTO 約 8.1、Officer Shek 約 8.7（含 6 筆）、Officer Pokorny 約 2.4、CFO 約 1.6，合計約 125.7。

註：Shek 的 2026-11-02 交易（1,158.26）為拆前價格，拆後約 144.8 USD，與 11-23 拆後成交價 91–98 USD 相比，顯示 11 月內股價再下跌約 35%。

Notable：
- CEO David Goeckeler 於 9 月中以 1,520–1,590 拆前價（約 190–199 拆後）出售約 67,000 股，合計約 105.0M USD，為窗口內最大單筆。
- CFO Visoso 於 9 月 15 日出售 1,000 股。
- 11 月下旬的賣出（Pokorny 2.4M、Ilkbahar 0.2M）發生在股價跌至 90–98 USD 區間。
- 董事（Sayiner、Caulfield、Kumar、Shook、Bradley、Suzuki、Cassidy）於 11-17 之獲贈股票為例行授予，非市場買賣。
- 注意：窗口內無公開市場買入紀錄。內部人持股比例約 1.1%（yf major_holders）。

## Ownership shifts

- 機構持股約 76.9%，機構家數 2,434（yf major_holders，快取）。
- 前十大機構（2026-09-30 申報）：BlackRock 71.2%（持股 1.01 億股，季增 +22.9%）、Vanguard Capital 53.8%（季減 -1.0%）、FMR 43.8%（季減 -0.8%）、State Street 37.3%（季增 +11.8%）、Invesco 32.8%（季增 +4.1%）、Geode 21.2%（季增 +5.0%）、Vanguard PM 19.9%（季增 +0.6%）、Arrowstreet 16.6%（季增 +36.2%）、Morgan Stanley 14.9%（季增 +10.4%）、JPMorgan 12.3%（季減 -44.7%）。
- Tilt：前十大中 7 家季增，以指數型與量化資金為主，主動型基金（FMR）微減。JPMorgan 大幅減持需追蹤是否為對沖部位調整。
- 持股集中度：機構占比高，對 11 月拋售的緩衝性有限，需留意被動資金流向。
- 空單比率：Short % of float 3.75%（yf 快取），空方擁擠度低。

## Net sentiment score

Composite：**中性（信心：中）**

- 分析師面：偏多（88% 買進系，無賣出評等，目標價均值仍高於現價約 2.7 倍）。分數：偏多。
- 內部人面：偏空。6 個月 USD 約 125.7M 賣出、0 買入，CEO 於 9 月大量出售。但多為 9 月高價區，11 月後僅小額賣出。分數：偏空，時效性降低。
- 散戶面：中性偏空（資料缺口大）。11 月下跌後 StockTwits 情緒由 bearish 回到 neutral，缺乏 11 月中下旬即時讀數。分數：中性，信心低。
- 籌碼面：中性。機構持股穩定，前十大多數季增，空單比率低。

Divergence flag：**是**。分析師偏多，散戶與內部人轉為偏空或觀望；此背離屬於中等程度。信心中等，因散戶與 Reddit 資料時效性不足，Reddit 未取樣，需於後續輪次補強。

Data gaps：
- Reddit 直連封鎖，無近期貼文樣本。
- StockTwits 直連與即時 feed 未取得。
- Yahoo 直連失敗，yf 資料為快取（2026-12-01）；評等與持股資料可能有 1 日延遲。
- Benzinga 與 Yahoo 目標價統計不一致（Benzinga 18 家、均價 1,636.83 拆前；Yahoo 24 家、均價 238.9 拆後，換算約 204.6），以 Yahoo 為主。
- yf insider 中 2026-08-20 之 276 股交易無金額欄位，未計入金額。

SENTIMENT REPORT COMPLETE
