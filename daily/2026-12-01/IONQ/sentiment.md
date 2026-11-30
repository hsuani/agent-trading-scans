# Sentiment — IONQ as of 2026-12-01

資料來源說明：Yahoo 即時端點在沙箱中被阻擋，`pipeline/tools/yf.py` 改以快取 `prices/yf/IONQ.json` 回傳（rec_summary、insider、major/inst holders）。Insider 快取最新一筆為 2026-09-10。Reddit / StockTwits 直連遭阻擋，本報告僅以 WebSearch 取得的間接線索補充。`recommendations` 子命令回傳內容與 `rec_summary` 相同，故無逐筆升降評等歷史。

## Analyst consensus

分析師評等分布（家數，來源：yf 快取 rec_summary）

| 評等 | 本期 (0m) | 一個月前 (-1m) | 三個月前 (-3m) |
|---|---|---|---|
| Strong Buy | 1 | 1 | 1 |
| Buy | 11 | 11 | 10 |
| Hold | 2 | 2 | 2 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 |

目前合計 14 家：12 Buy / 2 Hold / 0 Sell，Buy 佔 86%。三個月內 Buy 由 10 家增至 11 家（淨增 1 家，屬評等上調或新覆蓋，快取未標註來源）。

近期動向（WebSearch 線索，未全部經一手來源確認）：
- **Cantor Fitzgerald** 於 11/6（Q3 財報隔日）將目標價由 $70 下調至 $60，報導稱仍有約 84% 上漲空間。
- **Jefferies** 曾以 Buy 初始覆蓋，目標 $100，初始覆蓋日期未確認。
- **Wedbush** 以 Outperform、目標 $75 初始覆蓋（一篇 8/3 報導）。
- **Mizuho** 目標價約 $61（約 2026 年 4 月資料）。
- **J.P. Morgan** Neutral 初始覆蓋，Nasdaq 標示日期為 2025 年 11 月，屬舊資料。
- 11 月內未找到其他已確認的主要券商升降評等。
- 目標價共識無法驗證：某來源引用 $75.50 平均目標價，但該數字來自較舊的 Barchart 資料。
- 24/7 Wall St. 的 $28.03 (2026) / $35.03 (2027) 為模型推估，非分析師評等，不納入共識。Weiss Ratings 的 D+ (Sell) 為量化評等，亦不納入。
- 來源之間家數不一致：Benzinga 引用 19 家 Buy，yf 快取為 14 家。本報告以 yf 快取為準。

## 機構與內部人流向

### 內部人交易（近 6 個月：2026-06-01 至 2026-12-01，金額單位 USD）

| 項目 | 金額 (USD) | 筆數 |
|---|---|---|
| 公開市場買入 (Purchase) | $0 | 0 |
| 公開市場賣出 (Sale) | $602,780（約 $0.60M） | 4 |
| 淨額 | 約 -$0.60M（淨賣出） | — |
| 股票授予 (Stock Award，無現金價值) | 0 | 約 10 筆，皆為董事 |

明細（全部為董事 Director，無 CEO / CFO 交易）：

| 日期 | 內部人 | 性質 | 股數 | 價格 | 金額 (USD) |
|---|---|---|---|---|---|
| 2026-06-18 | Gabrielle B. Toledano | 賣出 | 2,757 | $55.01 | $151,663 |
| 2026-06-18 | Kathryn K. Chou | 賣出 | 2,757 | $55.02 | $151,690 |
| 2026-06-18 | John W. Raymond | 賣出 | 3,815 | $55.01 | $209,863 |
| 2026-09-10 | John W. Raymond | 賣出 | 2,407 | $37.21 | $89,564 |

解讀：6 月的賣出集中在約 $55，屬於董事個人層級、金額小（不到 $0.3M/人）。9 月的賣出價格已降至 $37 附近。快取無法辨識是否為 10b5-1 預設計畫，因此不能判定是否為看空訊號。窗口內無任何公開市場買入。較早期（窗口外）曾有 Teuber 於 2026-02-27 以 $38.38 買入 $115,155 的紀錄，可作為對照。

### 持股集中度（快取資料，13F 為 2026-09-30 季末）

- 內部人持股：約 0.62%。
- 機構持股：約 41.5%，機構家數 1,008。
- 前 9 大機構 Q3 股數變動（依 pctChange 反推，估算值）：合計約 +390 萬股，屬於小幅淨增。
  - 增加：Goldman Sachs +82%（基數小）、Bank of America +30%、Vanguard Capital Management +15%、Vanguard Portfolio Management +11%。
  - 減少：UBS -24%、BlackRock -9%、Morgan Stanley -2%。
- 結論：機構持股結構分歧，沒有明顯的集中化或撤離趨勢。13F 資料有 45 天延遲，且快取只有 Q3 一季，無法判斷近期動向。

## Retail social

- **Reddit**：直連 WallStreetBets / r/stocks 搜尋被阻擋，依規定不重試。WebSearch 只找到 2026 年 2 月 r/wallstreetbets 的一則貼文，IONQ 情緒一度升至 84（Very Bullish），但很快消退。11 月沒有可用的 Reddit 樣本，無法判定近期 tilt。
- **StockTwits**：直連被阻擋。WebSearch 線索如下：
  - 8 月的一項 StockTwits 投票顯示，約 81% 受訪者仍看好未獲利的量子股。
  - 11 月一篇標題為「Retail Bulls See Long-Term Value」的文章指出，財報後股價大跌，但散戶仍看重長期價值（發布日期未確認）。
  - 5 月時 IONQ 情緒曾短暫升至 "extremely bullish"。
- **X / 新聞**：
  - 11/5 股價下跌 10.5%，主要受晶片與 AI 股拋售影響（Motley Fool）。
  - 11/6 Q3 財報：營收約 $173.8M（年增 336%），調整後每股虧損 -$0.29，優於預期的 -$0.30。
  - 一篇 Kerrisdale 空方報告批評營收倍數「荒謬」（日期未確認）。
  - 11/13 有高階主管人事異動（Trefis 資料，未經一手來源確認）。
  - MarketBeat 指出近一個月空單部位增加 17.9%，並提及約 $2B 股權募資的稀釋疑慮。

**Top themes**
1. 營收高成長與虧損擴大之間的落差。
2. 量子股板塊（IONQ / RGTI / QBTS）同步波動。
3. 稀釋風險與募資疑慮。
4. 空方報告與高估值質疑。
5. 高階主管人事變動。

**Tone**：長期敘事偏多（看營收與技術），短期價格動能與空單增加偏空。

## 綜合情緒評分

| 面向 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師 | 偏多 | 中高 | 12/14 Buy，0 Sell；但 Cantor 目標價下修 |
| 內部人 | 偏空（弱） | 中 | 6 個月淨賣 $0.60M，全為董事，無買入 |
| 機構 | 中性 | 中 | 前 9 大淨增約 390 萬股，結構分歧 |
| 散戶 | 中性偏空 | 低 | 價格動能偏空、空單增加；11 月直接樣本不足 |

**綜合**：中性偏空（Composite: neutral-to-bearish），信心中低。資料缺口主要在散戶面（Reddit / StockTwits 直連全部被阻擋，只能依 WebSearch 片段判斷）。

**Divergence flag**：是。分析師整體偏多（Buy 佔 86%），但散戶的近期情緒與價格動能偏空。這種分歧值得留意，但因散戶樣本不完整，信心僅為低至中。

## 資料限制
- Reddit / StockTwits 直連遭阻擋，未取得 11 月的直接樣本。
- `recommendations` 無逐筆評等歷史，升降評等只能依 WebSearch 片段拼湊。
- Insider 快取最新一筆為 2026-09-10，11 月以後的內部人交易無法確認。
- 機構持股僅有 2026-09-30 季末資料。
- 多個 WebSearch 片段的日期與數字不一致，已在上文標註。

## 參考來源（WebSearch 線索）
- https://www.tikr.com/blog/cantor-fitzgerald-cut-its-ionq-target-to-60-it-still-sees-84-upside
- https://weissratings.com/en/instant-news-alerts/ionq-inc-ionq-down-5-3-time-to-unwind-the-position
- https://247wallst.com/investing/2026/11/06/ionq-beat-and-raised-can-the-quantum-stock-buck-the-tech-selloff
- https://fool.com/investing/2026/11/05/why-ionq-stock-just-fell-10-5-today
- https://stocktwits.com/news-articles/markets/equity/ionq-stock-falls-hard-as-ballooning-losses-outweigh-record-sales-raised-outlook-but-retail-bulls-see-long-term-value/cZXbGhGRefa
- https://www.nasdaq.com/articles/jp-morgan-initiates-coverage-ionq-ionq-neutral-recommendation
- https://www.marketbeat.com/instant-alerts/ionq-nyseionq-trading-up-15-whats-next-2026-08-17/

SENTIMENT REPORT COMPLETE
