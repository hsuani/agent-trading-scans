# Sentiment — VRT as of 2026-12-23

資料說明: yf 工具走 cache (Yahoo 端點被 proxy 403), cache 快照日期不明; 內部人交易最新一筆為 2026-10-05, 未見 2026-12-23 之後資料。WebSearch 結果日期混雜且彼此矛盾 (股價區間 $161 至 $305 不等), 下列價位不作為結論依據。Reddit / StockTwits 直接抓取本次未執行 (依指示改用 WebSearch), 散戶面以 WebSearch 摘要代替。

## Analyst consensus

| 指標 | 數量 | 占比 (32 家, 0m 快照) |
|---|---|---|
| BUY (含 strongBuy 4 + buy 23) | 27 | 84.4% |
| HOLD | 5 | 15.6% |
| SELL (含 strongSell) | 0 | 0.0% |

- 趨勢: 3 個月前為 29 家 (BUY 25 / HOLD 4), BUY 占比 86.2%。覆蓋家數增加 3 家, HOLD 由 4 增至 5, BUY 占比小幅下降約 1.8 個百分點。
- 近期評等與目標價 (WebSearch, 日期已標註):
  - 2026-12-04: BMO Capital Markets 目標價由 $331 下修至 $279, 維持 Outperform。
  - 2026-11-24: Evercore ISI 目標價由 $325 下修至 $275, 維持 Outperform。
  - 2026-11-11: JPMorgan 首次覆蓋, Neutral, 目標價 $240。
  - 2026-11-02: GLJ Research 目標價由 $188 微調至 $187, 維持 Sell (屬少數空方)。
  - 較早期 (日期不明): Baird 由 Outperform 降至 Neutral, 目標價 $200 (由 $320 下修)。Barclays 升至 Overweight 與 Wolfe Research 降評屬 2026 年初與 2025 年 12 月, 不計入近期趨勢。
- 共識目標價: 單一 Benzinga 快照 (12/2) 為 $308.68, 但該快照 21/25 Buy 與 yf 32 家計數不一致, 且與近期多家下修目標價的方向不符, 僅作參考。
- 觀察: 評等仍以 BUY 為主, 但近一個月目標價連續下修 (BMO、Evercore), 方向偏向"評等維持、目標價收斂"。yf 工具未提供逐筆升降評事件與目標價歷史, 此部分為不完整。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): WebSearch 未回傳 VRT 相關討論串, 本次無法取得樣本與 tilt。
- StockTwits / X: WebSearch 找到一則 StockTwits 新聞 (日期不明) 稱股價單日大漲超過 10% 並創高, 主因為一波目標價上調, 標題用詞為 "retail sentiment explodes"。此為偏多的單日情緒, 不代表持續性。
- Quiver Quantitative 的 AI 摘要描述散戶貼文為"樂觀與謹慎並存"。來源平台未註明。
- 聲量: 無法量化 (缺乏 Reddit / StockTwits 直接計數), 以定性判斷為一般水準, 未見明顯異常暴增。
- 散戶 tilt: 混合偏謹慎 (mixed-to-cautious)。主要看點是 AI 資料中心需求與基本面 (營收與 EPS 成長), 反對聲音集中在估值 (P/E 壓縮) 與近期股價回檔。

Themes:
- 多方: AI 資料中心基建需求、EPS 高成長、過去數季多數超預期 (Barchart)。
- 空方: 估值偏高 (Trefis 指 P/E 壓縮與高於內在價值約 14%)、內部人持續賣出、股價自高點回落。
- 引述 (≤15 字, 摘自 WebSearch 摘要): "wall of worry is too high despite strong fundamentals" (Baird 研究標題)。

## Insider activity

6 個月窗口 (2026-06-23 至 2026-12-23) 內:

| 類別 | 金額 (USD M) | 說明 |
|---|---|---|
| 公開市場買入 | 0.00 | 未見 |
| 公開市場賣出 | 3.88 | 1 筆, MONSER EDWARD L (Director), 2026-09-01, 15,287 股, 價格區間 $249.43 至 $256.36 |
| 淨額 (買 − 賣) | -3.88 | 淨賣出 |
| 其他 (不計入淨額) | — | 股票授予 (RESHA MICHAEL 2026-10-05 約 $0.81M 授予價值; 多名高管 2026-06-25 與 2026-03-26 小額授予); CEO ALBERTAZZI 2026-09-08 贈與 118,523 股 |

- 驗算: 15,287 股 × 約 $253.8 ≈ $3.88M, 與工具回傳金額一致。
- 重點人物: 董事 MONSER 為窗口內唯一公開市場賣出者。CEO 與 CFO 在窗口內無公開市場交易, 僅有授予與贈與。
- 參考 (窗口外, 12 個月脈絡): 2026-02 至 2026-03 出現大額賣出, 包括董事 FRADIN ROGER B (約 $51.4M, 2026-02-27)、董事 REINEMUND STEVEN S (約 $25.4M, 2026-02-26)、董事 MONSER (約 $19.0M, 2026-03-06)、董事兼高管 COTE DAVID M (約 $10.2M)、董事 VAN DOKKUM (約 $9.8M)、高管 KARLBORG ANDERS (約 $7.5M)。合計約 $123M。6 個月窗口內的賣壓已明顯低於早期。
- WebSearch 補充: Quiver 統計近 6 個月內部人公開市場交易 7 筆, 皆為賣出、0 筆買入, 與 yf 結果方向一致。

## Ownership shifts

- 機構持股比例: 83.9% (流通股比例 84.1%), 機構家數 2,674。
- 內部人持股比例: 0.25%。
- 趨勢: yf 僅提供單一快照, 無歷史機構持股變化, 無法判定機構資金流向為淨流入或淨流出。
- 機構資金流向: 無法判定 (資料不足)。高機構持股比例本身代表籌碼集中於專業投資人, 但不等於近期加碼。

## Net sentiment score

- 分析師面: 偏多 (BUY 84%, 無 SELL 評等), 但近期目標價連續下修, 動能減弱。
- 內部人面: 偏空 (6 個月淨賣 $3.88M, 0 筆買入), 力度較 2026 年初明顯減弱。
- 散戶面: 混合偏謹慎, 無明確方向, 缺乏直接量化資料。
- 綜合: 中性偏多 (neutral-to-bullish), 信心度 低至中。分析師評等支撐多方, 內部人賣出與目標價下修抵銷部分正面訊號。
- 分歧旗標: 部分分歧 (弱)。分析師評等偏多, 散戶與內部人交易偏謹慎, 兩者方向不完全一致。散戶資料薄弱, 分歧程度的判斷需保留。

## Summary table

| 項目 | 結果 |
|---|---|
| 分析師共識 (% BUY / HOLD / SELL) | 84.4% / 15.6% / 0.0% (32 家) |
| 機構資金流向 | 無法判定 (僅有快照, 機構持股 83.9%) |
| 散戶整體情緒 | 混合偏謹慎 (mixed-to-cautious), 信心度低 |
| 內部人 6 個月淨額 | 淨賣 $3.88M, 0 筆買入 |
| 綜合情緒 | 中性偏多, 信心度低至中 |
| 分歧旗標 | 部分分歧 (弱) |

SENTIMENT REPORT COMPLETE
