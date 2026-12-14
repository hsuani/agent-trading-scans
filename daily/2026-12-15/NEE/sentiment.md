# Sentiment — NEE (NextEra Energy) as of 2026-12-15

> 資料說明：yf 即時來源 (Yahoo) 因 proxy 403 無法連線，全部使用 `prices/yf/NEE.json` 快取（`_refreshed_at` 2026-12-14 09:47 UTC），最新價格為 2026-12-14 快取值，非 12-15 收盤。Reddit 直接串文無法取得 (DATA_UNAVAILABLE)。評級變動明細 yf 工具僅提供月度彙總，個別升降評等來自次級新聞來源，未經原始券商報告核對。

## Analyst consensus

目前 22 家（yf rec_summary 0m）：2 Strong Buy / 12 Buy / 7 Hold / 1 Sell / 0 Strong Sell。三個月前為 3 / 11 / 6 / 1 / 0（共 21 家）。買進側（SB+B）佔比 63.6%，較三個月前 66.7% 略降；Hold 增加 1 家，Strong Buy 減少 1 家，評等整體仍偏多但動能轉弱。

快取 info 欄位：recommendationKey = buy，分析師意見數 19，平均目標價 $94.57、最高 $117、最低 $57。以現價 $80.04 計，平均目標價隱含約 +18.1% 空間。

近期評等變動（次級來源，未核對原始報告）：
- Morgan Stanley：維持 Overweight，目標價升至 $117（2026 年 6 月底）
- Erste Group：Buy 降為 Hold（2026 年 6 月底）
- Wall Street Zen（量化評級機構）：Hold 降為 Sell（MarketBeat 標示 2026-08-01；另一來源稱 7 月 4 日，日期不一致）
- Bank of America：目標價調降至 $93（2026 年 7 月中）
- Evercore ISI：維持 Buy，目標價 $107（2026 年 7 月）
- BMO：維持 Outperform，目標價調降至 $88（2026 年 Q3 財報前）
- Jefferies：維持 Hold，態度偏保守

不同聚合來源的評等家數不一致（例如 MarketBeat 8 月快照為 1 SB / 17 B / 6 H），本報告以 yf 快取為主。

價格脈絡：收盤 $80.04（前收 $82.43，單日 -2.9%），52 週區間 $74.41–$98.75，現價距 52 週低點約 +7.6%、距高點約 -18.9%。市值 167.87 B USD（已用 股數 2,097.3 M × 價格 $80.04 反算驗證）。Forward P/E 18.3、Trailing P/E 14.4。

## Retail social

- **Reddit**：WebSearch 對 r/wallstreetbets 與 r/stocks 的 NEE 查詢未回傳任何串文結果；依任務指示未使用 WebFetch 直接抓取財經社群站。**DATA_UNAVAILABLE**，無法評估 Reddit 語氣與串文樣本。
- **StockTwits**：直接 API 未抓取（同上限制）。聚合頁 AltIndex 顯示情緒 88/100（偏多），訊息量約 18 則/日、較三個月前 +64%。頁面未標示日期，且 StockTwits 報價頁截取到的 $89.41 與現價 $80.04 不符，判定為舊快照，時效性低。
- **X**：未取得可用樣本，僅有新聞標題層級資訊。
- **LunarCrush 聚合**：X/Reddit/StockTwits 合計 335 則/24 小時，正面比例 88%；頁面截取價 $81.63，擷取時間不明。
- **訊息量**：以 StockTwits 約 18 則/日估計，對一檔市值 167.87 USD B 的公用事業股屬低到中等水準；無同期基準比較，僅能定性判斷。

**Retail tilt**：偏多（聚合來源），但樣本日期不明、缺 Reddit 驗證，信心低。

**Themes**（取自 StockTwits / 新聞標題的主題，非個別貼文）：
1. AI 與數據中心帶動的美國用電需求成長敘事（"accelerating US electricity demand"）
2. 管理層維持 2026–2027 指引，被散戶解讀為正面
3. 長期 EPS 成長目標（至 2032 年約 8% CAGR）
4. 利率上升與 Q3 營收低於預期的負面敘事（Trefis 2026-10-23 提及，股價當時約 $82）

## Insider activity

Net 6mo（2026-06-15 至 2026-12-15）：**$0 USD M 買入**、**$0.59 USD M 賣出**（1 筆），淨額 **-$0.59 USD M**。

- 唯一期間內交易：**Michael Dunne，CFO**，2026-11-02，賣出 6,888 股 @ $85.00，約 $0.585 USD M，直接持有（D）。
- 期間內無任何董監事或高管公開市場買入。
- 2026 年 2 月授予的股票（Grant，價值 0）不計入金額；2026 年 2 月起有數筆選擇權行使後賣出。

2026 年初至今脈絡（公開市場賣出）：共 10 筆、約 $18.5 USD M：
- CEO John Ketchum：2026-02-09 行使選擇權後以 $89.34 賣出 99,603 股，約 $8.90 USD M（為最大單筆）
- 董事 Armando Pimentel（2025-11-17，屬去年，不計入 2026 年合計）：賣出約 $12.18 USD M
- Terrell Crews（2026-03-09，$90.27）約 $1.78 USD M；Sieving（2026-02-04，$90.00）約 $2.70 USD M；Reagan（2026-02-04 與 02-17）合計約 $2.16 USD M；May、Lemasney、Daggs 等 2026 年 3 月賣出合計約 $1.45 USD M

解讀：2026 年 2–3 月賣出集中於股價 $85–95 區間，發生在指引更新後；2026 年 6 月後僅剩 CFO 一筆小額賣出。以上為 yf 原始資料，未判斷賣出動機（選擇權行使後賣出屬常見薪酬結構，但資料無法確認）。

## Ownership shifts

- 機構持股比例 87.9%（機構數 3,801），內部人持股 0.25%
- 前十大持股合計約 40.9%（BlackRock 9.45%、Vanguard Capital 6.51%、State Street 5.90%、JPMorgan 5.71% 為前四）
- 最近報告期（多為 2026 Q3，Norges Bank 為 Q2）前十大 5 家增持、5 家減持，無一致趨勢：
  - 增持：BlackRock +6.1%、Wells Fargo +6.8%、State Street +4.0%、JPMorgan +3.1%、Vanguard Capital +0.3%
  - 減持：Norges Bank -8.5%、Franklin -4.0%、Morgan Stanley -3.6%、Vanguard PM -0.7%、Geode -0.6%
- 結論：機構持股結構穩定，無明顯集中或撤離跡象。

## Net sentiment score

**綜合：偏多（中低信心）**

| 面向 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師 | 偏多 | 中高 | 63.6% 買進側、平均目標價隱含 +18%；但三個月動能轉弱，有 1 家量化評級降為 Sell |
| 內部人 | 中性偏空 | 中 | 6 個月無買入、僅 1 筆小額賣出；2026 年初至今累計賣出約 $18.5 USD M |
| 散戶 | 偏多 | 低 | StockTwits 88/100、LunarCrush 88% 正面，但日期不明、無 Reddit 驗證 |
| 機構持股 | 中性 | 中 | 前十大增減持各半，持股穩定 |

**Divergence flag：否**。散戶與分析師傾向同為偏多，內部人為中性偏空，不構成相反方向的分歧。需注意散戶資料時效性低，若日後取得 Reddit 或即時 StockTwits 樣本，結論可能改變。

本報告為情緒彙整，不構成買賣建議。

## 指標表

| 指標 | 數值 | 單位 / 備註 | 來源 |
|---|---|---|---|
| 收盤價（快取） | 80.04 | USD | yf 快取 2026-12-14 |
| 前收盤 | 82.43 | USD | yf 快取 |
| 52 週區間 | 74.41 – 98.75 | USD | yf 快取 |
| 市值 | 167.87 | USD B | 股數 2,097.3 M × 價格 |
| Forward / Trailing P/E | 18.3 / 14.4 | 倍 | yf 快取 info |
| 分析師家數（0m） | 22 | 家 | yf rec_summary |
| 買進側佔比（SB+B） | 63.6 | % | 三個月前 66.7% |
| Strong Buy / Buy / Hold / Sell / Strong Sell | 2 / 12 / 7 / 1 / 0 | 家 | yf rec_summary 0m |
| 平均目標價 | 94.57 | USD | yf 快取 info |
| 目標價最高 / 最低 | 117 / 57 | USD | yf 快取 info |
| 隱含上行（至平均目標價） | +18.1 | % | 94.57 / 80.04 - 1 |
| 6 個月內部人買入 | 0 | USD M | yf insider |
| 6 個月內部人賣出 | 0.59 | USD M（1 筆，CFO） | yf insider |
| 2026 年初至今公開市場賣出 | 約 18.5 | USD M（10 筆） | yf insider 加總 |
| 機構持股比例 | 87.9 | % | yf major_holders |
| 內部人持股比例 | 0.25 | % | yf major_holders |
| 前十大機構合計持股 | 約 40.9 | % | yf inst_holders |
| StockTwits 情緒 | 88 / 100（偏多） | 分數；日期不明 | AltIndex 聚合 |
| StockTwits 訊息量 | 約 18 | 則/日（+64% vs 三個月前） | AltIndex 聚合 |
| LunarCrush 正面比例 | 88 | % （335 則/24h） | LunarCrush 聚合 |
| Reddit 串文 | DATA_UNAVAILABLE | — | WebSearch 無結果 |
| 綜合情緒 | 偏多 | 中低信心 | 本報告 |
| 分歧旗標 | 否 | — | 本報告 |

SENTIMENT REPORT COMPLETE
