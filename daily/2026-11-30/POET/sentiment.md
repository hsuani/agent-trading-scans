# Sentiment — POET (POET Technologies) as of 2026-11-30

## 資料可得性

| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 回傳全為 0 (strongBuy/buy/hold/sell/strongSell 皆 0, 期間 0m 與 -1m 皆然). 這應視為**資料缺漏**, 不是「0 位分析師」. 未見 cache 訊息. |
| yf insider | 正常回傳, 含 2026-05 至 2026-08 交易紀錄 |
| yf major_holders | 正常回傳, 僅單一快照, 無時間序列 |
| Reddit (WebSearch) | 僅找到 2026-05 前後內容, 無 2026-11 貼文可驗證 |
| StockTwits (WebSearch) | 最近可辨識讀數為 2026-07-15 (由 bearish 轉 bullish). 另一摘要提及 2026-11-16 讀數, 但內容互相矛盾, 信心低 |
| WebFetch | 依使用者指示未對財經網站使用 WebFetch |

Yahoo cookie/crumb 取得失敗 (ConnectionError), 但 yf 其餘資料仍有回傳.

## Analyst consensus

- 分布: **無法取得** (yf rec_summary 全 0, 視為缺漏). 因此無法計算 %BUY.
- 外部線索 (WebSearch, 日期不一, 僅供參考, 不能當作正式共識):
  - Stockchase 摘要: 最新評等 "DON'T BUY", 1 家 BUY、1 家 SELL.
  - Benzinga 共識目標價 $6.25 (USD, 日期未確認).
  - Fintel 平均目標價 $7.80 (較舊).
  - Koyfin 12 個月平均目標價 $17.50 (經 StockTwits 引用, 日期未確認). 此數字與上兩者差距極大, 應視為不可靠.
  - TipRanks: Underperform Smart Score, 但 blogger sentiment 為 Bullish.
- 近期評等變動: yf recommendations 無資料, 無法列出升降評等紀錄.

## Retail social

- **Reddit**: 無法確認 2026-11 的討論量與語氣. 可找到的最近討論為 2026-05 (r/wallstreetbets 有 5 月 19 日貼文預測年底 $40, 依據為大額增資與 AAOI 的股價先例). 同期亦有 Reddit 情緒工具數據顯示 4 月底極度看空 (very_bearish 分數 8 至 12), 股價單日重挫 45%, 並有集體訴訟. 整體傾向: 多空對立, 近期無法判定.
- **StockTwits**: 2026-07-15 由看空轉看多, 訊息量增加逾 58%, 當日股價上漲逾 10%. 2026-11 讀數說法互相矛盾 (一則標題為 "Stock Plunges After Q3 Earnings", 另一則稱仍為 bullish). 信心低.
- **X / 新聞**: 未找到可靠的 2026-11 X 討論摘要.
- **關鍵聲音**: Photon Capital 的觀點 (引述, 不超過 15 字): "POET no longer needs another contract announcement." 其意思是市場要的是訂單轉化為出貨與營收, 不是再一則合約公告.
- **做空與促銷指控**: 空單比率約 8.6% (接近歷史高點, 相較 2 月的 6.1%). Wolfpack Research 指控股票促銷. Night Market Research 揭露空單部位. Benzinga 顯示 short interest 13.2%, 標示 "Rising — Bearish", put/call 0.35 標示 bullish.
- **主要主題**:
  1. 訂單與營收轉化 (對 Celestial AI 訂單取消的反應仍是負面記憶)
  2. 財報落差 (Q3 與 Q4 財報後股價反應劇烈)
  3. 稀釋與增資 (大型 $75M 募資後的情緒分歧)
  4. 做空與促銷爭議
  5. AI 光學題材 (NVIDIA 提及 optics 技術引發短期熱度)
- **討論量**: 相對於 2025 年底的 meme 型熱潮, 2026-11 的可辨識討論量偏低, 但缺乏直接計數, 只能定性判斷.
- **Retail tilt**: 混合偏空 (近期財報反應偏負面, 空頭比率高), 信心低.

## Insider activity

以 2026-05-30 至 2026-11-30 的 6 個月視窗計算 (單位 USD M). 只計入有價格的 "Disposition in the public market" 作為賣出; "Exercise of options" 列為行權, 不計為買入.

| 項目 | 金額 (USD M) | 筆數 |
|---|---|---|
| 公開市場買入 (Acquisition in the public market) | 0.00 | 0 |
| 公開市場賣出 (Disposition) | 約 3.86 | 約 24 |
| 選擇權行權 (Exercise, 非買入) | 約 0.23 | 6 |
| **淨額 (買入 − 賣出)** | **約 −3.86** | |

- 驗算: 賣出加總 = 3.86M USD, 其中 2026-06-05 與 06-03 兩天約 2.15M USD, 2026-08-07 至 08-19 約 0.85M USD. 筆數與金額以上方數字為準.
- **主要賣出者** (資料標示職稱為 "Senior Officer" 或 "Director", 未標示 CEO/CFO):
  - Kevin Barnes (Senior Officer): 2026-06-05 賣出 50,750 股 @ $11.25 (約 $0.57M); 2026-05-20 另有大量賣出 (不在視窗內); 2026-08-10 @ $8.93 (約 $0.13M)
  - Mo Jinyu (Senior Officer): 2026-06-05 賣出 60,000 股 @ $10.82 (約 $0.65M); 2026-06-03 賣出 30,000 股 @ $14.65 (約 $0.44M)
  - Lee James (Director / Senior Officer): 2026-06-12 賣出 25,000 股 @ $14.68 (約 $0.37M); 2026-06-03 賣出約 34,375 股 (約 $0.5M)
  - Thomas Mika (Senior Officer): 2026-08-07 賣出 45,799 股 @ $8.93 (約 $0.41M)
  - Venkata Kankipati (Senior Officer): 2026-08-07 賣出 23,241 股 @ $8.93 (約 $0.21M)
  - Glen Riley (Director): 2026-08-19 賣出 10,892 股 @ $9.45 (約 $0.10M)
- **解讀**: 6 個月內無任何公開市場買入紀錄, 賣出集中在 2026-06 (股價約 $10–15) 與 2026-08 (約 $9). 股價後續下跌, 但賣出價格仍遠高於 11 月的約 $5 (WebSearch 所見). 高層持續賣出, 偏負面訊號.
- 內部人持股僅 0.07%, 對持股結構影響有限.

## Ownership shifts

- 機構持股: 16.61% (流通股中 16.62%), 機構數 188 家 (yf major_holders).
- 趨勢: **無法判定**. 僅單一快照, 無前期比較數據, 無法判斷機構淨增減.
- 機構持股比例偏低, 股價對少數股東與散戶的敏感度可能較高 (推論, 信心中).

## Net sentiment score

- **Composite: 偏空 (confidence: 低)**
  - 分析師面: 資料缺漏, 無法評分 (中性待定)
  - 散戶面: 混合偏空, 2026-07 短暫轉多後, 2026-11 讀數矛盾, 空頭比率高
  - 內部人面: 6 個月淨賣出約 $3.86M, 無公開買入 (偏空, 信心中)
  - 機構面: 持股 16.6%, 無趨勢資料 (中性待定)
- **Divergence flag: 無法判定.** 分析師端無可用數據, 無法比較與散戶的方向是否相反.
- 本報告為情緒描述, 不構成任何交易建議.

## Metrics table

| 指標 | 數值 | 說明 |
|---|---|---|
| Analyst consensus % BUY | **N/A** | yf rec_summary 全 0, 視為資料缺漏 |
| 分析師目標價 (Benzinga 共識) | $6.25 (USD) | 日期未確認, 與其他來源衝突 |
| 內部人 6 個月淨額 | 約 −3.86 USD M | 0 筆公開買入, 約 24 筆賣出 |
| 機構持股比例 | 16.61% | 單一快照, 188 家 |
| **Institutional flow direction** | **無法判定** | 僅單一快照, 無時間序列 |
| 空單比率 | 約 8.6% (2026 年資料) | 接近歷史高點 |
| 散戶 tilt | 混合偏空 | 信心低 |

SENTIMENT REPORT COMPLETE
