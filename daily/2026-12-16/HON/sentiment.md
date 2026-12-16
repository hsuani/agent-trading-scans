# Sentiment — HON as of 2026-12-16

資料來源狀態: Yahoo 相關端點連線遭 proxy 拒絕 (403), yf 數據取自快取, 快取時間戳未能確認。Reddit 與 StockTwits 無法存取, 散戶社群部分僅能以第三方彙整資料輔助判讀。

## Analyst consensus

**BUY% = 54.2%** (strongBuy 3 + buy 10 = 13 / 總數 24)。Hold 10 (41.7%), Sell 0 + strongSell 1 (4.2%)。

| 期間 | strongBuy | buy | hold | sell | strongSell | BUY% |
|---|---|---|---|---|---|---|
| 當前 (0m) | 3 | 10 | 10 | 0 | 1 | 54.2% |
| 前 1 個月 (-1m) | 3 | 11 | 9 | 0 | 1 | 58.3% |
| 前 2 個月 (-2m) | 3 | 11 | 9 | 0 | 1 | 58.3% |
| 前 3 個月 (-3m) | 3 | 11 | 9 | 0 | 1 | 58.3% |

Recent moves: 近一個月淨變化為 1 家 buy 降為 hold (buy 14 → 13, hold 9 → 10), 其餘期間無變化。yf 工具未提供券商個別名稱與日期, 無法確認是哪家機構。目標價變動: DATA_UNAVAILABLE。

搜尋補充 (第三方, 日期不一致, 未採用為主數據): Barchart 一篇文章提到 23 位分析師, 共識 "Moderate Buy" (14 Strong Buy / 1 Moderate Buy / 7 Hold / 1 Strong Sell), 與 yf 的 24 家計數不同, 故以 yf 為主。另有 2025 年下半年 Bank of America 將 HON 由 Buy 連續下調至 Underperform (目標價 205 USD) 的舊聞, 屬較早期資料。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。Reddit 公開 JSON 端點無法存取, 未取得任何個別貼文樣本與情緒傾向。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (不在允許網域內), 需使用者於 session 網路設定中開放。
- X / 新聞 (WebSearch, 第三方彙整, 非直接抓取): 
  - AltIndex 顯示 HON 在 Reddit 每日約 2 則提及, 較近期均值下降約 53%, 屬低討論量。其綜合情緒分數偏多 (98/100), 但 Reddit 單一來源分數較低 (76/100)。
  - SentiSense 將 30 天情緒評為略偏多, Reddit 部分為中性。
  - Benzinga 指出 HON 近期選擇權成交偏負面。
- Themes (來自第三方摘要, 非直接樣本): 拆分 / 分拆 (Solstice 與 Aerospace 分離) 的價值解鎖論述; 過渡期的懷疑態度。

**散戶社群整體判讀: DATA_UNAVAILABLE (直接來源皆失敗)**。僅有低討論量與偏多的第三方綜合分數, 不足以單獨形成散戶傾向結論。

## Insider activity

Net 6mo (2026-06-16 至 2026-12-16): **約 6.3M USD 賣出, 0 USD 公開市場買入**。

以"Sale at price"標註的公開市場賣出 (USD M):

| 日期 | 內部人 | 職稱 (工具標示) | 股數 | 金額 (USD M) |
|---|---|---|---|---|
| 2026-10-26 | KAPUR VIMAL M | Chief Executive Officer | 6,459 | 1.43 |
| 2026-10-26 | LU SU PING | General Counsel | 2,943 | 0.65 |
| 2026-08-03 | WEST KENNETH J | Officer | 316 | 0.08 |
| 2026-07-27 | WEST KENNETH J | Officer | 17,032 | 4.15 |

合計約 6.31M USD (以上 4 筆加總, 與工具數值一致)。

另有同期的 derivative 轉換 / 行使 (Conversion of Exercise) 紀錄, 包括 2026-10-26 KAPUR 8,684 股 (行使價 114.44, 約 0.99M USD 行使價值)、2026-07-27 WEST 17,032 股 (行使價 181.39 至 200.61, 約 3.31M USD)。行使後賣出的情況, 不宜直接視為淨拋售加倍計算。

Notable: 
- CEO Vimal Kapur 於 2026-10-26 行使選擇權後賣出約 6,459 股, 為 6mo 內金額最大的 CEO 交易之一。
- Kenneth West (工具標示 Officer, 2025 年部分紀錄標示 CEO) 於 2026-07-27 賣出 17,032 股, 為 6mo 內金額最大的單筆交易。
- 多數 2026-07 與 2026-02 的大量無金額紀錄 (RSU 歸屬 / 稅務扣繳性質, 工具未標示) 未計入, 需以 SEC Form 4 確認。
- 2026-04-15 董事批次取得 625 股等紀錄, 性質為董事報酬股票, 非公開市場買入。

前 6 個月外參考: 2025-08-27 BOLDEA LUCIAN (前任 CEO 級別) 賣出約 9.3M USD。

## Ownership shifts

- 機構持股 82.5% (2,863 家機構)。內部人持股 0.058%。
- 前十大持股 (2026-09-30 申報, 合計約 38.7%, 市值合計約 26.7B USD):

| 機構 | 持股比例 | 股數 (M) | 市值 (B USD) | 季度股數變化 |
|---|---|---|---|---|
| BlackRock | 7.91% | 25.09 | 5.45 | +10.2% |
| Vanguard Capital Management | 6.54% | 20.74 | 4.51 | +0.2% |
| State Street | 6.07% | 19.26 | 4.19 | +2.8% |
| Vanguard Portfolio Management | 3.99% | 12.68 | 2.75 | +61.2% |
| Invesco | 3.33% | 10.58 | 2.30 | -6.0% |
| Morgan Stanley | 3.26% | 10.36 | 2.25 | +7.6% |
| Geode Capital | 2.50% | 7.93 | 1.72 | -3.4% |
| Newport Trust | 2.03% | 6.43 | 1.40 | -50.0% |
| Franklin Templeton | 1.61% | 5.11 | 1.11 | -21.5% |
| MFS | 1.48% | 4.70 | 1.02 | -7.3% |

判讀: 被動型指數機構持續增持, 主動型 (Franklin, MFS, Invesco, Newport) 多數減碼。Vanguard Portfolio Management (+61%) 與 Newport (-50%) 的大幅變動可能含結構性調整或帳戶歸屬改變, 需核對原始申報。內部人持股比例極低, 不構成籌碼面支撐或壓力的主要來源。

## Net sentiment score

**Composite: 中性 (信心: 低)**

- 分析師面: 偏多但轉弱 (BUY% 54.2%, 較一個月前 58.3% 下降約 4 個百分點, 無賣方評級)。
- 內部人面: 偏空 (6mo 淨賣約 6.3M USD, 無公開市場買入)。
- 散戶面: DATA_UNAVAILABLE (直接來源皆失敗; 第三方彙整為低量、偏多)。
- 第三方選擇權流向: 偏空 (Benzinga 摘要, 未量化)。

信心偏低的原因: 散戶資料缺失、yf 數據為快取且時間戳未確認、分析師個別評級變動無明細。

Divergence flag: **是 (部分)**。分析師端偏多, 但內部人交易與選擇權流向偏空, 方向相反。散戶端因資料缺失無法判定是否與分析師分歧。

SENTIMENT REPORT COMPLETE
