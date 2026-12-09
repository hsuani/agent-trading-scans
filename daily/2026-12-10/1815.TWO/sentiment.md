# Sentiment — 1815.TWO 富喬 (Fulltech Fiber Glass) as of 2026-12-10

注意事項：(1) 任務指定 as-of 2026-12-10，但系統日期為 2026-12-09；快取 `_refreshed_at` 為 2026-12-09 20:32Z，本報告以此為準。(2) 沒有直接用 Reddit、StockTwits、TWSE，改用 WebSearch。

## 資料可得性總表

| 來源 | 狀態 | 說明 |
|---|---|---|
| yf rec_summary / recommendations | DATA_UNAVAILABLE | 快取為空陣列；info 內 recommendationKey、numberOfAnalystOpinions、targetMeanPrice 皆為 null |
| yf insider | DATA_UNAVAILABLE | 快取為空陣列，無 6 個月內交易明細 |
| yf major_holders | 可用 | 快取（refreshed 2026-12-09） |
| yf earnings_dates | 可用 | 最近一次財報 2026-11-13 |
| Reddit / StockTwits | 封鎖 | 未抓取 |
| PTT / Dcard 等論壇 | WebSearch 未抓到 | 只搜到新聞轉載，無網友原文 |

## Analyst consensus
DATA_UNAVAILABLE：快取無評等分布、無平均目標價，無法給出 N buy / N hold / N sell。
WebSearch 找到的目標價皆為本土投顧或來源不明，數字彼此不一致，未標明日期與機構，不列為共識：
- 一篇報導引述「買進、目標價 180 元」，未註明發布機構。
- 理周投研部目標價 135 元。
- 一篇標題提及「瞄準 141.5 元」，評等來源不明。
- TradingView 頁面（無明確日期）顯示單一分析師目標價 128 元，並列 one-month 買進訊號。
- 未找到外資評等明細。

Recent moves：無可確認的 upgrade 或 downgrade 紀錄。基本面面向的分析師修正是正面的：最近一季 EPS 1.28 對比預估 1.05，超出 22.18%（快取 earnings_dates）。

## Retail social
- Reddit / StockTwits：封鎖，未抓取。
- PTT / X / 論壇：WebSearch 未找到網友原文，無法判斷多空比例。
- 新聞面語氣偏多：
  - 2026-11-30 法說，估 2027 年 Low DK 與 Low CTE 合計營收占比逾六成，Low DK2 為主要成長動能。
  - 泰國新廠投資約 31 億元，預計 2027 下半年量產，市場關注初期折舊壓力。
  - 前三季稅後純益 20.82 億元，年增近 4 倍，EPS 3.41。
  - 玻纖布供不應求，公司 7 月表示泰國新產能尚未開出即已被客戶訂滿。
- 新聞中也有負面提醒：本業高度跟隨 PCB 景氣循環，需求轉弱時售價與產能利用率會下滑；一篇報導提到當日沖率約 36%，短線投機成分高。
- 一篇報導提到股價「不漲反跌」，但日期不明，不採信為當前走勢。

Buzz volume: 無法量化（只有新聞量，無社群原始量）。定性判斷為新聞曝光度高，集中在玻纖布漲價與 AI 高速傳輸題材。

Themes（新聞層面）:
1. AI 高速傳輸與 Low DK2 / Low CTE 高階玻纖布需求。
2. 玻纖布漲價與供不應求（E-glass 新單調漲 30%，FLD2 調漲 15%）。
3. 泰國新廠產能與折舊。
4. PCB 景氣循環風險。

## Insider activity
DATA_UNAVAILABLE（6 個月窗口內）。快取 insider 為空。
WebSearch 找到的 Yahoo 股市內部人頁面列出 2026/01/12 一批申報，多為信託持股：董事張元賓申報 441 張（信託）、經理人黃少梅 117 張（信託）。這批資料距今超過 6 個月，且性質為信託申報，不能當作買賣訊號。
另有公司公告：2026-06-26 因限制員工權利新股收回註銷，減資 35 萬元、消除 35,000 股，屬技術性註銷，非內部人買賣。
Net 6mo：無法判定。

## Ownership shifts
快取 major_holders：
- insidersPercentHeld 23.95%
- institutionsPercentHeld 20.25%（float 口徑 26.62%）
- institutionsCount 27

快取 inst_holders 為空，無法判斷法人持股的季度變化趨勢，只有單點快照。
股本參考：sharesOutstanding 614,027,462 股。

## Price reference（快取，僅供換算，非情緒結論）
- currentPrice 110 TWD（快取）。
- marketCap 約 675.4 億 TWD（67,543,019,520 TWD；換算驗證：614.0M 股 × 110 TWD ≈ 675 億 TWD，單位一致）。
- 前三季稅後純益 20.82 億 TWD，EPS 3.41，與 H1 營收 40.13 億 TWD 等數字來自新聞，單位為 TWD 億，未與快取財報逐項核對。
- 單位註記：TWD 金額以億表示，本報告未混用 B。

## Net sentiment score
Composite: 中性偏多（neutral-to-bullish），信心：低（low）。
理由：
- 基本面與新聞面偏多（法說、EPS beat、高階玻纖布題材）。
- 分析師評等與目標價資料缺失，無法確認 sell-side 傾向。
- 內部人與社群資料皆缺，無法驗證多空一致性。

Divergence flag: 無法判定。分析師端資料不足，無法比較零售與分析師方向，因此不標記 divergence。

關鍵缺口（若要升級信心，需補）：
1. 取得 Yahoo rec_summary 與 target 的實際快取，或改用可用投顧報告。
2. 取得 6 個月內 insider 明細（TWSE / MOPS 董監申報）。
3. 取得 PTT 股票板、Dcard 原文搜尋結果以量化 retail tilt。

SENTIMENT REPORT COMPLETE
