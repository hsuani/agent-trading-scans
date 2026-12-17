# Sentiment — ABBNY (ABB Ltd ADR) as of 2026-12-18

資料截止: 2026-12-18。2026-12-18 之後的資料視為未知。Yahoo 端點於本次 session 被 proxy 阻擋, yf 數據多為 cache fallback, 請依下方來源註記判讀。

## Analyst consensus

yf (cache, 0m 期間, 6 家評等口徑): 0 buy / 5 hold / 1 strong sell。過去 3 個月口徑 (-3m) 為 0 buy / 3 hold / 2 strong sell, 趨勢偏向轉弱 (sell 端由 1 增至 2)。

| 來源 | 日期 | Buy | Hold | Sell | 覆蓋家數 |
|---|---|---|---|---|---|
| yf rec_summary (cache) | 0m | 0 | 5 | 1 (strong) | 6 |
| Earnings Whispers (ABBNY) | 2026-12-04 | 5 | 14 | 0 | 19 |
| Investing.com ADR 頁 (日期不明) | 未標示 | 0 | 3 | 2 | 小樣本, 不採信 |
| Investing.com 普通股 (近 3 個月) | 未標示 | 7 | 15 | 5 | 27 |

判讀: 三個 ADR 來源的覆蓋家數與分布差異極大 (yf 6 家 vs Earnings Whispers 19 家)。yf 的 0 buy 很可能早於 2026-12-02 的 Citi 升評, 屬過期快照。以 Earnings Whispers 較新且覆蓋較廣, 整體為 Hold 主導。

Recent moves:
- 2026-12-02: Citi (Martin Wilkie) 由 Neutral 升 Buy, 目標價 85 CHF。理由為公司獲利能力高於歐洲工業同業, 市場過度反映資料中心業務崩跌的風險。升評時點接近 ABB 宣布收購 Ziehl-Abegg (約 2.65B USD)。
- 較早期: Citi 曾於 2025 年 7 月升 Buy、之後降為 Neutral (認為股價已充分反映價值), 日期細節未在結果中確認。
- 目標價: 本次僅確認 Citi 85 CHF; 其他券商目標價變動 DATA_UNAVAILABLE。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。proxy 阻擋 www.reddit.com, 依指示未重試。
- StockTwits: DATA_UNAVAILABLE。依指示未嘗試已被阻擋的來源。
- X / 論壇 / 新聞 WebSearch: 兩次搜尋均未找到散戶論壇或社群貼文, 僅有新聞與分析師報導。無法估計散戶提及量 (buzz volume) 與多空比例。
- 代理訊號 (非散戶): 媒體報導以 Citi 升評為主軸, 並提及部分分析師擔憂工業與資本支出放緩可能使溢價估值承壓。
- Themes (僅來自新聞, 非散戶): 資料中心與公用事業需求、利潤率、估值溢價是否合理、Robotics 拆分預期。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列, 無法區分「無交易」與「資料未取得」 (Yahoo 端點被阻擋), 不應解讀為零交易。

## Ownership shifts

- yf major_holders: insidersPercentHeld = 0.0 (不可靠, 疑為資料缺漏); institutionsCount = 82; institutionsPercentHeld = 0.0015 (數值疑似單位或縮放錯誤, 明顯偏低, 不採用)。
- 機構持股集中度趨勢: DATA_UNAVAILABLE (無可靠歷史比較)。

## Net sentiment score

Composite: **neutral** (信心: 低)

理由:
- 分析師面: Hold 主導, 但 2026-12-02 出現單一大型券商升 Buy, 近期略偏正面。
- 散戶面: DATA_UNAVAILABLE, 無法評估。
- 內部人面: DATA_UNAVAILABLE。
- 資料品質: yf 快照可能過期且與 Earnings Whispers 差異大; 散戶與內部人資料全缺, 綜合分數的信心偏低。

Divergence flag: **無法判定 (no)**。因缺乏散戶資料, 無法確認散戶傾向是否與分析師傾向相反。若日後取得 Reddit / StockTwits 資料, 應重新檢查。

## 資料缺口與來源

- yf 指令 (recommendations, rec_summary, insider, major_holders) 因 Yahoo 端點 403 而使用 cache。
- Reddit 與 StockTwits 無法取得。
- aktiencheck.de 無法解析 (DNS 失敗), 無法核對 Citi 升評原文細節; 升評資訊來自 WebSearch 結果摘要 (boerse-express, placera.se, defenseworld.net 等報導交叉)。

Sources:
- [ABBNY analyst ratings, Earnings Whispers](https://www.earningswhispers.com/analysts/ABBNY)
- [Citi upgrade, Placera (2026-12-02)](https://www.placera.se/telegram/abb-citi-hojer-abb-till-kop-ser-attraktiv-vardering-efter-sektornedgang-20261202)
- [ABB (ABBNY) Upgraded at Citigroup, DefenseWorld (2026-12-05)](https://www.defenseworld.net/2026/12/05/abb-otcmktsabbny-upgraded-at-citigroup.html)
- [ABB Aktie: Citi sieht Überreaktion, Börse Express](https://www.boerse-express.com/news/articles/abb-aktie-citi-sieht-ueberreaktion-968757)
- [ABB ADR consensus, Investing.com](https://za.investing.com/equities/abb-ltd-adr-consensus-estimates)

SENTIMENT REPORT COMPLETE
