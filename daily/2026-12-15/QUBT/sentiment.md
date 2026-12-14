# Sentiment — QUBT as of 2026-12-15

資料時效註記: 系統日為 2026-12-14, 本報告以 2026-12-15 為 as-of。yf 資料取自 `prices/yf/QUBT.json` (refreshed 2026-12-14 09:47 UTC, 無 miss)。Yahoo 直連遭 proxy 403, 全部走快取。散戶與新聞資料來自 WebSearch 摘要, 日期多不完整。

## Analyst consensus
4 buy / 2 hold / 0 sell (共 6 家, strongBuy 0, strongSell 0), **%BUY = 66.7%**。yf `recommendations` 與 `rec_summary` 四個期間數字完全相同, 代表快照而非真正的歷史評等變化, 無法從工具判定近期升降評。

近期動作 (依 WebSearch, 非 yf):
- Cantor Fitzgerald: Hold, 目標價 $10 (2026-08-11 重申, 6 月亦為 $10)。
- Ascendiant Capital: Buy, 目標價 $27→$30 (2026-06-15), 後續 $32 (2026-08-26 Benzinga 條目)。全場最多頭。
- Rosenblatt: Buy 重申, 目標價 $22 (2026-06 底)。
- Northland Capital Markets: 首次覆蓋 Outperform, 目標價 $20 (2026-04-20)。
- Wedbush: Hold, 目標價 $12 (2026-05-11)。
- Wall Street Zen (非券商): 2026-06-13 由 Hold 調為 Sell。

目標價: yf 快取 targetMeanPrice $16.67、最高 $24、最低 $10。WebSearch 另引 Investing.com 平均 $18.67、最高 $30。兩來源不一致, 以 yf 快取為主, 報告內標示差異。現價 $5.46, 距平均目標價仍有大幅上行空間 (數字為分析師目標, 非建議)。

## Retail social
- Reddit: 本輪未取得 r/wallstreetbets 與 r/stocks 的 2026-12 貼文 (依指示以 WebSearch 取代直接 WebFetch, 搜尋未找到 WSB 相關 12 月內容)。唯一可見的 Reddit 數據為 Chart Exchange 的 2025-12 快照, 語氣分歧: 一則偏空 (認為公司並不真正製造量子電腦) 與一則偏多 (股價貴但上漲快)。依此無法判斷當前 Reddit tilt。
- StockTwits: AltIndex 估 "昨日" 約 1,485 次提及 (無明確日期), 2025 年中月均約 270–666 次。2026-03 StockTwits 報導指訊息量單週暴增約 602%, 同時有估值疑慮。12 月當期 sentiment 頁面未能擷取。
- X / 新聞: 2026-12-03 Finviz 報導指 QUBT 上漲, 原因為 NSA 於 12-02 發布的後量子密碼遷移建議, 並提到同業 Riverlane 募資 $140M 屬產業消息, 非 QUBT 直接投資。2026-12-09 Zacks 文章稱股價自上次財報後跌 12.9%, Zacks Rank #4 (Sell), 但預估值趨勢上修。
- 聲量: 相對 2025 年均值可能偏高 (StockTwits 估計值), 但無 12 月的可比基準數字, 只能定性判為 **中等, 信心低**。
- Themes:
  1. 量子產業炒作與估值爭議 (「概念股」 vs 營收不足)。
  2. 後量子密碼 (PQC) 政策消息是 12 月主要催化。
  3. 股價 YTD 約 -45%, 1 個月約 -11% (無日期快照)。
  4. 短期投機屬性, 多篇 Motley Fool 類文章稱為 meme 型交易。
  5. 空頭持倉偏高: yf `shortPercentOfFloat` 34.5%, 意味散戶與空方對立激烈。

## Insider activity
6 個月窗口 (2026-06-15 至 2026-12-15, USD):
- 公開市場買入: **$0.0M** (0 筆)。
- 公開市場賣出: **$0.0M** (0 筆)。
- 非市場性交易: CEO HUANG YUPING 於 2026-08-20 有股票授予 (@$8.95, 工具值 $5.23M) 與衍生性證券轉換 (@$8.14, 工具值 $4.76M)。yf 列出同一轉換事件兩次, 疑為重複列, 不應加總。性質為薪酬與授予, 非市場信號。
- 2026-05-28 的 $0 授予 (CEO、COO、Officer) 在窗口外。

窗口外背景 (不計入淨額):
- General Counsel ROBERTS CHRISTOPHER BRUCE 2026-03-11 賣出 78,262 股 (@$7.85, 約 $0.61M), 同日轉換 400,000 股 (@$6.85)。
- COO BEGLIARBEKOV MILAN 2026-01-07 賣出 2,860 股 (約 $0.03M)。
- 2025 年多筆大額賣出: CEO HUANG 2025-09-04 賣 1,000,000 股 (約 $14.4M); CFO BOEHMLER 2025-06 合計約 $6M。皆超過一年, 僅供脈絡。

解讀: 6 個月內無公開市場買賣, 內部人信號為中性。過去一年以高管減持為主, 2026 年下半年幾乎無市場交易。

## Ownership shifts
- 內部人持股 12.13%, 機構持股 48.81% (佔流通股 55.55%), 機構家數 439。
- 資料為 2026-09-30 的 13F 快照 (一季落後)。前十大機構合計約 67.2M 股, 佔已發行股數約 29.6%。
- 前十大機構淨變化約 **+3.1M 股** (加碼約 +3.9M, 減碼約 -0.8M), 相當於已發行股數約 +1.4%。
- 加碼者: Susquehanna +143%、Mirae Asset +63%、Morgan Stanley +16%、Geode +1.6%、State Street +1.4%、Vanguard Capital +1.3%。
- 減碼者: BlackRock -2.9%、Penserra -2.2%、Vanguard PM -1.1%、Defiance ETFs -1.4%。
- **機構流向: 淨流入 (小幅, 集中於少數加碼者)**。BlackRock 為最大持股卻小幅減碼, 需留意。

## Net sentiment score
Composite: **neutral, 偏多傾向, 信心低**。
- 分析師面: 偏多。4/6 Buy (66.7%), 達 Sentiment 條件 ≥60% BUY。但快照不具歷史性, 目標價來源互相衝突, 且 Wall Street Zen 近期降為 Sell (非券商, 權重低)。
- 內部人面: 中性 (6 個月無公開市場交易)。
- 機構面: 小幅淨流入, 但 13F 為 9/30 資料, 時效落後。
- 散戶面: 混合偏弱。新聞與 Zacks 偏空, PQC 消息偏多, 缺少 12 月 Reddit 與 StockTwits 直接數據。
- 整體信心: 低, 主因為散戶資料缺失、yf 資料為快取、目標價與時間戳不一致。

Divergence flag: **可能 (弱)**。分析師偏多 (66.7% BUY) 與散戶語氣 (混合偏弱、Zacks Sell 評級、34.5% 空單比例) 有方向差異, 但因散戶樣本不足, 無法確認為真實背離。

## Data gaps / 後續
1. Reddit JSON 與 StockTwits 直接端點未取得 (依任務指示改用 WebSearch), 散戶樣本偏薄。
2. yf `recommendations` 與 `rec_summary` 無歷史變化, 近期升降評依賴 WebSearch 且日期不完整。
3. 目標價來源不一致 (yf $16.67 vs Investing.com $18.67), 建議以 2026-12 的券商原始報告核實。
4. 13F 持股為 9/30 資料, 下一次 13F 更新後需重算機構流向。

## 指標摘要

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師 BUY 比例 (%BUY) | 66.7% | 4 Buy / 2 Hold / 0 Sell (共 6 家) |
| 分析師目標均價 | $16.67 (yf) / $18.67 (Investing.com) | USD, 來源不一致 |
| 目標價區間 | $10–$24 (yf) / $10–$30 (search) | USD |
| 機構流向 | 淨流入 (前十大約 +3.1M 股) | 股數, 9/30 13F |
| 機構持股比例 | 48.81% | 佔已發行股數 |
| 內部人持股比例 | 12.13% | 佔已發行股數 |
| 6 個月公開市場買入 | $0.0M | USD |
| 6 個月公開市場賣出 | $0.0M | USD |
| 6 個月非市場授予/轉換 (CEO) | 約 $5.2M 授予 + $4.8M 轉換 (可能重複列) | USD, 不計入淨額 |
| 做空佔浮動股比 | 34.5% | yf shortPercentOfFloat |
| 市值 | $1.24B | USD (= $5.46 × 226.9M 股) |
| 現價 | $5.46 | USD, 快取 |
| 散戶提及量 | 約 1,485 次 (StockTwits 估計, 無日期) | 定性: 中等, 信心低 |
| 綜合情緒 | Neutral (偏多, 信心低) | — |
| 背離旗標 | 可能 (弱) | 分析師偏多 vs 散戶混合偏弱 |

SENTIMENT REPORT COMPLETE
