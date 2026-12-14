# Sentiment — IBM as of 2026-12-15

> 資料時點注意: 執行日為 2026-12-14, 報告日期指定為 2026-12-15。搜尋結果最新僅到 2026-12 初 (約 12/03–12/07), 無 12/15 當日資料。Yahoo 端點 (finance / query1 / query2) 在本 session 遭 proxy 403, yf 工具使用快取 (cache fallback)。

## Analyst consensus

**13 buy / 11 hold / 2 sell** (rec_summary 0m; buy = strongBuy 3 + buy 10; sell = sell 1 + strongSell 1)。**% BUY = 50.0%**。

- 三個月趨勢: -3m 為 12 buy / 10 hold / 2 sell (50.0%), 過去三個月 %BUY 持平, 買方家數 +1、持有家數 +1、賣方家數不變。
- Recent moves (WebSearch, 部分日期不確定):
  - 目標價上修: Citi 280 → 345 USD; JPMorgan 269 → 293 USD; RBC 270 → 300 USD (維持 Outperform); BofA 280 → 300 USD (維持 Buy); Jefferies 目標 330 USD (維持 Buy)。
  - 下修或保守: Morgan Stanley 目標 217 USD (報導日期 12/07/2026); Wedbush 目標 276 USD (11/25/2026, 評級未確認); UBS 目標 236 USD (Neutral, 日期未確認); Truist 持保守評等。
  - 評等變動 (yf 無逐筆升降評紀錄, 以下為單一來源): Oppenheimer 7/15/2026 由 Outperform 降為 Perform; HSBC 7/14/2026 降為 Reduce。DZ Bank 升為 Buy, 目標 295 USD (年份不明)。
- 目標價共識不一致: 某 Benzinga 預覽為平均 268 USD (區間 217–300), 另一來源為 315.15 USD。兩者差距大, 建議以 analyst rating 原始紀錄為準。
- 解讀: 評等結構偏中性, 買方占比未變, 但目標價上修集中於大型券商, 同時也有低目標價 (217) 的新增保守看法。

## Retail social

- **Reddit**: 依任務指定以 WebSearch 取代 Reddit 直接 JSON 抓取, 未取得 r/wallstreetbets 或 r/stocks 的 12 月原始貼文。可用的間接紀錄僅有: 2026-06 Axios 報導 IBM 成為 meme stock, WSB 提及與 call 買盤大增 (與 Trump 相關話題連動); 2026-02 r/wallstreetbets 將回檔視為買點, r/stocks 語氣偏冷 (聚合站摘要, 非原文)。傾向: 近期無可靠的 12 月 Reddit 傾向數據, 歷史紀錄為偏多但有分歧。
- **StockTwits / X**: StockTwits 相關報導 (WebSearch 來源) 指出過去一個月散戶情緒維持在 "extremely bullish" 區間, 12 月股價 (依報導) 反彈約 11%, 年初至今約 -7%。報導數據來源不同, 年初至今漲跌幅有衝突, 僅供參考。
- **Buzz volume**: 定性判斷為中等。12 月有分析師目標價上修與量子 (quantum) 與後量子密碼 (post-quantum cryptography) 話題推動, 但未取得可靠的提及次數, 無法與常態相比。
- **Themes (重複出現)**:
  1. 量子運算與後量子密碼 (Goldman、Jefferies、RBC 都提到); 多數為正面。
  2. 生成式 AI 侵蝕顧問與現代化 (modernization) 營收的風險, 為主要看空論點 (TradingKey 與 Anthropic 相關報導)。
  3. 估值: 2025 年漲幅約 40% 後的 "fully priced" 質疑 (舊文章, 2025-12)。
- 代表性散戶意見 (≤15 字引述, 為 StockTwits 報導文字): "extremely bullish" 情緒區間。

## Insider activity

6mo 期間 (2026-06-15 至 2026-12-15): **Net 6mo: $0 open-market buys, $5.76M sells** (單一筆)。

| 日期 | 姓名 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-26 | THOMAS ROBERT DAVID | Officer | 公開市場賣出 @ 230.32 | 25,000 | 5.76 |
| 2026-07-01 | ROBINSON ANNE | Officer | 無價格紀錄 (類型未明) | 7,295 | 無 |
| 2026-06-04 | FEHRING NICOLAS A. | Officer | 贈與 (Stock Gift) | 400 | 0 |

- 驗算: 25,000 × 230.32 ≈ 5.758M USD, 與工具值相符。
- 6mo 之外的背景: 2026-01-30 董事 FARR DAVID N 公開買進 1,000 股 @ 304 (約 0.30M USD); 2026-02-25 董事 MIEBACH MICHAEL 買進 434 股 @ 233.33 (約 0.10M USD) 與 HOWARD MICHELLE J. 買進 50 股 @ 237.83 (約 0.01M USD)。董事端有小額買進, 高階主管 (CEO KRISHNA ARVIND、CFO KAVANAUGH JAMES J.) 近 6 個月無公開市場買賣紀錄。
- 2026-02 多筆高階主管無價格紀錄的交易 (如 CEO KRISHNA ARVIND 16,903 股), 類型未在工具中標註, 可能為歸屬或稅務代扣, 未計入買賣淨額。

## Ownership shifts

- insidersPercentHeld 0.16%; institutionsPercentHeld 64.6%; institutionsCount 4,297。
- 最新 13F 季 (2026-09-30) 前十大機構合計約 3.10 億股, 淨變動約 -766 萬股 (-2.4%)。
  - 主要減持: Capital World Investors -32.5% (約 -527 萬股); JPMorgan -13.9% (約 -174 萬股); Northern Trust -7.7%; BlackRock -1.0% (仍為第一大, 8.04%, 約 20.9B USD 市值)。
  - 增持: BofA +4.8%; Geode +2.1%; Vanguard Capital Management +0.5%。
- 方向: 前十大機構淨流出, 集中於單一大型主動基金; 指數型機構持股變動小。整體機構流向為**淨減 (mildly negative)**。

## Net sentiment score

- **Analyst tilt**: 中性偏多 (50.0% BUY, 持平; 目標價上修多於下修, 但有保守評等新增)。
- **Retail tilt**: 偏多 (StockTwits 極度看多敘述, 量子話題主導)。證據品質中等, 無可靠 Reddit 12 月樣本。
- **Insider**: 偏空 (6mo 無買進, 1 筆 5.76M USD 賣出), 但董事於 2026 年初有小額買進。
- **Institutional flow**: 偏空 (前十大淨減 2.4%)。
- **綜合**: **中性 (neutral)**, 信心 **低-中**。看多的來源 (散戶、分析師目標價) 與看空的來源 (內部人賣出、機構淨減) 強度相當, 且資料日期與來源一致性不足。

**Divergence flag: 否 (weak)**。散戶偏多與分析師 50/50 中性不算方向相反; 但內部人賣出與散戶偏多之間存在明顯分歧, 值得後續追蹤。


## 指標表

| 指標 | 數值 | 單位/備註 |
|---|---|---|
| Analyst consensus % BUY (current, 0m) | 50.0% (13 / 26) | 家數 |
| Analyst consensus % BUY (-3m) | 50.0% (12 / 24) | 家數, 持平 |
| Analyst hold / sell | 11 / 2 | 家數 |
| Institutional flow direction (top-10, 2026-09-30) | 淨減 -2.4% (約 -766 萬股) | 股數 |
| Insider net 6mo | 買進 0 / 賣出 5.76 | USD M |
| Insider notable | THOMAS ROBERT DAVID (Officer) 賣出 25,000 股 @ 230.32 | USD |
| Institutions % held | 64.6% | 百分比 |
| Insiders % held | 0.16% | 百分比 |
| Retail tilt | 偏多 (定性) | 無量化 |
| Composite sentiment | 中性, 信心低-中 | 綜合判定 |
| Divergence flag | 否 (弱) | 內部人 vs 散戶 |

SENTIMENT REPORT COMPLETE
